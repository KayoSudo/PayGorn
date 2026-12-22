# Runtime probe — builds 024–033 (Diana Palace translated in 033)

Date: 2026-12-21 (sandbox). Probe: `translation_work/runtime_probe_033.py`
(adapted from `runtime_probe_032.py`; build range extended to 033).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_033` stay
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

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (53828 rows
in build 033). Reachable counts include the `__rockwell00_start_CTRL`
entry, which is present (still Japanese) in builds 024–031.

The Rockwell opening (ambush, Baksi including the event-only hosts
baksi04/05/06 with their MemParts, BOI, intro with MemPart-first call and
the safehouse subtree up to safehouse07) and the Diana Palace chain
(dianapalace01–12 including the event-only hosts dianapalace04/07, the
11_MemPart mid-scene call, the three localized select menus and the
bad-end tail through the 12_CTRL_SUB Xaicologic dice chain to
`__EndingNormal`) are reachable from the `__rockwell00_start_CTRL` entry;
the entry controller's `PlayPart` and `RouteName` `@@params` are preserved
byte-identical and ignored by the simulation. On the low-Count_CR5 path
the chain hands off to `__rockwell03_03dianapalace13_CTRL` (next
untranslated section); the simulation explores the random Xaicologic
gates on both arms.
ZIP 033: 10 747 131 B, sha256 `00231d8b318a6771e61c7bd60fe903555e0437206f86609a8a54184d2d710e0c` (written by `verify_patch_033.py`).

Stock verify for 033: PASS (`All final regression checks passed.`).
