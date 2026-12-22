from pathlib import Path
src=Path('translation_work/verify_patch_037.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)
def repall(old,new):
    global src
    c=src.count(old)
    assert c>=1,old[:90]
    src=src.replace(old,new)
    return c

rep('"""Independent final regression checks + release ZIP. Run after build_patch_037.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_038.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_037');mat=root/'materials'","root=Path('LuckyDog_RU_patch_038');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,838,31051,8998,463)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,0,31051,8998,0)")
rep("assert not r['runtime_tested_037']","assert not r['runtime_tested_038']")
rep("assert r['all_previous_sections_match_036_except_localized_memo_display']",
    "assert r['all_previous_sections_match_037_except_localized_memo_display_and_revision038_sections']")
rep("assert len(expectedvoices)==463 and len(set(expectedvoices.values()))==453",
    "assert len(expectedvoices)==0 and len(set(expectedvoices.values()))==0")
rep("assert sum(vc.values())==463 and len(vc)==453","assert sum(vc.values())==0 and len(vc)==0")
rep("prior=list(Path('LuckyDog_RU_patch_036/materials').glob('*_ru_script.txt'))\nassert len(prior)==565",
    "prior=list(Path('LuckyDog_RU_patch_037/materials').glob('*_ru_script.txt'))\nassert len(prior)==581")
rep("'patch037'","'patch038'")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_036/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==20883\nfor row in oldrows:assert lookup[row['scene'],int(row['source_block'])]==row",
    "REV038V={'__as01_bernardo_001','__as01_bernardo_002','__as01_bernardo_003','__as01_bernardo_004','__as01_bernardo_005','__as01_bernardo_006','__as01_bernardo_007','__as01_bernardo_008','__as01_bernardo_009','__as01_bernardo_010','__as01_bernardo_011','__prison06_01AM05_scrapyard_ep04','__prison06_01AM05_scrapyard_ep04_MemPart','__prison06_03Night02_morgue04','__prison07_01escape19','__prison07_01escape23','__prison07_01escape30'}\n"
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_037/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==21721\n_skippedrows38=0\nfor row in oldrows:\n if row['scene'] in REV038V:\n  _skippedrows38+=1;continue\n assert lookup[row['scene'],int(row['source_block'])]==row\nassert _skippedrows38==sum(x['source_blocks'] for x in r['scene_statistics'] if x['scene'] in REV038V)")
rep("reading=Path('LuckyDog_RU_037_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_036/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_038_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_037/materials/translation_reading.md').read_text()")
n1=repall("(838,463)","(0,0)"); print('(838,463) replaced',n1)

rep("for p in prior:assert memo_localize(p.read_text())==(mat/p.name).read_text(),('prior script changed',p.name)",
    "_revfile38={'as01_bernardo_001_ru_script.txt','as01_bernardo_002_ru_script.txt','as01_bernardo_003_ru_script.txt','as01_bernardo_004_ru_script.txt','as01_bernardo_005_ru_script.txt','as01_bernardo_006_ru_script.txt','as01_bernardo_007_ru_script.txt','as01_bernardo_008_ru_script.txt','as01_bernardo_009_ru_script.txt','as01_bernardo_010_ru_script.txt','as01_bernardo_011_ru_script.txt','prison06_01AM05_scrapyard_ep04_ru_script.txt','prison06_01AM05_scrapyard_ep04_MemPart_ru_script.txt','prison06_03Night02_morgue04_ru_script.txt','prison07_01escape19_ru_script.txt','prison07_01escape23_ru_script.txt','prison07_01escape30_ru_script.txt'}\n"
    "_skippedfile38=0\n"
    "for p in prior:\n"
    " if p.name in _revfile38:\n"
    "  _skippedfile38+=1;continue\n"
    " assert memo_localize(p.read_text())==(mat/p.name).read_text(),('prior script changed',p.name)\n"
    "assert _skippedfile38==17,_skippedfile38")

rep("assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 7 — побег: вступление')])==without_notes(reader022[reader022.index('## Сцена 01'):reader022.index('## День 7 — побег: вступление')])",
    "assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 7 — побег: вступление')])==without_notes(reader022[reader022.index('## Сцена 01'):reader022.index('## День 7 — побег: вступление')].replace('Бакси','Бакши'))")

RELEASE = r'''
# Release038: revision build — Baksi->Bakshi name fix (6 sections) + Bernardo epilogue 001-011 rewritten.
REV38={'__as01_bernardo_001','__as01_bernardo_002','__as01_bernardo_003','__as01_bernardo_004','__as01_bernardo_005','__as01_bernardo_006','__as01_bernardo_007','__as01_bernardo_008','__as01_bernardo_009','__as01_bernardo_010','__as01_bernardo_011','__prison06_01AM05_scrapyard_ep04','__prison06_01AM05_scrapyard_ep04_MemPart','__prison06_03Night02_morgue04','__prison07_01escape19','__prison07_01escape23','__prison07_01escape30'}
assert len(REV38)==17
assert REV38<=changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['revision_038'] and r['revised_sections']==17 and r['bernardo_rewritten_sections']==11 and r['baksy_name_fix_sections']==6
assert r['rockwell_037_sections']==16 and r['rockwell_037_source_blocks']==838
assert r['rockwell_037_voiced_blocks']==463 and r['rockwell_037_screens']==1044 and r['rockwell_037_complete']
assert r['rockwell_next_untranslated']=='__divan00_start'
assert not any('Бакси' in x['russian'] or 'Бакси' in x['speaker'] for x in rows)
assert 'Бакши' in lookup['__prison06_01AM05_scrapyard_ep04',36]['russian']
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in REV38)
for _sc in sorted(REV38):
 _st=[x for x in r['scene_statistics'] if x['scene']==_sc][0]
 assert _st['translated_screens']==_old_pages38[_sc],_sc
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in REV38)
def _old_pages38_from_prior():
 _pr=json.loads(Path('LuckyDog_RU_patch_037/validation.json').read_text(encoding='utf-8'))
 _pm={x['scene']:x['translated_screens'] for x in _pr['scene_statistics']}
 return {k:_pm[k] for k in REV38}
_old_pages38=_old_pages38_from_prior()
'''
# Insert old-pages map BEFORE its use: move its definition above the assert loop by reordering.
RELEASE = RELEASE.replace("for _sc in sorted(REV38):", "def _old_pages38_from_prior():\n _pr=json.loads(Path('LuckyDog_RU_patch_037/validation.json').read_text(encoding='utf-8'))\n _pm={x['scene']:x['translated_screens'] for x in _pr['scene_statistics']}\n return {k:_pm[k] for k in REV38}\n_old_pages38=_old_pages38_from_prior()\nfor _sc in sorted(REV38):")
RELEASE = RELEASE.replace("\ndef _old_pages38_from_prior():\n out={}\n for _k in REV38:\n  _p=mat.parent.parent/'LuckyDog_RU_patch_037'/'materials'/(_k[2:]+'_ru_script.txt')\n  out[_k]=sum(1 for ln in _p.read_text(encoding='utf-8').splitlines() if ln.startswith('@@message'))\n return out\n_old_pages38=_old_pages38_from_prior()\n","")
# Remove the old Release037 block, insert Release038 before the README assert.
i=src.index("# Release037:")
j=src.index("assert (root/'README_RU.md').is_file()",i)
src=src[:i]+RELEASE.strip()+"\n"+src[j:]
rep("archive=Path('LuckyDog_RU_patch_037.zip')","archive=Path('LuckyDog_RU_patch_038.zip')")
Path('translation_work/verify_patch_038.py').write_text(src)
print('verify_patch_038.py written',len(src))
