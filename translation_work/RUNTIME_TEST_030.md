# Runtime probe — builds 024–030 (Giuliano epilogue completed in 030)

Date: 2026-12-22 (sandbox). Probe: `translation_work/runtime_probe_030.py`
(adapted from `runtime_probe_029.py`; build range extended to 030 and the
`__as03_giulio_001_CTRL` entry added).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_030` stay
`false`. This probe is a protocol surrogate: UnityPy bundle load plus a
script-engine simulation (params/call/if/select/message, all branches
explored) from the prologue entry and the three afterstory route entries.

## Verdicts

| Build | Verdict | Modified sections | Source blocks | Screens | Voiced | Reachable | Unreachable modified | Cycles | Layout over-limit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 024 (rebuilt) | PASS | 184 | 6485 | 9423 | 1951 | 1775 | 0 | 0 | 0 |
| 025 (rebuilt) | PASS | 224 | 7914 | 12159 | 2549 | 1775 | 0 | 0 | 0 |
| 026 (rebuilt) | PASS | 245 | 8927 | 13451 | 3046 | 1775 | 0 | 0 | 0 |
| 027 (rebuilt) | PASS | 271 | 9884 | 14425 | 3505 | 1775 | 0 | 0 | 0 |
| 028 | PASS | 289 | 10930 | 15662 | 3961 | 1775 | 0 | 0 | 0 |
| 029 | PASS | 319 | 12369 | 17818 | 4640 | 1775 | 0 | 0 | 0 |
| 030 | PASS | 352 | 14063 | 21819 | 5598 | 1775 | 0 | 0 | 0 |

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (44209 rows
in build 030). Reachable counts include the `__as03_giulio_001_CTRL`
entry, which is present (still Japanese) in builds 024–029.

The whole Giuliano route (001–030, including MemPart hosts 001/002/028 and
`END_CTRL` → `__GameEnd::AfterStorys`) is reachable from the
`__as03_giulio_001_CTRL` entry; the first controller's extra `RouteName`
`@@params` is preserved byte-identical and ignored by the simulation.

ZIP 030: 8 960 886 B, sha256 `10f6cdde9ff7de9c15f30b5a3be2183e4648ed51a6b58ddd87ce11f515ef7e7f` (written by `verify_patch_030.py`).

Stock verify for 030: PASS (`All final regression checks passed.`).
