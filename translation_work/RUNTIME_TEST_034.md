# Runtime probe — builds 024–034 (Diana Palace completed in 034)

Date: 2026-12-21 (sandbox). Probe: `translation_work/runtime_probe_034.py`
(adapted from `runtime_probe_033.py`; build range extended to 034).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_034` stay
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

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (54757 rows
in build 034). Reachable counts include the `__rockwell00_start_CTRL`
entry, which is present (still Japanese) in builds 024–031.

The Rockwell opening, the Diana Palace chain dianapalace01–12 (including
the 12_CTRL_SUB Xaicologic dice chain and the bad-end tail to
`__EndingNormal`) and its continuation dianapalace13–22 (the four
localized select menus 17/18/19/20, the 21 gate on Count_CR5<=5, the
mid-scene 14_MemPart call after block 11 with the LuckyPoint<=70 cap) are
reachable from the `__rockwell00_start_CTRL` entry; the entry controller's
`PlayPart` and `RouteName` `@@params` are preserved byte-identical and
ignored by the simulation. The chain hands off at
`dianapalace22_CTRL` → `__rockwell04_01town_CTRL` (next untranslated
section); the simulation explores the random Xaicologic gates on both
arms.
ZIP 034: 10 951 401 B, sha256 `ed0c23d228fe2c81bd171073a41a34ec80d3041f664747434ac12c88f391e121` (written by `verify_patch_034.py`).

Stock verify for 034: PASS (`All final regression checks passed.`).
