"""Final regression checks and ZIP creation for009. Run from /home/user after builder."""
from pathlib import Path
import json,csv,re,hashlib,zipfile
root=Path('LuckyDog_RU_patch_009')
r=json.loads((root/'validation.json').read_text())
assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(650,121,911,196,5)
assert r['untouched_sections_verified']==1843 and len(r['scene_statistics'])==24
assert r['source_structure_exactly_reconstructed'] and r['unvoiced_dialogue_continuations_preserve_metadata']
prior=list(Path('LuckyDog_RU_patch_008/materials').glob('*_ru_script.txt'))
assert len(prior)==19
for p in prior:assert p.read_bytes()==(root/'materials'/p.name).read_bytes()
for name,sha in [('scriptdatas','47d98e9ab79a96f83d2d06e2b8018b97d1b36682da6f888090b88136a8afcf59'),('scriptpoints','533635dc0926c2f2e4fcf8abeea5561836d210959fd49624cba6a2b88fc6fc4c')]:
 assert hashlib.sha256((Path('repo')/name).read_bytes()).hexdigest()==sha==r['sha256'][name]['original']
 assert hashlib.sha256((root/'package'/name).read_bytes()).hexdigest()==r['sha256'][name]['patch009']
rows=list(csv.DictReader((root/'materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(rows)==650 and sum(bool(x['voice']) for x in rows)==196
assert not any(re.search(r'[\u3040-\u30ff\u3400-\u9fff]',x['russian']+x['speaker']) for x in rows)
newrows=[x for x in rows if re.search(r'prologue(16|17|18)(_|$)',x['scene'])]
assert len(newrows)==121
assert {x['voice'] for x in newrows if x['voice']}=={f'gian_{i:04}.mp3' for i in range(52,57)}
# Verify every named unvoiced page independently of builder's continuation helper.
pat=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
continuations=[]
for suffix in ['16','16_MemPart','17','17_MemPart','18']:
 key='__prison00_prologue'+suffix
 original=Path('translation_work/prison00_prologue'+suffix+'_original.txt').read_text()
 translated=(root/'materials'/('prison00_prologue'+suffix+'_ru_script.txt')).read_text()
 pages=json.loads(Path('translation_work/prologue'+suffix+'_ru_009.json').read_text())
 src=list(pat.finditer(original));dst=list(pat.finditer(translated));cursor=0
 for bi,(m,parts) in enumerate(zip(src,pages),1):
  prev=original[:m.start()].splitlines()[-1]
  meta=json.loads(prev[9:]) if prev.startswith('@@message{') else {}
  label=next(x['speaker'] for x in newrows if x['scene']==key and int(x['source_block'])==bi)
  for pi in range(len(parts)):
   hit=dst[cursor+pi]
   if meta.get('label') and not meta.get('voiceFile'):
    command=translated[:hit.start()].splitlines()[-1]
    assert command.startswith('@@message{')
    actual=json.loads(command[9:])
    expected=meta.copy();expected['label']=label
    assert actual==expected,(key,bi,pi,actual,expected)
    if pi:continuations.append((key,bi,label))
  cursor+=len(parts)
 assert cursor==len(dst)
assert continuations==[('__prison00_prologue18',11,'Заключённый 6'),('__prison00_prologue18',27,'Надзиратель 3')]
assert len(r['named_dialogue_continuations'])==2
new=Path('LuckyDog_Prologue_01-18_RU_009.md').read_text()
old=Path('LuckyDog_Prologue_01-15_RU_008.md').read_text()
assert 'Дейбан' not in new
assert re.findall(r'^## Сцена (\d+)$',new,re.M)==[f'{i:02}' for i in range(1,19)]
assert new[new.index('## Сцена 01'):new.index('## Сцена 16')].strip()==old[old.index('## Сцена 01'):].strip()
assert new.index('в форме вытянутой буквы Т')<new.index('словно гарпунщик с Нантакета')<new.index('А, это же задняя сторона')
assert new.index('Звук этих ворот')<new.index('Ты! Ни с места!')<new.index('Никто не сбежал')
for token in ['Maestro','Cazzo','cavolo','Fanculo']:assert token in new
# Archive contains deliverables only, with package/ directly at archive root.
archive=Path('LuckyDog_RU_patch_009.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(root))
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 for p in root.rglob('*'):
  if p.is_file():assert z.read(str(p.relative_to(root)))==p.read_bytes()
print('All final checks passed; ZIP bytes:',archive.stat().st_size)
print('ZIP SHA256:',hashlib.sha256(archive.read_bytes()).hexdigest())
print('Package hashes:',json.dumps(r['sha256'],indent=2))
