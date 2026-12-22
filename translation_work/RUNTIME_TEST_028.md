# Runtime probe — rebuilt builds 024–027 and build 028 (surname unification)

Date: 2026-12-22 (sandbox). Probe: `translation_work/runtime_probe_028.py`
(adapted from `runtime_probe_021_027.py`; entry set extended with the third
route entry `__as02_luchino_001_CTRL`).

**Honesty note (unchanged):** no Unity client executable, UnityPlayer or Wine
exists in the repository or sandbox — `originals/` contains only
`scriptdatas`, `scriptpoints` and `Assembly-CSharp.dll`. A real in-client
launch remains impossible; `runtime_tested_024`–`runtime_tested_028` stay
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

For every build: package hashes equal `validation.json`; 1867 sections;
offsets in-bounds without overlaps; all `@@` JSON parses; 0 dangling calls;
modified/source/screens/voiced counts exactly match validation; no page
over 3 lines in modified sections; layout audit 0 over-limit.

The surname unification touched only visible text (same sections, same
structure), so the rebuilt 024–027 pass the same protocol checks as before;
their refreshed `package/` hashes match the new `validation.json` files
written by the rebuilds. ZIPs 025–027 were repacked from the rebuilt folders
(deflated, level 9, arcnames relative to the patch root) and
`testzip`-verified byte-identical to folder contents:

- 025: 6 538 994 B, sha256 `31014ffad30286eff62358348e0a373e5c67af5b6dfc858162081d18c3ba6455`
- 026: 6 879 924 B, sha256 `54238f4b00de1dab47bf2736d036ae16fcacd95936535ac2911b1413b3dcd424`
- 027: 7 214 466 B, sha256 `63b381d001497bf0d9072d239c9535e7d65d795bb1c51085b9c3467c51f0085f`
- 028: 7 598 293 B, sha256 `30e82146ac408da7cdd2fcaa2b2fbb46361fdce15fd9a66e9fca8e4a2d8cb7ca` (written by `verify_patch_028.py`)

Stock verify for 028: PASS (`All final regression checks passed.`).
