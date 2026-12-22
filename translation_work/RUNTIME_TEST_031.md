# Runtime probe — builds 024–031 (Ivan epilogue completed in 031)

Date: 2026-12-22 (sandbox). Probe: `translation_work/runtime_probe_031.py`
(adapted from `runtime_probe_030.py`; build range extended to 031 and the
`__as04_ivan_001_CTRL` entry added).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_031` stay
`false`. This probe is a protocol surrogate: UnityPy bundle load plus a
script-engine simulation (params/call/if/select/message, all branches
explored) from the prologue entry and the four afterstory route entries.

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

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit (48909 rows
in build 031). Reachable counts include the `__as04_ivan_001_CTRL`
entry, which is present (still Japanese) in builds 024–030.

The whole Ivan route (001–041, including the event-only hosts 009/041 with
their MemParts, host 017 calling `017_MemPart` after block 99, and
`END_CTRL` → `__GameEnd::AfterStorys`) is reachable from the
`__as04_ivan_001_CTRL` entry; the first controller's extra `RouteName`
`@@params` is preserved byte-identical and ignored by the simulation.

ZIP 031: 9 780 424 B, sha256 `6ba385e8ea94df2b9f0e917d29e8403fe27dece9ffc36aadd26278730b34c00f` (written by `verify_patch_031.py`).

Stock verify for 031: PASS (`All final regression checks passed.`).
