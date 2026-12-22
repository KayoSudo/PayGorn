# Runtime probe — builds 024–029 (Luchino epilogue completed in 029)

Date: 2026-12-22 (sandbox). Probe: `translation_work/runtime_probe_029.py`
(adapted from `runtime_probe_028.py`; build range extended to 029).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_029` stay
`false`. This probe is a protocol surrogate: UnityPy bundle load plus a
script-engine simulation (params/call/if/select/message, all branches
explored) from the prologue entry and the two afterstory route entries.

## Verdicts

| Build | Verdict | Modified sections | Source blocks | Screens | Voiced | Reachable | Unreachable modified | Cycles | Layout over-limit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 024 (rebuilt) | PASS | 184 | 6485 | 9423 | 1951 | 1613 | 0 | 0 | 0 |
| 025 (rebuilt) | PASS | 224 | 7914 | 12159 | 2549 | 1613 | 0 | 0 | 0 |
| 026 (rebuilt) | PASS | 245 | 8927 | 13451 | 3046 | 1613 | 0 | 0 | 0 |
| 027 (rebuilt) | PASS | 271 | 9884 | 14425 | 3505 | 1613 | 0 | 0 | 0 |
| 028 | PASS | 289 | 10930 | 15662 | 3961 | 1711 | 0 | 0 | 0 |
| 029 | PASS | 319 | 12369 | 17818 | 4640 | 1711 | 0 | 0 | 0 |

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (39255 rows
in build 029).

The whole Luchino route (001–047, including MemPart hosts 038/047 and
`END_CTRL` → `__GameEnd::AfterStorys`) is reachable from the
`__as02_luchino_001_CTRL` entry; the empty host `as02_luchino_047` passes
through unchanged and its MemPart is reached by the point-0 call.

ZIP 029: 8 128 999 B, sha256 `f53b22e22b2462057091d5e46041b77d7872a5f96c7d4d68dcada772a3b695ac` (written by `verify_patch_029.py`).

Stock verify for 029: PASS (`All final regression checks passed.`).
