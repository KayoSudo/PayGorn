import pathlib
src = pathlib.Path('translation_work/build_patch_037.py').read_text(encoding='utf-8')
s = src

def rep(old, new, cnt=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, cnt)

REV = "REV038={'__as01_bernardo_001','__as01_bernardo_002','__as01_bernardo_003','__as01_bernardo_004','__as01_bernardo_005','__as01_bernardo_006','__as01_bernardo_007','__as01_bernardo_008','__as01_bernardo_009','__as01_bernardo_010','__as01_bernardo_011','__prison06_01AM05_scrapyard_ep04','__prison06_01AM05_scrapyard_ep04_MemPart','__prison06_03Night02_morgue04','__prison07_01escape19','__prison07_01escape23','__prison07_01escape30'}\n"

# 1 OUT dir
rep("OUT=Path('LuckyDog_RU_patch_037')", "OUT=Path('LuckyDog_RU_patch_038')")
# 2 report header fields (revision build: no new blocks)
rep("'patch':'037'", "'patch':'038'")
rep("'new_source_blocks':838", "'new_source_blocks':0")
rep("'new_voiced_blocks':463", "'new_voiced_blocks':0")
rep("'revision_of':'036'", "'revision_of':'037'")
rep("'all_previous_sections_match_036_except_localized_memo_display'", "'all_previous_sections_match_037_except_localized_memo_display_and_revision038_sections'")
rep("'runtime_tested_037':False", "'runtime_tested_038':False")
rep("'patch037':hashlib", "'patch038':hashlib")
rep("LuckyDog_RU_037_reading.md", "LuckyDog_RU_038_reading.md")
# totals unchanged: flat==21721, voiced sum==8998 already asserted in 037 builder
# 3 preservation check: compare against patch_037 materials, skipping REV038
rep("previous_files=list(Path('LuckyDog_RU_patch_034/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==514",
    "previous_files=list(Path('LuckyDog_RU_patch_037/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==581\n" + REV +
    "_skipped038=0")
rep("for p in previous_files:\n key='__'+p.name.removesuffix('_ru_script.txt')\n assert _prior_text(key).encode('utf8')==p.read_bytes(),('Changed previous section',key)",
    "for p in previous_files:\n key='__'+p.name.removesuffix('_ru_script.txt')\n if key in REV038:\n  _skipped038+=1;continue\n assert _prior_text(key).encode('utf8')==p.read_bytes(),('Changed previous section',key)\nassert _skipped038==17,_skipped038")
# 4 report fields for revision (after rockwell_037 update anchor)
anchor8 = " 'rockwell_afterstory_sections':170})\n"
block8 = (
"report.update({'revision_038':True,'revised_sections':17,'bernardo_rewritten_sections':11,'baksy_name_fix_sections':6,\n"
" 'revision_note':'Quality rewrite of Bernardo epilogue scenes 001-011 from JP blocks and Baksi->Bakshi name fix in 024/025 sections; all other sections byte-identical to 037. Page counts per block preserved, totals unchanged.'})\n"
)
rep(anchor8, anchor8 + block8)
# 5 header updates
rep("Русский перевод, сборка 037.", "Русский перевод, сборка 038.")
rep("и rockwell08 (Боуик, ловушка Нормана). Фамилия", "и rockwell08 (Боуик, ловушка Нормана). Сборка 038 — ревизия качества: имя «Бакши» вместо ошибочного «Бакси» в секциях 024–025 и начисто переписаны секции 001–011 эпилога Бернардо (остальные эпилоги — следующими сборками). Фамилия")
rep("во всех сборках 024–037 по утверждённому глоссарию", "во всех сборках 024–038 по утверждённому глоссарию")
# 6 italian notes 038 after 037 supplement line
lines = s.split('\n')
out = []
done = False
for ln in lines:
    out.append(ln)
    if (not done) and ('## Дополнение 037' in ln):
        out.append("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n f.write('\\\\n\\\\n## Дополнение 038\\\\n\\\\nСборка 038 — ревизия качества без новых секций. В переписанных секциях эпилога Бернардо (001–011) латинские вставки оригинала сохранены латиницей: «Cavolo» (02), «Cosa Nostra» (05). Новых итальянских слов переводчик не добавлял; прочие вставки без изменений относительно 037.\\\\n')")
        done = True
assert done
s = '\n'.join(out)

pathlib.Path('translation_work/build_patch_038.py').write_text(s, encoding='utf-8')
print('written build_patch_038.py', len(s.splitlines()))
