# CoreFoundry — Research Archive

Detailed research history, measured results, attribution, and engineering methodology.

<details>
<summary>Measured performance results and attribution</summary>

## 🚀 Selected high-impact upstream work

| Project / PR | What it is | What changed | Measured impact | Why this matters |
|---|---|---|---:|---|
| **[LZ4 #1927](https://github.com/lz4/lz4/pull/1927)** | Foundational LZ4 frame-file compression | **Original code author: Johnny Kao.** The PR author submitted the exact one-line fix Johnny first published in [issue #1858](https://github.com/lz4/lz4/issues/1858); an upstream contributor submitted it and the maintainer merged it on 2026-10-26. Skips zero-length `fwrite()` calls in `LZ4F_write()` | **~10–25% faster** for tested 1- and 16-byte buffered writes (`autoFlush=0`) across x86-64 GCC/Clang and ARM64 GCC; x86-64 GCC 1-byte example: **11.1 → 8.7 ns/call** (Johnny's original tests) | Removes an avoidable call without changing compressed output in the tested cases; larger writes and `autoFlush=1` showed mixed results |
| **[idna #279](https://github.com/kjd/idna/pull/279)** → **[maintainer #287](https://github.com/kjd/idna/pull/287)** | Python IDNA domain-label validation | Proposed an early return for ordinary non-ACE ASCII labels; the maintainer later merged an independent, simpler `check_label()` fast path in #287, explicitly referencing #279 and #286. Original #279 was closed unmerged. | **#279 candidate only:** 79.5–85.1% lower execution time in two tested ASCII `encode()` cases; not a benchmark of #287 | Demonstrates that validated performance ideas can be incorporated upstream in a different, more maintainable implementation |
| **[urllib3 #5304](https://github.com/urllib3/urllib3/pull/5304)** | Core HTTP gzip decompression | Eliminated unnecessary output copying on single-output paths | **~19–23% lower client CPU time** for tested 32 MiB gzip HTTP responses (8 paired A/B rounds) | Small, API-preserving changes can reduce CPU cost in foundational HTTP handling; controlled workloads, not a production-wide average |
| **[urllib3 #5287](https://github.com/urllib3/urllib3/pull/5287)** | Core HTTP infrastructure used throughout Python | Optimized the common single-value header path | **~9–13%** faster in representative request-construction workloads | Foundational HTTP improvements can propagate across a large number of Python applications |
| **[Memray #1035](https://github.com/bloomberg/memray/pull/1035)** | Python memory profiling and allocation-analysis infrastructure | Reduced high-contention synchronization overhead on Linux/glibc | **Up to 28%** runtime reduction at 256 threads | Profiling should observe workloads without becoming a major bottleneck itself |
| **[c-blosc2 #805](https://github.com/Blosc/c-blosc2/pull/805)** | High-performance compression infrastructure | Avoided unnecessary parallel startup and worker wakeups for small jobs | **35.86 μs → 2.02 μs** on a targeted 64-byte workload | Small workloads should not pay parallel execution costs they cannot amortize |
| **[python-blosc2 #728](https://github.com/Blosc/python-blosc2/pull/728)** | Python interface to high-performance compressed-data infrastructure | Removed redundant full-block zeroing in a NumPy miniexpr gather path | **~2–15%** improvement in tested workloads | Avoiding unnecessary memory work improves throughput without adding compute |

**LZ4 attribution and evidence:** Johnny Kao authored and publicly supplied the exact merged code in [lz4 issue #1858](https://github.com/lz4/lz4/issues/1858), with his original cross-platform benchmark measurements. Another contributor submitted that code unchanged as [PR #1927](https://github.com/lz4/lz4/pull/1927), which was merged upstream. The [public attribution note](https://github.com/lz4/lz4/pull/1927#issuecomment-6406029416) records this provenance. Johnny is **not** claimed as the PR submitter or a Git commit co-author. The measurements above are from Johnny's original tests, not a universal production speedup. No temporary research repository or CI-run links are needed to preserve this record.

**idna attribution and evidence:** Johnny Kao proposed and tested the ASCII LDH fast-path idea in [idna #279](https://github.com/kjd/idna/pull/279), including differential, boundary-case, and performance validation. The maintainer's [PR #287](https://github.com/kjd/idna/pull/287) explicitly says it addresses the optimization sought in **#279 and #286**, and was [merged on 2026-10-29](https://github.com/kjd/idna/commit/605884450001cb08c71ab04433c2581f25ca347c). **#287 is the maintainer's separate implementation, not Johnny's code; #279 was closed without merge.** The 79.5–85.1% measurements above are from the #279 candidate on its stated benchmarks, not measured speedups of the merged #287.

</details>

<details>
<summary>Security vulnerability reports</summary>

## 🔐 Security vulnerability discoveries

**[CERN ROOT #23940 — RNTuple mini-file anchor decompression](../SECURITY_RESEARCH.md#cern-root-23940--rntuple-mini-file-anchor-decompression)** — **Discovered and reported by Johnny Kao.** ROOT maintainer Jakob acknowledged the report and submitted [upstream fix PR #23940](https://github.com/root-project/root/pull/23940), explicitly stating **“Issue reported by Johnny Kao.”** The fix validates anchor size/length combinations, uses on-disk compressed input size, and includes a malformed-anchor regression test. **MERGED 2026-11-04 11:31 UTC** ([commit `916c66b`](https://github.com/root-project/root/commit/916c66b5933cfab7112e96c7839c3be1a4bfb095)); two approvals and reported 3,883 tests passed. This is **reporter credit, not PR authorship**; no CVE, severity, exploitability, or release-inclusion claim.

**[CVE-2026-115529 — curl Schannel TLS session resumption](../SECURITY_RESEARCH.md)** — **Originally discovered and reported by Johnny Kao** on 2026-10-22. Johnny provided reproducible Schannel/TLS test evidence and identified the 8.12.0 regression. curl accepted the report, assigned a CVE, and committed a fix with explicit `Reported-by: Johnny Kao` credit. Severity: Low (upstream assessment). The HackerOne report was fully disclosed on 2026-10-26; formal advisory and curl 8.24.0 remain scheduled for 2026-12-09. [Original report](https://hackerone.com/reports/4136767) · [Upstream fix](https://github.com/curl/curl/commit/12ab9f50d7c358b44188fe972cc15ba068901de9) · [Advisory draft](https://github.com/curl/curl-www/pull/665).

**[CVE-2026-145249 — Vulnerability-Lookup API account-takeover flaw](../SECURITY_RESEARCH.md#cve-2026-145249--vulnerability-lookup-api-account-takeover-flaw)** — **Jointly credited to Johnny Kao and Moe Jia (CoreFoundry Project)** in the official CVE and GCVE records. An unauthenticated registrant could obtain a pre-confirmation API key for an email address they did not own; because first confirmation did not rotate that key, it became valid after the legitimate owner confirmed the account. CIRCL assigned CVSS 4.0 5.1 (Medium), CWE-287. Fixed and released in Vulnerability-Lookup 7.2.1. The public timeline records private report at 15:20 UTC, fix available at 17:25 UTC, and GCVE advisory publication at 17:31 UTC on 2026-12-04. CoreFoundry is credited for the security finding/report, not authorship of the upstream remediation. [CVE record](https://cve.circl.lu/vuln/cve-2026-145249) · [GCVE record](https://db.gcve.eu/vuln/GCVE-1-2026-20017) · [Upstream fix](https://github.com/vulnerability-lookup/vulnerability-lookup/commit/7400ad26681369052131ad231463b13d491890c9) · [v7.2.1 release](https://github.com/vulnerability-lookup/vulnerability-lookup/releases/tag/v7.2.1).

---

</details>

## InterUSS DSS — RID subscription capacity update (maintainer alternative merged)

**[Original PR #2200](https://github.com/interuss/dss/pull/2200) → [maintainer PR #2202](https://github.com/interuss/dss/pull/2202)** — Johnny Kao submitted an upstream PR and regression coverage for a correctness bug in RID subscription updates: at the ten-subscriptions-per-cell limit, an update could incorrectly reject an existing subscription by counting itself as additional capacity. Johnny independently researched alternative approaches and reviewed the maintainer's simpler implementation. Maintainer/InterUSS committer Maximilien Cuony (`the-glu`) authored and merged his own implementation as #2202 on **2026-12-18 16:34 UTC**, describing it as an **“Alternative implementation of #2200”**. He subsequently [thanked Johnny for the review, PR and tests](https://github.com/interuss/dss/pull/2200#issuecomment-7846725238) and closed #2200 **without merging Johnny's code**. This is original authored-PR, regression and review credit, **not** authorship or co-authorship of #2202's final code.

**Follow-up correctness observation (separate, unresolved in #2202):** The merged update path uses `SearchSubscriptionsByOwner` to enforce the capacity cap. The existing SQL search limit of 10,000 results can truncate a dense query and omit a full cell. Johnny's [real CockroachDB regression CI](https://github.com/Johnny-Kao/dss-circle-area-research/actions/runs/50331391614) observed a valid geo covering with 10,012 matched subscriptions truncated to 10,000; the update was incorrectly accepted and one cell increased from **10 to 11** subscriptions. This is a demonstrated **conditional** failure, not a claim that every query over 10,000 fails. The maintainer [pointed to existing issue #1120](https://github.com/interuss/dss/issues/1120) and [separate PR #1640](https://github.com/interuss/dss/pull/1640) for handling over-limit results; their future disposition is distinct from the already-merged #2202.

**Evidence:** [Original PR and discussion](https://github.com/interuss/dss/pull/2200) · [Maintainer's merged alternative](https://github.com/interuss/dss/pull/2202) · [Merge commit `1c5f054`](https://github.com/interuss/dss/commit/1c5f0546ef9416ca5504d9332e99ccfa001cde82) · [Maintainer acknowledgment](https://github.com/interuss/dss/pull/2200#issuecomment-7846725238) · [CockroachDB regression](https://github.com/Johnny-Kao/dss-circle-area-research/actions/runs/50331391614).

## PX4 — MAVLink mission-upload timeout correctness (merged)

**[PX4/PX4-Autopilot #29537](https://github.com/PX4/PX4-Autopilot/pull/29537)** — **authored and merged code by Johnny Kao**, integrated 2026-11-17 23:33:37 UTC ([merge commit `483f73d`](https://github.com/PX4/PX4-Autopilot/commit/483f73d19dfdec9e31e43216ee516631d4ef84af)). The mission upload handler used to refresh the current transfer's last-received timestamp on a foreign sender's `MISSION_COUNT` before rejecting it. Repeated rejected traffic could therefore keep an abandoned upload alive beyond the five-second timeout and block a new upload. The upstream patch moves the timestamp assignment after the existing system/component identity check: **one source file, +2/-2**, direct adoption of the author's fix. Original-versus-patched disarmed PX4 SITL replay demonstrated timeout and recovery; no physical-flight validation is claimed. Latest-head CI had ten successful workflow families and one failed SITL Tests workflow, with a ThreadSanitizer race suspected unrelated but not baseline-proven independent; upstream merge is not equivalent to all CI checks passing.

<details>
<summary>Other selected upstream work</summary>

## 🧩 Other selected upstream work

**SBB MATSim converter — original discovery, validated fix and adopted review ([Issue #232](https://github.com/SchweizerischeBundesbahnen/netzgrafik-editor-converter/issues/232) → [PR #235](https://github.com/SchweizerischeBundesbahnen/netzgrafik-editor-converter/pull/235), merged 2026-11-13 UTC):** Johnny Kao discovered the multi-segment MATSim route-topology defect, independently implemented and tested a working corrective approach (full Maven build, 90 passing library tests), and developed route-validation and converging-segment regression coverage. Reviewing the maintainer's implementation, he also identified a missed reused-node coordinate conflict and first-seen-wins behavior for conflicting segment lengths/link attributes. The maintainer adopted the findings and tests, added `NODE_CONFLICT` / `SEGMENT_CONFLICT`, documented the segment identity contract and publicly credited Johnny. **The original defect investigation and independently validated solution were Johnny's; the final integrated code and PR #235 were maintainer-authored.**



| Project / PR | What it is | What changed | Measured / practical impact | Why this matters |
|---|---|---|---:|---|
| **[QuickFIX/J #1363](https://github.com/quickfix-j/quickfixj/pull/1363)** | FIX financial-messaging transport | Corrected synchronous `IoSessionResponder.send()` to distinguish a completed MINA `WriteFuture` from a successfully written one | **Merged correctness fix**; regression coverage and **9/9 fork CI jobs passed** (Java 8/11/21 × Linux/Windows/macOS) | Prevents completed-but-failed synchronous writes from being reported as successful, without changing asynchronous or timeout behavior |
| **[NumPy #32802](https://github.com/numpy/numpy/pull/32802)** | Foundational numerical-computing library | Fixed undefined shift behavior | **Correctness fix** | Low-level correctness bugs can affect a very large downstream dependency graph |
| **[SciPy #26225](https://github.com/scipy/scipy/pull/26225)** | Scientific-computing algorithms and numerical methods | Improved bracketing-solver iteration statistics | **More accurate solver accounting** | Better internal accounting improves reliability and makes behavior easier to reason about |
| **[python-blosc2 #713](https://github.com/Blosc/python-blosc2/pull/713)** | Compressed-array and data infrastructure | Improved free-threaded Python correctness | **Concurrency readiness** | Infrastructure must remain correct as Python moves toward broader free-threaded execution |

</details>

<details>
<summary>Research map and infrastructure context</summary>

## 🗺️ CoreFoundry project map

CoreFoundry is not a collection of unrelated PRs. The work follows a deliberate path from scientific/data infrastructure toward more general Python infrastructure, protocol/native boundaries, and eventually system-level infrastructure.

```mermaid
flowchart LR
    A["✅ Current depth<br/>NumPy · SciPy · pandas<br/>Blosc2 · urllib3"]
    B["🟡 Expanding now<br/>packaging · h11 · idna<br/>cffi · dateutil · attrs"]
    C["🔭 Candidate frontier<br/>certifi · charset-normalizer<br/>pycparser · typing-extensions"]
    D["🌐 Long-term systems<br/>Linux · cloud-init<br/>OS / AI infrastructure"]

    A --> B --> C --> D
```

### Project groups

| Group | Projects | Role |
|---|---|---|
| **Scientific & data infrastructure** | NumPy, SciPy, pandas, python-blosc2, c-blosc2 | Numerical computing, arrays, compression, data movement |
| **General Python infrastructure** | urllib3, packaging, python-dateutil, attrs | Widely reused runtime and packaging foundations |
| **Protocol / trust / native boundaries** | h11, idna, certifi, cffi | HTTP, naming, TLS trust, Python↔C boundary |
| **Candidate infrastructure frontier** | charset-normalizer, pycparser, typing-extensions, six | Broader foundational dependency surface |
| **Long-term systems direction** | Linux distribution, cloud-init, OS/runtime infrastructure | Deeper system layers and AI-era infrastructure |

> Status matters: projects in the final two rows are **directional targets or candidates**, not claims of existing contribution.

---

## 🧱 Where the work sits

The common thread is leverage: work lower in the stack can propagate upward into many downstream workloads.

```mermaid
flowchart LR
    A["Applications<br/>AI · Cloud · Data"]
    B["Languages & Libraries<br/>Python · C"]
    C["Core Infrastructure<br/>HTTP · Compression · Memory"]
    D["Runtime & Concurrency<br/>Threads · Scheduling"]
    E["System & Hardware<br/>OS · CPU · GPU"]

    A --> B --> C --> D --> E
```

That is why CoreFoundry deliberately prioritizes foundational infrastructure instead of isolated application-level optimization.

---

</details>

<details>
<summary>Organization-linked work</summary>

## 🏢 Organization-linked open-source work

Some projects are maintained by companies or foundations. These are grouped separately so infrastructure teams can quickly find work relevant to their ecosystem.

### Bloomberg-maintained open source

| Project / PR | What it is | What changed | Impact |
|---|---|---|---:|
| **[Memray #1035](https://github.com/bloomberg/memray/pull/1035)** | Python memory profiling infrastructure | Reduced contention overhead | **Up to 28%** at 256 threads |

> Listing an organization or project here refers only to public open-source work. It does not imply sponsorship, endorsement, or representation of CoreFoundry.

---

</details>

<details>
<summary>Research principles and methodology</summary>

## 🎯 How I choose what to work on

```mermaid
flowchart LR
    A["🧭 Strategic<br/>importance"]
    B["🔬 Research<br/>curiosity"]
    C["🏢 Industry<br/>demand"]

    D["⚡ Technical leverage<br/>+ feasibility"]
    E["🎯 Research<br/>priority"]

    A --> D
    B --> D
    C --> D
    D --> E
```

I prioritize opportunities where several factors overlap:

- broad infrastructure reach;
- a measurable recurring cost;
- strong technical leverage;
- realistic upstream acceptance;
- clear correctness boundaries;
- real-world demand or a compelling research question.

---

## 🧠 Research philosophy

> **Before optimizing a cost, ask why the system is paying it at all.**

```mermaid
flowchart LR
    A["👀 Observe<br/>the cost"] --> B["❓ Ask why<br/>it exists"] --> C["♻️ Already<br/>paid?"]
    C --> D["✂️ Remove or<br/>reuse safely"] --> E["📏 Measure &<br/>validate"] --> F["⬆️ Upstream the<br/>smallest change"]
```

The principle is **zero-incremental-resource optimization**:

> Extract more useful work from the resources already being used before asking for additional ones.

In practice, that means reducing unnecessary CPU, memory, synchronization, data movement, initialization, or control-path work while preserving correctness and maintainability.

---

</details>

---

