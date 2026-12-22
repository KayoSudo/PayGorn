# Runtime probe — builds 024–038 (038 = revision: Bakshi name fix + Bernardo epilogue 001–011 rewrite)

Date: 2026-12-21 (sandbox). Probe: `translation_work/runtime_probe_038.py`
(adapted from `runtime_probe_037.py`; build range extended to 038).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_038` stay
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
| 037 | PASS | 581 | 21721 | 31051 | 8998 | 1861 | 0 | 0 | 0 |
| 038 (revision) | PASS | 581 | 21721 | 31051 | 8998 | 1861 | 0 | 0 | 0 |

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (61772 rows
in build 038).

## Build 038 specifics

Revision build, no new sections: 0 new blocks, totals unchanged
(21721 / 31051 / 8998, modified 581 / untouched 1286). Changes confined to
17 sections (`REV038`): six 024/025 sections with the approved name
«Бакши» instead of the erroneous «Бакси» (user-reported from the scrapyard
screenshot; page counts there unchanged), and `as01_bernardo_001`–`011`
rewritten fresh from the JP blocks in the established style with
per-block page counts preserved from 037 (checked against 037's
`validation.json`). The independent verifier asserts: no «Бакси» anywhere
in the shipped TSV, «Бакши» present in `__prison06_01AM05_scrapyard_ep04`
block 36, no Japanese text in the revised sections, speakers match the
approved name map. Remaining epilogue sections (Bernardo 012–049, Luchino,
Giulio, Ivan) keep their 025–031 texts for now and are scheduled for
similar revision builds.
