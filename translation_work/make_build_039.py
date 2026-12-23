import pathlib, re
src = pathlib.Path('translation_work/build_patch_038.py').read_text(encoding='utf-8')
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)
stems = [l.strip() for l in pathlib.Path('translation_work/rev039_manifest.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
assert stems, 'manifest empty'
REV039 = "REV039={" + ",".join("'__%s'" % s for s in stems) + "}"
rep("OUT=Path('LuckyDog_RU_patch_038')", "OUT=Path('LuckyDog_RU_patch_039')")
rep("'patch':'038'", "'patch':'039'")
rep("'revision_of':'037'", "'revision_of':'038'")
rep("'all_previous_sections_match_037_except_localized_memo_display_and_revision038_sections'",
    "'all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections'")
rep("'runtime_tested_038':False", "'runtime_tested_039':False")
rep("'patch038':hashlib", "'patch039':hashlib")
rep("LuckyDog_RU_038_reading.md", "LuckyDog_RU_039_reading.md")
rep("previous_files=list(Path('LuckyDog_RU_patch_037/materials').glob('*_ru_script.txt'))",
    "previous_files=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))")
src2, n = re.subn(r"^REV038=\{.*\}\n", REV039 + "\n", src, count=1, flags=re.M); assert n == 1; src = src2
rep("_skipped038=0", "_skipped039=0")
rep("if key in REV038:\n  _skipped038+=1;continue", "if key in REV039:\n  _skipped039+=1;continue")
rep("assert _skipped038==17,_skipped038", "assert _skipped039==%d,_skipped039" % len(stems))
giulio = sum(1 for s in stems if s.startswith('as03_giulio'))
luchino = sum(1 for s in stems if s.startswith('as02_luchino'))
ivan = sum(1 for s in stems if s.startswith('as04_ivan'))
bernardo = sum(1 for s in stems if s.startswith('as01_bernardo'))
old_block = ("report.update({'revision_038':True,'revised_sections':17,'bernardo_rewritten_sections':11,'baksy_name_fix_sections':6,\n"
             " 'revision_note':'Quality rewrite of Bernardo epilogue scenes 001-011 from JP blocks and Baksi->Bakshi name fix in 024/025 sections; all other sections byte-identical to 037. Page counts per block preserved, totals unchanged.'})")
new_block = ("report.update({'revision_039':True,'revised_sections':%d,'giulio_rewritten_sections':%d,'luchino_rewritten_sections':%d,'ivan_rewritten_sections':%d,'bernardo_rewritten_sections':%d,'baksi_name_fix_sections':0,\n"
             " 'revision_note':'Quality rewrite from JP blocks of Giulio, Luchino, Ivan and Bernardo epilogue scenes in rev039_manifest.txt (rewrap_rev039: natural pagination, voiced 1 page <=3 lines, unvoiced <=41 chars/570px). Bakshi form confirmed in source JSONs (fixed in 038); no Baksi remains. Page counts are NOT preserved - screens are re-laid out naturally, so total_screens differs from 038. Remaining epilogue scenes keep their 038 texts.'})" % (len(stems), giulio, luchino, ivan, bernardo))
rep(old_block, new_block)
rep("Русский перевод, сборка 038.", "Русский перевод, сборка 039.")
rep("(остальные эпилоги — следующими сборками). Фамилия",
    "(остальные эпилоги — следующими сборками). Сборка 039 — ревизия качества: переписаны с японского сцены эпилога Джулио, Лукино, Ивана и Бернардо из манифеста rev039_manifest.txt (естественная вёрстка, без сохранения старых чисел страниц). Имя «Бакши» проверено по исходным JSON (исправлено в 038), «Бакси» в переводе не осталось. Фамилия")
rep("во всех сборках 024–038 по утверждённому глоссарию", "во всех сборках 024–039 по утверждённому глоссарию")
# Natural re-pagination changes page counts: recompute the Giulio (NEW030) total
# from the current JSONs instead of preserving the old 4001.
import glob as _glob, json as _json
_m = re.search(r"NEW030=\[(.*?)\]", src, re.S)
tot30 = 0
for _stem in eval('[' + _m.group(1) + ']'):
    _files = _glob.glob('translation_work/%s_ru_*.json' % _stem)
    assert len(_files) == 1, (_stem, _files)
    tot30 += sum(len(_p) for _p in _json.loads(pathlib.Path(_files[0]).read_text(encoding='utf-8')))
rep("assert sum(sum(map(len,translations[k])) for k in keys30)==4001",
    "assert sum(sum(map(len,translations[k])) for k in keys30)==%d" % tot30)
tot28 = 0
_m28 = re.search(r"NEW028=\[(.*?)\]", src, re.S)
for _stem in eval('[' + _m28.group(1) + ']'):
    _d = _json.load(open('translation_work/%s_ru_028.json' % _stem))
    tot28 += sum(len(e) for e in _d)
rep("assert sum(sum(map(len,translations[k])) for k in keys28)==1237",
    "assert sum(sum(map(len,translations[k])) for k in keys28)==%d" % tot28)
rep("'voiced_blocks':456,'screens':1237,", "'voiced_blocks':456,'screens':%d," % tot28)
rep("'as02_028_screens':1237,", "'as02_028_screens':%d," % tot28)
print('keys28 recomputed pages:', tot28)
# Same dynamic recompute for the Luchino 019+ group (NEW029) and coverage
# screen totals that were hard-coded from the old gloss pagination.
tot29 = 0
_m29 = re.search(r"NEW029=\[(.*?)\]\n", src, re.S)
for _stem in eval('[' + _m29.group(1) + ']'):
    _d = _json.load(open('translation_work/%s_ru_029.json' % _stem))
    tot29 += sum(len(e) for e in _d)
rep("assert sum(sum(map(len,translations[k])) for k in keys29)==2156",
    "assert sum(sum(map(len,translations[k])) for k in keys29)==%d" % tot29)
rep("'voiced_blocks':1135,'screens':3393,", "'voiced_blocks':1135,'screens':%d," % (tot28 + tot29))
rep("'as02_029_screens':2156,", "'as02_029_screens':%d," % tot29)
rep("'voiced_blocks':958,'screens':4001,", "'voiced_blocks':958,'screens':%d," % tot30)
rep("'as03_030_screens':4001,", "'as03_030_screens':%d," % tot30)
print('keys29 recomputed pages:', tot29)
# Same dynamic recompute for the Ivan (NEW031) group.
tot31 = 0
_m31 = re.search(r"NEW031=\[(.*?)\]\n", src, re.S)
for _stem in eval('[' + _m31.group(1) + ']'):
    _d = _json.load(open('translation_work/%s_ru_031.json' % _stem))
    tot31 += sum(len(e) for e in _d)
rep("assert sum(sum(map(len,translations[k])) for k in keys31)==2448",
    "assert sum(sum(map(len,translations[k])) for k in keys31)==%d" % tot31)
rep("'voiced_blocks':966,'screens':2448,'complete':True,", "'voiced_blocks':966,'screens':%d,'complete':True," % tot31)
rep("'as04_031_screens':2448,", "'as04_031_screens':%d," % tot31)
print('keys31 recomputed pages:', tot31)
# Same dynamic recompute for the Bernardo (NEW026/NEW027) groups:
# their screens were hard-coded from the 038 gloss pagination.
tot26 = 0
_m26 = re.search(r"NEW026=\[(.*?)\]", src, re.S)
for _stem in eval('[' + _m26.group(1) + ']'):
    _d = _json.load(open('translation_work/%s_ru_026.json' % _stem))
    tot26 += sum(len(e) for e in _d)
rep("assert sum(sum(map(len,translations[k])) for k in keys26)==1292",
    "assert sum(sum(map(len,translations[k])) for k in keys26)==%d" % tot26)
rep("'voiced_blocks':497,'screens':1292,",
    "'voiced_blocks':497,'screens':%d," % tot26)
rep("'as01_026_screens':1292})",
    "'as01_026_screens':%d})" % tot26)
print('keys26 recomputed pages:', tot26)
tot27 = 0
_m27 = re.search(r"NEW027=\[(.*?)\]", src, re.S)
for _stem in eval('[' + _m27.group(1) + ']'):
    _d = _json.load(open('translation_work/%s_ru_027.json' % _stem))
    tot27 += sum(len(e) for e in _d)
rep("assert sum(sum(map(len,translations[k])) for k in keys27)==974",
    "assert sum(sum(map(len,translations[k])) for k in keys27)==%d" % tot27)
rep("'voiced_blocks':459,'screens':974,",
    "'voiced_blocks':459,'screens':%d," % tot27)
rep("'as01_027_screens':974})",
    "'as01_027_screens':%d})" % tot27)
print('keys27 recomputed pages:', tot27)
pathlib.Path('translation_work/build_patch_039.py').write_text(src, encoding='utf-8')
print('written build_patch_039.py', len(src.splitlines()), 'REV039 scenes:', len(stems), 'keys30 pages:', tot30)
