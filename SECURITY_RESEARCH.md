# Security Research — Confirmed Upstream Findings

## GHSA-6hgq-w42w-26pg — OpenEMS Edge authorization flaw

**Independent vulnerability finder: Johnny Kao (`Johnny-Kao`), jointly credited with Sharvil Shetty and Karsten Scholten.**  
**Official GitHub credit:** Finder; credit accepted on 2026-12-03.  
**Severity:** Critical — CVSS v3.1 9.8 (official advisory assessment).  
**Weakness:** CWE-863 (Incorrect Authorization).  
**CVE identifier:** No known CVE as of 2026-12-03.  
**Affected versions:** >= 2025.5.0, < 2026.12.0.  
**Upstream status:** **FIXED AND RELEASED** in OpenEMS 2026.12.0.  
**Public disclosure:** 2026-12-02 (UTC).  
**Public evidence:** [GitHub Security Advisory GHSA-6hgq-w42w-26pg](https://github.com/OpenEMS/openems/security/advisories/GHSA-6hgq-w42w-26pg) and [OpenEMS 2026.12.0 release notes](https://github.com/OpenEMS/openems/releases/tag/2026.12.0).  
**Attribution type:** Independent security discovery / jointly credited Finder; not a claim of exclusive discovery or remediation authorship.

### Discovery and research contribution

Johnny independently investigated and responsibly reported an authorization flaw in OpenEMS Edge on 2026-11-19. His research included runtime validation across six official releases (2025.6.0–2026.11.0). The public advisory explicitly acknowledges this independent six-release validation by a second reporter, and its Credits section identifies Johnny as a Finder. The contribution therefore includes both independent discovery and supporting cross-version validation incorporated into the public advisory.

### Upstream recognition and disposition

The vendor's final assessment is Critical (9.8), and the fix was released in OpenEMS 2026.12.0. The official advisory credits three Finders. This record distinguishes the researcher's discovery and validation from the vendor's remediation.

**Limits:** No claim of sole discovery, CVE assignment, authorship of the upstream fix, or verbatim reuse of the private report. Private disclosure materials are not reproduced here.

## CERN ROOT #23940 — RNTuple mini-file anchor decompression

**Original security issue discoverer and reporter: Johnny Kao.**  
**Upstream evidence:** [root-project/root PR #23940](https://github.com/root-project/root/pull/23940), authored by a ROOT maintainer, explicitly states **“Issue reported by Johnny Kao.”**  
**Recognition date:** 2026-11-02 (Jakob's reply acknowledging the report and linking the fix).  
**Attribution type:** Security vulnerability report / upstream-credited reporter; **not PR author or commit co-author**.  
**Upstream status:** **MERGED** on 2026-11-04 11:31:16 UTC (20:31:16 JST); [merge commit `916c66b`](https://github.com/root-project/root/commit/916c66b5933cfab7112e96c7839c3be1a4bfb095).

### Finding and disposition

Research identified a memory-safety issue in the RNTuple mini-file anchor decompression/read path and reproduced a heap-buffer-overflow with AddressSanitizer. The maintainer-authored PR addresses invalid anchor size-versus-length combinations and corrects input-buffer sizing to use the on-disk size rather than the decompressed length. The upstream PR body explicitly credits Johnny as reporter. The merged patch rejects inconsistent anchor size/length combinations, reads the compressed input according to its on-disk size, and adds a malformed-anchor regression test. Reviewers `pcanal` and `silverweed` approved the PR; the reported automated test summary was 3,883 passed, 0 failed.

**Limits:** Merged into upstream does **not** prove inclusion in a released ROOT version. This record does not assert a CVE assignment, CVSS severity, demonstrated remote exploitability, remote code execution, or independent post-patch PoC/ASan verification. Detailed unpublished reproduction material is not included here.

## CVE-2026-115529 — curl Schannel TLS session resumption

**Original vulnerability discoverer and reporter: Johnny Kao (`johnnykao`).**  
**Recognition:** CVE assigned, report accepted, upstream fix committed, publicly credited by curl.  
**Severity:** Low (curl's final published-to-date assessment).  
**Date reported:** 2026-10-22 (UTC).  
**Public disclosure:** 2026-10-26 (UTC).  
**As of 2026-10-27:** Advisory PR open; official advisory and curl 8.24.0 scheduled for 2026-12-09.

### Discovery and technical contribution

Johnny independently identified and reported a security-relevant mismatch in curl/libcurl's Schannel TLS session cache. When `CURLSSLOPT_AUTO_CLIENT_CERT` changes, the cache lookup could reuse an already-authenticated TLS session from the **same TLS origin** even though the client's auto-certificate policy differs.

Johnny supplied a Windows Server 2022 / Schannel / TLS 1.2 reproduction, including TLS ticket and session-ID modes and session-cache-disabled controls, and follow-up testing with Git for Windows. He also traced the regression to `fa0ccd9f1fbbbd7`, introduced in curl 8.12.0: the earlier `ssl_primary_config` comparison included `ssl_options`, whereas the replacement `ssl_peer_key` omitted the auto-client-cert distinction. The official draft lists curl 8.12.0 through 8.23.0 as affected.

**The discovery, security report, reproductions, regression analysis, and supporting technical evidence are Johnny Kao's contributions.** The maintainer subsequently implemented and committed a fix following this report. These are distinct roles; PR authorship is not a criterion for attribution of original security discovery.

### Upstream recognition and disposition

- [HackerOne report #4136767](https://hackerone.com/reports/4136767) — submitted by Johnny Kao; resolved and fully disclosed on 2026-10-26, after curl adopted a policy of public handling for Low/Medium reports.
- [curl security fix commit `12ab9f50d7c358b44188fe972cc15ba068901de9`](https://github.com/curl/curl/commit/12ab9f50d7c358b44188fe972cc15ba068901de9) — committed by Daniel Stenberg, explicitly credits `Reported-by: Johnny Kao` and closes [curl/curl PR #23570](https://github.com/curl/curl/pull/23570). The PR was **closed, not GitHub-merged**; the patch was integrated as a separate commit.
- [curl-www advisory PR #665](https://github.com/curl/curl-www/pull/665) — credits **Reported-by: Johnny Kao** and **Patched-by: Daniel Stenberg**. The PR was open as of 2026-10-27.
- **CVE identifier:** CVE-2026-115529. No HackerOne bounty was granted.

### Validated scope and limits

The confirmed flaw is the same-origin TLS session cache-key / auto-client-certificate-policy mismatch. Johnny additionally reported cross-origin redirect and authenticated-POST reproduction scenarios; the curl maintainer challenged the broader attack interpretation because TLS session resumption remains origin-bound and judged practical triggering unlikely. Thus the record does **not** claim upstream acceptance of remote cross-origin exploitation or Medium severity.

### Disclosure timeline

| Date (UTC) | Event |
|---|---|
| 2026-10-22 | Johnny submitted original HackerOne security report #4136767. |
| 2026-10-23 | Daniel incorporated the fix in the upstream curl codebase through a separate commit. |
| 2026-10-26 | curl updated public handling rules for Low/Medium findings; HackerOne resolved and fully disclosed the report. |
| 2026-10-26 | Public CVE advisory draft appeared as curl-www PR #665. |
| 2026-12-09 (planned) | Official CVE advisory publication and curl 8.24.0 release; **not complete as of the date of this record**. |

**Summary for attribution:** *Johnny Kao discovered and reported CVE-2026-115529 in curl's Schannel TLS session resumption, supplied reproduction and root-cause evidence, and received explicit upstream security credit. Daniel Stenberg authored and committed the remediation.*

## CVE-2026-145249 — Vulnerability-Lookup API account-takeover flaw

**Jointly credited security researchers: Johnny Kao and Moe Jia (CoreFoundry Project).**  
**Official identifiers:** [CVE-2026-145249](https://cve.circl.lu/vuln/cve-2026-145249) · [GCVE-1-2026-20017](https://db.gcve.eu/vuln/GCVE-1-2026-20017).  
**Severity:** Medium — CVSS 4.0 5.1 (CIRCL CNA record).  
**Weakness:** CWE-287 (Improper Authentication).  
**Affected versions:** vulnerability-lookup 1.4.0 and later versions before 7.2.1, as recorded by the CVE source.  
**Upstream status:** **FIXED AND RELEASED** in Vulnerability-Lookup 7.2.1.  
**Public disclosure:** 2026-12-04 (UTC).  
**Official evidence:** [CIRCL CVE record](https://cve.circl.lu/vuln/cve-2026-145249) · [GCVE record](https://db.gcve.eu/vuln/GCVE-1-2026-20017) · [upstream fix commit](https://github.com/vulnerability-lookup/vulnerability-lookup/commit/7400ad26681369052131ad231463b13d491890c9) · [Vulnerability-Lookup v7.2.1](https://github.com/vulnerability-lookup/vulnerability-lookup/releases/tag/v7.2.1).  
**Attribution type:** Jointly credited vulnerability research / responsible disclosure. This record does not claim authorship of the upstream remediation.

### Finding and impact

When self-registration was enabled, the `POST /api/user/` endpoint returned a newly registered account's API key before ownership of the submitted email address had been confirmed. The key was initially rejected, but first-time account confirmation did not rotate it. An attacker who registered another person's email address could therefore retain a key that became valid when the legitimate owner confirmed the account, bypassing password and second-factor authentication for API access.

### Upstream remediation

The maintainer's fix made two complementary changes:

1. The registration response now uses a `UserRegistered` representation that excludes the API key.
2. On first confirmation of an account that has never had a password, the API key is rotated in the same database update, invalidating any pre-confirmation key. Existing-account password resets preserve their API keys to avoid disrupting API clients.

The patch also updates the Swagger schema and adds regression tests covering both response disclosure and key invalidation. The upstream maintainer authored the remediation; CoreFoundry's credit is for the reported security finding, not for authorship of that patch.

### Disclosure and remediation timeline

| Date (UTC) | Event |
|---|---|
| 2026-12-04 15:20 | Privately reported to CIRCL by email with reproduction steps and a proposed patch. |
| 2026-12-04 16:58 | Upstream corrective change authored. |
| 2026-12-04 17:25 | Fix available on main and in release 7.2.1. |
| 2026-12-04 17:31 | GCVE advisory published. |

**Report-to-fix:** 2 hours 5 minutes. **Report-to-advisory:** 2 hours 11 minutes. These durations follow the published GCVE timeline; they are not independent measurements by CoreFoundry.

**Attribution and scope limits:** The public CVE/GCVE records credit Johnny Kao and Moe Jia (CoreFoundry Project), alongside Cédric Bonhomme and Claude Fable 5.2. This entry records the published credit and upstream disposition. It does not claim that CoreFoundry authored or merged the upstream fix, nor does it infer a broader affected-version range than the published record.

## CVE-2026-159268 — Lookyloo denial-of-service vulnerability

**Vulnerability finder: Johnny Kao (`Johnny-Kao`).**  
**Official recognition:** CIRCL CNA — credited Finder.  
**Official identifiers:** [CVE-2026-159268](https://www.cve.org/CVERecord?id=CVE-2026-159268) · [GCVE-1-2026-20265](https://vulnerability.circl.lu/vuln/GCVE-1-2026-20265).  
**Severity:** Medium — CVSS 4.0 6.9 (published CNA assessment).  
**Weakness:** CWE-400 (Uncontrolled Resource Consumption).  
**Affected versions:** Prior to 1.43.3, according to the published advisory.  
**Public disclosure:** 2026-12-24 (UTC).  
**Upstream status (2026-12-24):** Fixed in the upstream development branch; pending stable release. The latest published stable release was [v1.43.2](https://github.com/Lookyloo/lookyloo/releases/tag/v1.43.2); v1.43.3 had not yet been published.  
**Public evidence:** [Official CVE JSON — Finder credit](https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/159xxx/CVE-2026-159268.json) · [GCVE record](https://vulnerability.circl.lu/vuln/GCVE-1-2026-20265) · [upstream remediation commit](https://github.com/Lookyloo/lookyloo/commit/db20f3526b84e435761fa6b92b255101a95b27d9) · [development-branch ancestry](https://github.com/Lookyloo/lookyloo/compare/db20f3526b84e435761fa6b92b255101a95b27d9...develop).  
**Attribution type:** Original vulnerability discovery, responsible disclosure, remediation recommendations and post-fix validation.

Johnny identified a resource consumption vulnerability affecting the availability of Lookyloo, responsibly reported the finding, and provided remediation recommendations. After the upstream maintainer implemented the fix, Johnny independently repeated his local validation against the corrective commit and confirmed that the reported unauthenticated vulnerability was addressed. CIRCL formally credited him as a Finder in the published CVE record. The official advisory identifies the upstream corrective commit; that commit is present in `develop` but not an ancestor of `main` at verification.

**Limits:** This entry records Johnny's discovery, disclosure, remediation recommendations and local post-fix validation, not exclusive discovery or authorship of the upstream remediation. The original validation evidence is not reproduced here. CVE and GCVE identify the same finding. No production testing or stable-release inclusion is claimed.
