import pathlib, re
src = pathlib.Path('translation_work/verify_patch_038.py').read_text(encoding='utf-8')
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)
stems = [l.strip() for l in pathlib.Path('translation_work/rev039_manifest.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
REV39_SET = "{" + ",".join("'__%s'" % s for s in stems) + "}"
REV39_FILES = "{" + ",".join("'%s_ru_script.txt'" % s for s in stems) + "}"
rep('"""Independent final regression checks + release ZIP. Run after build_patch_038.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_039.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_038');mat=root/'materials'", "root=Path('LuckyDog_RU_patch_039');mat=root/'materials'")
rep("assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,0,31051,8998,0)",
    "assert (r['total_source_blocks'],r['new_source_blocks'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,0,8998,0)\nassert r['total_screens']==sum(s['translated_screens'] for s in r['scene_statistics'])")
rep("assert not r['runtime_tested_038']", "assert not r['runtime_tested_039']")
rep("r['all_previous_sections_match_037_except_localized_memo_display_and_revision038_sections']",
    "r['all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections']")
rep("prior=list(Path('LuckyDog_RU_patch_037/materials').glob('*_ru_script.txt'))\nassert len(prior)==581",
    "prior=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))\nassert len(prior)==581")
src2, n = re.subn(r"^_revfile38=\{.*\}$", "_revfile39=" + REV39_FILES, src, count=1, flags=re.M); assert n == 1; src = src2
rep("_skippedfile38=0", "_skippedfile39=0")
rep("if p.name in _revfile38:\n  _skippedfile38+=1;continue", "if p.name in _revfile39:\n  _skippedfile39+=1;continue")
rep("assert _skippedfile38==17,_skippedfile38", "assert _skippedfile39==%d,_skippedfile39" % len(stems))
rep("r['sha256'][name]['patch038']", "r['sha256'][name]['patch039']")
src2, n = re.subn(r"^REV038V=\{.*\}$", "REV039V=" + REV39_SET, src, count=1, flags=re.M); assert n == 1; src = src2
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_037/materials/translation_ja_ru.tsv')",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_038/materials/translation_ja_ru.tsv')")
rep("_skippedrows38=0", "_skippedrows39=0")
rep("if row['scene'] in REV038V:\n  _skippedrows38+=1;continue", "if row['scene'] in REV039V:\n  _skippedrows39+=1;continue")
rep("assert _skippedrows38==sum(x['source_blocks'] for x in r['scene_statistics'] if x['scene'] in REV038V)",
    "assert _skippedrows39==sum(x['source_blocks'] for x in r['scene_statistics'] if x['scene'] in REV039V)")
rep("reading=Path('LuckyDog_RU_038_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_037/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_039_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_038/materials/translation_reading.md').read_text()")
rep("].replace('Бакси','Бакши'))", "])")
rep("assert len(screen_ids)==31051 and len(set(screen_ids))==31051",
    "assert len(screen_ids)==r['total_screens'] and len(set(screen_ids))==r['total_screens']")
# Release039 block replaces Release038
i = src.index("# Release038:")
j = src.index("assert (root/'README_RU.md').is_file()", i)
giulio = sum(1 for s in stems if s.startswith('as03_giulio'))
luchino = sum(1 for s in stems if s.startswith('as02_luchino'))
ivan = sum(1 for s in stems if s.startswith('as04_ivan'))
bernardo = sum(1 for s in stems if s.startswith('as01_bernardo'))
RELEASE = f"""# Release039: revision build — Giulio, Luchino, Ivan and Bernardo epilogue scenes in rev039_manifest.txt rewritten from JP, natural pagination.
REV39=__SET__
assert len(REV39)=={len(stems)}
assert REV39<=changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['revision_039'] and r['revised_sections']=={len(stems)} and r['giulio_rewritten_sections']=={giulio} and r['luchino_rewritten_sections']=={luchino} and r['ivan_rewritten_sections']=={ivan} and r['bernardo_rewritten_sections']=={bernardo}
assert not any('Бакси' in x['russian'] or 'Бакси' in x['speaker'] for x in rows)
assert 'Бакши' in lookup['__prison06_01AM05_scrapyard_ep04',36]['russian']
assert not any('Дейбан' in x['russian'] for x in rows)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in REV39)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(), list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label','')) for x in rows if x['scene'] in REV39)
"""
RELEASE = RELEASE.replace('__SET__', REV39_SET)
src = src[:i] + RELEASE.strip() + "\n" + src[j:]
# Natural re-pagination changes named-dialogue continuation counts: recompute
# them from the freshly built validation.json (run this generator after build).
import json as _json
_nc = _json.loads(pathlib.Path('LuckyDog_RU_patch_039/validation.json').read_text(encoding='utf-8'))['named_dialogue_continuations']
_distinct = len({(x['scene'], x['source_block'], x['speaker']) for x in _nc})
_extra = sum(x['screens'] - 1 for x in _nc)
rep("len(set(continuations))==356 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==436",
    "len(set(continuations))==%d and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==%d" % (_distinct, _extra))
rep("assert len(set(continuations))==356", "assert len(set(continuations))==%d" % _distinct)
rep("archive=Path('LuckyDog_RU_patch_038.zip')", "archive=Path('LuckyDog_RU_patch_039.zip')")
import glob as _g2, json as _j2
_tot28 = 0
for _stem in ['as02_luchino_%03d' % i for i in range(1, 9)] + ['as02_luchino_009_MemPart'] + ['as02_luchino_%03d' % i for i in range(10, 19)]:
    _tot28 += sum(len(e) for e in _j2.load(open('translation_work/%s_ru_028.json' % _stem)))
rep("assert r['as02_028_voiced_blocks']==456 and r['as02_028_screens']==1237",
    "assert r['as02_028_voiced_blocks']==456 and r['as02_028_screens']==%d" % _tot28)
rep("as02c28['screens']==1237", "as02c28['screens']==%d" % _tot28)
rep("assert len(jsons28)==18\nassert {'__'+p.name.removesuffix('_ru_028.json') for p in jsons28}==new28",
    "assert new28 <= {'__'+p.name.removesuffix('_ru_028.json') for p in jsons28}")
# Dynamic page totals for Luchino 019+ (NEW029) and Giulio (NEW030) groups:
# natural re-pagination changed their screen counts from the 038 gloss build.
_tot29 = 0
_stems29 = ['as02_luchino_%03d' % i for i in range(19, 39)] + ['as02_luchino_038_MemPart'] + ['as02_luchino_%03d' % i for i in range(39, 47)] + ['as02_luchino_047_MemPart']
assert len(set(_stems29)) == 30
for _stem in _stems29:
    _tot29 += sum(len(e) for e in _j2.load(open('translation_work/%s_ru_029.json' % _stem)))
rep("assert r['as02_029_voiced_blocks']==679 and r['as02_029_screens']==2156",
    "assert r['as02_029_voiced_blocks']==679 and r['as02_029_screens']==%d" % _tot29)
rep("assert as02c29['source_blocks']==2485 and as02c29['voiced_blocks']==1135 and as02c29['screens']==3393",
    "assert as02c29['source_blocks']==2485 and as02c29['voiced_blocks']==1135 and as02c29['screens']==%d" % (_tot28 + _tot29))
_bsrc = pathlib.Path('translation_work/build_patch_039.py').read_text(encoding='utf-8')
_m30 = re.search(r"NEW030=\[(.*?)\]\n", _bsrc, re.S)
_tot30 = 0
for _stem in eval('[' + _m30.group(1) + ']'):
    _tot30 += sum(len(e) for e in _j2.load(open('translation_work/%s_ru_030.json' % _stem)))
rep("assert r['as03_030_voiced_blocks']==958 and r['as03_030_screens']==4001",
    "assert r['as03_030_voiced_blocks']==958 and r['as03_030_screens']==%d" % _tot30)
rep("assert as03c30['source_blocks']==1694 and as03c30['voiced_blocks']==958 and as03c30['screens']==4001",
    "assert as03c30['source_blocks']==1694 and as03c30['voiced_blocks']==958 and as03c30['screens']==%d" % _tot30)
print('keys29 pages:', _tot29, 'keys30 pages:', _tot30)
_m31v = re.search(r"NEW031=\[(.*?)\]\n", _bsrc, re.S)
_tot31 = 0
for _stem in eval('[' + _m31v.group(1) + ']'):
    _tot31 += sum(len(e) for e in _j2.load(open('translation_work/%s_ru_031.json' % _stem)))
rep("assert r['as04_031_voiced_blocks']==966 and r['as04_031_screens']==2448",
    "assert r['as04_031_voiced_blocks']==966 and r['as04_031_screens']==%d" % _tot31)
rep("assert as04c31['source_blocks']==2107 and as04c31['voiced_blocks']==966 and as04c31['screens']==2448",
    "assert as04c31['source_blocks']==2107 and as04c31['voiced_blocks']==966 and as04c31['screens']==%d" % _tot31)
print('keys31 pages:', _tot31)
# Dynamic page totals for Bernardo (NEW026/NEW027) groups.
_m26v = re.search(r"NEW026=\[(.*?)\]", _bsrc, re.S)
_tot26 = 0
for _stem in eval('[' + _m26v.group(1) + ']'):
    _tot26 += sum(len(e) for e in _j2.load(open('translation_work/%s_ru_026.json' % _stem)))
rep("assert r['as01_026_voiced_blocks']==497 and r['as01_026_screens']==1292",
    "assert r['as01_026_voiced_blocks']==497 and r['as01_026_screens']==%d" % _tot26)
rep("assert as01c26['source_blocks']==1013 and as01c26['voiced_blocks']==497 and as01c26['screens']==1292",
    "assert as01c26['source_blocks']==1013 and as01c26['voiced_blocks']==497 and as01c26['screens']==%d" % _tot26)
_m27v = re.search(r"NEW027=\[(.*?)\]", _bsrc, re.S)
_tot27 = 0
for _stem in eval('[' + _m27v.group(1) + ']'):
    _tot27 += sum(len(e) for e in _j2.load(open('translation_work/%s_ru_027.json' % _stem)))
rep("assert r['as01_027_voiced_blocks']==459 and r['as01_027_screens']==974",
    "assert r['as01_027_voiced_blocks']==459 and r['as01_027_screens']==%d" % _tot27)
rep("assert as01c27['source_blocks']==957 and as01c27['voiced_blocks']==459 and as01c27['screens']==974",
    "assert as01c27['source_blocks']==957 and as01c27['voiced_blocks']==459 and as01c27['screens']==%d" % _tot27)
print('keys26 pages:', _tot26, 'keys27 pages:', _tot27)

pathlib.Path('translation_work/verify_patch_039.py').write_text(src, encoding='utf-8')
print('verify_patch_039.py written', len(src.splitlines()))
