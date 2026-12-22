# Runtime probe — builds 024–036 (Rockwell05 completed in 036)

Date: 2026-12-21 (sandbox). Probe: `translation_work/runtime_probe_036.py`
(adapted from `runtime_probe_035.py`; build range extended to 036).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_036` stay
`false`. This probe is a protocol surrogate: UnityPy bundle load plus a
script-engine simulation (params/call/if/select/message, all branches
explored) from the prologue entry, the four afterstory route entries and
the Rockwell entry.

## Verdicts

| Build | Verdict | Modified sections | Source blocks | Screens | Voiced | Reachable | Unreachable modified | Cycles | Layout over-limit |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 024 (rebuilt) | PASS | 184 | 6485 | 9423 | 1951 | 1861 | 0 | 0 | 0 |
| 025 (rebuilt) | PASS | 224 | 7914 | 12159 | 2549 | 1861 | 0 | 0 | 0 |
| 026 (rebuilt) | PASS | 245 | 8927 | 13451 | 3046 | 1861 | 0 | 0 | 0 |
| 027 (rebuilt) | PASS | 271 | 9884 | 14425 | 3505 | 1861 | 0 | 0 | 0 |
| 028 | PASS | 289 | 10930 | 15662 | 3961 | 1861 | 0 | 0 | 0 |
| 029 | PASS | 319 | 12369 | 17818 | 4640 | 1861 | 0 | 0 | 0 |
| 030 | PASS | 352 | 14063 | 21819 | 5598 | 1861 | 0 | 0 | 0 |
| 031 | PASS | 394 | 16170 | 24267 | 6564 | 1861 | 0 | 0 | 0 |
| 032 | PASS | 456 | 17683 | 26077 | 7105 | 1861 | 0 | 0 | 0 |
| 033 | PASS | 488 | 18369 | 26873 | 7354 | 1861 | 0 | 0 | 0 |
| 034 | PASS | 514 | 18840 | 27388 | 7665 | 1861 | 0 | 0 | 0 |
| 035 | PASS | 538 | 19627 | 28360 | 7979 | 1861 | 0 | 0 | 0 |
| 036 | PASS | 565 | 20883 | 30007 | 8535 | 1861 | 0 | 0 | 0 |

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (59937 rows
in build 036). Reachable counts include the `__rockwell00_start_CTRL`
entry, which is present (still Japanese) in builds 024–031.

The Rockwell opening, the Diana Palace chain dianapalace01–22 (including
the 12_CTRL_SUB Xaicologic dice chain, the bad-end tail to `__EndingNormal`,
the four localized select menus 17/18/19/20 and the 21 gate on
Count_CR5<=5), rockwell04 (town, Casablanca, the Max necklace gate, Norman's
phone deal, the 03town select menu) and its continuation rockwell05
(Casablanca siege, Baksi chase, GD HQ assault, canal fight; final
04canal04 gate on Count_Baxy>=6 to `__rockwell06_01casablanca01_CTRL` or the
normal-end MemPart to `__EndingNormal`) are reachable from the
`__rockwell00_start_CTRL` entry; the entry controller's `PlayPart` and
`RouteName` `@@params` are preserved byte-identical and ignored by the
simulation. The chain hands off at `04canal04_CTRL` →
`__rockwell06_01casablanca01_CTRL` (next untranslated section) or the
normal-end branch.
ZIP 036: see STATUS.md (written by `verify_patch_036.py`).

Stock verify for 036: PASS (`All final regression checks passed.`).
