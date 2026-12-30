<p align="center"><img src="assets/corefoundry-readme-banner.jpg" alt="CoreFoundry — independent research and upstream engineering" width="100%"></p>

# CoreFoundry

**Independent research and engineering for open-source infrastructure.**

I investigate performance bottlenecks, correctness bugs, security issues, and governance design—and contribute validated findings and control requirements upstream. The goal is to improve the infrastructure other systems depend on, including the rules that govern their operation.

## 🔬 Research & Upstream Engineering

**⚡ Performance · 🛠️ Correctness · 🔐 Security · Governance & Standards**

| Research Area | Selected Projects | Upstream Evidence |
|---|---|---|
| 🌐 Networking & Web | [curl](https://github.com/curl/curl/commit/12ab9f50d7c358b44188fe972cc15ba068901de9), [urllib3](https://github.com/urllib3/urllib3/pull/5304), [NGINX](https://github.com/nginx/nginx/pull/1889), [Rack](https://github.com/rack/rack/pull/2549), [reqwest](https://github.com/seanmonstar/reqwest/pull/3116)| [**urllib3: 19–23% less CPU**](https://github.com/urllib3/urllib3/pull/5304) |
| 🔐 Security & Cryptography | [AWS-LC](https://github.com/aws/aws-lc/pull/3700), [curl](https://github.com/curl/curl/commit/12ab9f50d7c358b44188fe972cc15ba068901de9), [CERN ROOT](https://github.com/root-project/root/pull/23940), [OpenEMS](https://github.com/OpenEMS/openems/security/advisories/GHSA-6hgq-w42w-26pg), [Vulnerability-Lookup](https://github.com/vulnerability-lookup/vulnerability-lookup), [Lookyloo](https://github.com/Lookyloo/lookyloo) | [**Lookyloo: CVE-2026-159268 (Medium 6.9; Finder & fix validation)**](https://vulnerability.circl.lu/vuln/GCVE-1-2026-20265); [**curl: CVE-2026-115529**](https://github.com/curl/curl/commit/12ab9f50d7c358b44188fe972cc15ba068901de9); [**Vulnerability-Lookup: CVE-2026-145249 (Medium 5.1; jointly credited researchers)**](https://cve.circl.lu/vuln/cve-2026-145249); [**CERN ROOT: merged RNTuple safety fix (credited report)**](https://github.com/root-project/root/pull/23940); [**OpenEMS: GHSA-6hgq-w42w-26pg (Critical 9.8; credited Finder)**](https://github.com/OpenEMS/openems/releases/tag/2026.12.0) |
| ☁️ Cloud & Containers | [Apple Container](https://github.com/apple/container/pull/2293)| [**Apple Container: State recovery**](https://github.com/apple/container/pull/2293) |
| 🔬 Scientific Computing | [NumPy](https://github.com/numpy/numpy/pull/32802), [SciPy](https://github.com/scipy/scipy/pull/26225), [CERN ROOT](https://github.com/root-project/root/pull/23940)| [**NumPy: Fixed undefined shifts**](https://github.com/numpy/numpy/pull/32802) |
| 🖥️ HPC & Parallel Computing | [MPICH](https://github.com/pmodels/mpich/pull/8085), [Kokkos](https://github.com/kokkos/kokkos/pull/9725)| [**Kokkos: Fixed tile-size overflow**](https://github.com/kokkos/kokkos/pull/9725); [**MPICH: Resource cleanup**](https://github.com/pmodels/mpich/pull/8085) |
| 🏢 Enterprise Infrastructure | [Bloomberg BDE](https://github.com/bloomberg/bde/pull/317), [BlazingMQ](https://github.com/bloomberg/blazingmq/pull/1803), [Memray](https://github.com/bloomberg/memray/pull/1035)| [**Memray: Up to 28% faster**](https://github.com/bloomberg/memray/pull/1035); [**Bloomberg BDE: 14–73% lower latency**](https://github.com/bloomberg/bde/pull/317) |
| 💹 Financial Infrastructure | [QuickFIX/J](https://github.com/quickfix-j/quickfixj/pull/1363), [QuantLib](https://github.com/lballabio/QuantLib/pull/2980)| [**QuickFIX/J: Fixed false write success**](https://github.com/quickfix-j/quickfixj/pull/1363) |
| 🚀 Aerospace & Flight Systems | [NASA F´](https://github.com/nasa/fprime/pull/6292), [PX4](https://github.com/PX4/PX4-Autopilot/pull/29537)| [**PX4: Merged mission-timeout correctness fix**](https://github.com/PX4/PX4-Autopilot/pull/29537) |
| 🗜️ Compression & Data | [Blosc2](https://github.com/Blosc/c-blosc2/pull/805), [LZ4](https://github.com/lz4/lz4/pull/1927), [pandas](https://github.com/pandas-dev/pandas/pull/69916)| [**Blosc2: 35.86 → 2.02 μs**](https://github.com/Blosc/c-blosc2/pull/805); [**LZ4: Original fix adopted upstream (credited)**](https://github.com/lz4/lz4/pull/1927#issuecomment-6409651206); [**pandas: 17–25% faster conversion**](https://github.com/pandas-dev/pandas/pull/69916) |
| 🐍 Python Ecosystem | [packaging](https://github.com/pypa/packaging/pull/1429), [attrs](https://github.com/python-attrs/attrs/pull/1636), [dateutil](https://github.com/dateutil/dateutil/pull/1590), [cffi](https://github.com/python-cffi/cffi/pull/282)| [**packaging: Reduced parsing overhead**](https://github.com/pypa/packaging/pull/1429); [**attrs: Faster attribute access**](https://github.com/python-attrs/attrs/pull/1636) |
| 🎥 Computer Vision & Media | [OpenCV](https://github.com/opencv/opencv/pull/30177)| [**OpenCV: macOS BGRA fast path**](https://github.com/opencv/opencv/pull/30177) |
| ⚙️ Systems & Runtime | [Apple Container](https://github.com/apple/container/pull/2293), [cffi](https://github.com/python-cffi/cffi/pull/282)| [**Apple Container: Runtime-state safety**](https://github.com/apple/container/pull/2292) |

## Governance & Standards Contributions

I contribute to open governance frameworks and technical standards, focusing on financial controls, agent authority and the interaction of autonomous systems. These are design and specification contributions, not claims of implemented software or measured production impact.

**FINOS AI Governance Framework — runtime recovery and authority continuity.** In [MI-24 #412](https://github.com/finos/ai-governance-framework/pull/412), I proposed that resetting an agent's circuit breaker must not renew its mandate, reset rolling exposure limits or discard unresolved transactions. The requirements were adopted in the merged framework, with [formal co-authorship](https://github.com/finos/ai-governance-framework/commit/490d0fd73e8f47f459698ee8c6e0843e0f9204cc).

Related work covers [fail-closed approval semantics (#415)](https://github.com/finos/ai-governance-framework/pull/415), [commitment-time financial controls (#422)](https://github.com/finos/ai-governance-framework/pull/422), and [collective and cross-institutional agent risk (#420, #421, #425)](https://github.com/finos/ai-governance-framework/pull/425). See the [governance contribution ledger](CONTRIBUTIONS.md#governance--standards-contributions) for current status, evidence and attribution.

## Engineering Contributions

I contribute through **original bug discovery, root-cause analysis, tested fixes, regression tests, performance work, security research, and upstream design/code review**. The engineering contribution matters independently of who submits the final pull request. Each record distinguishes **my work** from **the upstream integration method**, with evidence and attribution.

- **Cross-project root-cause fix:** [IIPImage Server #300 → Microsoft vcpkg #56046](https://github.com/microsoft/vcpkg/pull/56046) — I investigated a Windows dependency installation failure in IIPImage Server, validated a downstream workaround, and submitted the permanent fix to vcpkg's libavif port. My vcpkg PR was merged; the original [iipsrv PR](https://github.com/ruven/iipsrv/pull/300) was [closed as superseded](https://github.com/ruven/iipsrv/pull/300#issuecomment-8226210811). Patched x64-windows and x64-windows-static installations and CMake consumer builds passed; iipsrv's Windows CI was not independently rerun against the merged vcpkg revision.
- **Performance optimization adopted and formally co-authored:** [PhysRisk #661 → #663](https://github.com/os-climate/physrisk/pull/661) — I identified repeated aggregation of loss-invariant assets, proposed and validated a sparse optimization (8.18× faster in the original synthetic 100,000-asset, 50,000-event benchmark), and contributed regression tests. Joe Moorhouse merged a scalar-based alternative in [#663](https://github.com/os-climate/physrisk/pull/663) with an adapted test and [formal co-authorship](https://github.com/os-climate/physrisk/commit/a3942eed6b20147cf00b39d0b44f5f75006894b2). #661 closed unmerged; the benchmark applies to my original patch, not the merged implementation.
- **Upstream alternative adopted after original PR and tests:** [InterUSS DSS #2200 → #2202](https://github.com/interuss/dss/pull/2200) — I submitted a tested fix for RID subscription updates incorrectly counting themselves toward the ten-per-cell limit. The committer merged his own alternative in [#2202](https://github.com/interuss/dss/pull/2202), explicitly citing #2200 and thanking me for the PR, tests and review; my PR closed unmerged. [Independent follow-up](https://github.com/Johnny-Kao/dss-circle-area-research/actions/runs/50331391614) reproduced a separate 10,000-result truncation risk in the merged approach.
- **Original discovery, authored fix & upstream resolution:** [evcc circuit overload protection #36184 → #36185](https://github.com/evcc-io/evcc/issues/36184) — I identified a phase-power failure path that bypassed stale-current timeout protection, reproduced its effect on charger control, and independently wrote and CI-tested a minimal fix and regression tests. Upstream merged its own alternative implementation in PR #36185, resolving my reported issue; I am not the author of that merged PR.
- **Original discoveries & validated fixes:** [SBB MATSim converter #232 → #235](https://github.com/SchweizerischeBundesbahnen/netzgrafik-editor-converter/pull/235) — I identified a multi-segment route-topology defect, developed and tested a working correction and regression cases, then uncovered two further segment-consistency gaps during code review. The maintainer incorporated the findings and tests, authored the final implementation, and explicitly credited my research.
- **Original fixes integrated by other contributors:** [LZ4 #1858 → #1927](https://github.com/lz4/lz4/pull/1927) — I proposed the original one-line fix and benchmarks; another contributor submitted the merged PR with attribution.
- **Original issue and analysis, fixed upstream:** [MPICH #8232 → #8255](https://github.com/pmodels/mpich/issues/8232) — I reported a UCX RMA local-completion issue, provided an analysis, candidate patch and test. A maintainer authored and merged [#8255](https://github.com/pmodels/mpich/pull/8255), explicitly crediting the report and analysis. The original test did not exercise the asynchronous RDMA path.
- **Original issue research resolved by maintainers:** [CERN ROOT #24018 → #24085](https://github.com/root-project/root/issues/24018) — I reported and reproduced the checksum-free RNTuple merge failure; the maintainer implemented the fix.
- **Direct code contributions:** The [contribution ledger](CONTRIBUTIONS.md) tracks my own submitted upstream PRs and their actual merge/review state.

**Attribution rule:** A maintainer-authored PR is not represented as an authored PR. Likewise, original discoveries, validated solutions and accepted testing are not downgraded to incidental review simply because someone else integrated the final patch.

Performance figures are from targeted benchmarks. See linked upstream records for review and integration status.

[Complete contribution record](CONTRIBUTIONS.md) · [Security research](SECURITY_RESEARCH.md)

## 💚 Support Independent Upstream Engineering

**Better open-source infrastructure benefits everyone building on it.**

CoreFoundry independently investigates performance, correctness, security and governance design in open infrastructure, with findings and improvements contributed upstream.

**Initial funding goal: USD 100/month** — to cover baseline AI-assisted research and engineering tools.

Corporate sponsorships and institutional research collaborations are welcome.

Funding supports independent, public-interest engineering. It does not purchase roadmap control, priority fixes, or guaranteed outcomes.

**[Become a Sponsor](https://github.com/sponsors/Johnny-Kao)** · [Funding Principles](FUNDING.md)

## 📚 Further Reading

[Research archive](docs/RESEARCH_ARCHIVE.md) · [Contribution ledger](CONTRIBUTIONS.md) · [Security research](SECURITY_RESEARCH.md)

[Research areas](docs/RESEARCH_AREAS.md) · [Roadmap](docs/ROADMAP.md) · [Current work](docs/CURRENT_WORK.md) · [Publishing process](docs/AUTONOMOUS_PUBLISHING.md)

---

**Johnny Kao** · [GitHub](https://github.com/Johnny-Kao) · [GitHub Sponsors](https://github.com/sponsors/Johnny-Kao)
