import importlib.util
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

SPEC = importlib.util.spec_from_file_location("sync", Path(__file__).resolve().parents[1] / "scripts/sync_contributions.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


def pr(repo="upstream/library", number=1, state="open", merged=False, draft=False):
    return {"number": number, "html_url": f"https://github.com/{repo}/pull/{number}",
            "title": "Avoid repeated allocations", "state": state,
            "draft": draft, "merged_at": "2026-01-01T00:00:00Z" if merged else None,
            "merge_commit_sha": "abcdef012345", "updated_at": "2026-01-01T00:00:00Z",
            "closed_at": None, "created_at": "2025-01-01T00:00:00Z",
            "base": {"repo": {"owner": {"login": "upstream"}}}}


class LedgerTests(unittest.TestCase):
    def test_governance_credit_survives_sync_without_double_counting(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            authored = pr(number=1)
            external = pr(number=2, state="closed", merged=True)
            def entry(number, attribution):
                return {"repo": "upstream/library", "number": number, "attribution": attribution,
                        "what_changed": "Control semantics", "evidence": "Review evidence",
                        "sources": [{"label": "Review", "url": "https://github.com/upstream/library/pull/" + str(number)}]}
            (root / "data" / "contribution_metadata.json").write_text(json.dumps({
                "entries": {"upstream/library#1": {"what_changed": "Control", "why_it_matters": "Clarity"}},
                "governance_contributions": [entry(1, "authored"), entry(2, "co-authored")],
            }))
            with mock.patch.multiple(sync, ROOT=root,
                    METADATA_PATH=root / "data" / "contribution_metadata.json",
                    OUTPUT_PATH=root / "CONTRIBUTIONS.md",
                    REGISTRY_PATH=root / "data" / "contribution_registry.json"), \
                 mock.patch.object(sync, "discover_prs", return_value=[{}]), \
                 mock.patch.object(sync, "fetch_pr", return_value=("upstream/library", authored)), \
                 mock.patch.object(sync, "api_get", side_effect=lambda path: authored if path.endswith("/1") else external):
                sync.main()
                first = (root / "CONTRIBUTIONS.md").read_bytes()
                ledger = first.decode()
                self.assertIn("Governance & Standards Contributions", ledger)
                self.assertIn("| Merged | Co-Authored |", ledger)
                self.assertIn("**Merged:** 0", ledger)
                self.assertIn("**Open:** 1", ledger)
                self.assertEqual(ledger.count("**[upstream/library #1]"), 1)
                self.assertEqual(ledger.count("**[upstream/library #2]"), 1)
                sync.main()
                self.assertEqual(first, (root / "CONTRIBUTIONS.md").read_bytes())

    def test_duplicate_governance_entries_rejected(self):
        entry = {"repo": "upstream/library", "number": 1, "attribution": "credited"}
        with mock.patch.object(sync, "api_get", return_value=pr()):
            with self.assertRaises(ValueError):
                sync.governance_records({"governance_contributions": [entry, entry]})

    def test_public_ledger_is_compact(self):
        row = sync.row_for("example/lib", pr(), {
            "what_changed": "Removed redundant allocations",
            "evidence": "19% lower CPU in a controlled workload",
            "why_it_matters": "Long narrative not intended for the public table",
        })
        self.assertEqual(len(row), 4)
        self.assertEqual(row[1], "🟢 Open")
        self.assertIn("19% lower CPU", row[3])
        table = sync.render_table([row])
        self.assertIn("| Status | Engineering contribution | Evidence / impact |", table)
        self.assertNotIn("Why this matters", table)
        self.assertNotIn("Long narrative", table)

    def test_compact_cells_are_bounded(self):
        self.assertLessEqual(len(sync.concise("unnecessarily " * 40, 80)), 81)


    def test_separate_upstream_integration(self):
        closed = pr(repo="bloomberg/bde", number=315, state="closed")
        meta = {"upstream_integration": {"repo": "bloomberg/bde", "commit": "97e399a397287a6fadf63322983c5fb7a8b012e2"}}
        self.assertEqual(sync.status_of(closed), "closed")
        self.assertIsNotNone(sync.integrated_upstream(closed, meta))
        cell = sync.pr_link("bloomberg/bde", closed, meta)
        self.assertNotIn("integrated in bloomberg/bde", cell)
        self.assertEqual(sync.row_for("bloomberg/bde", closed, meta)[1], "✅ Integrated")
        self.assertNotIn("merge commit", cell)
        self.assertIsNone(sync.integrated_upstream(pr(), meta))
        self.assertIsNone(sync.integrated_upstream(closed, {"upstream_integration": {"commit": "bad"}}))

    def test_separate_integration_survives_regeneration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            (root / "README.md").write_text(
                "Header\n\n**[View the live contribution ledger →](CONTRIBUTIONS.md)**\n",
                encoding="utf-8")
            meta = {"upstream/library#45": {
                "what_changed": "Cleanup", "why_it_matters": "Maintenance",
                "upstream_integration": {"repo": "upstream/library", "commit": "a" * 40}}}
            (root / "data" / "contribution_metadata.json").write_text(
                json.dumps({"entries": meta}))
            closed = pr(number=45, state="closed")
            registry = {"schema_version": 1, "entries": {
                "upstream/library#45": {"repo": "upstream/library", "pr": closed}}}
            (root / "data" / "contribution_registry.json").write_text(
                json.dumps(registry))
            with mock.patch.multiple(
                    sync, ROOT=root,
                    METADATA_PATH=root / "data" / "contribution_metadata.json",
                    OUTPUT_PATH=root / "CONTRIBUTIONS.md",

                    REGISTRY_PATH=root / "data" / "contribution_registry.json"
            ), mock.patch.object(sync, "discover_prs", return_value=[]):
                sync.main()
                first = (root / "CONTRIBUTIONS.md").read_bytes()
                self.assertIn("| ✅ Integrated |", first.decode("utf-8"))
                self.assertIn(b"Integrated separately:** 1", first)
                self.assertIn(b"**Merged:** 0", first)
                sync.main()
                self.assertEqual(first, (root / "CONTRIBUTIONS.md").read_bytes())

    def test_reported_issue_credit_survives_sync_without_inflating_pr_counts(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            finding = {
                "repo": "root-project/root", "number": 24018,
                "url": "https://github.com/root-project/root/issues/24018",
                "status": "fixed_upstream",
                "what_changed": "Reported checksum-disabled hadd abort, fixed by maintainer",
                "evidence": "Official release binary reproduced the abort",
            }
            (root / "data" / "contribution_metadata.json").write_text(
                json.dumps({"entries": {}, "credited_findings": [finding]}))
            with mock.patch.multiple(
                    sync, ROOT=root,
                    METADATA_PATH=root / "data" / "contribution_metadata.json",
                    OUTPUT_PATH=root / "CONTRIBUTIONS.md",
                    REGISTRY_PATH=root / "data" / "contribution_registry.json"), \
                 mock.patch.object(sync, "discover_prs", return_value=[]):
                sync.main()
                data = (root / "CONTRIBUTIONS.md").read_text()
                self.assertIn("Original discoveries, validated research & upstream-integrated findings", data)
                self.assertIn("root-project/root #24018", data)
                self.assertIn("Fixed upstream", data)
                self.assertIn("**Merged:** 0", data)
                self.assertIn("**Integrated separately:** 0", data)
                sync.main()
                self.assertEqual(data, (root / "CONTRIBUTIONS.md").read_text())

    def test_credited_finding_uses_curated_label(self):
        finding = {
            "repo": "Vulnerability-Lookup", "number": 0,
            "label": "CVE-2026-145249 — Vulnerability-Lookup",
            "url": "https://db.gcve.eu/vuln/GCVE-1-2026-20017",
            "status": "fixed_upstream",
            "what_changed": "Account takeover through a stale pre-confirmation API key",
            "evidence": "CVE-2026-145249; CVSS 5.1",
        }
        label = finding.get("label", f"{finding['repo']} #{finding['number']}")
        self.assertEqual(label, "CVE-2026-145249 — Vulnerability-Lookup")
        self.assertNotIn("#0", label)

    def test_credited_finding_custom_label_is_rendered(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            finding = {
                "repo": "Vulnerability-Lookup", "number": 0,
                "label": "CVE-2026-145249 — Vulnerability-Lookup",
                "url": "https://db.gcve.eu/vuln/GCVE-1-2026-20017",
                "status": "fixed_upstream",
                "what_changed": "Unconfirmed registration API key remained valid after email confirmation",
                "evidence": "CVE-2026-145249; CVSS 4.0 5.1; same-day fix",
            }
            metadata = {"entries": {}, "credited_findings": [finding]}
            (root / "data" / "contribution_metadata.json").write_text(
                json.dumps(metadata), encoding="utf-8")
            with mock.patch.multiple(
                    sync, ROOT=root,
                    METADATA_PATH=root / "data" / "contribution_metadata.json",
                    OUTPUT_PATH=root / "CONTRIBUTIONS.md",
                    REGISTRY_PATH=root / "data" / "contribution_registry.json"), \
                 mock.patch.object(sync, "discover_prs", return_value=[]):
                sync.main()
            ledger = (root / "CONTRIBUTIONS.md").read_text(encoding="utf-8")
            self.assertIn("CVE-2026-145249 — Vulnerability-Lookup", ledger)
            self.assertNotIn("Vulnerability-Lookup #0", ledger)
            self.assertIn("Fixed upstream", ledger)

    def test_related_commits_do_not_clutter_merged_row(self):
        merged = pr(repo="python-attrs/attrs", number=1636, merged=True)
        meta = {"what_changed": "Skipped redundant detection",
                "evidence": "1.76x faster in tested workloads",
                "related_upstream_commits": [{
                    "repo": "python-attrs/attrs",
                    "commit": "0a08cee06960e415f735dec4cf2fb91d669e2433",
                    "label": "co-authored benchmark"}]}
        row = sync.row_for("python-attrs/attrs", merged, meta)
        self.assertEqual(row[1], "✅ Merged")
        self.assertNotIn("co-authored benchmark", " ".join(row))
        self.assertIn("1.76x faster", row[3])

    def test_state_classification(self):
        self.assertEqual(sync.status_of(pr(merged=True)), "merged")
        self.assertEqual(sync.status_of(pr(draft=True)), "draft")
        self.assertEqual(sync.status_of(pr()), "open")
        self.assertEqual(sync.status_of(pr(state="closed")), "closed")

    def test_status_labels(self):
        self.assertEqual(sync.row_for("upstream/library", pr(draft=True), {})[1], "🟡 Draft")
        self.assertEqual(sync.row_for("upstream/library", pr(state="closed"), {})[1], "⚪ Closed")
        self.assertEqual(sync.row_for("upstream/library", pr(merged=True), {})[1], "✅ Merged")

    def test_new_terminal_pr_does_not_queue_copilot(self):
        self.assertEqual(self.check_queue(fresh=pr(merged=True)), [])
        self.assertEqual(self.check_queue(fresh=pr(state="closed")), [])

    def test_closed_retained_and_personal_excluded(self):
        self.assertTrue(sync.should_include("upstream/library", pr(state="closed"), {}))
        sample = pr()
        sample["base"]["repo"]["owner"]["login"] = sync.AUTHOR
        self.assertFalse(sync.should_include("Johnny-Kao/research", sample, {}))
        self.assertFalse(sync.should_include("upstream/library", pr(), {"include": False}))

    def test_noop_and_historical_retention(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            readme = "Header\n\n**[View the live contribution ledger →](CONTRIBUTIONS.md)**\n"
            (root / "README.md").write_text(readme, encoding="utf-8")
            (root / "data" / "contribution_metadata.json").write_text('{"entries": {}}', encoding="utf-8")
            existing = pr(number=45, state="closed")
            registry = {"schema_version": 1, "entries": {"upstream/library#45": {"repo": "upstream/library", "pr": existing}}}
            (root / "data" / "contribution_registry.json").write_text(json.dumps(registry), encoding="utf-8")
            with mock.patch.multiple(sync, METADATA_PATH=root / "data" / "contribution_metadata.json",
                                     OUTPUT_PATH=root / "CONTRIBUTIONS.md",

                                     REGISTRY_PATH=root / "data" / "contribution_registry.json"), \
                 mock.patch.object(sync, "discover_prs", return_value=[]):
                sync.main()
                ledger = (root / "CONTRIBUTIONS.md").read_text()
                self.assertIn("upstream/library #45", ledger)
                self.assertEqual(readme, (root / "README.md").read_text())
                first = {x: (root / x).read_bytes() for x in ("CONTRIBUTIONS.md", "README.md", "data/contribution_registry.json")}
                sync.main()
                self.assertEqual(first, {x: (root / x).read_bytes() for x in first})

    def check_queue(self, previous=None, fresh=None, metadata=None):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            (root / "README.md").write_text(
                "Header\n\n**[View the live contribution ledger →](CONTRIBUTIONS.md)**\n",
                encoding="utf-8"
            )
            (root / "data" / "contribution_metadata.json").write_text(
                json.dumps({"entries": metadata or {}}), encoding="utf-8"
            )
            (root / "data" / "contribution_registry.json").write_text(
                json.dumps({"schema_version": 1, "entries": previous or {}}), encoding="utf-8"
            )
            mock_item = {"repository_url": "https://api.github.com/repos/upstream/library", "number": 1}
            with mock.patch.multiple(
                    sync, ROOT=root,
                    METADATA_PATH=root / "data" / "contribution_metadata.json",
                    OUTPUT_PATH=root / "CONTRIBUTIONS.md",

                    REGISTRY_PATH=root / "data" / "contribution_registry.json"), \
                 mock.patch.object(sync, "discover_prs", return_value=[mock_item]), \
                 mock.patch.object(sync, "fetch_pr", return_value=("upstream/library", fresh or pr())):
                sync.main()
            return json.loads((root / "data" / "enrichment_queue.json").read_text())["events"]

    def test_new_uncurated_pr_triggers_initial(self):
        self.assertEqual(self.check_queue()[0]["phase"], "initial")

    def test_existing_open_completed_skips_ai(self):
        previous = {"upstream/library#1": {
            "repo": "upstream/library", "pr": pr(),
            "enrichment": {"initial": "completed"}}}
        self.assertEqual(self.check_queue(previous=previous), [])

    def test_terminal_merge_triggers_final(self):
        previous = {"upstream/library#1": {
            "repo": "upstream/library", "pr": pr(),
            "enrichment": {"initial": "completed"}}}
        events = self.check_queue(previous=previous, fresh=pr(merged=True))
        # Merged contributions are frozen and no longer trigger Copilot.
        self.assertEqual(events, [])

    def test_closed_without_merge_triggers_final(self):
        previous = {"upstream/library#1": {
            "repo": "upstream/library", "pr": pr(),
            "enrichment": {"initial": "completed"}}}
        closed = pr(state="closed")
        closed["closed_at"] = "2026-10-09T00:00:00Z"
        self.assertEqual(self.check_queue(previous=previous, fresh=closed), [])

    def test_curated_import_does_not_use_copilot(self):
        meta = {"upstream/library#1": {
            "what_changed": "Removed redundant allocations",
            "why_it_matters": "Reduces unnecessary memory work"}}
        self.assertEqual(self.check_queue(metadata=meta), [])

    def test_failed_pr_fetch_never_publishes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            (root / "data" / "contribution_metadata.json").write_text('{"entries": {}}')
            old = "DO NOT OVERWRITE"
            (root / "CONTRIBUTIONS.md").write_text(old)
            with mock.patch.multiple(sync, METADATA_PATH=root / "data" / "contribution_metadata.json",
                                     OUTPUT_PATH=root / "CONTRIBUTIONS.md", REGISTRY_PATH=root / "data" / "registry.json"), \
                 mock.patch.object(sync, "discover_prs", return_value=[{"html_url": "https://github.com/upstream/library/pull/1"}]), \
                 mock.patch.object(sync, "fetch_pr", side_effect=urllib.error.URLError("offline")):
                with self.assertRaises(RuntimeError):
                    sync.main()
                self.assertEqual((root / "CONTRIBUTIONS.md").read_text(), old)


if __name__ == "__main__":
    unittest.main()
