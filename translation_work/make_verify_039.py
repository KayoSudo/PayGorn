import pathlib, re, json
src = pathlib.Path('translation_work/verify_patch_038.py').read_text(encoding='utf-8')

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)

# REV039 stems (163 epilogue sections rewritten vs 038)
_mats = sorted(p.name.removesuffix('_ru_script.txt') for p in pathlib.Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))
_rev = [m for m in _mats if m.startswith(('as01_bernardo', 'as02_luchino', 'as03_giulio', 'as04_ivan'))
        and not (m.startswith('as01_bernardo_') and m.split('_')[-1].isdigit() and int(m.split('_')[-1]) <= 11)]
assert len(_rev) == 163, len(_rev)
REV39_SET = "{" + ",".join("'__%s'" % x for x in _rev) + "}"
REV39_FILES = "{" + ",".join("'%s_ru_script.txt'" % x for x in _rev) + "}"

rep('"""Independent final regression checks + release ZIP. Run after build_patch_038.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_039.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_038');mat=root/'materials'", "root=Path('LuckyDog_RU_patch_039');mat=root/'materials'")
rep("assert not r['runtime_tested_038']", "assert not r['runtime_tested_039']")
rep("assert r['all_previous_sections_match_037_except_localized_memo_display_and_revision038_sections']",
    "assert r['all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections']")
rep("prior=list(Path('LuckyDog_RU_patch_037/materials').glob('*_ru_script.txt'))\nassert len(prior)==581",
    "prior=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))\nassert len(prior)==581")
rep("'patch038'", "'patch039'")
# prior files skip set -> _revfile39
src2, n = re.subn(r"^_revfile38=\{.*\}$", "_revfile39=" + REV39_FILES, src, count=1, flags=re.M)
assert n == 1; src = src2
rep("_skippedfile38=0", "_skippedfile39=0")
rep("if p.name in _revfile38:\n  _skippedfile38+=1;continue", "if p.name in _revfile39:\n  _skippedfile39+=1;continue")
rep("assert _skippedfile38==17,_skippedfile38", "assert _skippedfile39==163,_skippedfile39")
# oldrows TSV skip set REV038V -> REV039V, prior patch_037 -> patch_038 (len stays 21721)
src2, n = re.subn(r"^REV038V=\{.*\}$", "REV039V=" + REV39_SET, src, count=1, flags=re.M)
assert n == 1; src = src2
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_037/materials/translation_ja_ru.tsv')",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_038/materials/translation_ja_ru.tsv')")
rep("_skippedrows38=0", "_skippedrows39=0")
rep("if row['scene'] in REV038V:\n  _skippedrows38+=1;continue", "if row['scene'] in REV039V:\n  _skippedrows39+=1;continue")
rep("assert _skippedrows38==sum(x['source_blocks'] for x in r['scene_statistics'] if x['scene'] in REV038V)",
    "assert _skippedrows39==sum(x['source_blocks'] for x in r['scene_statistics'] if x['scene'] in REV039V)")
# reading compare: 038 already has Bakshi, no replace needed
rep("reading=Path('LuckyDog_RU_038_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_037/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_039_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_038/materials/translation_reading.md').read_text()")
rep("].replace('Бакси','Бакши'))", "])")

RELEASE = '''
# Release039: revision build — all remaining epilogue sections (163) rewritten from JP.
REV39=__REV39_SET__
assert len(REV39)==163
assert REV39<=changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['revision_039'] and r['revised_sections']==163 and r['bernardo_rewritten_sections']==40 and r['luchino_rewritten_sections']==48 and r['giulio_rewritten_sections']==33 and r['ivan_rewritten_sections']==42
assert r['rockwell_037_sections']==16 and r['rockwell_037_source_blocks']==838
assert r['rockwell_037_voiced_blocks']==463 and r['rockwell_037_screens']==1044 and r['rockwell_037_complete']
assert r['rockwell_next_untranslated']=='__divan00_start'
assert not any('Бакси' in x['russian'] or 'Бакси' in x['speaker'] for x in rows)
assert 'Бакши' in lookup['__prison06_01AM05_scrapyard_ep04',36]['russian']
assert not any('Дейбан' in x['russian'] for x in rows)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in REV39)
def _old_pages39_from_prior():
 _pr=json.loads(Path('LuckyDog_RU_patch_038/validation.json').read_text(encoding='utf-8'))
 _pm={x['scene']:x['translated_screens'] for x in _pr['scene_statistics']}
 return {k:_pm[k] for k in REV39}
_old_pages39=_old_pages39_from_prior()
for _sc in sorted(REV39):
 _st=[x for x in r['scene_statistics'] if x['scene']==_sc][0]
 assert _st['translated_screens']==_old_pages39[_sc],_sc
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in REV39)
'''
RELEASE = RELEASE.replace('__REV39_SET__', REV39_SET)
i = src.index("# Release038:")
j = src.index("assert (root/'README_RU.md').is_file()", i)
src = src[:i] + RELEASE.strip() + "\n" + src[j:]
rep("archive=Path('LuckyDog_RU_patch_038.zip')", "archive=Path('LuckyDog_RU_patch_039.zip')")
pathlib.Path('translation_work/verify_patch_039.py').write_text(src, encoding='utf-8')
print('verify_patch_039.py written', len(src.splitlines()))
