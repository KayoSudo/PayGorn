# Build 034 BUILT AND VERIFIED — Rockwell03 Diana Palace completed (dianapalace13–22)

Pipeline: `make_build_034.py` → `build_patch_034.py` (exit 0) → `make_verify_034.py` → `verify_patch_034.py` → **All final regression checks passed.** Scope: rockwell03_03dianapalace13 + 14/14_MemPart + 15 + 16 + 17/17_a/17_b/17_c + 18/18_a/18_b + 19/19_a/19_b + 20/20_a/20_b + 21/21_a/21_b + 22 (22 sections, **471 blocks / 515 screens / 311 voiced**, all 311 unique voice files), JSON suffix `*_ru_034.json`; `check_layout_034.py` → 0 issues (all 22 stems listed). Cumulative: **18840 / 27388 / 7665**; 514 modified sections, 1353 untouched, 486 scene_statistics. Named continuations unchanged: 349 blocks / 429 screens (034 adds none).
Hosts: dianapalace14 after block 11 sets `LuckyExceed=0`, caps LuckyPoint at 70 via a conditional `=70` (if LuckyPoint>70, type or), calls `__LuckyProcess`, sets `StandardPlay=1` and calls 14_MemPart; MemPart if/else/endif pairs at 0 and 21. Memo body events (single params each): 17_a @1 `‐タレコミ`, 17_b @1 `‐タレコミ`, 18_a @5 `‐ゴミクズ`, 18_b @1 `‐有名人`, 19_a @1 `‐秘密厳守`, 20_a @1 `‐野良犬`, 20_b @7 `‐負け犬` (positions after_source_block per pattern count). Controllers: 21 from dianapalace13_CTRL to 22_CTRL → `__rockwell04_01town_CTRL`; branch subtrees set Count_Baxy/Count_CR5 + LuckyPoint then `__LuckyProcess` before the body call (17_a/b Baxy+3/Lucky+5; 18_a Baxy+1/Lucky+5, 18_b CR5+1/Lucky+3; 19_a Baxy+1/Lucky+5; 20_a Baxy+1/Lucky+5, 20_b CR5+1/Lucky+3); all byte-identical except the four select menus (17, 18, 19, 20 — UI_KEYS 26 total, localized_choices 71). 21_CTRL gates on Count_CR5<=5 → 21_a else 21_b. DISPLAY grows to 52 entries / 60 replacements (+7 memo strings localized RU: Наводка×2, Отброс, Знаменитость, Хранить тайну, Бродячий пёс, Проигравший пёс). Reading doc: 14 «Роквелл — » chapters; route coverage `rockwell_coverage_034.json` cumulative (104 sections / 3356 blocks / 1350 voiced / 3917 screens, complete=false, next=`__rockwell04_01town`) and `rockwell_transitions_034.json` (21).
Labels: no new speaker plates in 034 (all speakers already mapped: イーサン, バクシー, ジャン, コロンビ, エルネスト, デイヴ, シカゴマフィア２). Terms: «Лаки-Дог», Итан Маккроа, Алессандро, Гонсалес, бухгалтерия в холстере, пожарная лестница. Italian: «Vaffanculo» (dianapalace20_b), «Cazzo» (dianapalace20) Latin; CR:5/GD Latin identifiers — italian_notes Дополнение 034; `translation_style.md` §034 added. Patch-root `README_RU.md` renewed from template `translation_work/README_RU_034_template.md` and copied before verify. Note: a truncation bug in the 19_a block-2 CJK fix was caught by verify's quote-balance assert and repaired (full block restored) before the final rebuild.
Runtime probe 024–034 (`translation_work/runtime_probe_034.py`): ALL PASS — hashes==validation, 1867 sections, counts exact, 1861 reachable, 0 unreachable modified, 0 cycles, audit 54757 rows 0 over-limit. Report: `translation_work/RUNTIME_TEST_034.md`. `runtime_tested_034 = false` — still no client launch possible.
ZIP 034: 10 951 401 bytes, sha256 `ed0c23d228fe2c81bd171073a41a34ec80d3041f664747434ac12c88f391e121`.
Remaining untranslated (scriptdatas inventory): 66 text sections / 2881 blocks / 1334 voiced — rockwell04 from `__rockwell04_01town` onward (town/casablanca, rockwell04–08), then the divan branch. Next pass 035 recommended: rockwell04_01town… (extract with the batch-034 extractor pattern).

---

# Build 033 BUILT AND VERIFIED — Rockwell03 continued: Diana Palace (dianapalace01–12 + bad-end)

Pipeline: `make_build_033.py` → `build_patch_033.py` (exit 0) → `make_verify_033.py` → `verify_patch_033.py` → **All final regression checks passed.** Scope: rockwell03_03dianapalace01–03 + 04_MemPart/04_sub_cr5 + 05/06/06_sub01_ethan + 07_a/07_b + 08/08_sub + 09/09_a01/09_b01 subtree (a01, b01, b02) + 10/10_sub_ethan + 11/11_MemPart/11_sub_ethan + 12 + 12_badend01/01_sub/02/03/03_MemPart (29 sections, **686 blocks / 796 screens / 249 voiced**, 247 unique voice files), JSON suffix `*_ru_033.json`; `check_layout_033.py` → 0 issues (all 29 stems listed). Cumulative: **18369 / 26873 / 7354**; 488 modified sections, 1379 untouched, 464 scene_statistics. Named continuations: 349 blocks / 429 screens.
Hosts: dianapalace04 has 0 blocks (calls 04_MemPart at 0); dianapalace07 has 0 blocks and no call (its controller gates straight to 07_a/07_b); dianapalace11 calls 11_MemPart after block 14; 12_badend03 calls its MemPart after block 55 — all with `params StandardPlay=1`. MemPart if/else/endif pairs at point 0 and at the end (04_MemPart 0/30, 11_MemPart 0/11, badend03_MemPart 0/14). dianapalace08 carries an internal `LuckyPoint+20` call after block 44. Memo body events in the dice subtree: 09_b01 memo A ‐“9” @20 (+Lucky+10), memo B ‐“3” @24, Lucky+20 @25; 09_b01_b01 memo ‐“12” @2 (+Lucky+35); 09_b01_b02 memo ‐“11” @5 (+Lucky+55) and Flag_P_Dice_01 memo ‐LUCKYDOG_1 @16. Controllers: 32 from dianapalace01_CTRL to 12_badend03_CTRL including the 12_CTRL_SUB → SUB02 → dice → dice_sub chain with Xaicologic random gates; all byte-identical except the three select menus (09, 09_b01, 09_b01_b01 — UI_KEYS 22 total, localized_choices 62). 12_CTRL: Count_CR5>=10 → 12_badend01 else 12_CTRL_SUB; badend01 gates on Flag_P_Dice_01 to badend01_sub; 12_badend03_CTRL → `__EndingNormal`. DISPLAY grows to 45 entries / 53 replacements (+5 dice-subtree memo strings; digits and the LUCKYDOG_1 identifier unchanged). Reading doc: 12 «Роквелл — » chapters; route coverage `rockwell_coverage_033.json` cumulative (82 sections / 2199 blocks / 790 voiced / 2606 screens, complete=false, next=`__rockwell03_03dianapalace13`) and `rockwell_transitions_033.json` (32).
Labels added: イーサン→Итан; コロンビ→Коломби; ディーラー→Дилер; マーグロ→Магро; シカゴマフィア１–４→Чикагская мафия 1–4. Confirmed from shipped maps: ジャン→Джан, エルネスト→Эрнесто, デイヴ→Дейв. Terms: отель «Дайана Палас», Батти (прозвище Марго), закрытый дро-покер, анте, фулл-хаус, крэпс, рулетка револьвера. Italian: «Vaffanculo» (dianapalace04_sub_cr5) Latin; CR:5/GD Latin identifiers; memo ‐LUCKYDOG_1 kept as identifier — italian_notes Дополнение 033; `translation_style.md` §033 added. Patch-root `README_RU.md` renewed from template `translation_work/README_RU_033_template.md` and copied before verify.
Runtime probe 024–033 (`translation_work/runtime_probe_033.py`): ALL PASS — hashes==validation, 1867 sections, counts exact, 1861 reachable, 0 unreachable modified, 0 cycles, audit 53828 rows 0 over-limit. Report: `translation_work/RUNTIME_TEST_033.md`. `runtime_tested_033 = false` — still no client launch possible.
ZIP 033: 10 747 131 bytes, sha256 `00231d8b318a6771e61c7bd60fe903555e0437206f86609a8a54184d2d710e0c`.
Remaining untranslated (scriptdatas inventory): 88 text sections / 3352 blocks / 1645 voiced — rockwell03 from `__rockwell03_03dianapalace13` onward (dianapalace13–22, town/casablanca, rockwell04–08), then the divan branch. Next pass 034 recommended: rockwell03_03dianapalace13… (extract with the batch-033 extractor pattern).

---

# Build 032 BUILT AND VERIFIED — Rockwell opening (rockwell01, rockwell02, rockwell03 up to safehouse07)

Pipeline: `make_build_032.py` → `build_patch_032.py` (exit 0) → `make_verify_032.py` → `verify_patch_032.py` → **All final regression checks passed.** Scope: rockwell01 ambush01–07_b (incl. 05_a_MemPart) + baksi01–06_B_MemPart (hosts 04/05/06 event-only, no JSON) + rockwell02 boi01–03 + rockwell03 intro01/02(+MemPart)/safehouse01–07 incl. the whole 04_b01 subtree (53 sections, **1513 blocks / 1810 screens / 541 voiced**, 539 unique voice files — gian_dmg_0002 and gian_0816 each reused twice), JSON suffix `*_ru_032.json`; `check_layout_025.py` → 0 issues (glob extended with `rockwell*_ru_032.json`; all 53 stems listed). Cumulative: **17683 / 26077 / 7105**; 456 modified sections, 1411 untouched, 435 scene_statistics. Named continuations: 344 blocks / 424 screens.
Hosts baksi04/baksi05 call their MemPart at point 0; baksi06 calls 06_A_MemPart then 06_B_MemPart at point 0; ambush05_a calls 05_a_MemPart after block 50 (memo params at 11); intro02 calls intro02_MemPart at point 0 before its own 8 blocks — all with `params StandardPlay=1`. MemPart if/else/endif pairs at point 0 and at the end (ambush05_a_MemPart 0/11, baksi04_MemPart 0/60, baksi05_MemPart 0/85, baksi06_A_MemPart 0/33, baksi06_B_MemPart 0/20, intro02_MemPart 0/37). Twelve sections carry a single memo params (ambush07_a@6, ambush07_b@2, baksi01_a@6, baksi01_b@7, baksi02_b@1, safehouse04_a02@22, b01_a01@2, b01_b01_a01@5, b01_b01@1, b01_b01_b01@5, safehouse05_b@1, safehouse06_b@17). Controllers: 51 from `__rockwell00_start_CTRL` (carries PlayPart + RouteName=ロックウェル編, left Japanese by standing rule) to `safehouse07_CTRL` → `__rockwell03_03dianapalace01_CTRL`; all byte-identical except the nine select menus (ambush05/07, baksi01/02, safehouse04, safehouse04_b01, safehouse04_b01_b01, safehouse05/06 — UI_KEYS 19 total, localized_choices 56; only safehouse04_CTRL and safehouse04_b01_CTRL selectlabels carry `"disabled":false`). DISPLAY grows to 40 entries / 48 replacements (+13 rockwell memo strings, entered as direct `_d` calls because the prison list loop prepends the DayPrison prefix). Reading doc: 8 «Роквелл — » chapters; route coverage written to `rockwell_coverage_032.json` (complete=false, next=`__rockwell03_03dianapalace01`) and `rockwell_transitions_032.json` (51).
Labels added: デイヴ→Дейв; ホーナス→Хонас; 男の声→Мужской голос; スーツの男→Мужчина в костюме; シカゴギャング１–４→Гангстер из Чикаго 1–4; ＧＤギャング１/２→Гангстер GD 1/2; デイヴの部下１→Подчинённый Дейва 1. Confirmed from shipped maps: バクシー→Бакши, ホーマー→Хомер, ロイド→Ллойд, ジョシュア→Джошуа, 看守11→Надзиратель 11, 囚人Ｂ–Ｅ→Заключённый B–E. Italian: «Cazzo» (safehouse04_a02), «Cavolo» (safehouse05), «Fanculo» (safehouse04_b01_b01_b01, safehouse05, safehouse05_b), «Stronzo» (safehouse04_a04, safehouse04_b01_b01_b01), «Va a cagare» (safehouse06 choice + safehouse06_b), «Cosa Nostra» (safehouse04_b01_b01_b01) Latin; memo «‐Омерта» Cyrillic; CR:5/GD/BOI Latin identifiers — italian_notes Дополнение 032; `translation_style.md` §032 added before the final rebuild. Patch-root `README_RU.md` renewed from template `translation_work/README_RU_032_template.md` (rm -rf safety) and copied before verify.
Runtime probe 024–032 (`translation_work/runtime_probe_032.py`, entries += `__rockwell00_start_CTRL`): ALL PASS — hashes==validation, 1867 sections, counts exact, 1861 reachable, 0 unreachable modified, 0 cycles, audit 52399 rows 0 over-limit. Report: `translation_work/RUNTIME_TEST_032.md`. `runtime_tested_032 = false` — still no client launch possible.
ZIP 032: 10 460 743 bytes, sha256 `aee7db5439256b012bce4343a468ccc5caff5f8b83e84ff4a7c05d184fb8f8c1`.
Remaining untranslated (scriptdatas inventory): 492 text sections / 18518 blocks / 9517 voiced — rockwell03 from `__rockwell03_03dianapalace01` onward (dianapalace, town and later rockwell04–08), then the divan branch. Next pass 033 recommended: rockwell03_03dianapalace01… (extract with the batch-032 extractor pattern; note the chain gates in dianapalace11/12/21 controllers with Count_CR5 ifs).

---

# Build 031 BUILT AND VERIFIED — Ivan epilogue COMPLETE (scenes 001–041)

Pipeline: `make_build_031.py` → `build_patch_031.py` (exit 0) → `make_verify_031.py` → `verify_patch_031.py` → **All final regression checks passed.** Scope: as04_ivan 001–008 + 009_MemPart + 010–016 + 017 + 017_MemPart + 018–040 + 041_MemPart (42 sections, **2107 blocks / 2448 screens / 966 voiced**, all 966 unique voice files), JSON suffix `*_ru_031.json`; `check_layout_025.py` → 0 issues (glob extended with `as04_ivan_*_ru_031`). Cumulative: **16170 / 24267 / 6564**; 394 modified sections, 1473 untouched, 382 scene_statistics. Named continuations: 335 blocks / 415 screens.
Hosts 009 and 041 have 0 blocks (params+call at point 0, deliberately no JSON — same class as as02 host 047 in 029); host 017 calls 017_MemPart after block 99 (mid-scene). MemPart if/else/endif pairs at point 0 (017_MemPart also at 8; 009_MemPart only at 0; 041_MemPart has no events). Controllers 001_CTRL…041_CTRL + END_CTRL byte-identical; only 001_CTRL additionally carries `@@params RouteName=イヴァン：アフター` (left Japanese by standing rule). Chain 001_CTRL → … → 041_CTRL → END_CTRL → `__GameEnd::AfterStorys`. Reading order: 001…008 → 009_MemPart → 010…017(blocks1–99) → 017_MemPart → 017(blocks100–105) → 018…040 → 041_MemPart; reading doc: 41 «Эпилог Ивана» chapters. Route totals (as04): 86 sections (44 text + 42 controllers), 2107 blocks, 966 voiced, 2448 screens, complete.
Labels added: ロッシ→Росси; ロザーリア→Розалия; ピロータ→Пилота; カミッラ→Камилла; トーポ→Топо; マリーア→Мария; ボスコーノ→Босконо; つやつやじじい→Глянцевый дед; 棺桶じじい→Гробовой дед; ゴーレムじじい→Голем-дед; ルキーノの部下→Подчинённый Лукино; 工場主→Владелец фабрики; 相談所窓口→Окно консультации; 警護隊長→Начальник охраны; 村長→Староста деревни; 村長夫人→Жена старосты; ぼうず→Малыш; 紳士 (plain, no digit)→Джентльмен; チンピラＡ–Ｄ→Пискля A–D; 護衛Ａ/Ｂ→Охранник A/B; レディＡ/Ｂ→Леди A/B; ボスコーノの部下１/２→Подчинённый Босконо 1/2; 村人１/２→Житель деревни 1/2; ＣＲ：５役員３→Член правления CR:5 3; ＣＲ：５役員11 (halfwidth "11")→Член правления CR:5 11. Existing ＣＲ：５役員１/２ keep the no-№ forms «Член правления CR:5 1/2» (an attempted № variant broke byte-preservation of older sections and was reverted). Terms: плата за пыль (塵代, first occurrence — no as02/as03 precedent), Центральный вокзал, порт Локфорт, Эстремита, клуб «Бьянканеве», клуб «Пиккола Сирена», монастырь Святой Риты, академия Святой Патрисии, Синг-Синг, девятый пирс, деревня Боуик. Italian: «Cosa nostra» (015 etc.), «Salute» (017), «Cazzo» (030) Latin; «Грацие»/«Шерефе»/«синьор» Cyrillic locked forms kept; CR:5/GD/DOI/BOI Latin identifiers, DOI joke kept (001) — italian_notes Дополнение 031; `translation_style.md` §031 added (rebuild+reverify after). Two quote-balance fixes at final verify: as04_ivan_005 b78 duplicate closer removed; as04_ivan_007 b54 closer appended.
Post-build notes: patch-root `README_RU.md` is manual each pass (template kept at `translation_work/README_RU_031_template.md` because `rm -rf` of the patch folder deletes it); the verifier's reading-chain check needed block-level adjacency for the mid-scene 017_MemPart call (generic scene-adjacency false-fails there).
Runtime probe 024–031 (`translation_work/runtime_probe_031.py`, entries += as04_001_CTRL): ALL PASS — hashes==validation, 1867 sections, counts exact, 1861 reachable (031), 0 unreachable modified, 0 cycles, audit 48909 rows 0 over-limit. Report: `translation_work/RUNTIME_TEST_031.md`. `runtime_tested_031 = false` — still no client launch possible.
ZIP 031: 9 780 424 bytes, sha256 `6ba385e8ea94df2b9f0e917d29e8403fe27dece9ffc36aadd26278730b34c00f`.
Remaining untranslated (scriptdatas inventory): divan*/rockwell* branches, scene behind `__prison99_clear_CTRL`. All four epilogues (as01/as02/as03/as04) are now complete; the remaining work is the divan/rockwell branch set and the prison99-clear scene.

---

# Build 030 BUILT AND VERIFIED — Giuliano epilogue COMPLETE (scenes 001–030)

Pipeline: `make_build_030.py` → `build_patch_030.py` (exit 0) → `make_verify_030.py` → `verify_patch_030.py` → **All final regression checks passed.** Scope: as03_giulio 001 + 001_MemPart + 002 + 002_MemPart + 003–027 + 028 + 028_MemPart + 029 + 030 (33 sections, **1694 blocks / 4001 screens / 958 voiced**, all 958 unique voice files), JSON suffix `*_ru_030.json`; `check_layout_025.py` → 0 issues (glob extended with `as03_giulio_*_ru_030`). Cumulative: **14063 / 21819 / 5598**; 352 modified sections, 1515 untouched, 340 scene_statistics. Named continuations: 308 blocks / 386 screens.
Hosts 001/002/028 call their MemPart after the final block (5/20/27) with `@@params StandardPlay=1`; MemPart if/else/endif pairs at point 0 (001_MemPart also at 56, 028_MemPart also at 24; 002_MemPart only at 0). Controllers 001_CTRL…030_CTRL + END_CTRL byte-identical; only 001_CTRL additionally carries `@@params RouteName=ジュリオ：アフター` (left Japanese by standing rule). Chain 001_CTRL → … → 030_CTRL → END_CTRL → `__GameEnd::AfterStorys`. Reading order: 001 → 001_MemPart → 002 → 002_MemPart → 003…030; reading doc: 30 «Эпилог Джулио» chapters. Route totals (as03): 64 sections (33 text + 31 controllers), 1694 blocks, 958 voiced, 4001 screens, complete.
Labels added: アメディオ→Амедио; チエコ→Тиэко; ベレット→Беретто; メイヤーズ→Майерс; ラグトリフ→Рагтриф; ヴェスプッチ→Веспуччи; 子供たち→Дети; ベルナルドの部下→Подчинённый Бернардо; ベルナルドの部下Ｂ→Подчинённый Бернардо B; 襲撃者１–７→Нападавший 1–7; 女の子Ａ/Ｂ→Девочка A/B; 男の子Ａ/Ｂ→Мальчик A/B. (The un-suffixed ベルナルドの部下 first occurs in scenes 011/013/019/022; only its Ａ form was registered in 029.) Terms: советник/консильери/Команданте, Рабби Бенджамин, «Каракум», порт Додж-Айленд, залив Сэнди-Хук, «Юнкерс», директор Гувер, санаторий Святого Кристобаля, «Свэллоу Салун», «Форд», «Дайван Шейдинг Пикчерз», Банковская улица, отель «Сансет», Корал-Гейблз, Микеланджело Лондон, Алмазная компания, концерн Бондоне, гордиев узел, фонд Бондоне помощи сиротам. Italian: «Fanculo» (021), «Cazzo» (026), «Stronzo» (021/025), «Dio mio» (020), «Eccellente» (022), «l’uomo» (020) Latin; Twinkle song Cyrillic transliteration (030); CR:5/DSP/GD Latin identifiers — italian_notes Дополнение 030; `translation_style.md` §030 added (rebuild+reverify after). 49 blocks needed closing «» appended (speech split across blocks) — same fix class as 029.
Runtime probe 024–030 (`translation_work/runtime_probe_030.py`): ALL PASS — hashes==validation, 1867 sections, counts exact, 1775 reachable (030, incl. as03 entry), 0 unreachable modified, 0 cycles, audit 44209 rows 0 over-limit. Report: `translation_work/RUNTIME_TEST_030.md`. `runtime_tested_030 = false` — still no client launch possible.
ZIP 030: 8 960 886 bytes, sha256 `10f6cdde9ff7de9c15f30b5a3be2183e4648ed51a6b58ddd87ce11f515ef7e7f`.
Remaining untranslated (scriptdatas inventory): as04_ivan 86 sec/2107 blocks, divan*/rockwell* branches, scene behind `__prison99_clear_CTRL`. Next pass 031 recommended: as04_ivan (~2107 blocks, two passes by the 029/030 template).

---

# Build 029 BUILT AND VERIFIED — Luchino epilogue COMPLETE (scenes 019–047)

Pipeline: `make_build_029.py` → `build_patch_029.py` (exit 0) → `make_verify_029.py` → `verify_patch_029.py` → **All final regression checks passed.** Scope: as02_luchino 019–037 + 038 + 038_MemPart + 039–046 + 047_MemPart (30 sections, **1439 blocks / 2156 screens / 679 voiced**, all 679 unique voice files), JSON suffix `*_ru_029.json`; `check_layout_025.py` → 0 issues (glob extended earlier with `as02_*_ru_029`; checker patched to tolerate the missing dump of the 0-block host 047). Cumulative: **12369 / 17818 / 4640**; 319 modified sections, 1548 untouched, 307 scene_statistics. Named continuations: 285 blocks / 328 screens.
Host 038 calls 038_MemPart after block 77 (MemPart if/else/endif at point 0); host 047 has 0 blocks (params+call at point 0) — deliberately no JSON, like host 009 in 028; 047_MemPart (99 blocks) carries no events. Controllers 019_CTRL…047_CTRL + END_CTRL byte-identical; chain 018 → 019_CTRL → … → 047_CTRL → END_CTRL → `__GameEnd::AfterStorys`. Reading order extends 028 tail: 018 → 019…037 → 038 → 038_MemPart → 039…046 → 047_MemPart; reading doc: 47 «Эпилог Лукино» chapters. Route totals (as02): 48 sections, 2485 blocks, 1135 voiced, 3393 screens, complete.
Labels added: ギャングＡ/Ｂ/Ｃ→Бандит A/B/C; ストレイフ夫人→госпожа Штрайф; ベルナルドの部下Ａ→Подчинённый Бернардо A; 女性→Женщина; 署長→Начальник полиции. Confirmed from shipped maps: アル→Алвин (names_approved N045 «Ал» not used in labels), 運転手→Шофёр. Terms: Дайван Трибюн, Дом мечты Анны, церковь Святой Лючии, Святая Клара, Аличе/Киара. Italian: «Grazie mille!» (031) and «cazzo» (043) Latin; something-blue formula Cyrillic transliteration «Самсинг нью…» (047_MemPart); CR:5/DOI/DDN/VIP Latin identifiers — italian_notes Дополнение 029; `translation_style.md` §029 added (rebuild+reverify after).
Runtime probe 024–029 (`translation_work/runtime_probe_029.py`): ALL PASS — hashes==validation, 1867 sections, counts exact, 1711 reachable (029), 0 unreachable modified, 0 cycles, audit 39255 rows 0 over-limit. Report: `translation_work/RUNTIME_TEST_029.md`. `runtime_tested_029 = false` — still no client launch possible.
ZIP 029: 8 128 999 bytes, sha256 `f53b22e22b2462057091d5e46041b77d7872a5f96c7d4d68dcada772a3b695ac`.
Remaining untranslated (scriptdatas inventory): as03_giulio 64 sec/1694 blocks, as04_ivan 86/2107, divan*/rockwell* branches, scene behind `__prison99_clear_CTRL`. Next pass 030 recommended: as03_giulio (~1694 blocks, one–two passes by the 029 template).

---

# Build 028 BUILT AND VERIFIED — surname unified to «Ортолани», builds 024–027 rebuilt; Luchino epilogue 001–018 translated

User-mandated pass (two parts). (1) SURNAME UNIFICATION: all forms of Bernardo's surname now the approved glossary form «Ортолани» (N003). Fixed in source JSONs (10 files): `as01_bernardo_007/012/019/025_ru_026` + `029/030/046/048/049_MemPart_ru_027` («Ольтрани»→«Ортолани», 13 occurrences) and `prison06_03Night99_badend_cr5rinchi_ru_024` («Ортрани»→«Ортолани», b28). «Отрани» never existed in project (0 occurrences). `translation_work/translation_style.md` §§026–027 corrected retroactively + new §028 added BEFORE rebuilds so materials snapshots are current. Builds 024→025→026→027 re-run in chain order (each exit 0; previous-files byte asserts pass against the freshly rebuilt predecessor folder); ZIPs 025–027 rezipped with the verify-identical recipe (deflated level 9, arcnames relative to patch root): 025 = 6 538 994 B sha256 `31014ffad30286eff62358348e0a373e5c67af5b6dfc858162081d18c3ba6455`; 026 = 6 879 924 B `54238f4b00de1dab47bf2736d036ae16fcacd95936535ac2911b1413b3dcd424`; 027 = 7 214 466 B `63b381d001497bf0d9072d239c9535e7d65d795bb1c51085b9c3467c51f0085f`. Only `materials/translation_style.md` (historical mentions) still names the old variants — as history notes in §028, intentionally.
(2) TRANSLATION: `make_build_028.py` → `build_patch_028.py` → `make_verify_028.py` → `verify_patch_028.py` → **All final regression checks passed.** Scope: as02_luchino 001–008 + 009_MemPart + 010–018 (18 sections, **1046 blocks / 1237 screens / 456 voiced**), JSON suffix `*_ru_028.json`. Cumulative: **10930 / 15662 / 3961**; 289 modified sections, 1578 untouched, 277 scene_statistics. Named continuations: 271 blocks / 306 screens. `check_layout_025.py` → 0 issues (globs extended with `as02_*_ru_028` + `prison06_*_ru_024`).
Host 009 body has 0 blocks (params StandardPlay=1 + call at point 0) — deliberately no JSON; 009_MemPart if/else/endif triples at points 0 and 150. Controllers 001_CTRL…018_CTRL byte-identical; 001 carries RouteName `ルキーノ：アフター` (left Japanese by standing rule). Reading order: as01_049_MemPart → as02 001…008 → 009_MemPart → 010…018 → (019 untranslated). Reading doc: 18 «Эпилог Лукино» chapters.
Labels added: ストレイフ→Штрайф; バンディーニ→Бандини; バンディーニ夫人→госпожа Бандини; フーヴァー→Гувер; ベアトリーチェ→Беатриче; 運転手→Шофёр (plain form; トラック運転手 already «Водитель» — uniqueness assert); 助役→Вице-мэр; 市議→Член горсовета; 医者→Врач; 部下→Подчинённый; 捜査員１–２→Следователь 1–2; 看護婦１–２→Медсестра 1–2; 紳士１–４→Джентльмен 1–4; レディ１–２→Леди 1–2; ＮＹレディ１–３→Нью-йоркская леди 1–3.
Terms: Феррарин, О'Нигл, мистер Джонс, Силвер Констракшн, больница Святой Клары, Дайван Дейли Ньюз, Дайван Шейдинг Пикчерз, Толсон, конференция Восточного союза, союз Восточного побережья итальянских иммигрантов, эро-лягушка/эро-горилла. Italian: none Latin in 001–018; «хани»/«дарлинг» Cyrillic nicknames (007) — italian_notes Дополнение 028.
Runtime probe rerun on rebuilt 024–028 (`translation_work/runtime_probe_028.py`, entries += as02_001_CTRL): ALL PASS — hashes==validation, 1867 sections, counts exact, 1711 reachable (028), 0 unreachable modified, 0 cycles, 0 over-limit. Report: `translation_work/RUNTIME_TEST_028.md`. `runtime_tested_028 = false` — still no client launch possible.
ZIP 028: 7 598 293 bytes, sha256 `30e82146ac408da7cdd2fcaa2b2fbb46361fdce15fd9a66e9fca8e4a2d8cb7ca`.
Remaining untranslated (scriptdatas inventory): as02_luchino 019…047_MemPart (~1439 blocks; 038/047 are MemPart hosts like 009), as03_giulio 64 sec/1694, as04_ivan 86/2107, divan*/rockwell* branches, scene behind `__prison99_clear_CTRL`. Next pass 029 recommended: finish as02_luchino (019–047 incl. 038_MemPart/047_MemPart), ~1439 blocks.

---

# Runtime probe 021–027 — SURROGATE PASS 022–027 (no client launch possible), 021 folder incomplete

Independent test requested by user, report `translation_work/RUNTIME_TEST_021_027.md`, probe `translation_work/runtime_probe_021_027.py`. IMPORTANT: no game executable/UnityPlayer/Wine exists in repo or sandbox (originals/ = scriptdatas+scriptpoints+Assembly-CSharp.dll only) — a real in-client launch was impossible; `runtime_tested_*` stay false. Probe = UnityPy bundle load + engine-protocol simulation (params/call/if/select/message, all branches explored) from prologue01_CTRL + as01_001_CTRL.
Results: builds 022–027 PASS everything — package hashes == validation.json, 1867 sections, offsets in-bounds/no overlaps, all @@JSON parses, 0 dangling calls, 1613 reachable sections, 0 cycles, 0 unreachable modified, modified/source/screens/voiced counts exactly == validation (124/4394/6182/1395 … 271/9884/14425/3505), 0 pages >3 lines in modified, 0 JP labels/text in modified, layout audit 0 over-limit, voice(face,target) sequences == original in every section (16618 total).
Build 021: `package/scriptdatas` MISSING from repo folder (git never tracked it; only scriptpoints) — cannot install 021 standalone; content validated via materials+points (118 modified lengths/offsets consistent, voices == original); verify_patch_021 fails loading the absent bundle. Superseded by 022+.
Re-run of stock verifies: 027 PASS (`All final regression checks passed.`); 022–026 fail ONLY at the frozen `materials/translation_style.md` snapshot assert (style doc grew in later passes) after all package/content asserts passed — rerun artifact, not a package defect.
027 ZIP repacked during rerun (same content; container hash order/timestamp-dependent): current sha256 `5586b53a1be006e09dc5c0406fc3b354f43134766d729d2f69af04853c07325f` (supersedes the `778efc08…` recorded at pass close; package file hashes unchanged vs validation).
SURNAME ISSUE (user asked to clarify «Ольтрани — Ортрани»): one and the same surname オルトラーニ (Bernardo). Approved dict N003 = «Ортолани» (prologue/days, 5× in 027 reading); «Ольтрани» introduced in 026 afterstory (13× cumulative) — deviation from approved dict; «Ортрани» = single leftover in prison06_03Night99_badend_cr5rinchi b28 (024). «Отрани» (no р) occurs 0× anywhere — presumably meant «Ортрани». Recommendation for pass 028: unify all to approved «Ортолани» (JSONs 024 badend + 026/027, rebuild 024–027; Ольтрани→Ортолани equal length).

---

# as01_bernardo 026–049 COMPLETED — Bernardo epilogue COMPLETE — build 027 BUILT AND VERIFIED

Build 027 pipeline done: `make_build_027.py` → `build_patch_027.py` → `build_027_report.json`; `make_verify_027.py` → `verify_patch_027.py` → **All final regression checks passed.**; `LuckyDog_RU_patch_027.zip` written (7 213 177 bytes, sha256 `778efc0874982d1dbb9c79c4c20103b142996bf6a3f95a25c3674738c488ea8e` — recorded in README_HANDOVER_RU.md). `runtime_tested_027 = false` — not run in game.
Scope of this pass: as01_bernardo 026–048 + 042_A_MemPart + 042_B_MemPart + 049_MemPart (26 scenes, **957 blocks / 974 screens / 459 voiced**), JSON suffix `*_ru_027.json`. Body `as01_bernardo_049` has 0 text blocks (empty; calls 049_MemPart only) — deliberately no JSON. Cumulative: **9884 / 14425 / 3505**; 271 modified sections, 1596 untouched, 259 scene_statistics. Continuing translations: continuations 259 blocks / 294 screens.
`check_layout_025.py` → 0 issues over the whole project (glob extended with `_ru_027` — keep extending when suffixes are added).
Labels added (make_build_027/make_verify_027): ジャンマルコ → Джанмарко; バンビ店主 → Хозяин Бамби; ベニヤミン → Бенджамин; ベルボーイ → Швейцар; ホーマー → Хомер; ボンドーネの私兵 → Частник Бондоне; マダム → Мадам; レヴィ → Леви; 支配人 → Управляющий; 財務局員 → Агент Казначейства; 浮浪児１–２ → Беспризорник 1–2; ヤクザ５ → Бандит 5. Digit keys via `chr(0xFF10+i)`; label_map values unique (global assert). ヤクザ１–４ → Бандит 1–4 already existed from 026.
Voice uniqueness quirk: source reuses `bernardo_0573.mp3` in two different blocks → 459 voiced blocks but only 458 unique voice files. Verify asserts for expectedvoices/vc uniqueness adjusted to 458 (counts themselves stay 459).
Controllers 026_CTRL…048_CTRL, 049_CTRL and END_CTRL unchanged byte-identical (chain `debug+call+call`). Key finding: `042_CTRL` calls `043_CTRL` DIRECTLY — MemParts are invoked from the 042 BODY: after block 61 `@@params StandardPlay=1` + call A + call B. A/B bodies carry mode triples at both ends (0 and len); `049_MemPart` body has only the opening triple (0). Reading order: …041 → 042[1–61, A, B, 62–70] → 043 → … → 048 → 049_MemPart → END. Reading doc: 49 epilogue chapters (A/B folded into the 042 chapter note). RouteName stays Japanese (standing rule); epilogue read after day 7 (chronology assumption unconfirmed).
Terms (full list in translation_style.md §Сборка 027): Хомер, Агент Казначейства, Частник Бондоне, Проктор продакт, Институт космических путешествий Годдарда, Линдберг, Каол Ила, Петрюс, Мемориальная больница Святого Андрея, джи-мены, фляжка, квитанция, жидкостная ракета, второй капо, первый в совете, Лакки Дог. オルトラーニ aligned to locked «Ольтрани» (026) in 046/048/049MP — note one pre-existing «Ортрани» remains in prison06_03Night99_badend_cr5rinchi_ru_024 (older pass, untouched). Italian: Грацие (048 b17), синьор (046 b22) Cyrillic — italian_notes Дополнение 027.
Remaining: Bernardo epilogue COMPLETE (001–049). Still Japanese: the scene behind `__prison99_clear_CTRL` and everything after it in the game. Next build 028 should assess `__prison99_clear`. Runtime testing of 021–027 still pending user feedback (only 004 wide profile approved).

---

# as01_bernardo 005–025 COMPLETED — build 026 BUILT AND VERIFIED

Build 026 pipeline done: `make_build_026.py` → `build_patch_026.py` → `build_026_report.json`; `make_verify_026.py` → `verify_patch_026.py` → **All final regression checks passed.**; `LuckyDog_RU_patch_026.zip` written (6 877 111 bytes, sha256 `7df546bc70afbae29109a2e30b2ac6c6b064bcaa31e72ba720efdcaba582699c` — recorded in README_HANDOVER_RU.md). `runtime_tested_026 = false` — not run in game.
Scope of this pass: as01_bernardo 005–025 (21 scenes, **1013 blocks / 1292 screens / 497 voiced**), JSON suffix `*_ru_026.json` (per-pass convention; keeps verify-025 glob at 40). Cumulative: **8927 / 13451 / 3046**; 245 modified sections, 1622 untouched, 233 scene_statistics. Continuing translations: continuations 257 blocks / 292 screens.
`check_layout_025.py` → 0 issues (glob now covers `prison07_*_ru_025`, `as01_bernardo_*_ru_025` and `as01_bernardo_*_ru_026` — keep extending when suffixes are added).
Labels added (make_build_026/make_verify_026): ウェイター/ボーイ → Официант/Мальчик; アル → Алвин; エルネスト → Эрнесто; エルネストの部下１–３ → Подчинённый Эрнесто 1–3; ザネリ → Дзанни; ナスターシャ → Настасья; ボンドーネ → Бондоне; ヤクザ１–４ → Бандит 1–4; 役員私兵１–２ → Частник 1–2; 重役１–３ → Член правления 1–3; ＣＲ：５役員１–２ → Член правления CR:5 1–2. All digit keys via `chr(0xFF10+i)`; `ＣＲ：５` fully wide. label_map values unique (global assert).
PROJECT-WIDE UNIFICATION applied this pass (old shipped sections included, patch_025 rebuilt): Дэйван→Дайван ×8 (as01_001/002/004, escape21), Рокуэлл→Роквелл ×3 (escape04/05), 役員→«член правления» forms in 13 files (советник kept; 幹部会→«Совет»), 財務局→Казначейство ×5 (incl. 025 b33 rewrite). Patch_025 materials/ZIP regenerated after these fixes.
as01 controllers 005–026_CTRL unchanged byte-identical (chain `debug+call+call`); bodies 005–025 carry NO params/if/call/select events; RouteName «ベルナルド：アフター» stays Japanese (standing rule). Reading chain linear 004→005→…→025→026_CTRL (026 untranslated); no MemPart in 005–025; reading doc ends with «Эпилог Бернардо переведён до сцены 025…».
Terms (full list in translation_style.md §Сборка 026): Мулен, Колледа Нелло, Эрнесто Бонго, Капоне, Алькатрас, Роквелл, Biancomangiare (Latin), ГД, Кисайдо, Дзанни, Настасья, CR:5, капо Дельмонте, оберут, Бетти Грэйбл, Хампти-Дампти, Греголетти, Джованни, Алессандро, Барни, Бондоне, Ольтрани, дель Сарто, капо Фиори, дань, Бюро; омерта/Коза Ностра Cyrillic (italian_notes Дополнение 026); no Cazzo/Cavolo in 005–025.
Fixed during verification: 019 b37 stray CJK «添ёт» → «своё и без лишних проблем»; fused-word typos 007 b8 / 013 («правленияи» → «членами правления»); Cyrillic-lookalike contamination in docs (style/README Japanese terms rebuilt via codepoint maps — typing kana by hand keeps producing Cyrillic н/р/а/ф lookalikes; ALWAYS scan for kana+Cyrillic mixes).
Remaining: as01_bernardo 026–049 (~957 blocks, incl `_049_MemPart`), __prison99_clear_CTRL scene, everything after; next build 027. Runtime testing of 021–026 still pending user feedback (only 004 wide profile approved).

---

# Day 7 + as01_001–004 COMPLETED — build 025 BUILT AND VERIFIED

Build 025 pipeline done: `make_build_025.py` → `build_patch_025.py` → `build_025_report.json`; `make_verify_025.py` → `verify_patch_025.py` → **All final regression checks passed.**; `LuckyDog_RU_patch_025.zip` written (sha256 recorded in README_HANDOVER_RU.md). `runtime_tested_025 = false` — not run in game.
Scope of this pass: day 7 COMPLETE (36 text sections, 1243/1243 blocks, incl. five `_MemPart`, `99_badend_hit`, escape22 SUBs) + as01_bernardo 001–004 (186 blocks). New total for the pass: **1429 blocks / 2736 screens / 598 voiced** (day7 489, as01 109). Cumulative: **7914 / 12159 / 2549**; 224 modified sections, 1643 untouched, 212 scene_statistics.
`check_layout_025.py` → 0 issues (SCENES glob covers `prison07_*` and `as01_bernardo_*`).
Labels added (make_build_025/make_verify_025): 囚人69–82 → Заключённый 69–82; 囚人たち → Заключённые; 看守Ｃ–Ｈ → Надзиратель C–H (**full-width letters — keys built with `chr(0xFF23+i)`; ASCII keys silently miss**); トラック運転手 → Водитель; ジョバンニ → Джованни (N035); アレッサンドロ → Алессандро (N016); カヴァッリ → Кавалли (N019).
Day-7 branch: escape22_CTRL — Flag_P_Baxy_01==1 → escape23; else SUB: Baxy_02==1 → random Xaicologic=8 <=3 → escape23 or badend; else badend. badend_hit reads right after escape22. escape30 → __prison99_clear_CTRL (unchanged, scene not translated). as01 RouteName «ベルナルド：アフター» left Japanese (standing rule); as01 controllers unchanged.
MemPart call positions (after_source_block): escape04=16 (body ends at 16, MP after body), escape10=0 (MP before body), escape14=25 (body ends at 25), escape21=19 (mid, body 35), escape23=0 (body 37). Reading order follows call position; verify chain anchors handle MP-first/MP-last sections.
Terms: Grave Digger → «Грейв Диггер» (was Latin, fixed); Cosa Nostra unified → «Коза Ностра» (escape12 had Latin, fixed); Стронцо Cyrillic; Cazzo/Cavolo Latin kept; «У-уugh» → «У-у, …» Cyrillic onomatopoeia fix.
Remaining: as01_bernardo_005 → 049 (45 scenes, 1970 blocks), __prison99_clear_CTRL scene, everything after; then next build 026. Runtime testing of 020–025 still pending user feedback (only 004 wide profile approved).

---

# Current checkpoint — cumulative 024 COMPLETED / final verification passed

024 built+verified programmatically (verify_patch_024.py: All final regression checks passed); NOT run in game (runtime_tested_024 false). Runtime020 still pending user feedback; 021–024 untested in game; only 004 wide profile explicitly approved.
Completed day 6 (all 40 text sections): 1550 new source blocks / 2451 screens / 359 voiced slots (morning 178, night 181). Cumulative 6485 blocks / 9423 screens / 1951 voices. Day 6 bad ends: __prison06_01AM99_badend_timeover, __prison06_03Night01_canteen_badend_bob, __prison06_03Night99_badend_cr5rinchi. Next control: __prison07_01escape01_CTRL (still Japanese).
Checkpoint menu __prison06_01AM03_checkpoint_CTRL_SUB: «Столярная мастерская» (Flag_P_Tool_01 or Flag_P_Baxy_01) and «Свалка металлолома» (Flag_P_Baxy_01); both end in the afternoon checkpoint. Menu hidden unless tool or Baxy known.
Day-6 journal Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool → «Столярная мастерская: проволока добыта». memo_display_024: 27 parameters / 35 occurrences.
Speaker label 看守Ｂ (6 rows in prison06_03Night01_canteen_07_simon_06) → «Надзиратель B», by analogy with 看守Ａ; 囚人Ｅ → «Заключённый E». Both added to make_build_024.py / make_verify_024.py.
Verifier fixes (generator-level, no hand edits): continuation count = 182 blocks / 184 screens (2 blocks span 3 screens: scrapyard_ep04 176, canteen_04 73); voice slots 359; localized choices 38 / UI sections 10; night voiced 181 (not 247).
Builder: make_build_024.py → build_patch_024.py → build_024_report.json; verifier: make_verify_024.py → verify_patch_024.py (writes LuckyDog_RU_patch_024.zip). Scripts: build_patch_024.py / verify_patch_024.py / make_*_024.py / check_layout_024.py (0 issues).
Deliverables: LuckyDog_RU_patch_024/ (package, materials, README_RU.md, validation.json), LuckyDog_RU_024_reading.md, LuckyDog_RU_patch_024.zip (sha256 811612fd…4bd, 5 881 363 bytes; not tracked in git, like 023).

---

# Current checkpoint — cumulative 023 COMPLETED / final verification passed

023 built+verified programmatically; NOT run in game. Runtime020 STILL PENDING user feedback; 021/022/023 UNTESTED; only 004 wide profile explicitly approved. Continuation is not approval. Completed 541 new source blocks / 790 screens / 197 voiced slots. Cumulative 4935 blocks / 6972 screens / 1592 voices (13.63% of 36201). Prologue693+day1all736+day2all878+day3all1268+day4all819+day5all541. DAY5 NOW COMPLETE (утро295+день240+ночь6, 15 text sections, day5_complete true). 143 changed sections (132 scene/stat + 9 menus + 2 display-only), 1724 untouched, 1867 UTF-8 byte offsets verified. Original repo/DLL/font/geometry untouched; both packages replaced together in badegg_Data\StreamingAssets\package\.

FINAL DELIVERABLES LuckyDog_RU_patch_023.zip (5174886 bytes; SHA256 5f999e24e035e6befe26e330c09d8eb79c94b546e25454a7baa6b8451480b67d); LuckyDog_RU_023_reading.md (765669 bytes; SHA256 429adedad6be4448d00eec5bd2c2abb140f8e47d204f0237f1ce872065710a57). Datas SHA256 ca814e749ca2ea8171b2134004592e06c6f4f5fdb53b145cd6cd9bc81b01bd4a; points SHA256 a8288b0fe49dde0bb080bafee2b00f214bc49242d33785841dd3e45401b08437 (source datas 47d98e9a…, points 533635dc…). Authoritative translation_work/build_patch_023.py, verify_patch_023.py, make_build_023.py, make_verify_023.py, extract_batch_023.py, structure_023.py, check_layout_023.py, build_023_report.json. ZIP hashes vary run-to-run because entry timestamps differ; the recorded hash is of the delivered file — do not rebuild before hashing. Derive 024 only from FINAL 023 scripts.

MAJOR DECISION in 023 — player-facing memo/day/action strings are now Russian. 25 param values / 32 occurrences: 18 `Memo_*` journal strings (6 of them on day 5, the rest retro-fitted to days 1–5), 5 `DayPrison` («День 1 /»…«День 5 /») and 2 `ActionPrison` («Ход 1 /», «Ход 2 /»). Only the display string after `":"` changed; keys, flag names, command order and structure are untouched, so saves/flags are unaffected. Day 6 and the foreign routes (Диван, Роквелл) keep Japanese memos because their scenes are still Japanese. Consequence: the 124 sections inherited from 022 no longer match 022 byte-for-byte, but `memo_unlocalize(patch)==patch_022` holds for every one of them — the verifier checks exactly that, and the report field is `all_previous_sections_match_022_except_localized_memo_display`. Two non-text sections (`__prison04_02PM01_intro` action label and `__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON` wire memo) were changed ONLY in those display strings and are listed in `localized_display_only_sections`. The old `text_reuse_022.json` record is frozen as the historical empty list; day-5 reuse is `text_reuse_023.json`.

Fifteen final *_ru_023.json: intro 29blocks/54screens/0voice; canteen_ep03_01on 31/52/2; canteen_ep03_02off 57/90/2; cellblock_baksi_ep03 59/93/9; cellblock_baksi_ep03_MemPart 43/57/20; woodwork_ep03_off 36/47/22; woodwork_ep03_on 40/56/18; 02PM01_intro 1/1/0; canteen_ep04_01 5/8/0; canteen_ep04_02 52/79/16; canteen_ep04_03 48/55/42; woodwork_baksi_ep04_01 31/53/4; woodwork_baksi_ep04_02 54/71/34; scrapyard_ep03 49/65/28; 03Night 6/9/0 → 541/790/197 total, 249 added screens (16 named unvoiced continuations; 103 cumulative). 197 voiced blocks use 197 unique files, no repeats, no splits.

Day-5 flow (verified from source commands, not changed): AM01_intro_CTRL = body call → three tunnel `if` blocks (Flag_P_Tunnel==1 with Simon_01==0 → workshop ON; with Simon_02==1 → workshop ON; with Simon_02==0 AND Simon_01==1 → workshop OFF) → `select` with 食堂→_SUB / 独房棟→cell CTRL / 木工作業場→OFF when Simon_02==0&&Simon_01==1 else ON. `_SUB` splits on Flag_P_Gonzalez_02 (01on vs 02off). Wrappers add Flag_P_Tunnel=1 (+10 canteen), Flag_P_Baxy_01=1 + Flag_P_Tunnel=1 (+30 cell), Flag_P_Simon_02=1 (+10 wood OFF); wood ON has no flag — all reach 02PM01_intro. PM menu: 食堂→ep04_01→02→03→night; 木工作業場→baksi_01→02 (Flag_P_Baxy_02=1)→night; スクラップ置場→Flag_P_Giulio_01==1 → SUB_Giulio_ON else _OFF; _OFF rolls Xaicologic=8 (randomFlg) and calls ON at <=3; ON sets Flag_P_Tool_01=1 + wire memo + LuckyPoint +10. Night → __prison06_01AM01_intro_CTRL. Menu labels: morning «Столовая, Камерный корпус, Столярная мастерская, Столярная мастерская» (4 selectlabels in 2 branches, 3 visible; targets differ), afternoon «Столовая, Столярная мастерская, Свалка металлолома». select{}/label/call/order unchanged, nothing blocked.

Day-5 bodies hold no text inside conditionals; control events only at: intro DayPrison@0 + ActionPrison@29, PM intro ActionPrison@1, canteen memos@24/@49, cell memo@27 + StandardPlay=1@43 + call _MemPart(clearAfter:false)@43 + memo@54, wood OFF memo@32, baksi_04_01 memo@30, _MemPart if/else/endif @0 and @43, scrapyard if/call/else/call/endif @35; wood ON, canteen 01/02/03, baksi_04_02 and night have no control commands. 24 cross-build reuse pairs: day-5 woodwork_ep03_off reuses 022 `prison04_02PM07_woodwork_ep02_01on` blocks (7←10, 11–30←14–33, 32–34←35–37) with identical Russian and identical voice files.

Independent verification: full route walk over Flag_P_Tunnel × Gonzalez_02 × Simon_01 × Simon_02 × Giulio_01 × 3 morning choices × 3 afternoon choices × both random outcomes, asserting every branch stops at the day-6 control, the morning menu appears only when the tunnel is unconfirmed, and the union of visited blocks covers all 15 sections completely. Reading doc: new chapters «День 5 — утреннее вступление / утренний выбор / утренние ветки (столовая 1on, столовая 2off, камерный корпус, мастерская с просьбой, мастерская без просьбы) / день: вступление / дневной выбор / столовые части 1–3 / мастерская части 1–2 / свалка / ночь», ending with the day-6 boundary note; everything up to «День 5 — утреннее вступление» is byte-identical in body to 022's reader.

Layout unchanged: narrow 570px/41chars, wide 900/900/700, ≤3 lines, DejaVu Serif 24 surrogate ≠ game font; maxima 846.0 / 566.0 px, 63 chars. New labels: Заключённый 54/55/56/57, Надзиратель 7/9/11/13/14, Хомер (N032), Заключённый B/C. `ホーマー`/`囚人54–57` had to be added to the label map — before that they stayed Japanese in the speaker column.

NEXT024: day 6 from `__prison06_01AM01_intro` (its body/CTRL and the checkpoint `__prison06_01AM03_checkpoint` still need source inspection; do not assume size or layout). Day-6 memos (`Memo_Prison_Flag_P_Tool_02_…`) and the `６日目／` label are still Japanese on purpose and should be handled together with that day. Also still open: user runtime feedback for 020 (and now 021, 022, 023), translator-plugin diagnosis (separate, unresolved; don't assert Assembly-CSharp.dll presence).

---

# Current checkpoint — cumulative 022 COMPLETED / final verification passed

022 built+verified programmatically; NOT run in game. Runtime020 STILL PENDING user feedback, 021+022 UNTESTED; only 004 wide profile explicitly approved. Continuation is not approval. Completed214 new source blocks /313screens /65voicedslots. Cumulative4394blocks /6182screens /1395voices (12.14% of36201). Prologue693+day1all736+day2all878+day3all1268+day4all819. DAY4 NOW COMPLETE (утро276+день528+ночь15, 24 text sections, day4_complete true). Preserved 118 previous sections/4180 TSV rows/7 menus byte-exactly; 124 changed now (117text+7UI), 1743untouched, 1867 UTF-8 byte offsets verified. Original repo/DLL/font/geometry untouched; both packages replaced together in badegg_Data\StreamingAssets\package\.

FINAL DELIVERABLES LuckyDog_RU_patch_022.zip (4919629bytes; SHA256 b7189f08d963a2891f47973e01166dca634ed264069d12bcd063faf2e1729329); LuckyDog_RU_022_reading.md (689263bytes; SHA256 c95fbe74a491816a8e65f727c407da4f7537332038a3c154111e4ae154d7723c). Datas SHA256 ef1b4e2888b242cda5230b7ec3d83d9a4af11049f4e05ad68cd3a94336b07423; points SHA256 58a7edf41b7f4558a7ba91b8f099dd0a3706b29ed26d77e975dd0f8f958e0027 (source datas 47d98e9a…, points 533635dc…). Authoritative translation_work/build_patch_022.py, verify_patch_022.py, extract_batch_022.py, check_layout_022.py, make_build_022.py, make_verify_022.py, build_022_report.json. ZIP hashes vary run-to-run because entry timestamps differ; the recorded hash is of the delivered file — do not rebuild before hashing. Derive 023 only from FINAL 022 scripts.

Six final *_ru_022.json + original/blocks/CTRL extracts: cellblock_baksi_ep02_01 25blocks/40screens/4voice; cellblock_baksi_ep02_02 49/75/2; woodwork_ep02_01on 39/56/22; woodwork_ep02_02off_01 66/93/27; woodwork_ep02_02off_02 20/24/10; __prison04_03Night 15/25/0. Remaining PM text fully covered; 117 scene stats; 87 named continuations (new: woodwork ON block4 «Надзиратель 10», 2 screens). Voices gian_0460–0488 (29) + luchino_0107–0142 (36), 65 blocks/65 unique files, no splits, no repeats; gian_0438 skip and the intentional gian_0459 duplicate elsewhere left alone.

Day-4 menu __prison04_02PM04_intro02_CTRL CLOSED: all three choices translated. Record lives in materials/day4_pm_menu_021.json (day4_pm_menu_022.json deliberately not produced); readiness field renamed all_menu_branches_translated, branch_translated_022[true,true,true]. select{}, labels/targets/order unchanged, no disabled/leading entries, nothing blocked or redirected. Wood dispatcher in intro02_CTRL_SUB untouched: IF Flag_P_Simon_01==INTEGER1 → woodwork_ep02_01on_CTRL ELSE woodwork_ep02_02off_01_CTRL (not the Gonzalez flag).

Order checks: cellblock 01→02→Night; wood ON = Flag_P_Simon_02:"=1" before 39-block body → LuckyPoint:"+10" → __LuckyProcess → Night (never collapse); wood OFF 01→02→Night; Night CTRL unchanged → __prison05_01AM01_intro_CTRL. Journal Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on («木工作業場：シモン爺の移動を手配») sits after source block 35 (between Luchino and Gian lines) and is not merged with flag assignment; in the patched section it lands after 50 output blocks because block 35 stays one screen. No if/call in new bodies; conditional_blocks still 8 byte-exact entries; body events only that journal; OFF body keeps source colorflush/effect verbatim.

Independent traversal of the day-4 menu over Gonzalez01 0/1 × Simon01 0/1 × 3 choices (12 cases), source→package, stops at the Japanese controller when needed: canteen 320/442 with Gonzalez else 125/184; cellblock 185/265 else 107/168; woodwork 150/206 else 72/109 with Simon flag, 197/267 else 119/170 without. Path requests [-10,-30,+10] or [-10] for canteen, [+10] for wood ON, none otherwise. Helper opaque, not executed, no actual game-stat claim. Prior 021 audits preserved and re-checked through this build; text_reuse_022 empty (0 reconciled pairs).

Reading doc: new chapters «День 4 — камерный корпус, часть 1/2», «День 4 — столярная мастерская, вариант ON/OFF», «День 4 — ночь» plus a note that the night is common to all three daytime branches and is not a continuation of a particular workshop; cumulative branch appendix kept from 021; no prose rebuilt from old drafts; all 021 material byte-identical (verified against patch_021 materials).

Layout unchanged: narrow570px/41chars, wide900/900/700, ≤3 lines, DejaVu Serif 24 surrogate ≠ game font; maxima 846.0 / 566.0 px (previous 846.75 / 569.33), 63 chars. 98 narration pages added, 1 named unvoiced continuation. UnityPy install needed again after reset (--break-system-packages).

NEXT023: NOT translated/extracted/read. Day 4 is finished, so the next planned scope is day 5 starting at __prison05_01AM01_intro — its body/CTRL and following structure still need actual source inspection; do not assume size or branch layout. 250–350 blocks may require extending into the following PP/AM scenes after inspection. Also still open: user runtime feedback for 020 (and now 021, 022), translator-plugin diagnosis (separate, unresolved; don't assert Assembly-CSharp.dll presence).

---
## Historical checkpoints — newest above supersedes progress / next-step statements

# Current checkpoint — cumulative 021 COMPLETED / final verification passed

User praised work and asked to continue planned translation while THEY WILL TEST020. No runtime results received. Runtime020 PENDING user feedback, runtime021 UNTESTED; only004wideprofile explicitlyapproved. Completed329new source blocks /452screens /124voicedslots. Cumulative4180blocks /5869screens /1330voices (~11.5466% of36201,11.55%rounded). Prologue693+day1all736+day2all878+day3all1268+day4AM276+day4PMpartial329. Day4total605. All107modified020sections incl6menus byte-exact;3851priorTSVrows unchanged. Current118changed(111text+7UI),1749untouched,1867UTF8byteoffsets verified. Originalrepo/DLL/font/geometry untouched.

FINAL DELIVERABLES LuckyDog_RU_patch_021.zip (4827323bytes;SHA256 d82737b02fc0d3de55f7c9de1c981e3428a3f6116c0fc9d2df45cffbed1b475f); LuckyDog_RU_021_reading.md (654293bytes). DatasSHA256 711661bb7641e9846b31e084258a93e0287d3ac2930e972aece865a758c28525;pointsSHA256 03d04f7bfcdec68eb7f8bcdfcdafb88204d16a945c454eb6c1b554cd14a8cc7a. Finalbuild_patch_021.py+verify_patch_021.py PASSED after README/styletypo cleanup. EveryZIPentry reread/compared. Earlier4827331byteZIP/hash2dc5346c... superseded beforedelivery by4827323/d82737b0...;packages unchanged. Authoritative translation_work/build_patch_021.py,verify_patch_021.py,extract_batch_021.py,build_021_report.json. Temporary prepare_021.py/prepare_verify_021.py deleted; derive022onlyfromFINAL021scripts.

Ten final *_ru_021.json +original/blocks/CTRL extracts:
prison04_02PM02_on_01 21blocks37screens1voice;
prison04_02PM02_on_02 71/83/59;
prison04_02PM03_off 14/23/0;
prison04_02PM04_intro02 4/5/1;
prison04_02PM05_canteen_ep02 82/119/17;
prison04_02PM05_canteen_ep02_01on_01 20/27/10;
prison04_02PM05_canteen_ep02_01on_02 22/29/14;
prison04_02PM05_canteen_ep02_01on_03 54/75/10;
prison04_02PM05_canteen_ep02_01on_04 31/42/8;
prison04_02PM05_canteen_ep02_02off 10/12/4.
Also extracted PM01_intro(emptybody),PM01_intro_CTRL,PM04_intro02_CTRL_SUB. FullPM15nonemptytextsections528blocks;329translatedin10,remaining199in5sections. Nightnottranslated. FullPM/fullDAY4notclaimed.

Voice124slots/123unique files: gian0437–0459 EXCEPT0438=22unique;gonz0012–0049=38;norman0039–0067=29;harvey0011–0022=12;bob0037–0058=22. gian_0459.mp3 appears TWO times in mutually exclusive scenes ON01b8/OFFb4. Exactlyonceperactualcanteenpath, notvoicesplit. Sourceorder jumps0459back0447,don'trenumber/sort/fill438. Allonescreen<=3lineswide004. 123addedpages=117narration+6namedunvoiced, total86namedcontinuations. New6: basecanteenb14Заключённый42,b43/45Заключённый44,b76Заключённый43;ON01b4Заключённый43;ON03b31Заключённый52. Newlabel52only;metadataexactpresence/absence. Narrow570px/41chars,wide900/900/700,DejaVuSerif24surrogateNOTgamefont,max846.75/569.33unchanged. FiveoverflowsthirdlinesintroON02b21/37/43/58/60rewrappedwithoutworddeletion. Fixed2draftJSONerrors,all10valid. UnityPy1.25.4checked/reinstalled.

EntryPM01_intro hasZEROtext,nottranslated/modified: paramsActionPrison:"行動２／",blackBGimagey-14 andalphafade untouched. CTRLDebug→callbodyfalse→IF Flag_P_Gonzalez_01==INTEGER1 typeor→PM02_on_01_CTRLtrue ELSEPM03_off_CTRLtrue. ON01→ON02→PM04_intro02_CTRL;OFF→same. ONintro92blocks120screens+common4/5=96/125;OFF14/23+common=18/28. ON02isoutsidePOVmeetingroom,GiandoesNOTknowagentsconversation. Readerexplicitbothalternatives+commononce.

SEVENTHMENU __prison04_02PM04_intro02_CTRL: Столовая→__prison04_02PM05_canteen_ep02_CTRL;Камерный корпус→__prison04_02PM06_cellblock_baksi_ep02_01_CTRL;Столярная мастерская→__prison04_02PM04_intro02_CTRL_SUB. select{},onlylabel/call,nodisabled/leading. Readinessbranch_translated_021[true,false,false]. Untranslatedbranches accessible,notblocked/redirected. Earlier6menusbyteexact020. readinessfunction newdestinations verifiesALLchildtextsections,notonlyroot. WoodCTRL_SUB unchanged IF Flag_P_Simon_01==INTEGER1→woodwork_ep02_01on_CTRL ELSEwoodwork_ep02_02off_01_CTRL,clearAftertrue. BothwoodpathsJA. ThisflagindependentofGonzalez01.

CanteenCTRL Debug→Flag_P_Gonzalez_02:"=1" BEFOREbody82/119→LuckyPoint:"-10"→__LuckyProcessfalse→IF Gonzalez01==int1→ON01_CTRL ELSEOFF_CTRL. ONfourbodies127/173, wholebranch209/292;OFF10/12,whole92/131. Both→__prison04_03Night_CTRLunchangedJA. ON04CTRL BEFOREbody31/42: Flag_P_Bob:"=1"→LuckyPoint:"-30"→__LuckyProcess→Flag_P_Tunnel:"=1"→LuckyPoint:"+10"→__LuckyProcess→body→NightCTRL. Nevercollapse2helpercallsinto−20;allpathrequests[-10,-30,+10]or[-10]. Helperopaque,notexecuted,noactualgamestatclaim.
Fourjournalparams:ON01after19 Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_01on_01;ON02after8 Memo_Prison_Flag_P_Bob_prison04_02PM05_canteen_ep02_01on_02;ON03after53 Memo_Prison_Flag_P_Tunnel_prison04_02PM05_canteen_ep02_01on_03;OFFafter9 Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_02off. ExactJapanesevalues retained with‐${DayPrison}${ActionPrison}. Journalmayprecedeflagassignment,dontcombine. Noif/callinnewtextbodies,conditionsallCTRL;conditional_blocks8entriesbyteexact020. Sourcecommands/comments/music/SFX/images untouched beyondtexts/labels/screens.

Audits: linear_transitions_021.json8edges,day4_pm_logic_021.json12unchangedcontrollers+bodyevents,day4_pm_menu_021.json,day4_pm_coverage_021.json15all/10translated/5remaining,day4_pm_path_checks_021.json12cases,text_reuse_021.json10pairs. Independentexactcontroller reconstruction andbounded source/package traversal: Gonzalez01 0/1×Simon01 0/1×3menuchoices. CanteenON305sourceblocks417screens;OFF110/159 inclrespectiveintro. Otherchoicesonlyintro96/125or18/28 thenstopbeforeJapanese cell/wood controllerchosenbySimon. ChecksflagGonz02beforebase,exactBob/-30/helper/Tunnel/+10/helper sequencebeforeON04block1,journalsbetweenproperblocks,one459voiceperpath,unchangedinputflags/DayPrison andAction2. Nohelper/Japaneseexecution. Old020paths/audits preserved;pastmenuJSONreadinessfieldrenamedcurrent021butrawmenusunchanged. Previouslinear20 nowprior_linear_transitions_020; currentnew_linear21. Historicalboundedendpointsnotcurrentlimit.

TenrepeatedJPpairs verifiedwhitespace-onlynormalize, RU/screens exact: OFFintro5/11/13/14=ONintro1b10/13/17/21;OFFcanteen1/4/7/8/9/10=ONcanteen1b6/8/17/18/19/20. Voiceidsremainoriginal evenidenticaltext. Largerrepeatsacrosspast/new searched,nounreconciledlargeonesfound. Readerentire020prosepreserved;newONintroPOV/alternativeOFF/commonmenu/basecanteen/ONfour/OFFten explicitlyseparated,notsequentialgameevents.

SemanticQA: M035Де Мартино,N013ИтанМаккроа(shortИтан),N055Гувер,C003ЭлиотНесс(shortНесс/Несса),N028ХарвиФорест(shortФорест)checked. Роквелл confirmedcitybyoriginalcontext,notbossname;nofutureplotinsertions. 財務局→Казначейство,notIRS. Originalル・オモ preserved l’uomo inGian(gian0440)basecanteenb65withsource«мужчинасредимужчин»;notLuchino. Luchinoabsentin021,allpriorItalianexact. GDleadersnotкапо;CR5幹部canкапо. Gian'spardonhypothesisnotreplacedbyNorman'sactualbailpromise;20kdeposit,nextweek,notbeforeDecember,one-daydelay retained. Legal/racist/historicalclaimsremaincharacterspeech,notendorsement/factcheck/externalreference. Foodhumiliationandnarrator'sethniccomparisonnotintensified. Threewhiskeybottles=Gian1Bob2(bosom/sleeve),laterBobtakesGian1andhands2over;don'tmisparseellipticalJPas4bottles. Fiveleftinstockretained. Sourcehallmanworkmentionnotrewrittenforcontinuity. Tunneldiscoveryunfoldsinoriginalorder;Bobboastsnotconfirmedtruthbeyondobservations. Finalforceduprightposturenaturalized,not«собираетпозвоночниквкулак».

NEXT022 proposedscopeNOTtranslated/extracted/readprose: remainingPM199blocks = cellblock_baksi_ep02_01(25)+_02(49)+woodwork_ep02_01on(39)+woodwork_ep02_02off_01(66)+_02(20). Controlsinspectedatstart021:cell01→cell02→Night;woodONFlag_P_Simon_02:"=1"beforebody→LuckyPoint+10/helperafterbody→Night;woodOFF01→OFF02→Night. Fullread/bodyconditionsstillneeded. Night __prison04_03Night has15blocks;CTRL inspected→__prison05_01AM01_intro_CTRL. Remainingday4total214 (below250–350target);couldextendwithday5introAFTERactualsourceinspectionoracceptsmallercomplexbatch,notyetdecided. NoJAproseofremainingPM/nightread. Don'tassumebranchabsence/currentbodyconditions. NeedverifyfullDAY4coverageafterremainingwork. Preserve118previoussections/4180rows/7menus. 021technicalpassednotruntimeapproved;waitfor020userfeedback andfixifreported. Translatorplugindiagnosisseparateunresolved,don'taskAssembly-CSharp.dllasconfirmedpresentinuserfolder.

---
## Historical checkpoints — newest above supersedes progress / next-step statements

# Current checkpoint — cumulative 020 COMPLETED / final verification passed

User said duplicated «Продолжай работу» after019. Continuation, NOT runtime approval. Completed276new source blocks /394screens /84voicedtexts; cumulative3851blocks /5417screens /1206voices (~10.6378% of36201). Fullprologue693 + day1allpaths736 + day2allpaths878 + day3allpaths1268 + COMPLETE DAY4 MORNING276. Eight nonempty __prison04_01AM sections, all covered. Previous98modified019sections including5menus byte-exact;3575priorTSVrows unchanged. Current107changed(101text+6UI),1760untouched;1867byteoffsets verified. Runtime020 NOTtested; only004wideprofile explicitlyapproved.

FINAL DELIVERABLES LuckyDog_RU_patch_020.zip (4660023bytes; SHA256 9be3649b8108a8de1e24023b77930f099887287cfc3d626d1ab4ff2efd5cb786); LuckyDog_RU_020_reading.md (606061bytes). DatasSHA256 a10fd8c8494f8c53329873af7fdf700d06e75bc1ddf2550e3ee007516dd140ac;pointsSHA256 a27ce1511272a93ac49bb07697363029569e95772fa573151faa9bc7c0341cd8. Final build_patch_020.py and verify_patch_020.py PASSED afterfinalREADME/style/reuseQA; eachZIPentryreread/compared. Originalrepo/DLL/font/geometryuntouched. Authoritative scripts translation_work/build_patch_020.py,verify_patch_020.py,extract_batch_020.py,build_020_report.json. Temporaryprepare_020.py/prepare_verify_020.py deleted; derive021fromFINAL020scripts, nottemporarypreparers.

Eight final *_ru_020.json with *_original.txt/*_blocks.txt/*_CTRL_original.txt:
prison04_01AM01_intro01 38blocks/65screens/1voice;
prison04_01AM01_intro02 32/50/0;
prison04_01AM02_canteen_ep01_01 29/43/4;
prison04_01AM02_canteen_ep01_02 48/57/32;
prison04_01AM02_canteen_ep01_03 11/16/2;
prison04_01AM03_cellblock_simon_ep02 26/36/9;
prison04_01AM04_cellblock_baksi_ep01 42/61/11;
prison04_01AM05_scrapyard_ep02 50/66/25.
Also extracted prison04_01AM01_intro02_CTRL_SUB_original.txt.

All84newvoiceblocks onepage <=3lines wide004. Files gian0405–0436 EXCEPT0427 (31); bob0012–0036(25);simon0035–0040(6);baxy0019–0026(8);giulio0100–0106 PLUSgiulio_0101_plus.mp3(8);ivan0138–0143(6). Normalfilenames underscore+4digits. DO NOT invent gian0427 or replace giulio0101_plus. 118addedpages=111narration+7namedunvoiced; total80namedcontinuations. New7: intro01b8 Надзиратель13,b9 Надзиратель14,b20/24/26 Надзиратель13; canteen01b12 Заключённый42,b22 Заключённый43. Originalmetadata exact inclpresence/absence of fields. No newnameplates. Limits570px/41chars narrow,900/900/700wide;DejaVuSerif24surrogate NOTgamefont. Alllayoutpasses,maxwidths846.75/569.33unchanged. UnityPy1.25.4 reinstalled aftermissingdependency.

SIXTHMENU __prison04_01AM01_intro02_CTRL: bodyintro02→select{}→Столовая (canteen01_CTRL),Камерный корпус(intro02_CTRL_SUB),Свалка металлолома(scrapyard_ep02_CTRL). Onlylabel/callfields,order/targetsunchanged,nodisabled/leading.26storedlabels6menus. Earlier5menusbyteexact019. Readinessbranch_translated_020 alltrue, with explicit dispatcher resolution forCTRL_SUB (don't treat asbodybyremovesuffix).
DispatcherCTRL_SUB UNCHANGED: IF Flag_P_Simon_01 == INTEGER1, typeor → baksi_CTRL true;ELSE→simon_CTRL true;ENDIF. Not a secondmenu or sequentialtwoencounters. Notclaimfirst-evermeetingwithSimonwhenflagoff. Readerthreeoptions/fouralternativeencounters,notsequentialevents.

Independent TextControl_CellBlockReview logic: Simon after3 IF==int1 emptyTHEN; ELSEb4–6→paramsflag"=1"after6→ENDIF→common7–26. First26blocks36screens,reviewed23/30. Baksi after7 IF==int1→b8 ELSE9–12→setflagafter12→ENDIF→common13–42. First41/59,reviewed38/53,uniqueall42/61. conditional_blocks now8entries;old6dictentries exact019 (wholefilecan'tbebyteexactbecause2appended). Do notconflateSimonrouteflagandreviewflag.

Newcontrollers preserved: intro01→intro02menu; canteen01→02→03. Canteen03CTRL Flag_P_Gonzalez_01:"=1" BEFOREbody→body11blocks→LuckyPoint:"-20"→__LuckyProcessfalse→__prison04_02PM01_intro_CTRL. SimonCTRL Flag_P_Simon_01:"=1" BEFOREbody→body26→LuckyPoint:"+10"→helperfalse→samePMCTRL. Baksi/scrapbody→samePMCTRL withoutluckrequest. AllcontrolledparamsrandomFlgfalse/globalfalse exact; noRNG. Helpers opaque inchecks, notsimulated;commandsnotassertactualgame luck. PMintrobody/controller stillJAunchanged.
Bodyevents: intro01DayPrison:"４日目／"beforeblock1;intro02ActionPrison:"行動１／"after32. Canteen03journalafter10 Memo_Prison_Flag_P_prison04_02PM02_on_01 with«‐${DayPrison}${ActionPrison}食堂：ゴンザレス一味に接触». ThePM02_on_01insidekeyisoriginaldespiteAMscene,don'trename. Simonjournalafter22 Memo_Prison_Flag_P_Simon_01_prison04_01AM03_cellblock_simon_ep02 with«‐${DayPrison}${ActionPrison}独房棟：シモン爺の窮状». Canteen01/02/scrapnootherparams/call/if/selectlogic. Alloriginalnonmessagecommands/comments/music/SFX/images unchanged.

Newaudits linear_transitions_020.json(7edges),day4_am_menu_020.json,day4_am_logic_020.json(exactcontrollers+bodyeventpositions/types),day4_am_coverage_020.json(all8textsections),day4_am_path_checks_020.json(12combinations),text_reuse_020.json(10identicalpassages). Independent source/package interpreter fromintro01 acrossONEselectedmenuoption, 2Simonstates×2reviewstates×3choices. Commonintro70blocks115screens. Completepaths: canteen158/231;Simonfirst96/151,reviewed93/145;Baksifirst111/174,reviewed108/168;scrap120/181. Textsequence,flagsbeforebodies/afterreviewparagraphs,journalafter10/22,luckafterfinalbodyblock,helperleaf,STOPBEFOREPMintroverified. Prior019boundedwalkstillstopsday4morning;historicalday3_coverage_019.next_untranslated_control intentionallyretainedunchanged (nowhistorical,notcurrentlimit). Reportprior_linear_transitions_019 added;new_linear_transitions020. Allhistoricalaudits15–19preserved exceptappendconditionalblocks. Wholepriorreaderprose019unchanged; onlyheader/endnotesupdates.

ReuseQA found10identicalJPblocks inNEWday4Simon versus day2Simon014: new1/2/3/4/5/7/10/11/15/17 = old7/8/9/10/11/13/16/17/20/22. Copied EXACTpriorRU+screens forconsistency, oldsceneunchanged; everyJPpairchecked ignoringwhitespaceonly, punctuation/contentexact. Voices KEEP NEWids(gian0419,simon0036 etc), notoldaudio. Changed draftSimon37screens→36,newbatch395→394; cumul5418draft→FINAL5417. Bothversionspassedlayout; no deliveredstale020ZIP. Allothereighttexts manuallytranslated/read againstsource.

Semanticstyle: approvedДайван/Боб-Молния/Счастливыйпёс;GianfullintroducedsourceomitsBourbon,souseДжанкарло дельМонте;noinventfullname. BOI/lastnightknownonlytooutsidePOV,Giandoesn'tsuddenlyknowtheirdeal. GonzasinternalGDthreat remainsconjecture;BobstoriesKinglifeinCuba/Florida nextmonthnotcertainties. Аники kept«брат» from018—notbloodrelation. Лысаялампочка/Молния wordplay;«тайныйклинок»Bobboast,«Клинок-Молния»Gianreactionnotnewcanonname. GDleadersnotItalianкапо. BonitaSpanish→красотки byGian,notLuchinoItalian. NoLuchinoin020;allpriorItalianpreserved. Baksisceneviolentbutnodiagnosis/origininserted, insectnotbiologicalbeetle;originalcrookedpronunciationpreserved. Simonlostsavings,5–6giftcigarettes,limitedtimewithoutpreciselifespanclaim. Giulioformalvy/gospodinGian;grandfather/Familypossiblyarrangedmove;Ivansuspectstraitorcouldlearn;notassertconfirmed. Allfiveinsamemovedbuildinghelpplan;peanutbuttertoastjoke,Giulioignoranceonlynarrator«будто». Originalcrudemasturbationsmellcomparisontranslatednotexpanded. Readerconditionalnotesexplicit,nostoryspoilersbeyondsource.

NEXT021: start __prison04_02PM01_intro (controller __prison04_02PM01_intro_CTRL). NOTscoped/extracted/translated; inspect actualsourcebranchgraph beforechoosing250–350/~300blocks. Preserveall107modifiedsections/3851rows/6menus andallcondition/voicecontracts. Don'tassumePMlinear orfull4thdayinonebatch. Plugin diagnosisstillseparate/unresolved;don'tre-requestAssembly-CSharp.dllasconfirmedpresentinuserfolder. ContinuationdoesNOTapprove020runtime.

---
## Historical checkpoints — newest above supersedes progress / next-step statements

# Current checkpoint — cumulative 019 COMPLETED / verified

User requested continued work after 018, not runtime approval. Finished all 254 new blocks in six scenes. Cumulative 3575 source blocks / 5023 screens / 1122 voiced blocks = 9.8754% of 36201 (~9.88%). Full prologue 693 + day1 736 + day2 878 + COMPLETE DAY3 1268. Day3 has exactly 32 nonempty source text sections, all translated. All 92 modified sections of 018 and all 3321 prior TSV rows remain exact. Current 98 changed (93 text + 5 UI), 1769 untouched, all 1867 byte ranges verified. Runtime019 untested; only004 wide profile explicitly user-approved.

FINAL deliverables: LuckyDog_RU_patch_019.zip (4516542 bytes; SHA256 6afb822e96db8f67bfd6cea3074eb5c2b0fc859ed820f3dc3439875ab92e0f97); LuckyDog_RU_019_reading.md (565318 bytes). Datas SHA256 1def1ecfd6438555fa921c5c26d7913447e255901408d14f8101970ddc1c71fb; points SHA256 cffe9d008e0e98d2ee505c55205584e7504e4344a2ffa2add12167c40a57e0ed. Final build_patch_019.py + verify_patch_019.py PASSED after README/style/final wording. Every ZIP entry reread and compared. Original repo/DLL/font/geometry unchanged. Authoritative scripts translation_work/build_patch_019.py, verify_patch_019.py, extract_batch_019.py; report build_019_report.json. Temporary preparers deleted after finalization; derive 020 from FINAL019 scripts only.

Six final *_ru_019.json with original/blocks/CTRL extracts:
prison03_02PM04_scrapyard_ep01_01 34 blocks /47 screens /14 voices;
prison03_02PM04_scrapyard_ep01_02 57/74/36;
prison03_03Night01 56/97/0;
prison03_03Night02 62/66/56;
prison03_03Night03 32/35/28;
prison03_03Night04 13/13/13.
New 147 voicefiles: gian0381–0404 (24), ivan0121–0137 (17), giulio0091–0099 (9), josh0017–0039 (23), brooks0011–0032 (22), roid0032–0050 (19), norman0016–0038 (23), harvey0001–0010 (10); underscore before four-digit number. All one screen <=3 lines. 78 additional narration screens, zero new named continuations, total named continuations still73. New nameplates Харви (N028 Харви Форест) and Надзиратель A (LATIN A, original 看守Ａ fullwidth letter, not integer). First verifier found unmapped 看守Ａ; fixed builder and independent verifier maps, all other checks passed. UnityPy1.25.4 reinstalled again. Final max widths846.75/569.33, narrow570px/41chars, voice900/900/700px, DejaVuSerif24 surrogate NOT confirmed gamefont.

Fifth menu section __prison03_02PM01_intro12_CTRL stays byte-identical018: Камерный корпус/Столярная мастерская/Свалка металлолома and original targets/order/select{} fields onlylabel/call. Documentation readiness branch_translated_019 now alltrue. Old fourmenus unchanged too. Reader has three ALTERNATIVE branches, common night ONCE after all. All previous reading prose unchanged except explanatory notes/header.

Control019: Scrap01_CTRL→body01→Scrap02_CTRL. Scrap02_CTRL DebugID→Flag_P_Lynch_01:"=1" BEFOREbody02→body02→LuckyPoint:"+10" AFTERbody→__LuckyProcess false→Night01_CTRL. All params randomFlgfalse/globalfalse exact. Body02 Japanese Memo_Prison_Flag_P_Lynch_01_prison03_02PM04_scrapyard_ep01_02 remains after SOURCEblock50, exactvalue «‐${DayPrison}${ActionPrison}スクラップ置場：構成員への通達». Other five new bodies no params/if/call/select logic. Night01→02→03→04→__prison04_01AM01_intro01_CTRL. Day4 body/controller and helpers unchanged. Scrapyard is NOT random woodwork condition. Tests check request/order, NOT actual game luck; helper opaque leaf.

Audits: linear_transitions_019.json (sixedges), scrapyard_luck_019.json (exactcontrollercommands+journalposition), day3_coverage_019.json (all32sections/1268blocks). Independent traversal source/package from scrap01 to STOP BEFOREday4, initiallynchflag0/1:254blocks332screens, flagbeforefirstblock02, journalafter50, luckafter57 beforehelper. Commonnightseparateentry163blocks211screens, nohelper/luckrequest. Old018 traversal stillstopsNight01 by design (historical bounded audit, not current end). Old control audits through018 preserved byte-exact incl conditional_blocks; report prior_linear_transitions_018/prior_mempart_018 with olderprior17/16 retained. new_linear_transitions is019; no new MemPart in019.

SemanticQA: all254blocks reread JP→RU. Scrap01b31 easily won over by praise, not merely talkative. Scrap02b41 mob reprisal «самосуд», not slight beating; b44singular «неженка»; b27 nextboss/predecessor succession not second-in-command. Pretenddefection, tattoo/Family/companions never genuinely renounced. Giulio vy/gospodinGian. Night01 preserves suspicions,monthplan,5–6tools,1min,one5dollarbill,no extrapolated facts. Night02 changePOV outsideGian; agents' racist/dehumanizing/legalclaims remain fictional character speech, not endorsement or external fact. BOI kept, notFBI, priorRussianexpansion Федеральное бюро расследований. Норман Эйнсуорт N012/Харви Форест N028; Синг-Синг/«Форд»standardforms. Night03 Capone/historyhedge retained; “сынки бедняков” not calque“сынкинищеты”, eye-smile naturalized. Night04 fear/fantasy not actual assault; explicit fantasy-versus-unacceptable-reality distinction; no added graphic details. No new Luchino Italian, priorItalianexact. Night02b52 width corrected ONLY by moving words betweenlines. All six JSONs final valid. FinalREADME includes install/runtimecaveat/coverage, style019 appended with proper human-readable spaces.

NEXT020 not scoped/extracted/translated: begin __prison04_01AM01_intro01, reached from Night04. Inspect actual source controller/body graph before choosing250–350/~300blocks; don't assume day4 intro is linear or exactsectioncounts. Keep all98previouschangedsections/3575rows,5menus, voiceprofile004. Translatorplugindiagnosis separate/unresolved; don'trequestAssembly-CSharp.dll as confirmedpresentinuserfolder. Continue natural human translation; preserve approvednames+Italian+Дайван. Runtime019 not approved by mere continuation.

---
## Historical checkpoints — newest above supersedes progress / next-step statements

# Current checkpoint — cumulative018 COMPLETED

User said «Продолжай работу» after017; NOT runtime approval. Finished275NEW source blocks /390screens/67voicedtexts. Cumulative3321blocks4691screens975voices,~9.17% of36201 (~9.2% rounded). Fullprologue693 + fullDAY1allpaths736 + fullDAY2allpaths878 + DAY3total1014 (morning293 + completePMintro555 + two work branches166). All85previous017sections byte-exact including4oldmenus; all3046previousTSVrows unchanged.92changed(87text+5UI),1775untouched,1867offsets checked. Zero voice splits. Runtime018 NOTtested; only004wideprofileuserapproved.

FINAL DELIVERABLES LuckyDog_RU_patch_018.zip (4391334bytes;SHA256 14362c3b8ef3645bfd812988e0300ddeca526f43fab4ef7cf37ed14329aa045b); LuckyDog_RU_018_reading.md (527082bytes). DatasSHA256 c465d39dcea30f85efa20a2197b43ce9b0b6352efacb49af2d284a55fe8061b7;pointsSHA256 9d9fca50ca294738901a77f1f8b8fc2f1378dcd2729797fe3af00950af6aab9f. Finalverify_patch_018.py PASSED after finalstylecleanup/rebuild. ZIPentrycontentsallreread/compared. EarlierZIP0c3f6da... (4391242bytes) superseded by final14362c3... after styleformatting; packagehashes unchanged. README/style/Italian notes complete. Originalrepo/DLL/font/geometryuntouched.

Authoritative scripts translation_work/build_patch_018.py,verify_patch_018.py,build_018_report.json,extract_batch_018.py. Sixfinal *_ru_018.json plus_original.txt/_blocks.txt/CTRLextractswhereexists:
prison03_02PM01_intro11 75blocks/98screens/24voices;
prison03_02PM01_intro12 16/24/0;
prison03_02PM01_intro12_MemPart 18/21/9;
prison03_02PM02_cellblock_hallman_ep01_01 32/51/2;
prison03_02PM02_cellblock_hallman_ep01_02 87/135/8;
prison03_02PM03_woodwork_ep01 47/61/24.
Temporaryprepare_builder_018.py/prepare_verify_018.py deleted afterfinalization. Derive019fromFINAL018scripts. UnityPy1.25.4reinstalled becausemissing. Builderfirstpasspassed. Verifierfirstfailed onarithmeticexpectedknowncellbranch114; correctedto113 (26+87), NOTtranslation/sourcechange. All other technicalchecks passed; beforeREADMEonlystoppedatREADMEpresence. FinalREADME/styleadded,rebuild/reverifyPASSEDtwice. Newstyle018writtenwithnormalhumanreadablespaces, unlikeoldercompressedcheckpointstyle.

New67voicefiles: gian0357–0380(24),luchino0097–0106(10),gonz0001–0011(11),bob0001–0011(11),baxy0008–0018(11). Allonescreen<=3lineswide004. 115addedpages=107narration+8namedunvoiced. New8: intro12MemPartb13 Заключённый42,b16 Заключённый43;cell01b27 Надзиратель9;cell02b10 Заключённый47,b63/65/71/75 Заключённый11. Total73namedcontinuations. CRITICALMemPartb16metadataONLYlabel/target, nofaceFile/voiceFileevenempty; preservedexactly. Newnumericroles39–51;namedlabelsГонсалес/Боб/Бакши approvedN021/N031/N002. OriginalJPnowhasnamedlabels;earlier???still???—doNOTretroactivelyrenameunknown015baxyvoices. Narrativetextintro11onlysaysБакшиatb74,notinsertedbeforebyvoicefilename. Maxvoice844.19/narrow569.33 unchanged;570px/41charsnarrow,900/900/700voice,DejaVuSerif24surrogateNOTactualgamefont. All275layoutfirstpasspassed; newmenuwidthsinchoiceCSV,clienttestpending.

Flow: intro11→intro12_CTRL→NEW5thmenu. intro12body callsMemPartBEFOREblock1:after0 paramsStandardPlay:"=1" then callMemPartfalse;Mem18→body16;afterbody16 ActionPrison:"行動１／" retained. MemPartnotflashback. ModeIFStandardPlay==INTEGER1at0and18;noneof18blocksconditional. Bothmodes18blocks/21screens. Normalalphafade[0];replay[0,1000,0,1000];normalinheritsinitialbackground/musicfromparent,replayinitializesown. Oldintro06MemPartafter45notconfused. mempart_018.json.
Newmenu __prison03_02PM01_intro12_CTRL select{},3labels ONLYlabel/call,noleading/disabled. Камерныйкорпус(cellblock_hallman_ep01_01_CTRL),Столярнаямастерская(woodwork_ep01_CTRL),Свалкаметаллолома(scrapyard_ep01_01_CTRL). ActualRUlabelsproperlyspaced. Readiness[true,true,false],3rdJAavailableunchanged,notblocked/redirected. Newday3_menu_availability.json;23labels5/5/6/4/3storedacross5menus. Original4menusbyteexact017. Allthreebranches→__prison03_03Night01_CTRL (stillJA),notnextreaderbranch. Readerhas2explicitworkalternatives,lastnoteJAthirdbranch/night. All017readerprosepreserved. CurrentcompletePMintro555 checkedagainstALLnonempty__prison03_02PM01_ source.

Cell01 conditions:after14 IFTextControl_CellBlockReview==int1→b15 ELSE16–19;common20–21;after21 IFsameflagemptyTHEN ELSE22–23 thenparamsTextControl_CellBlockReview:"=1" after23;common24–32. Firstvisit31blocks50screens +cell02 87/135 =118/185. Revisit26/42 +87/135 =113/177. Uniqueall119/186. b15&b16sameRUbyoriginal,butalternatives,notduplicateingame. Newconditional_blocks sixthentry[15,16,17,18,19,22,23];old5entriesunchangedbydictcomparison,NOTrawwholefilebecauseappendednewkey. Independenttraversal mutatesflagAFTERb23, checksbothstatesend1,first-onlyassignmenttiming.

Woodworkall47blocks61screenscommon. After41 ALLrandomgatecommands:paramsrandomFlgtrue Xaicologic:"=8";IFXaicologic<="3" (STRINGthreshold);paramsFlag_P_Lynch_01:"=1" WITHOUTexplicitrandomFlg;paramsMemo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01 Japanesevalue;paramsLuckyPoint:"+10";call__LuckyProcessfalse;ENDIF. Thenblock42. random_gate_018.jsonexactsourceevents/positions/types/fieldpresence. Independentboundedtraverse injectshypotheticaldraw2/3/4, comparesbothsidesof<=3;doesNOTexecuteRNG/helperorclaimprobability3/8/actualluckoutcome. Helperasleaf,nightasstop;Japanesejournal/Actionfieldsretained. Readerusesboundedblockenumerationforwood,NOTgenericwalk_sectionwhichwouldwalkintoLuckhelper. Existinggenericconditionevaluatorstill==only;newindeptraverse18supportsspecific<=conditionwithoutnormalizingsource.
Oldconditioncalls/readingrefs/linear15/linear16/day3pmbranch16/linear17/mempart17 exact017;linears18has4edgesintro11→12,cell01→02,cell02→night,wood→night. Historicalnew_linear/new_mempartreport17movedprior_* whilecurrentpoints018. READMEexplainsoldboundarieshistorical.

SemanticQA: Гонсалес/Боб/Бакши shortformsnotfullnameinventions;БезумныйБакшиtranslatesactualマッド・バクシー (don'tsubstituteapprovedotheraliasБакши-Дробовикnotinthispassage). GD幹部→главарь/одинизглаварей,noItaliancaporankimposed. 切り込み隊長→командирударногоотряда;Janreactionwarriorquestionretained. Sourcegangslurs/brutalityandJandiscomfortjudgmentsretainedwithoutdiagnosis/biography/spoiler. “Жалкийзэк”NOTnecessarilyshort;finalusesмучительnotнедомерок. OnlynewItalianCiao woodb43Gian(gian0380),notLuchino;noneinventedLuchino. Старшийхоллманisrole,labelЗаключённый11. Cell02b19fearofrapeisTHOUGHT,notactualevent. Janhelp/bossguardcollusionuncertaintykept;notassertparticulardealalreadyknown. Fullprisonerhellsmellnotliteraldeadcorspes. Luchinopromisetotellsubordinatesversusseparaterandomflagpreserved;endmonthdeadlineandBernardocontactprohibitionkept. Newreadersceneorderfullintro12MemBEFOREbody,notfalselyend.

NEXT proposed019:254blocks tofinishwholeDAY3, NOTextracted/translated; JPproseNOTread. Counts/CTRLs/controlcommandsINSPECTED:
__prison03_02PM04_scrapyard_ep01_01 34;
__prison03_02PM04_scrapyard_ep01_02 57;
__prison03_03Night01 56;
__prison03_03Night02 62;
__prison03_03Night03 32;
__prison03_03Night04 13.
Total91scrap+163night=254;fullDAY3projected1268blocks,overall3575~9.88%. Needreadprosetoconfirmnofurtherimpliedscopeissues;currentcountsbodiesknown.
Scrap01CTRLbodyfalse→Scrap02CTRLtrue. Scrap02CTRL FIRSTFlag_P_Lynch_01:"=1" (randomFlgfalse)→bodyfalse→LuckyPoint:"+10"→__LuckyProcessfalse→Night01_CTRLtrue. Scrap02bodyafter50 params Japanesejournal Memo_Prison_Flag_P_Lynch_01_prison03_02PM04_scrapyard_ep01_02, value«‐${DayPrison}${ActionPrison}スクラップ置場：構成員への通達» unchanged. Scrap01bodyandall4nightbodiesNOcall/if/else/params/selectcommandsininspectedcontrolregex. Night01→02→03→04→__prison04_01AM01_intro01_CTRL (notbareAM01). NeedappendthirdworkalternativethenCOMMONnightONCEafterall3branches;old2branchesnotsequentialgameactions. Fifthmenulabelsunchangedbytes018;readyfieldthirdbecomestrue. Currentverifierasserts3rd/nightNOTchangedand18traverse stopsNight01;019mustretainboundedhistoricalwalkbutremoveobsoleteunchangedbodyclaims,keepcontrols/helperexact. Updateendnoteandheader/readme—notclaimfullday4. OnlyafterverifyingallnonemptyprefixDAY3coverageclaimcompleteday3. Acceptedtarget250–350/~300;254fits. Translatorplugindiagnosisseparateunresolved;donotre-requestAssembly-CSharp.dllasconfirmedpresentinuserfolder.

---
## Prior checkpoints (historical; newest above supersedes progress statements)

# Current checkpoint — cumulative017 COMPLETED

User said «Продолжай работуПродолжай» after016; NOT runtime approval. Finished293NEWsourceblocks410screens109voicedtexts. Cumulative3046blocks4301screens908voices, ~8.41% of36201sourceblocks. Fullprologue693 + fullDAY1allpaths736 + fullDAY2allpaths878 + DAY3MORNING293 + DAY3PMintrothrough10=446 (DAY3total739). All78previous016sections byte-exact, including4menus; all2753previousparallelTSVrows unchanged.85changed(81text+4UI),1782untouched,1867offsets verified. Zero voice splits. Runtime017 NOTtested; only004wideprofileuserapproval.

FINAL DELIVERABLES LuckyDog_RU_patch_017.zip (4257519bytes;SHA256 31c2e2af9fb796466b5ac3d0ed873d0f006b5f5ffab4452873c5b355ad0ca5b1); LuckyDog_RU_017_reading.md (488044bytes). DatasSHA256 6e0a42ec306e921e6f47d9242a081ced616983d7480ccf2ea8f2150e40c24ac3;pointsSHA256 5a3401ee21a2b011b26354efae3000163ffa34b7deb1fcce2ecacb9a8026cc03. Finalindependent verify_patch_017.py PASSED, eachZIPentryreread/compared. README/style/Italian notes complete. Workspaceoriginalrepo/DLL/font/geometryuntouched.

Authoritative scripts translation_work/build_patch_017.py,verify_patch_017.py,build_017_report.json,extract_batch_017.py. Sevenfinal *_ru_017.json plus_original.txt/_blocks.txt/CTRLextracts(ifexists):
prison03_02PM01_intro05 28blocks/35screens/16voices;
prison03_02PM01_intro06 45/76/4;
prison03_02PM01_intro06_MemPart 41/49/26;
prison03_02PM01_intro07 68/82/49;
prison03_02PM01_intro08 24/33/13;
prison03_02PM01_intro09 22/35/1;
prison03_02PM01_intro10 65/100/0.
Temporaryprepare_builder_017.py/prepare_verify_017.py deletedafterfinalization; derive018fromFINAL017scripts, not016preparers. ReleaseidentifierupdateswereTARGETEDtoavoidchangingN016/V016/nameIDs/pasttranslationpaths. MissingUnityPyreinstalledsame1.25.4. Initialindependenttest expectedonlyMemPartboundaryfades; failedbecausecommoninternalfadesalsoexist. FixedexpectedFULLsequencesafterreadingallcommands:normal750/500/500/1000;replay0/1000/500/500/1000/1000. No remainingassertionerrors. FirstcompleteverifybeforeREADMEonlystoppedatREADMEpresence; finalbuildafterREADME/stylepassed.

New109voicefiles: gian0317–0356(40),bernardo0118–0137(20),luchino0080–0096(17),ivan0099–0120(22),giulio0081–0090(10); filenamesunderscore4digits.mp3. Allonescreen<=3lineswide004. 117extrapages=112narration+5namedunvoiced. New5: intro09b10(Надзиратель11),intro10b21/54(Заключённый34),intro10b46/55(Заключённый37);allmetadataexactfaceFileempty/voiceFileempty/targetmessage,labeltranslated. Cumulative65namedcontinuations. Newlabels囚人31–38→Заключённый31–38 (actualspacebeforeinteger). Maxvoice844.19,narrow569.33unchanged;570px41charsnarrow,900/900/700voice,DejaVuSerif24surrogateNOTactualgamefont. Twooverflowsthirdlineintro08b10/19rewrappedwithoutworddeletion;alllayoutpassed.

Flow05→06→MemPart→07→08→09→10→untranslated11. intro06AFTERblock45(76RU screens):paramsStandardPlay:"=1" thencallintro06_MemPart(clearAfterfalse). MemPartNOTFLASHBACK;directcontinuationpresentconversation,separatelyreplayable. Assistantinitialannouncementcalleditвоспоминание;correctedexplicitlyafterreading. MemPartIFStandardPlay==INTEGER1 atsource0and41;ELSE/ENDIFalsoat0and41, noalternativetext. All41blocks/49screensbothmodes. Parentassigns1whetherinitial0/1;independentboundedtraversalchecksall293blocks410screensstopsbeforeintro11. Directalbum0andnormal1bothcheckedforproseandALLnonmessagecommands inclsharedinternalgraphics/audioeffects. Newmempart_017.json,linear_transitions_017.json(6edges);oldconditional_blocks/calls/readingrefs/linear15/linear16/day3pmbranch16exact016. Historicalbranch16stopintro05remainsboundaryofOLDaudit,notcurrenttranslationendpoint;READMEexplains. Readerpreservesall016prose, insertsMemafter45once;intro08after19/before20explicitthirdpersonGiulionote;intro09firstpersonGianreturns. BotholdGiulioarrivalstates/Luckpenaltystillchecked.

SemanticQA: sourceItalianLuchino intro05b23 Fa…Vaffanculo! (ファッ……ヴァッファンクーロ),intro06b25 Cavolo/Cazzo,intro07b45 Cavolo. Faonlyoriginalfragment;don'tinventextraItalian. ГонсалесN021short,notaddАнхель;ПопайC031;СчастливыйпёсV014;ДжанкарлодeльМонтеomitsBourbonasoriginal;Дайван. Монте-Кристоordinaryculturalreference;Жёлтаямамочкаelectricchairnickname,notnewwoman;консомеfood. Three-monthIvansentenceandothersretainoriginalnumbers;conditionalIFGiuliochargedmurderb05–6notassertalreadychargedthatcase. Lawyerprivateaudienceunderothercharge/rightsretainedin07b44. BrotherhoodMPb35explicit«какстаршийбрат»,notbloodclaim. Gianprivateodds50/50butpublicbravadoandweekdeadlinewithoutfirmplanpreserved. Godwagerextendedmetaphortranslatednotnamedasexternalphilosophy. Allfiveescapecondition,distributionoftheirstakes,Italianandformal/comicalvoicechangesretained. b10Englishcoarseaccentnotnecessarilylackofproficiency. MealintheGDcanteenREAL,notearlierfalsesouprumour. Intro08GiulioalonekeepsletterbecauseofGian;notknowledgeGianacquires. Finalb10–55generousfood«всемдоотвалахватит»,notinventedleftoverspromise. Intro10endsmidobservationdoorway;don'trevealnextsceneearly.

NEXT proposed018:275blocks, NOTextracted/translated, JPproseNOTread. Counts/bodycommands/CTRLsINSPECTED. Finishintro109+cellblock119+woodwork47;leave3rdscrapyardbranch91forlater. Sixtextsections:
__prison03_02PM01_intro11 75;
__prison03_02PM01_intro12 16;
__prison03_02PM01_intro12_MemPart 18;
__prison03_02PM02_cellblock_hallman_ep01_01 32;
__prison03_02PM02_cellblock_hallman_ep01_02 87;
__prison03_02PM03_woodwork_ep01 47.
Willneed5thmenu __prison03_02PM01_intro12_CTRL:bodyintro12→select{}→3selectlabels onlylabel/call:独房棟→cellblock_hallman_ep01_01_CTRL,木工作業場→woodwork_ep01_CTRL,スクラップ置場→scrapyard_ep01_01_CTRL. LikelyRU«Камерныйкорпус»/«Столярнаямастерская»/«Свалкаметаллолома»butreadcontext/earlierterminologyfirst;actualspacesneeded. NOdisabled/leading/sourceflagsinselect. Twofuturetranslatedbranches,thirdJapanese: don'tassertALLfivemenubranchestranslatedorsilentlychangecallIDs. Useracceptedpartialmenusbeforeinpriorbuilds. Canadjustscopeifcomplexity.
IMPORTANTintro12MemPartcalledBEFOREsourceblock1:after0 paramsStandardPlay=string"=1"→callMemPartfalse;thenintro12blocks1–16;after16paramsActionPrison:"行動１／". PreservejournalingJapanesefields. MemPartIFStandardPlayint1at0and18;presentationonly,inspectfullcommandsbeforemodeexpectations.
Cellblock01: after14 IFTextControl_CellBlockReview==int1→b15 ELSEb16–19 ENDIF;common20–21;after21 IFsameflagemptyTHEN ELSEb22–23,thenparamsTextControl_CellBlockReview:"=1" after23 ENDIF;common24–32. SourceflagchangedinsideELSE, preservetiming;eachpathcountsneedlaterverify. body01→CTRL02/body87→Night01_CTRL. Twoinlineconditions;oldgenericreader/evaluatorallowedflaglistmayneedextension.
Woodwork:all47proseblockscommon. After41 paramsrandomFlg:true Xaicologic:"=8";IFXaicologic<="3" (THRESHOLD STRING,comparison<=not==),thenFlag_P_Lynch_01:"=1" params(noexplicitrandomFlg!),Memo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01 Japanesejournal, LuckyPoint:"+10"→__LuckyProcessfalse;ENDIFalsoafter41;common42–47. CTRLbody→Night01_CTRL. MUSTskipLuckhelperinreader;don'tblindwalk_sectionallcallsintohelper. Preserveexactrandomflag/parameterpresence/order/type. Independenttestthresholdbothsideswithoutclaiming3/8probabilityoractualrandomgeneratorsemanticsunlessengineinspected. Existingevaluate/visibleassume==,needboundednewcheckerfor<= ratherthannormalizefieldtypes. MemPartandcellreviewcanreusebasic==partswithaddedflagallowlist.
Laterunchosenscrapyard01=34,02=57;01CTRL→02CTRL;02CTRL FIRSTFlag_P_Lynch_01=1→body→LuckyPoint+10→__LuckyProcess→Night01_CTRL;body02journalparam. Entirefutureday3work3branches257blocks;fullintrorest109+all257=366so275two-branchscopefitsaccepted250–350. Day3NightremainJapanese. Translatorplugindiagnosisseparateunresolved;donotre-requestAssembly-CSharp.dllasknownpresentinuserfolder.

---
## Prior checkpoints (historical; newest above supersedes progress statements)

# Current checkpoint — cumulative016 COMPLETED

User said «Продолжай работу» after015; NOT runtime approval. Finished315NEWsourceblocks409screens155voicedtexts. Cumulative2753blocks3891screens799voices, about7.60% of36201sourceblocks. Fullprologue693 + fullDAY1allpaths736 + fullDAY2allpaths878 + fullDAY3MORNING293 + earlyDAY3PM153. All69previous015sections byte-exact, including4menus; all2438previousparallelTSVrows unchanged.78changed(74text+4UI),1789untouched,1867offsets verified. Zero voice splits. Runtime016 NOTtested; only004wideprofileuserapproval.

FINAL DELIVERABLES LuckyDog_RU_patch_016.zip (4111019bytes; SHA256 d7461538a8519c0cf4bf486618c7baaa848d9ec7ef5a8100def4ffc2e3bdd940); LuckyDog_RU_016_reading.md (443902bytes). Package datasSHA256 873da195fec2c5aa571ae142d42ad1ab540c1c1d147799de5ff689a3fe5b7c2c; pointsSHA256 4fd0403fb4a1b42fd16bede77a2d4f33ba5ffa57e7c7e2c909599f3763fb7ea5. Independent verify_patch_016.py PASSED after finalbuild, ZIPeveryentry reread and compared. README/style/italian notes complete. No source/DLL/font/layoutgeometrychanges.

Authoritative tools translation_work/build_patch_016.py, verify_patch_016.py, build_016_report.json, extract_batch_016.py. Temporary prepare_builder_016.py/prepare_verify_016.py deleted afterfinalization; derive017fromFINAL016scripts. Nine *_ru_016.json final plus original/block/controller extracts:
prison03_01AM05 49blocks/65screens/24voices;
prison03_01AM06 44/54/27;
prison03_01AM07 34/46/5;
prison03_01AM08 35/49/6;
prison03_02PM01_intro01 27/38/12;
prison03_02PM01_intro02_01_giulio 5/8/2;
prison03_02PM01_intro02_02_nogiulio 12/15/8;
prison03_02PM01_intro03 50/64/27;
prison03_02PM01_intro04 59/70/44.

New155voices: gian0270–0316(47),bernardo0087–0117(31),luchino0051–0079(29),ivan0070–0098(29),giulio0061–0080 EXCEPT0064(19). Actualfilenames haveunderscore/fourdigit/extensionmp3. No invented missing0064. All stayonescreen/max3lines/wide004. 94extra screens ONLYnarration; no newnamedunvoicedcontinuations,still60total. Rolelabels囚人27–30→Заключённый27–30 (actual spaces beforedigits). All315finalpageslayoutpassed. Maxvoice844.19,narrow569.33unchanged; narrow570px/41chars;voice900/900/700px.DejaVuSerif24surrogateNOTgamefont.

Flow: AM05→06→07→08→PMintro01. PMintro01_CTRL bodythenIF Flag_P_Giulio_01==INTEGER1→intro02_01_giulio_CTRL ELSEintro02_02_nogiulio_CTRL(clearAftertrue). Knownbody→intro03. Unknown FIRSTparams LuckyPoint:"-10"→call__LuckyProcessfalse→body→intro03_CTRLtrue. Both→intro03→intro04→untranslatedintro05. All9newCTRLs/helper/nextbodyCTRL unchanged. Independent boundedwalk originalandpatched checksbothstates, representshelperasleaf (NOTexecuted), stopsbeforeintro05. Newbatchknownpath303blocks394screens,unknown310/401. Reader bothintro02 explicitly ALTERNATIVE, intro03/04once. Newday3_pm_branch_016.json andlinear_transitions_016.json(7edges). Historical linear_transitions_015.json remainsseparateexactcopy. Oldconditional_blocks(5sections),conditional_calls,reading_references byteexact015. All oldreader literaryprose unchanged throughAM04; updatedheader/endreadinessnotes. Fullmorningindependentlycomparedtoallnonemptyprefixsections293.

SemanticQA: Ciao AM07b14 Gianoriginalチャオ; Cavolo AM08b25 andPMintro04b56 Luchinooriginalカーヴォロ. NoothernewItalianinsertions. Kозимо ди БондонеN017;КаваллиN019;Алессандро Дель СальтоN016;Джанкарло Бурбон дель МонтеN001;Дайван;РокфеллерC013;Гог/МагогC038. Гасконскийлис ismetaphornotnewpersonalname. Советстарейшин長老会 vsправление役員会 retaineddifferentterms. PMintro03escapeorder SHOULDHAVEarrived,notalreadyreceived;promotion/succession conditionalonescape with4officers. PMintro04boardhasconfirmedknowledgebutPLANSapproval,notalreadyapproved;nextLuchinoremarkrelieson«намерено». UnknownGiulio sayslongtimenosee despiteGiannotremembering;don'tresolvebackstory. Prisonerblack/whiteinAM06 meansSTRIPES,notracialdivision. AM07originalsetupisonefrightenedcivilianannouncesmeatinonepotthenGiancrouchespretendinglacesaddsvoice; meatFALSE,notactualfind. Initial erroneousAM07draft replacedinfullagainstJPbeforeanybuild;finalblock-alignment/voices independentlyverified. FinalminorAM05b30razormetaphornaturalRU;PMintro04b5millionDOLLARSretained. Allmeaning/layoutchecksfinal.

Buildissuesresolved: missingUnityPy reinstallsame1.25.4. Initialpreparer broad015→016 accidentallychangednameIDN015(Lloyd)toN016;firstbuildstoppedearly. FixedsubstitutiontopreserveNIDsandallold_ru_015.jsonpaths; rebuiltfromfinal015. No remainingassertionfailures. IndependentverifierfirststoppedonlyatREADMEpresencebecauseREADMEwasnotyetwritten;finalREADME/styleaddedthenrebuild/reverifyPASSED. DoNOTregeneratefromdeletedpreparers or015olderdraft.

NEXT proposed017: 293blocks, NOTextracted/translated; JPprose NOTread. Countsandbody/CTRLcommandsinspected:
__prison03_02PM01_intro05 28;
__prison03_02PM01_intro06 45;
__prison03_02PM01_intro06_MemPart 41;
__prison03_02PM01_intro07 68;
__prison03_02PM01_intro08 24;
__prison03_02PM01_intro09 22;
__prison03_02PM01_intro10 65.
CTRLs05→06→07→08→09→10→untranslated11; allbodyfalse,nextCTRLtrue. Intro06bodyAFTERblock45 paramsStandardPlay:"=1" then callMemPart(clearAfterfalse). MemPart41blocks hasIFStandardPlay==INTEGER1 at0and41, ELSE/ENDIFalsoat0/41(noalternateproseblocks); inspectFULLcommandstoensuremodepreservation, don'tassumegraphicscanchange. Reader should06blocks1–45→MemPart1–41→07. No newmenus/othercalls/paramsininspected05/07/08/09/10bodies. Further11=75,12=16+MemPart18,notinproposed293. Currentacceptedbatchtarget250–350/~300. Translatorpluginseparateunresolved;donotre-requestAssembly-CSharp.dllasconfirmedpresent.

---
## Prior checkpoints (historical; newest above supersedes progress statements)

# Current checkpoint — cumulative015 COMPLETED

User said «Продолжай работу» after014; NOT runtime approval. Completed325NEWsourceblocks504screens5voicedtexts. Cumulative2438blocks3482screens644voices, about6.73% of36201sourceblocks. Fullprologue693 + fullDAY1allpaths736 + fullDAY2allpaths878 + firstFOURDAY3AMscenes131. All62previous014sections byte-exact, including4menus; all2113previousparallelTSVrows unchanged.69changed sections(65text+4UI),1798untouched,1867offsets verified. Zero voiced splits. Runtime015 NOTtested; only004wideprofileuserapproval.

FINAL DELIVERABLES LuckyDog_RU_patch_015.zip (3960434bytes;SHA256 e0e4537e352a8da003923104fe11163159acf9eadde5dd9d3f993117908ab249); LuckyDog_RU_015_reading.md. Package datasSHA256 a024de5d1db4926a00bafb6355d1d72d9d78ff1394c68fe90e003a5ab3a0fc38; pointsSHA256 a2a24d9eda08e2fe2e609ce87b055271d3cc2862c945197731faafc3077d9625. EarlierZIPdfbdaff... andpackagesddbeb446/d6d6e6f... superseded by small final editorial change Night03 block93; use hashes here. Independent verifier passed afterfinalbuild; finalZIP everyentry reread and byte-compared. All old archives preserved.

Authoritative tools translation_work/build_patch_015.py,verify_patch_015.py,build_015_report.json,extract_batch_015.py. Sevenfinal *_ru_015.json plus_original.txt/_blocks.txt/_CTRL_original.txt:
prison02_03Night01 57blocks/89screens/0voices;
prison02_03Night02 40/66/0;
prison02_03Night03 97/145/5;
prison03_01AM01 36/50/0;
prison03_01AM02 31/48/0;
prison03_01AM03 24/35/0;
prison03_01AM04 40/71/0.
Newvoices ONLYbaxy_0003–0007.mp3 (Night03sourceblocks74/77/81/84/88). Allothernewdialogueunvoiced;preservenarrowlayout/nameplates. Unknownspeaker stays???; doNOTrevealБакши fromvoicefilename. NonewLuchinospeech. Certo atNight03block32 from囚人Ｂ retained;italian_notes.md appended new015paragraph (oldbytespreservedasprefix,verifierchecksstartswithinsteadexactwhole). NoItalianinsertionsinvented.

Dependency import preflight foundmissingUnityPy; pipinstalledsame1.25.4, buildthenpassed. No source/layout/regression assertion failures. Preparers deletedafterfinalization; derive016fromFINAL015tools,NOTolderpreparers. NoDLL/font/geometrychanges. README/style fullyupdated; archive includeslinear_transitions_015.json. Reportandguideexplicitlyscenario-only,notOP/audio/images/journal/systemUI.

Newroles:運転手１/２→Водитель1/2;州警察１/２→Полицейскийштата1/2;州兵１→Гвардеец1;保安官助手→Помощникшерифа;連絡員１/２→Связной1/2;囚人Ｂ/Ｃ→Заключённый B/C (LATINletters);囚人23–26;看守15;？？？→ASCII???. Allspacesnormalinactualnames. No newpersonalnameapprovalneeded,rolelabelsnotpeoplepropernames. Verifier ru_name nowhandlesnewroleprefixes withNFKCnumericnormalization;letterroles/unknownmappedexplicitly. label_map remainsone-to-one for reversibility;don'tcollapse sourcealiases blindly. ExistingN055Гувер,N001Gian,N004Luchinoetcunchanged.

28newnamedunvoicedcontinuations→60total. Night02 blocks8/16/21/23/25/28/32/33/35/37/39;Night03 4/5/20/35/36/72/75/92/93;Day3AM02 8/10/11/18/21/29/30;Day3AM03 24. Eachmeta exactlyoriginallabeltranslated/voiceempty/faceetc. All644voicesunsplit<=3lines. Narrow570px41chars,voice900/900/700pxDejaVuSerif24surrogate. Maxvoice844.19,narrow569.33unchanged. LongnewROLElabels needclientcheck,noactualgamefontmetricclaim.

Flow: SevennewCTRLslinearNight01→Night02→Night03→day3AM01→02→03→04→untranslated05. EveryCTRLunchanged;calls ownbody clearAfterFalse,then next_CTRL clearAfterTrue. NOnewbodycalls. linear_transitions_015.json records7links. ReaderaddsnightonceafterallfourPMalternatives,then4AMparts;newboundariesverifiedagainstsourcecontrollers. Night02/03omniscientoutsideGian'scell;notGianlearningevents. All014literaryreadertextunchangedafterstripping>updatedreadinessnotes. Fullprologue/day1/day2coverageverifiedagainstALLnonemptyoriginalprefixsections. Day2total878=370AM+314PM+194Night. Day3only131blocks/4sections;entiremorningNOTclaimed.

NEW inlinecondition in __prison03_01AM03: afterblock17 IF Flag_P_Giulio_01==STRING"1"→blocks18–19;ELSE→20–21;thencommon22–24. OriginalJSONtype retained byte-exact;doNOTnormalize tointeger. 24uniquesourceblocks/35screens inall-variantsreader,22blocks/32screens perevaluatedgamepath. conditional_blocks.json now5sections;old4unchanged,new[18,19,20,21],branchesTTFF. walk_conditional_section adds flagname and specialknown/unknownGiulionotes. Bothstates independentlyevaluatedsourceandpatched,all addedpagesstillinsideIF/ELSE. OldPMGuardconditionalCALLSafter96,sharedGiulio63reference,oldmenus8states/24textstates,AMGuard2states/MemPart2modes,Day2AM2menustates allretained. Fourmenusbyte-exactfrom014,20labels5/5/6/4,no newmenu.

SemanticQA: Keepcinematicthird-personregisterNight02/03 separatefromGianvoicenarration. Password先手/後手→Первыйход/Второйход,don'tinventchess/radiobackstory. Ferrara→Феррары in«великийгерцогФеррары»codephrase,don'tunmaskitsmeaning. GDexpansionグレイブ・ディガー→GraveDigger (actualtexttwoEnglishwords) alongsideGD,noarbitrarynewRussianpropername. Police/deputyroughanddiscriminatorydialogue issourcecharacterwords,nottranslatorviews. LabelDeputybutnarrative/address«шериф»reflectsoriginal保安官助手vs保安官. CaponealreadyAlcatrazsourceclaimretainednotexternalhistorycorrected. Bodycount/identityswitch countoriginal;voiceunknownnotnamed;fragmentaryescape/boss/relinquishletterreadingnotexpandedintospoiler. Day3AM04 sixthbreadoftoday retaineddespiteearlierwaitwithoutbreakfast,sourceinconsistencyNOTsilentlyfixed. Night01block18fedupnotinventedsuicidality;Night03b74«Чёэто…такое?»withoutaddedcurse;finalb93roughwife/kidsthreatwithoutinventeddogmetaphor. Cumulativeformatsunchanged.

NEXT proposed016 (NOTextracted/translated;JPproseNOTread): finishDAY3AM05–08=162 plus earlyPMintro01+bothintro02variants+intro03+intro04=153 →315blocks:
__prison03_01AM05 49;
__prison03_01AM06 44;
__prison03_01AM07 34;
__prison03_01AM08 35;
__prison03_02PM01_intro01 27;
__prison03_02PM01_intro02_01_giulio 5;
__prison03_02PM01_intro02_02_nogiulio 12;
__prison03_02PM01_intro03 50;
__prison03_02PM01_intro04 59.
OnlycountsandCTRLlinesinspected. AM05→06→07→08→PMintro01. PMintro01_CTRL callsbody27,thenIF Flag_P_Giulio_01=integer1→callintro02_01_giulio_CTRL(clearAftertrue),ELSE→intro02_02_nogiulio_CTRL(clearAftertrue). KnownCTRLbody5→intro03_CTRL. UNKNOWNCTRL FIRSTparamsLuckyPoint=-10→__LuckyProcess→body12→intro03_CTRL. Mustpreservepenalty/Luckyhelpersbyte-exact! No commonintro02wrapper;alternativeshavefullspecificIDs. Intro03→intro04→untranslatedintro05. MUSTreadbodycommands/conditions beforefinalscope;don'tblindwalkCTRLintoLuck/followingmanyPMscenes. FurtherPMintro05=28,06=45+MemPart41,07=68,08=24,09=22,10=65,11=75,12=16+MemPart18;laterworkchoices119/47/91blocks;Day3Night56+62+32+13. TheseNOTinproposed315. EntireDay3AM8=293. Translatorplugininvestigationseparate/unresolved;don'tre-requestAssembly-CSharp.dll asknownpresentinusergamefolder.

---
## Prior checkpoints (historical; newest above supersedes progress statements)

# Current checkpoint — cumulative014 COMPLETED

User said «Продолжай» after013; NOT runtime approval. Completed314NEWsourceblocks460screens72voicedtexts. Cumulative2113blocks2978screens639voices, about5.84% of36201sourceblocks. Fullprologue693 + fullDAY1allpaths736 + DAY2MORNING370 + DAY2PM314=day2total684. All four day2PM branches ready; afterany completePMbranch, day2Night01 stillJA. All54previous013sections byte-exact, including3menus; all1799previousparallelTSVrows unchanged.62changed sections(58text+4UI),1805untouched,1867offsets checked. Zero voiced splits. Runtime014 NOTtested; user-approved004wideprofile remains baseline.

FINAL DELIVERABLES LuckyDog_RU_patch_014.zip (3803486bytes;SHA256 0de6b1c1205f5d5791c171e2c2e3f467ace8b546807e0200aa0f117248104596); LuckyDog_RU_014_reading.md. Package datasSHA256 e973ad23ca26ef8e5c3ffe3774ea6c01757d8d85a63c5a7117254d92a2507508; pointsSHA256 36b101f5e01e098ab9503e503396fffb964163fd3a3ac6eaef3ca20a80dc363b. EarlierZIP181e1f... superseded by finalREADMEclarification; packages same. Independent verifier passed twice; finalZIP everyentry reread and byte-compared. No build/dependency failures in014; UnityPy already present. Style updatedthrough014 and copied into materials.

Authoritative tools translation_work/build_patch_014.py,verify_patch_014.py,build_014_report.json,extract_batch_014.py. Preparers removed to prevent overwriting finalbuilderheader. Derive015 from FINAL014. Seven final *_ru_014.json files with corresponding _original.txt/_blocks.txt/_CTRL_original.txt whereCTRL exists:
prison02_02PM01_intro 1block/1screen/0voices;
prison02_02PM02_simon_ep01 60/88/14;
prison02_02PM03_prisoner_ep01 50/79/0;
prison02_02PM04_cr5_ep01 68/103/4;
prison02_02PM05_guard_ep04 127/177/54;
prison02_02PM05_guard_ep04_Giulio_OFF 4/6/0;
prison02_02PM05_guard_ep04_Giulio_ON 4/6/0.
NewvoiceexactsetGian0235–0269(35),Simon0028–0034(7),Josh0005–0016(12),Roid0014–0031(18)=72. No newLuchinospeech, noItalianinvented. OldItalianallbyte-exact.

Newlabels囚人16–22→Заключённый16–22(withspace),看守14→Надзиратель14. OldСаймон/Джошуа/Ллойдapprovedformsunchanged; N022Саймон,N016АлессандроДельСальто,N055ЭдгарГувер;Гуверasserted. No arbitraryfullnameexpansion; shortАлессандро/Гувер source. GianfullДжанкарлоБурбондельМонте;shortдельМонте guard02856 preserved. New5namedunvoicedcontinuations:Saimon45/47/50/52 andPMGuard9;total32. All639voices singlepage<=3lines. Limits004570px41charsnarrow,900/900/700voice;maxwide844.19,narrow569.33unchanged. FontsurrogateDejaVuSerif24,NOTactualgamefont. NoDLL/font/geometryedits.

NEW fourthmenu __prison02_02PM01_intro_CTRL hasFOURlabels in order: Старик Саймон / Заключённый / Заключённые CR:5 / Надзиратель. CHOICE_MAP addsシモン爺 andＣＲ：５囚人. Allfouroriginalselectlabeldicts have ONLYlabel/call (NOdisabled); doNOTaddfields. select.leading=8 preserved. UI_KEYSnow4,explicitper-menuorders5/5/6/4;20choiceauditrows. day2_pm_menu_availability.json mirrorsnewfourlabels/calls. Alloldmenusbyte-exact. ActionPrisonJapaneseparam stilluntouched.

NEW conditional CALLS: PMGuardbody aftersourceblock96 hasIF Flag_P_Giulio_01=1→callGiulio_ON4,ELSE→callGiulio_OFF4,ENDIF→mainblock97. Neitherinsert hasownCTRL. Guardreader mustNOTuseordinarywalk_section unannotated: addedboundedwalk_pm_guard scanssourceevents, printsONthenOFF as labeledalternatives atcorrectposition, then resumesmain97. conditional_calls.json separatefromoldconditional_blocks.json (latterstill4sections,old8PMblocks+AMGuard26–29). Bothruntimeconditionalpaths independently traversed againstSOURCEandPATCHEDbytes: each131sourceblocks/183screens=main127/177+chosen4/6;neverbothinruntime. All314uniquePMsourceblockscountedonce/readerscreensunique2978. Reader boundary assertions main96→ON1;ON4→OFF1;OFF4→main97 referall-variantsreadingonly. ON3containsДжулио;OFF3doesnot. All013readerbody preserved after removing >notes; readinessnotesupdated (AMnowleadsRUday2PM,notJA). Reader title now«перевод до ночи второго дня».

All4newbranchCTRLsunchanged,end__prison02_03Night01_CTRL. SimonCTRL alsoFlag_P_Simon_01=1,LuckyPoint+10,__LuckyProcessunchanged. SimonbodyparamsTextControl_CellBlockReview=1 andMemo_PrisonJapanesejournal untouched. Newconditionallycalledtexts doNOTchange acquaintanceflag. Oldday2anonymousGiulio21→day1shared63explicitreaderreference remains unchanged; not countedtwice. OldPMmenu8states/24conditionaltextchecks,day2AM2menustates,AMGuard2textstates/MemPart2presentationmodes preserved. Fullprologue/day1/day2AM/day2PMcoverage independently checked against ALLcorresponding nonemptyoriginalsections.

Semantic/editorial: Simoncell4people1bed;Gian5–6cigarettesnotexact;newcomersfromChicagoandCookCountyreporttwofires(onealsoriot), don'trewritehistoricalgeographyorassertunrevealedcause. Prisonerroute~10bodybags,nearly2daysunattended,cremation/burialnotinvented;onlyGian'shintofpotentialescaperoute,nodetailednewplan. CR:5soldierssuddenlyformal/congratulatory;newrankNOTnamed;commanders=командиры;papasha-boss meansmafiapaternaltermnotbloodfatherclaim. Guard: roughgangrapejoke retainedasnonexplicitdialogue;NOinventedbarkingafter会いたかったンだわーん (editedbeforebuild). Falsecharge/transferoffer,approximatelyyearvsremaininghalfyear,sourcealso"two years"/"extra year"preservednotarithmeticcorrected. Omertamotivationandrefusalretained. Headlines BOI (NOTFBI),NewYorkDailyNews,Guver;possiblearrestsretainquestionnotassertion. Nospoilerstatusadded. Textreviewedagainstsourceandmanuallywrapped;alllinechecks passedwithoutoverflowerrors.

NEXT proposed015 (NOTextracted/translated;proseNOTread): fullDAY2NIGHT194 + firstFOURday3AMsegments131 =325sourceblocks,target250–350:
__prison02_03Night01 57;
__prison02_03Night02 40;
__prison02_03Night03 97;
__prison03_01AM01 36;
__prison03_01AM02 31;
__prison03_01AM03 24;
__prison03_01AM04 40.
Onlycounts/nightCTRLcommandsinspected. NightCTRLlinear01→02→03→__prison03_01AM01_CTRL. MUSTreadactualbodies/conditions/callsbeforeconfirmingscope;maybeincludesextrahelpertext. Day3AM01–08 names haveNO_intro suffix. LaterAM05=49,06=44,07=34,08=35;notintheproposed325. FullDAY3AMall8=293. AvoidblindglobalCTRLwalk; inspectnewflags/menu/bodycalledparts. Existingtranslationplugininvestigationseparate;don'trequestAssembly-CSharp.dll as definitelypresent inusergamefolder.

---
## Prior checkpoints (historical; newest above supersedes progress statements)

# Current checkpoint — cumulative013 COMPLETED

User said «Продолжай» after012; this is NOT runtime approval. Completed290NEWsourceblocks405screens123voicedtexts. Cumulative1799blocks2518screens567voices, about4.97% of36201sourceblocks. Fullprologue693 + fullDAY1allpaths736 + fullDAY2MORNINGallpaths370. After any complete morning route, day2PMintro is still JA. All48previous012sections byte-exact, including3menus; all1509previousparallelTSVrows unchanged. 54changed sections(51text+3UI),1813untouched,1867offsets checked. Zero voiced splits. Runtime013 NOTtested; user-approved004wideprofile remains baseline.

FINAL DELIVERABLES: LuckyDog_RU_patch_013.zip (3648650bytes; SHA256 0e030254bfb7b9e98666dfe4bb7a8218a1545cc2d38b76aee841ba7869cdd3ab); LuckyDog_RU_013_reading.md. Package datasSHA256 090ef3c1e4857fd7f98e1969b4d888c98681c42f4d0001f57af0824853e2dd8e; pointsSHA256 175730c16b26f4733b7f41ee96b58e30bdd267280a73b0ee643d8e663cc2611d. Ignore earlier pre-editorial package hashes f205bf/059312. README/style/materials are final and included. Independent verifier passed; all ZIP files reread and byte-compared.

Authoritative tools: translation_work/build_patch_013.py, verify_patch_013.py, build_013_report.json, extract_batch_013.py. Six final *_ru_013.json files with corresponding _original.txt/_blocks.txt/_CTRL_original.txt (MemPart has no separate CTRL):
prison02_01AM03_luchino_ep03 59blocks/80screens/26voices;
prison02_01AM04_giulio_ep03 79/109/35;
prison02_01AM04_giulio_epxx 21/29/12;
prison02_01AM05_ivan_ep03 75/112/25;
prison02_01AM06_guard_ep03 31/50/0;
prison02_01AM06_guard_ep03_MemPart 25/25/25.
Newvoices Gian0185–0234(50),Giulio0036–0060(25),Ivan0060–0069(10),Luchino0038–0050(13),Brooks0001–0010(10),Norman0001–0015(15)=123. All active real messageblocks, no commentvoicecounting.

Build first failed missingUnityPy (again dependency not persisted), pip install UnityPy==1.25.4 resolved. Initial verifier accidentally included localizedAMintro_CTRL in assertion that day2branchCTRLs are untouched; fixed to exempt r['localized_ui_sections']; all finalchecks passed. Preparers deleted after finalization to avoid overwriting fixed verifier. Derive014 from FINAL013 builder/verifier, NOT older preparers.

Newlabels: ブルックス=Брукс(N041), ノーマン=Норман(shortN012 НорманЭйнсуорт),囚人14/15=Заключённый14/15(withspace). Энди=M034; his source speaker remains Заключённый15, not hisname. Existingguardslabelmapalready covers看守11. Five new namedunvoicedcontinuations: Ivan41/57/59/66 andGuard20; total27. Metadata copied same label/face/emptyvoice; all567voicesunsplit. Maxwide844.19 andnarrow569.33 unchanged. Voice900/900/700px, narrow570px41chars,all<=3lines DejaVuSerif24surrogate. NoDLL/font/layoutgeometrychanges.

Reader/flow: all3oldmenus byte-exact from012; six newtextsections. Day2AM all6stored choice destinations fully translated (5visible at any time). NamedGiulio79 vs anonymous21 are DIFFERENT SCENES. Anonymous CTRL sets Flag_P_Giulio_01=1 → epXX21 → oldday1sharedCTRL63 → LuckyPoint+10 → LuckyProcess → day2PMintroCTRL. Oldshared63 EXACT012, NOT new translation and NOT countedtwice. Reader prints shared63once in day1PM, then afterday2epXX21 gives explicit reference pointingto the shared continuation (NOT entire day1branch, NOT nightday1aftershared). materials/reading_references.json holds exactreuse metadata. flatreader/table uniqueness preserved1799, screens2518unique. All012readerbodyexact after stripping >notes, newreader orderingverified.

Guardconditional: textblock26 IF TextControl_Bernardo_EP03=1; blocks27–29 ELSE; common1–25/30–31. Thisflag is set byday2BernardoCTRL after hisconversation; do notclaimbothconditionalpathsare normallyreachable in a single playthrough. Preserve original logic anyway. conditional_blocks.json now4sections (old3PMones+day2guard). Old8menu+24textstate tests retained; added2guardtextstates. MainGuard31 → StandardPlay=1 → MemPart25 (atEND, nointerleaving). MemPart ifStandardPlay chooses visualintroonly; all25voiceblocks availablebothmodes, verified. Thisis separateplayer-only conversationBrooks/Norman, NOT overheardbyGian. Readerwalk_conditional_section nowpermitsGuard→itsMemPart specifically; not generic uncontrolledCTRLwalk.

Semantic review: Luchino's impossible4-persondrill handledalone preserved; concrete mixing in block42 then drillagain46 isSOURCE oddity, nottranslatorerror, don'tnormalize. NOnewItalianinsertions inLuchino; previousItalianbyte-exact. Giulionamed: carbonpaper usedonce;112newprisoners;Sunday/tomorrow, gangarrivalhypothesis, status/ordershints UNFINISHED. Anonymous: exactepXXsource (hallmanspause→short-termwing, Gianspecialsupervisionforpreviousescapes→Giuliobehindbars→raisesraggedshirt toshowSIDEtattoo→rank/name). Don'tblend with similarfirstmeeting. Ivan: estimatedoneweektodismantle NOT confirmedshippingdate; Энди5yearsremainingformurder NOT releasing;3cigarettepaymentredistributedamong3men;internalGDfactionconflict preserved. Normanpolitecoercion/federalstatuspromiseconditionaloncooperation, Brooksfear; use priornationalguardofstate wording. Allnewtextreviewedagainstsource and manuallywrapped, no Russianaudio generated.

NEXT sensible batch014 (not authored/extracted yet): finishALLday2PM alternatives,314sourceblocks fits250–350 target:
__prison02_02PM01_intro 1;
__prison02_02PM02_simon_ep01 60;
__prison02_02PM03_prisoner_ep01 50;
__prison02_02PM04_cr5_ep01 68;
__prison02_02PM05_guard_ep04 127;
__prison02_02PM05_guard_ep04_Giulio_OFF 4;
__prison02_02PM05_guard_ep04_Giulio_ON 4.
Onlycounts and selectedCTRLcommandlines inspected; Japanese prose NOT read, alltranslationpending. GuardON/OFF4each likely conditionalcalledsubparts; MUSTinspectactualcall positions andconditions before reader/schema. Newfourthmenu __prison02_02PM01_intro_CTRL stores FOURlabels: シモン爺→simonCTRL, 囚人→prisonerCTRL, ＣＲ：５囚人→cr5CTRL, 看守→guardCTRL. No disabled field present in those rawcommands! Don't assume old5/6choice templates or add fields. Need newCHOICE_MAPentries/explicit menuorder/labelswidthaudit; selectleading8 unchanged. Introbody ActionPrison valueJapanese unchangedperexistingpolicy. GuardCTRL callsbody then__prison02_03Night01_CTRL. Day2nights later: Night01=57,Night02=40,Night03=97; not in proposed314scope. Full story not completed. Continue translatorplugininvestigation separately ifasked; don't re-request Assembly-CSharp.dll as definitely existing in user's folder.

---
## Prior checkpoints (historical; newest above supersedes progress statements)

# Current checkpoint — cumulative012 COMPLETED

User said «Продолжай» after011, not runtime approval. Completed294NEWblocks391screens118voices. Cumulative1509blocks2113screens444voices. Fullprologue693blocks + ENTIRE DAY1(allpaths/conditional variants)736blocks +day2intro13+Bernardo67=80day2blocks. Onlyday2morningBernardo fullyready;afteritPMintroJA. All40previousmodifiedsections011 EXACT,including2menus.48changed(45text+3UI),1819untouched,1867byteoffsets checked. No voiced splits. Runtime012 NOTtested;only004wideprofile explicitapproval.

DELIVERABLES LuckyDog_RU_patch_012.zip (3,509,023bytes,SHA256 b8450e65667b28875c9f72dba076175bac1f653bd90e0910c9e6fe870a2a0cd2); LuckyDog_RU_012_reading.md. datasSHA256 97137ef2dc3146b7161e5ff133547af7762507ea8e67ed77815a6ce3cb0901a9;pointsSHA256 f490d5b2540d114af71dacf925caaf989f03b431da213f93cff302174a6b0bab. TheseareFINALafterlastsmallnewtextedit«бешеному псу»,notearlier25b46a/014499packagehashes. README/style/materials included;archiveeveryentryre-read. Allindependentregressionspassed.

Latesttools translation_work/build_patch_012.py,verify_patch_012.py,build_012_report.json. RequiresUnityPy1.25.4+Pillow. FirstbuildfailedmissingUnityPy;reinstalled1.25.4withpip,alllaterbuildsworked. Initialprepare scriptsdeletedtopreventoverwritingfinaltools. extract_batch_012.py retained. SevenfinalJSONs *_ru_012.json plus_original.txt/_blocks.txt/_CTRL_original.txt:
prison01_02PM04_giulio_ep02:31blocks41screens14voices;
prison01_02PM04_giulio_ep02_subcommonpart:63/82/36;
prison01_02PM05_ivan_ep02:55/67/24;
prison01_02PM06_guard_ep02:40/57/4;
prison01_03Night:25/37/1;
prison02_01AM01_intro:13/19/0;
prison02_01AM02_bernardo_ep03:67/88/39.
Newvoiceexactsetgian0124–0184(61),giulio0014–0035(22),ivan0046–0059(14),bernardo0066–0086(21)=118. NoLuchinonewlines;oldItalianallretained.

SharedsceneCRITICAL: day1PMGiulioCTRL setsFlag_P_Giulio_01=1,callsmain31blocks→sharedCTRL63blocks→paramsLuckyPoint+10→__LuckyProcess→NightCTRL. ALLthesecontrolbytesunchanged. Readerexplicitlyappendscommon63aftermain31,doesNOTwalkglobalLuckyProcess/nightfromCTRL. Verifiedcallsequence. __LuckyProcess/__LuckyLimit/__LuckyLimitNoRingunchanged. Shared63 ALSOusedby __prison02_01AM04_giulio_epxx_CTRL;its21blockbodyNOTtranslatedyet,sointhatnotreadyrouteJAcanleadintoRUsharedpart. ReadinessreportedFALSEuntilwholebodydone. No replayingcommonasnewtranslationcount.

Thirdmenu __prison02_01AM01_intro_CTRL localized6rawselectlabels,5visible. AtFlag_P_Giulio_01=0visibleB,L,I,Заключённый,Надзиратель;at1B,L,Джулио,I,Надзиратель. NamedGiulio→__prison02_01AM04_giulio_ep03_CTRL;anonymous→__prison02_01AM04_giulio_epxx_CTRL. Differentdestinations,notcosmeticalias. disabled:false retained. GIANKNOWLEDGE,notplayerknowledgefromprologue/AMlawyer! Addedday2_menu_availability.json. UI_KEYS3;CHOICE_MAPhasジュリオ;expectedlabelorderpermenuexplicit. Do notappendGiuliotosame5labelassertforoldmenus. Oldsecondmenu8flagcombinationchecksretained+2day2states. choice_labels.tsv16rows5+5+6;fieldbranch_translated_012derivedfrombodypresence. Foreachfuturecomplexbodycheckcalledsubpartsreadinessseparately.

Readerfullold011body+headings exactafterremoving>updatedreadinessnotes;comparisonendpointnew«Ветка второго выбора:Иван». Firstchoice5secondchoice5,commonGiulio63once,nightcommononce,day2intro+menu+B. Fourcommon/sourceboundaryassertionsincludeGiulio31→shared1 andNight25→day2intro1. NewseventextsectionscontainNOif/else,conditional_blocks.json remainsold8blocks across3PMsections;all8states*3sections stilltested. Prologuecomplete693andday1complete736independentlyassertedagainstoriginalallnonemptykeys.

Newlabels囚人12/13,看守13→Заключённый12/13,Надзиратель13(withspaces). Newnamedunvoicedcontinuations3:PMGuard27/32,day2Bernardo12;total22. Allvoiceblocksremainonepageandmetadataeveryunvoicedpagechecked. Maxvoice844.19,narrow569.33 unchanged. TwooverflownewBern36/57thirdlinesfixedbymanualrewrap,preservingeveryword. NoDLL/font/UIgeometrychanges. Still570px41charsnarrow,900900700voice<=3lines.

Semantics/style: N041ブルックス=Брукс. Camelbrandpreserved,ラクダちゃん=верблюдик. Kinshiplanguagehierarchical«дядюшка/старшийбрат»,notactualfamilyclaim. KeepGiulio'sunfinishedremarksaboutorders/Gianstatus UNFINISHED,don'tinventspoilerexplanation.ナイフ使い=мастерножа,бешеномупсуinmetaphor. Nightfooddeliberatelydiscardeduntouchedtofulfilpigfarm«waste»sales,notgenuineinsufficientcooking. 十数人=десятокснебольшим,notexact15. Bernardobusiness/railmeasurements/USpublicprocurementasfictionalcharacterclaims;don'thistoricallyrewrite. Interpretguessesascautious,notfact.

SERVICESTRINGS NOTtranslated: Memo_Prison... value with${DayPrison}${ActionPrison}/JAentry,DayPrison/ActionPrison values. Allparamsunchanged,includingmoney/luck/flags. READMEexplicitlydoesNOTclaimjournal/systemUI/OP/audio/imageslocalized. Onlyscenarioand3menus. NoextraItalianmadeup.

NEXT NATURAL BATCH~290newblocks: remainingDAY2AMbranches Luchino59+Giulio79+Ivan75+anonymousGiulioepxx21+Guard31+GuardMemPart25=290. PreviouslyCOUNTEDONLY,NOTread/extractednextcontent. Inspectactualcalls/conditions/menusbeforeuse. Wholemorningcouldthenready;PMintroremainJAunlessextended. Especially epXX21 invokesALREADYTRANSLATEDcommon63: readerneedsreferenceorcontrolledrepeatwithsourcecallproof; currentflatassertlen(set)==table forbidsduplicates,doNOTblindlycallwalkCTRL. Don'tretranslate/rewriteoldcommonjustfornextbranch. Guardbody31callsMemPart25atunknownposition: inspectsource. Preserve48material_ru_scriptsbaseline,notonly45scene_statistics. Nextrelease013.

---

# Current checkpoint — cumulative011 COMPLETED

User said «Продолжай» after010; not runtime approval. Completed second largebatch275blocks385screens71voices. Cumulative1215blocks1722screens326voices,0voice splits. Fullprologue+all5FIRSTchoicebranches+PMintro+2SECONDchoicebranches(Bernardo,Luchino). RemainingPM3branches/night NOTtranslated. All33previousmodifiedsections010 EXACT,includingfirstmenu. Only004widevoicelayout explicitly approved in-game;011programmaticchecks only.

Deliverables LuckyDog_RU_patch_011.zip (3,363,204bytes;SHA256 107e9ea3c0b5d0a2f17558a560ba8bf23f20c6ead0bf337f8018dcafa6533ecf) and LuckyDog_Prologue_and_Day1_RU_011.md. Package datasSHA256 95675f6136df55a613a5f22886f2b052acb08cb233aff565d2d4b70978f5e24d;pointsSHA256 ffe529888c27e7f24fd4ad0a14e94f613d7cd2ece92324f8ade55eb5fb2099e7.40changedsections(38text+2UI),1827untouched,all1867byteoffsets verified. Bundle reloads/fullsource reconstruction/independent checks/ZIP bytes allpassed. Maxvoice844.19/maxnarrow569.33 unchanged.

Canonical latesttools: translation_work/build_patch_011.py +verify_patch_011.py; build_011_report.json. Initialprepare scripts deleted toprevent overwritingfinalfixes. extract_batch_011.py retained. SixnewdraftsFINAL: prison01_01AM04_giulio_ep01_ru_011.json(90blocks128screens14voices),prison01_01AM05_ivan_ep01(57/79/23),prison01_01AM06_guard_ep01(50/69/7),prison01_02PM01_intro(9/14/0),prison01_02PM02_bernardo_ep02(29/42/11),prison01_02PM03_luchino_ep02(40/53/16); allfilenameshave_ru_011.json. Original/numbered extractsreadfully retained. _02PM01_intro_CTRL_original.txt retainedtoo. Newvoicesgian0090–0123,giulio0006–0013,ivan0031–0045,bernardo0060–0065,luchino0030–0037 (exact71set asserted).

IMPORTANT CORRECTION toold010checkpoint: secondmenu isNOTinsidePMtextsection. Actualsource: __prison01_02PM01_intro_CTRL holds@@selectlabel andifguards. __prison01_02PM01_intro holds9blockswithconditions andunchangedActionPrisonparameter. Do nottrustoldguess fromenumeration.011builderhandlesUI_KEYSlist of2CONTROLsections withassertnotextblocks; everylabeltranslationreversiblewithallotherbytesunchanged. Onlyfive labelspermenu translated; nointernalparamsvalueschanged.

Secondmenuconditions: B availableifTextControl_Bernardo_EP01==0;L ifTextControl_Luchino_EP01==0;I ifTextControl_Ivan_EP01==1;prisoner+guardalways. AfterfirstB=>L/Giulio/guard;firstL=>B/Giulio/guard;firstI=>all5;firstGiulioorGuard=>B/L/Giulio/guard. All8flagcombinations verifiedagainstoriginal (inclnoncanonicalmultipletrue). materials/menu_availability.json canonicalfirstchoicecases. UI menu labelsremainЗаключённый,don'tspoilerexpandtoGiulio. Firstchoiceall5ready;secondonlyB/Lready. branchreadinesscalculatedfromtargetbodyinnew_scenes (notmanualhardcode).

ConditionalPROSE newPMintro b5ifB1,b6ifL1,b7–8ifI1,b9common. PMB b4IF(B1 OR L1),b5ELSE;PML b5IFsame,b6ELSE. No duplicatedparagraphbug: alternativevariants. Readerwalk_conditional_section inserts explicitconditionnotes thencommontextnote. conditional_blocks.json records8conditionalblocks across3sections. Independentverify011 evaluatesvisibleRUoutputpages vsoriginal+translation forALL8states*3sections toproveinsertedpagesdon'tescapetheirif/else. Allcontrolflags untouched. Firstreadervariantsneverpresentedasconsecutiveevents. First5branchorderB,L,I,prisoner,guard;thenPMintro+second2branches. Oldreader940blockbody+headings matches010afterexcludingupdated>readinessnotes.

Newlabels看守10/11/12→Надзиратель10/11/12 withspaces;顧問弁護士→Адвокат. Newunnvoicednamedcontinuations12(total19): AMGiulio25/28/31/34/39/44/73/77/81/83,AМGuard23/37. Allmetadataindependentlychecked. OriginalvoiceGianhummingAMGiulio60 hasNOaudio;keepunvoiced(♪sourceglyphretained). InAMGiulio POV switchesafterGianleaves toexternalGiulio/lawyer. Heirspeculationavoided:嫡孫«внук по прямой линии»,notinventedsoleheir. Shortボンドーネ→Бондоне,notfullCosimo. LawyerinformaltytoGian/respectfulвыtoGiulio.

Terminology retainedхоллман(notхоллмен);Дайван;all196approvednamesunchanged. GeoБуффало,Иллинойс,округКук;レディング→Рединг workingrendering(noinventedstate). Source214newarrivalsand2dollarsilvercoinpreservedwithoutrewritingfictionforhistoricalassumptions. Prometheus/Conan approvedC034/C027. NewItalianCavoloL0033/0036,CiaoG0115,ComandanteG0123. NoinventedItalianspeech;Gianlasttwo notLuchino. StyleandItalianmaterialsupdated.

Onefinaltestfailed ONLYonoldreaderkeywordАЛЬТЕРНАТИВНЫЕvsnewgrammaticalАЛЬТЕРНАТИВНЫХ (5branches);fixedassertandaddedstrongoldreaderprefixcheck. FinalrerunALLpassed;nooutstandingbuildfailure.

NEXT: finishremainingPMchoices:__prison01_02PM04_giulio_ep02(31blocks)+_subcommonpart(63),__prison01_02PM05_ivan_ep02(55),__prison01_02PM06_guard_ep02(40)=189. Night__prison01_03Night25=>214tofinishday1. Day2intro__prison02_01AM01_intro13=>227. CanaddoneDay2branchtohit250–350. DAY2countsONLY (notread):[('__prison02_01AM01_intro', 13), ('__prison02_01AM02_bernardo_ep03', 67), ('__prison02_01AM03_luchino_ep03', 59), ('__prison02_01AM04_giulio_ep03', 79), ('__prison02_01AM04_giulio_epxx', 21), ('__prison02_01AM05_ivan_ep03', 75), ('__prison02_01AM06_guard_ep03', 31), ('__prison02_01AM06_guard_ep03_MemPart', 25)]. No nextsourcecontentextracted/read beyondcounts/callIDs.

CAUTION nextGiulioCTRL callsbasebody→subcommonpart_CTRL→__LuckyProcess→Night. Inspectcontrolflow/conditionsbeforebuildingreader;doNOTblindlywalkCTRLthroughgamewideLuckyProcess/night/nextchoices. subcommonpartshouldincludedatcorrectpositionandconditionalpathsannotated. Day2introCTRL menuhas6selectlabelswithdisabled:false:Бернардо/Лукино/ジュリオ/Иван/囚人/看守;queryconditionsNOTyetread! UIbuilder011assumesexact5CHOICE_MAPandmustbegeneralizedforthirdmenuincludingДжулио(withoutunconditionallyreplacingseparate囚人). Retain010+011menusbyteexact;baseline40scriptfilesnot38statsrows. PMremainingsecondbranchmenusalreadytranslated,onlyreadinessmetadatawillchange.

---

# Current checkpoint — cumulative010 COMPLETED

User approved increasing batches to about250–350blocks (target~300), then said «Продолжай».010 fulfilled first large batch:290NEW blocks,426new screens,59active voiced lines. Cumulative940blocks1337screens255voices. Full20-scene prologue + three common day1 intro sections + TWO alternative first-choice branches:Bernardo,Luchino. Remaining3first-choice branches and PMintro NOTtranslated. No game runtime test010; only004 wide profile explicitly user-approved. Do not infer009/010 approval from continuation.

Deliverables LuckyDog_RU_patch_010.zip (3,225,902bytes; SHA256 2904f44f5fd75a2bc71df3aa0a1876a64f61b0594b60e0c7c9a0d14d20e1c2ba); LuckyDog_Prologue_and_Day1_RU_010.md. Folder LuckyDog_RU_patch_010/ contains README,package,materials,validation. Both packages reloaded; full ZIP re-read; independent final tests passed. datas SHA256 63daad3f28e5290d31409ba69f7118db142de0bdaed6a2723308a9048dc92900; points b432db51c5274117f3a9bbcc7a8245fe1acda997e7157b0ddec2eb71273d9446.

Latest builder translation_work/build_patch_010.py and standalone regression/ZIP tool translation_work/verify_patch_010.py. Run from /home/user. build_010_report.json complete. All32translatedtextsections+1UI=33changed,1834untouched,1867byte ranges validated. All24oldsections01–18 EXACT009. Reader01–18 body exact009. Allvoice references/nontext fields preserved; source byte-exactly reconstructed after reversal. No voiced splits. Maxcumulativevoice844.19/narrow569.33 unchanged; maxNEW voice698.06. Keep profiles570px41chars narrow,900900700voice,3linesmax.

New drafts FINAL (allmanually translated/reviewed): prologue19_MemPart_ru_010.json (18blocks27screens4voices),prologue20_ru_010.json(14/27/0),prologue20_MemPart_ru_010.json(11/14/4),prison01_01AM01_intro01_ru_010.json(22/30/2),intro02(62/89/0),intro03(76/115/16),prison01_01AM02_bernardo_ep01_ru_010.json(38/55/13),prison01_01AM03_luchino_ep01_ru_010.json(49/69/20). Fullprefixprison01_01AM01_onintro02/03 filenames. Corresponding_original.txt and_blocks.txt extracts retained. extract_batch_010.py extractionhelper retained.

IMPORTANT019 voice counts: previous naivegrep said6 but2references are COMMENTS. Real4activevoicesgiulio0002–0005;giulio0001 commentedneveractivated.59newvoices total,not61. Complete prologue has693sourceblocks,confirmedallcovered. Source19wrapper0text unchanged;20movieMemPart0text unchanged;OPmp4NOTtranslated. No video/subtitle claims.

Canonicalterm M001ホールマン=Холлман is listed as name in approved196glossary, but new context proves role/group. Preserve approvedstem as COMMONNOUNхоллман/холлманы/старшийхоллман,NOTхоллмен. Do not alter approveddictionaryfile. See newstyle010notes. NewlabelsДжулио,Надзиратель5–9,Заключённый8–11 with spaces before number. Bурмонте intentional misnaming of Gian (sourceブルモンテ; stem aligned approvedV032Бурмон); don'tcorrect torealname. Giulio respect in19rendered throughвы, notsuffix-сан. Fanculo Luchino0022 retained; Signore GIAN0073 inBernardo22 retained. Italian notes010 appendedto006material bybuilder.

UI firstchoiceNOWlocalized: __prison01_01AM01_intro03_CTRL:5labelsonly in@@selectlabel:Бернардо/Лукино/Иван/Заключённый/Надзиратель. Destinations/order/flags allunchanged; neverrenameЗаключённый tospoilerДжулио. Independentlinewiseverification andreverseexactsourceproof. ThisisFIRSTmodifiedCTRLsection. Old assertionallnonmessagecommandsunchanged replaced accurate exceptionfield original_non_message_commands_preserved_except_choice_labels +control_flow_and_nontext_fields_preserved. choice_labels.tsv haslabelmetrics+callIDs andbranchreadiness; no UIgeometryruntimeclaim.

010reader: prologue1–20via@@callpositions, then3day1intro linear. Then firstchoice note and explicit ALTERNATIVE branchchapters. Both branchCTRLs leadto __prison01_02PM01_intro_CTRL, NOT tooneanother. ReaderdoesnotwalkchoiceCTRLlinearly. Frontmatter/READMEclearonly2of5firstbranches translated. Sevennamedunvoicedcontinuations total (old18b11/27;newintro02b13/16/18/24/42). Metadata allpagesindependentlychecked. Neverturn theseinto voices.

NEXT LARGE BATCH candidate~275blocks: finish remaining firstchoicesGiulio90+Ivan57+Guard50=197; PMcommonintro9;PMBernardo29+PMLuchino40=78;sum275. All sourcecounts enumerated only, sourcecontentNOTyetextracted/read fornext. Alternatively choose natural scope afterinspection. Remainingfirstbranchpaths __prison01_01AM04_giulio_ep01, __prison01_01AM05_ivan_ep01, __prison01_01AM06_guard_ep01. PM__prison01_02PM01_intro, __prison01_02PM02_bernardo_ep02, __prison01_02PM03_luchino_ep02. ImportantPMmenu is INSIDE TEXTsection __prison01_02PM01_intro (9blocks),notseparateCTRL. Must adapt allowedchoice-label localization+reversevalidation tocoexistwithtranslatedtext, NOT overwritewholetextsectionwithoriginalUI. Preserveexisting010firstmenu byteexact aswellas32textsections; oldscene_statistics omitsUIso useall33materialscriptsforbaselinecheck. OlderbuilderUI_KEYsinglecase mustbegeneralizedforfuture. RemainingPMbranchesGiulio31+subcommon63,Ivan55,Guard40;Night25. Notyettranslated.

---

# Current checkpoint — cumulative 009 completed

User requested continuation after008; not runtime approval. Only004 wide-voice layout explicitly user-tested/approved. Keep approved names, Дайван, Luchino Italian, narrow narration and unsplit wide voiced dialogue.009 programmatically checked, NOT run in game.

009 added16–18 including16_MemPart and17_MemPart:121 source blocks,5voices(gian_0052–0056),178screens.16wrapper16blocks24screens0voices +Mem12/20/3;17wrapper21/32/0+Mem23/34/1;18=49/68/1. Cumulative01–18:650blocks911screens196voices,0voiced splits.24modifiedsections1843untouched;all1867offsets verified. All19 previous translated sections01–15 EXACTLY008. Source structure reversibly reconstructed, both bundles reloaded, full archive checked.

Deliverables: LuckyDog_RU_patch_009.zip (3,071,108bytes; SHA256 d4217be185d6cc540d42b8b8dc28866b3dfa647a22a0f0cab13c96fe34decb9d); LuckyDog_Prologue_01-18_RU_009.md. Package hashes datas9d7d7059bb2f268c95369350731208216d2ae6b2b1df3dc2c6081c4f0f2a3089; points6018885fe4dc9b3eb85baea9009b280027f9e906d1d34458a9266652289cde21.

New sourceJSON prologue{16,16_MemPart,17,17_MemPart,18}_ru_009.json. Original script and numbered block extracts saved translation_work/prison00_prologue{...}_original.txt /_blocks.txt. Builder translation_work/build_patch_009.py; final regression+ZIP tool translation_work/verify_patch_009.py (run after builder, from /home/user). UnityPy1.25.4+Pillow needed; currently worked. Unmodified originals repo/scriptdatas/scriptpoints. Full report translation_work/build_009_report.json.

IMPORTANT new build feature: initially unvoiced named NPC dialogue remains NARROW570px41chars. Two long dialogue blocks split into2screens:18block11 Заключённый6;18block27 Надзиратель3. Additional @@message repeats source metadata with translated label, same empty faceFile and empty voiceFile/target. Narration still gets bare target-only command. NO voiced block may be split; global voice Stop remains. continuation_meta/page_separator implement this. Exact source reconstruction verifies location/content of inserted messages; special message counts include extra named commands. Independent verify_patch_009.py checks EVERY named unvoiced output page against source metadata. Report lists both named_dialogue_continuations.

Scene stats now separate added_narration_pages from added_unvoiced_dialogue_pages; added_unvoiced_pages is total. Audit profiles narrow_unvoiced_dialogue / narrow_narration / wide_voice. Labels added囚人３–７→Заключённый3–7 and看守１–４→Надзиратель1–4 (with spaces before actual number). Do not expand unvoiced NPC dialogue to voiced width automatically. Old19sections package scripts unchanged despite richer audit tags.

Width maxvoice844.19px remains old simon_0008; maxunvoiced569.33px new17Memblock7 line3. Limits570/41narrow and900900700voice,<=3lines. User check targets secondpage18block11 («будете у меня пол языком вылизывать!»),18block27 («Без еды! Воду тоже перекроем!»), preserve nameplate;5shortGian voices and narrative transitions.

Reader source-call walker retained.16wrapperALL→16MemALL→17wrapperALL→17MemALL→18. Boundaries explicitly asserted plus prior06/07/14/15. Oldreader01–15 body equals008 exactly. Newreadable text has night train arrival/shooting/suppression and ends with Gian curled on bed guarding belongings, eyes closed unable to sleep.

NEXT: prologue19 and20 appear to finish numbered prologue;20_CTRL calls __prison01_01AM01_intro01_CTRL afterwards.19wrapper0blocks calls19_MemPart18blocks6voices.20wrapper14blocks0voices calls20_MemPart11blocks4voices AND20_movie_MemPart0blocks0voices. These were ONLY enumerated/counts/callIDs, not yet extracted/read/translated. Inspect exactcall positions and movie commands before next build; don't assume video's onscreen Japanese is covered by script translation. No prologue21 found in enumeration. Next batch19–20 has43textblocks10voices if scope unchanged.19wrapper/movie0text likely remain unmodified; readerwalk traverses them fromoriginals. Do not claim entire game complete when prologue ends.

---

# Current checkpoint — cumulative 008 completed

User requested continuation after007; not explicit runtime approval of007. Only004 wide-dialogue format explicitly user-approved. All standing name/Italian/Дайван/layout rules remain.

008 added13–15 with14_MemPart/15_MemPart:95 source blocks23 voices136 screens. Breakdown13=35blocks48screens13voices;14wrapper15/21/1+14Mem22/31/7;15wrapper4/6/1+15Mem19/30/1. Cumulative01–15:529blocks733screens191voices;0voice splits.19modifiedsections1848untouched;all1867offsets verified. All14 prior translated sections01–12 EXACTLY007, including04quarter-apple correction. Original source structure reversibly reconstructed per section, both bundle roundtrips and full ZIP checked.008 NOT run in game.

Deliverables LuckyDog_RU_patch_008.zip (3,001,296bytes; SHA256069fd8f51a31c611ea3f702d71c7960987d1f34198a5eb7a97676dd58339f427); reader LuckyDog_Prologue_01-15_RU_008.md. Package hashes datas f542b93bb1ca41d5b7238c6fa8a507e0b3003b344ac2bf15d117e0320026c47d; points83ad0c3555487dfe87328f87864e312b81b1e9cfa681945d4a25dd4e0728389a.

Source JSON prologue{13,14,14_MemPart,15,15_MemPart}_ru_008.json. Builder translation_work/build_patch_008.py; run from /home/user; dependencies UnityPy1.25.4+Pillow. UnityPy had disappeared with snapshot; reinstalled successfully via pip this turn. Unmodified inputs repo/scriptdatas and repo/scriptpoints. Build report translation_work/build_008_report.json.

Reader now generated recursively from real @@call positions in ORIGINAL script (walk_section), not hardcoded whole-wrapper ordering. 14:wrapperblock1→allMemPart→wrapper2–15;15:allMemPart→allwrapper. Previous06/07 boundaries explicitly asserted; oldreader01–12 body verified exactly007. This call walker is valid for inspected current sections; inspect future conditional narrative/calls before reusing blindly.

New nameplates Джошуа (approved N020 Джошуа Хэмилтон), Заключённый 2. Gian number02856 preserved twice in frisk. Джулио ди Бондоне, shortдон Бондоне, Бешеный пёс canonical. ナイフ使い translated descriptive «мастер ножа». Бернардо distinguishes役員 member of board vs幹部 capo; preserved, no invented father/fullname. Lloyd's オトモダチ in14 translated «дружба» hints, NOT literal penis/baton. Josh says collect goods, not throw away. Dream15 explicitly at age20; rescuer identity/fate remains uncompleted source phrases.

Width limits same570px41chars narration /900900700 voices /3lines. New max844.02px bernardo_0050 firstline; total844.19px (old simon_0008); narration567.55px. Check candidates bernardo_0050, bernardo_0048, josh_0001/0003/0004 and dream→wake transition. No font/UI/DLL/audio asset changes.

Plot endpoint: Gian wakes from frightening memory and sits up in dark cell, puzzling over noise. Next __prison00_prologue16:wrapper16blocks0voices+16_MemPart12blocks3voices.17:wrapper21/0+MemPart23/1.18:49blocks1voice, noMemPart. Counted and call IDs enumerated ONLY; not yet extracted/read/translated16 onward. Inspect source and call insertion positions before continuing. No later translations exist.

---

# Current checkpoint — cumulative 007 completed

User said continue after006; no explicit runtime approval of005/006/007. Only004 wide-dialogue format user-tested/approved. City Дайван; approved personal names unchanged; Luchino Italian retained.

007 added narrative10–12:116 source blocks,39voices,167screens. New10=20blocks31screens0voices;11=52/74/19;12=44/62/20. Cumulative01–12:434blocks597screens168voices,zero voiced splits.14modifiedsections,1853untouched,all1867offsets verified. All original source structures reconstructed exactly after reversing only text/page/nameplate edits; both bundles reloaded; ZIP full contents and hashes verified.

Deliverable LuckyDog_RU_patch_007.zip:2,943,888bytes; SHA256 f8f9ae449443ab5b4dd050ebfaf744dadd9bbe7ff968c671af627f1b36a140b1. Reader LuckyDog_Prologue_01-12_RU_007.md. Package hashes: datas aefe2c9e19bf1e22e7a395da7252ea4e1ed12a28c0c4d0fe27756ce308d6cc6c; points26ea012f919df7f8787e2c146f4618e7b6e99f50ccf94b6bcb4bcc980eb41f09.

Sources new: translation_work/prologue10_ru_007.json,prologue11_ru_007.json,prologue12_ru_007.json. ONE prior-text correction: prologue04_ru_007.json block4 firstpage now «На подносе валяется\nчетвертинка яблока.» (formerly whole apple cut into4). Context10/11 explicitly three leftover pieces from3capos supports quarter serving. Same2pages and all commands as006. All other01–09 text/commands remain exactly006; reader prior-body equality checked with that sole replacement. Do not reuse04_ru_005 over corrected04_ru_007 in future patches.

Builder translation_work/build_patch_007.py; run from /home/user with UnityPy+Pillow. It reuses all prior translation versions explicitly except04corrected. Original packages repo/scriptdatas and scriptpoints never modified. Report translation_work/build_007_report.json.

Width profiles unchanged: narration570px/41chars; voice900/900/700px surrogate DejaVuSerif24; all<=3lines. Actual maxvoice844.19px simon_0008 (secondline), narration567.55px. Other useful checks gian_0038 and bernardo_0035. No006/007 runtime claim.

Plot endpoint: evening meal with Bernardo; delayed lawyer meeting, expected orders, Gian keeps egg for later. Scene12 ends with Bernardo eating overboiled stale egg. New GD abbreviation kept Latin; no new speakers. Voice IDs gian_0030–0042, simon_0007–0020, bernardo_0032–0043 all unchanged links. Newcall ordering direct10→11→12, CTRL wrappers untouched; prior06/07 MemPart order preserved.

Next narrative scene __prison00_prologue13 (35blocks13voices). Originals and numbered block extracts for13–15 already saved in translation_work/prison00_prologue*_original.txt and *_blocks.txt but NOT yet translated or closely read.14 has15wrapperblocks1voice plus14_MemPart22blocks7voices;15 has4wrapperblocks1voice plus15_MemPart19blocks1voice. Inspect exact call insertion positions before translating/assembling reader. No translations13 onward yet.

---

# Current checkpoint — cumulative 006 completed

User requested continued translation after005; this is NOT explicit runtime approval of005. Only004 wide-dialogue format is explicitly user-tested and approved. City remains Дайван.

Completed006: narrative scenes07–09, including07_MemPart and07 wrapper. 126 new source blocks /71 new voices /151 new screens. Cumulative01–09:318 source blocks430screens129voices; no voiced splits.11 modified sections,1856 untouched;1867offsets verified. All7 previous translated sections01–06 byte-identical to005.

Deliverables: LuckyDog_RU_patch_006.zip (2,879,463bytes; SHA256 5e0e63c28c4f721877087fb6de0a70bf3a704619fe3ee3a656c014771cb8af4b); LuckyDog_Prologue_01-09_RU_006.md. README/validation/bilingual TSV/layout audit/Italian notes inside archive.006 runtime NOT tested here.

Sources: translation_work/prologue07_ru_006.json (1block), prologue07_MemPart_ru_006.json (45), prologue08_ru_006.json (50), prologue09_ru_006.json (30). Builder: translation_work/build_patch_006.py; requires UnityPy+Pillow; run from /home/user. It directly reuses005 JSON for01–06. Read-only originals remain repo/scriptdatas and repo/scriptpoints. Standalone originals/block extracts07–09 retained in translation_work.

Additional006 verification: restoring every source text block, removing ONLY inserted page commands, and restoring original nameplates yields each original section exactly. This verifies command PLACEMENT as well as lists/voices; both bundle roundtrips and complete archive contents verified. Patch hashes: datas d48cb9919aa4150c2310c9e869458f722aaa64582998760cf97df535c0563f8d; points87a7fa2e5dbe4c4a38bf311d1a96811cd157b15765907a38e0d2f830d3677e0b.

New nameplate Лукино. Approved full name Лукино Грегоретти; mentions Кавалли/Джулио checked against canonical glossary. Gian introduces himself with source's short form Джанкарло дель Монте, no invented Bourbon in that line. Luchino's Italian preserved: Maestro/Cazzo (luchino_0008), cavolo(luchino_0010), Fanculo(luchino_0014). Fanculo corresponds to clippedファンクーロ, not silently expanded. No in-game parenthetical glosses; separate materials/italian_notes.md.

Reader chronology06 remains block1 →MemPart→blocks2–4.07 is entireMemPart BEFORE sole wrapper line bernardo_0013, then08. Reader order explicitly checked. New widestvoice825.02px bernardo_0028; cumulative max827.20px simon_0001; narration567.55px. Same surrogate limits570/41narration,900/900/700voices,<=3lines.

Next narrative scene __prison00_prologue10:20unvoicedblocks; no10_MemPart key. Only counted, not yet extracted/read/translated. Scene09 ends with Gian leaving dining hall for exercise yard. Inspect nextscenes and call order before continuing.

---

# Status
Completed scene: __prison00_prologue01 (25 blocks).
Translations: prologue01_ru.json. Build: build_test_patch.py (run from /home/user).
Originals: /home/user/repo/scriptdatas and scriptpoints, never modify these for patch builds.
Patch: /home/user/LuckyDog_RU_test_001.zip. Reading version: /home/user/LuckyDog_Prologue_01_RU.md.
All 1867 offsets verified; other 1866 sections unchanged. Runtime test pending from user.
Next narrative scene: __prison00_prologue02. Do not assume physical order in scriptdatas is narrative order.
Scope of test: Cyrillic glyphs, line fit, next-scene loading, backlog. No DLL or font changes yet.
Glossary in patch materials. Russian text may need reflow after screenshots.

## Revision 002
User confirmed runtime for 001: Cyrillic works, but long text overflows right edge; no auto-wrap. Screenshot /home/user/uploads/image-1.png.
002 edits prologue01, 25 original blocks into 44 screens, max3lines; 19 narration commands added. Width audit DejaVuSerif24 surrogate max567.55px, limit600; NOT actual font verification.
Script build_test_patch_002.py; translations prologue01_ru_002.json. Deliverable LuckyDog_RU_test_002.zip. Runtime test pending. Must start new game, not in-scene save.
User prioritizes natural literary Russian and distinct character voices. See translation_style.md.
No subsequent scene translated yet. Next __prison00_prologue02. Do not automatically duplicate voiceFile for multi-page voiced dialogue.

## User confirmed 002
User verified new build: page splitting and layout now work as requested. Treat 002 layout as tested baseline at user's current settings.
User now requests approval of all names before proceeding.
Name review: LuckyDog_Names_Approval.xlsx + .md; source translation_work/names_proposals.tsv; 196 review entries (not unique persons), 568 nonempty source speaker labels.
NO names approved yet. All candidates tentative; don't apply alternatives globally. Approval fields blank/default. IDs N/M/V/C stable within this review. Name dictionary name_review/names_review.json.

## Names approved by user — supersedes previous unapproved status
All 196 proposed review entries approved, except 22 explicit changes applied. Canonical source: translation_work/names_approved.json and names_approved.tsv. Public deliverables LuckyDog_Names_Approved.xlsx and .md.
Review drafts in name_review/names_review.json and names_proposals.tsv are HISTORICAL, do not use them over approved dictionary.
Important: Walter Нойрат, Тешикага, Ландольфо Мейсфилд, Алессандро Дель Сальто, Козимо ди Бондоне, Джошуа Хэмилтон, Саймон, Штрайф, Хонас О’Салливан, Маргро, Хомер, Бонавита, Беретто, Насташа, Бенджамин, Нойрат, Элизе Штрайф, Николо, Госпожа Нойрат, Алиса Штрайф, О’Нигл, Мак-Кой.
Full name Алиса Штрайф replaced Элис Стрейф; separate Aliche/Аличе retained because user approved all other proposal forms. Explicitly disclosed in final reply.
Derived V002 aligned to Ландольф/Ландольфо; Рэнди unchanged as approved. No game package modified in this name-approval turn.

## Translation batch 003
User approved continuation and explicitly requested retaining Luchino's Italian words/phrases, optionally glossed in parentheses. Added to translation_style.md. Never replace Italian outright or invent it where absent.
Completed scenes __prison00_prologue02 (32 blocks /52 screens) and 03 (44 blocks /59 screens). Cumulative 003 includes unchanged approved 01 (25/44). Total101 source blocks155screens,76 newblocks.
Deliverable LuckyDog_RU_patch_003.zip. Reading LuckyDog_Prologue_01-03_RU.md. Build translation_work/build_patch_003.py. New translations prologue02_ru_003.json / prologue03_ru_003.json.
IMPORTANT finding: ScriptLauncherController.playNextInner stops active voiceSource before EVERY next script command. Cannot preserve voice across added @@message simply by omitting voiceFile! Evidence inspection/dialogue_paging_il.txt.
003 keeps all21 voiced messages on one screen; no voiced split, all original voice refs/portraits preserved. Only narration gains pages. Short labels Джан / Ллойд updated from approved glossary.
All1867offsets verified;1864othersections unchanged. 003 runtime test pending;002 tested by user. Width surrogate max570px DejaVuSerif24, max41chars3lines.
Next narrative scene __prison00_prologue04, original already extracted to translation_work/prison00_prologue04_original.txt (35blocks11voices). Subsequent scene05 etc. No Luchino dialogue in scenes02–03.
Place names Оссининг, Риверхилл, Мэдисон are working forms, not covered by user's personal-name approval.

## Revision 004: wider voiced lines
User explicitly: do NOT abbreviate voiced dialogue for central text area. Keep narration narrow as before; voiced dialogue can extend horizontally, max3lines. Re-edit existing dialogue now for testing.
004 cumulative same3scenes155screens. Reviewed all21voiced messages, changed19; all narration and all commands exactly match003. Restored fuller dialogue, manual wide line breaks. No added voiced pages; no DLL/font/position edits.
Limits surrogate: narration570px41chars; voice900/900/700px with no char cap. Actual max752.62px56chars. Runtime test pending.
Files: LuckyDog_RU_patch_004.zip, LuckyDog_Voiced_Dialogue_004.md. Source prologue03_ru_004.json, build_patch_004.py. Approved names and Luchino Italian-preservation rule unchanged.
Next narrative progress remains scene04 (not yet translated).

## User approved 004; completed cumulative 005
004 wide voice layout user-approved with screenshot of roid_0005. User corrected city to Дайван. Correction applies retroactively; old archives remain historical.
005: scenes 01–06, including 05_MemPart and 06_MemPart; 7 modified source sections. Scene05 wrapper unchanged (no text). 91 new blocks /37 new voiced blocks; cumulative192 blocks279 screens58 voices; zero voiced splits. Previous01–03 match004 except Дейбан→Дайван. All1867ranges verified;1860sections untouched. Bundles reloaded and ZIP integrity/hash checked. 005 runtime NOT tested here; only004 user-approved.
Sources: translation_work/prologue{01,02,03,04,05_MemPart,06,06_MemPart}_ru_005.json. Builder translation_work/build_patch_005.py (run from /home/user; UnityPy + Pillow).
Deliverable LuckyDog_RU_patch_005.zip; reader LuckyDog_Prologue_01-06_RU_005.md. README and full bilingual/layout audits inside. Reading order06: wrapper block1 → whole06_MemPart → wrapper blocks2–4.
Width actual max voice827.20px61chars; narration567.55px. Same limits570 narration41chars, voice900/900/700, all<=3lines. New longest line simon_0001; useful other check targets ivan_0004/gian_0020.
Names added to translated nameplates: Саймон, Иван, Бернардо, Заключённый 1. Italian Gian Ottimo/Viva retained; no Luchino dialogue yet.
Next narrative scene: __prison00_prologue07 and __prison00_prologue07_MemPart (1+45 original blocks, 1+25 voices according to prior enumeration; not yet translated). Inspect both before translating; preserve wrapper/call order.
