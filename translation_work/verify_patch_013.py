"""Independent final regression checks + release ZIP. Run after build_patch_013.py from /home/user."""
from pathlib import Path
import json,csv,re,hashlib,zipfile,unicodedata
import UnityPy
from PIL import ImageFont
root=Path('LuckyDog_RU_patch_013');mat=root/'materials'
r=json.loads((root/'validation.json').read_text())
assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(1799,290,2518,567,123)
assert r['modified_sections']==54 and r['untouched_sections_verified']==1813
assert len(r['scene_statistics'])==51 and r['voiced_blocks_split']==0
assert r['ui_source_exactly_reconstructed'] and r['source_structure_exactly_reconstructed']
assert not r['runtime_tested_013']
def load_asset(path):
 env=UnityPy.load(str(path));return next(o for o in env.objects if o.type.name=='TextAsset').read().m_Script
source=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
assert source==load_asset(Path('repo/scriptdatas')).encode('utf8')
op=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text())
patched=load_asset(root/'package/scriptdatas').encode('utf8')
pp=json.loads(load_asset(root/'package/scriptpoints'))
assert set(op)==set(pp) and len(pp)==1867
actual={}
for m in re.finditer(rb'^(__[^\r\n]+)\n',patched,re.M):
 end=patched.find(b'\n__\n',m.end());assert end>=0
 actual[m[1].decode()]=[m.end(),end]
assert actual==pp
changed={k for k,(a,z) in op.items() if source[a:z]!=patched[pp[k][0]:pp[k][1]]}
expected={x['scene'] for x in r['scene_statistics']}|set(r['localized_ui_sections'])
assert changed==expected
for key in changed:
 assert patched[pp[key][0]:pp[key][1]]==(mat/(key[2:]+'_ru_script.txt')).read_bytes()
 assert source[op[key][0]:op[key][1]]==(mat/(key[2:]+'_ja_script.txt')).read_bytes()
prior=list(Path('LuckyDog_RU_patch_012/materials').glob('*_ru_script.txt'))
assert len(prior)==48
for p in prior:assert p.read_bytes()==(mat/p.name).read_bytes()
for name,sha in [('scriptdatas','47d98e9ab79a96f83d2d06e2b8018b97d1b36682da6f888090b88136a8afcf59'),('scriptpoints','533635dc0926c2f2e4fcf8abeea5561836d210959fd49624cba6a2b88fc6fc4c')]:
 assert hashlib.sha256((Path('repo')/name).read_bytes()).hexdigest()==sha==r['sha256'][name]['original']
 assert hashlib.sha256((root/'package'/name).read_bytes()).hexdigest()==r['sha256'][name]['patch013']
rows=list(csv.DictReader((mat/'translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(rows)==1799 and sum(bool(x['voice']) for x in rows)==567
assert not any(re.search(r'[\u3040-\u30ff\u3400-\u9fff]',x['russian']+x['speaker']) for x in rows)
lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==1799
names={'ジャン':'Джан','ロイド':'Ллойд','シモン':'Саймон','イヴァン':'Иван','ベルナルド':'Бернардо','ルキーノ':'Лукино','ジョシュア':'Джошуа','ジュリオ':'Джулио','顧問弁護士':'Адвокат','ブルックス':'Брукс','ノーマン':'Норман'}
def ru_name(name):
 if not name:return ''
 if name in names:return names[name]
 for prefix,ru in [('囚人','Заключённый'),('看守','Надзиратель')]:
  if name.startswith(prefix):return ru+' '+str(int(unicodedata.normalize('NFKC',name[len(prefix):])))
 raise AssertionError(name)
pat=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def meta_before(s,m):
 prev=s[:m.start()].splitlines()[-1] if m.start() else ''
 return json.loads(prev[9:]) if prev.startswith('@@message{') else {}
continuations=[];newblocks=0;newvoices=0
prior_keys={'__'+p.name.removesuffix('_ru_script.txt') for p in prior}
for st in r['scene_statistics']:
 key=st['scene'];src=source[op[key][0]:op[key][1]].decode();dst=patched[pp[key][0]:pp[key][1]].decode()
 sm=list(pat.finditer(src));dm=list(pat.finditer(dst));cursor=0
 assert len(sm)==st['source_blocks'] and len(dm)==st['translated_screens']
 for bi,m in enumerate(sm,1):
  row=lookup[key,bi];parts=row['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n');meta=meta_before(src,m)
  assert row['japanese']=='\n'.join(l[1:] for l in m[0].splitlines())
  assert row['speaker']==ru_name(meta.get('label','')) and row['voice']==meta.get('voiceFile','')
  assert row['russian'].count('«')==row['russian'].count('»'),(key,bi,'Unbalanced quotes')
  if meta.get('voiceFile'):assert len(parts)==1
  if key not in prior_keys:newblocks+=1;newvoices+=bool(meta.get('voiceFile'))
  for pi,part in enumerate(parts):
   hit=dm[cursor+pi]
   assert hit[0]=='\n'.join('\t'+l for l in part.splitlines())
   if meta.get('label'):
    wanted=meta.copy();wanted['label']=row['speaker']
    assert meta_before(dst,hit)==wanted,(key,bi,pi)
    if pi:
     assert not wanted.get('voiceFile');continuations.append((key,bi,row['speaker']))
   elif pi:assert meta_before(dst,hit)=={'target':'message'}
  cursor+=len(parts)
 assert cursor==len(dm)
assert (newblocks,newvoices)==(290,123)
assert continuations==[(x['scene'],x['source_block'],x['speaker']) for x in r['named_dialogue_continuations']]
assert len(continuations)==27
# Prologue text coverage is complete, including called MemParts; movie untouched.
assert sum(len(pat.findall(source[a:z].decode())) for k,(a,z) in op.items() if k.startswith('__prison00_prologue'))==693
assert sum(1 for x in rows if x['scene'].startswith('__prison00_prologue'))==693
movie='__prison00_prologue20_movie_MemPart';assert movie not in changed
# Three menus: five/five/six stored labels; ALL condition bytes remain exact.
for ui in r['localized_ui_sections']:
 old=source[op[ui][0]:op[ui][1]].decode();new=patched[pp[ui][0]:pp[ui][1]].decode()
 oldlines=old.splitlines(keepends=True);newlines=new.splitlines(keepends=True);assert len(oldlines)==len(newlines)
 choices=[]
 for ol,nl in zip(oldlines,newlines):
  if ol.startswith('@@selectlabel'):
   od=json.loads(ol[13:]);nd=json.loads(nl[13:]);assert od.pop('label') in ['ベルナルド','ルキーノ','イヴァン','囚人','看守','ジュリオ']
   choices.append(nd.pop('label'));assert od==nd and nd['call'] in pp
  else:assert ol==nl
 assert choices==(['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'] if ui=='__prison02_01AM01_intro_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])
# Destination control scripts remain original, including flags and the night transition.
for suffix in ['01AM02_bernardo_ep01','01AM03_luchino_ep01','01AM04_giulio_ep01','01AM05_ivan_ep01','01AM06_guard_ep01','02PM02_bernardo_ep02','02PM03_luchino_ep02','02PM04_giulio_ep02','02PM05_ivan_ep02','02PM06_guard_ep02']:
 key='__prison01_'+suffix+'_CTRL';assert key not in changed
 target='__prison01_02PM01_intro_CTRL' if suffix.startswith('01AM') else '__prison01_03Night_CTRL'
 assert target in source[op[key][0]:op[key][1]].decode()
# Independently evaluate conditional text: every added screen must stay within its IF/ELSE.
from itertools import product
flags=['TextControl_Bernardo_EP01','TextControl_Luchino_EP01','TextControl_Ivan_EP01']
def events(text):
 result=[(m.start(),'block',i) for i,m in enumerate(pat.finditer(text),1)]
 for m in re.finditer(r'(?m)^@@(if|else|endif|selectlabel)(\{[^\n]*\})?$',text):
  result.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 return sorted(result)
def visible(text,state,kind):
 stack=[];result=[]
 for _,cmd,d in events(text):
  if cmd=='if':
   assert d['type'] in ['or','and']
   assert all(q['exp']=='==' for q in d['query'])
   checks=[str(state[q['name']])==str(q['value']) for q in d['query']]
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif cmd=='else':stack[-1]=not stack[-1]
  elif cmd=='endif':stack.pop()
  elif cmd==kind and all(stack):result.append(d)
 assert not stack
 return result
for vals in product((0,1),repeat=3):
 state=dict(zip(flags,vals))
 for key in ['__prison01_02PM01_intro','__prison01_02PM02_bernardo_ep02','__prison01_02PM03_luchino_ep02']:
  old=source[op[key][0]:op[key][1]].decode();new=patched[pp[key][0]:pp[key][1]].decode()
  expect=[]
  for bi in visible(old,state,'block'):
   expect.extend('\n'.join('\t'+l for l in page.splitlines()) for page in lookup[key,bi]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
  dm=list(pat.finditer(new))
  assert [dm[i-1][0] for i in visible(new,state,'block')]==expect,(key,state)
 key='__prison01_02PM01_intro_CTRL'
 original=visible(source[op[key][0]:op[key][1]].decode(),state,'selectlabel')
 translated=visible(patched[pp[key][0]:pp[key][1]].decode(),state,'selectlabel')
 assert [d['call'] for d in original]==[d['call'] for d in translated]
 expected_labels=[]
 if not state[flags[0]]:expected_labels.append('Бернардо')
 if not state[flags[1]]:expected_labels.append('Лукино')
 if state[flags[2]]:expected_labels.append('Иван')
 expected_labels+=['Заключённый','Надзиратель']
 assert [d['label'] for d in translated]==expected_labels
# The day2 name switch has two different routes, both retain their original fields.
key='__prison02_01AM01_intro_CTRL'
for met in (0,1):
 state={'Flag_P_Giulio_01':met}
 original=visible(source[op[key][0]:op[key][1]].decode(),state,'selectlabel')
 translated=visible(patched[pp[key][0]:pp[key][1]].decode(),state,'selectlabel')
 assert len(original)==len(translated)==5
 assert [d['call'] for d in original]==[d['call'] for d in translated]
 assert all(d['disabled'] is False for d in translated)
 assert [d['label'] for d in translated]==(['Бернардо','Лукино','Джулио','Иван','Надзиратель'] if met else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])
# Shared sequence and luck handling remain completely original, not executed by this verifier.
key='__prison01_02PM04_giulio_ep02_CTRL';assert key not in changed
ctrl=source[op[key][0]:op[key][1]].decode()
calls=[json.loads(m[1])['id'] for m in re.finditer(r'^@@call(\{[^\n]*\})',ctrl,re.M)]
assert calls==['__prison01_02PM04_giulio_ep02','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison01_03Night_CTRL']
assert '"LuckyPoint":"+10"' in ctrl and '"Flag_P_Giulio_01":"=1"' in ctrl
for key in ['__LuckyProcess','__LuckyLimit','__LuckyLimitNoRing','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__prison02_01AM04_giulio_epxx_CTRL','__prison02_01AM02_bernardo_ep03_CTRL','__prison01_03Night_CTRL']:
 assert key not in changed
# Day1 is fully covered, not just one route. Common scene counted once.
all_day1={k for k,(a,z) in op.items() if k.startswith('__prison01_') and pat.search(source[a:z].decode())}
assert all_day1<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_day1)==736
assert sum(x['scene'].startswith('__prison01_') for x in rows)==736
# Day2 AM coverage includes every nonempty source section and all called narrative.
all_am2={k for k,(a,z) in op.items() if k.startswith('__prison02_01AM') and pat.search(source[a:z].decode())}
assert all_am2<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_am2)==370
assert sum(x['scene'].startswith('__prison02_01AM') for x in rows)==370
for st in r['scene_statistics']:
 if not st['scene'].startswith('__prison02_01AM'):continue
 key=st['scene']+'_CTRL'
 if key in op and key not in r['localized_ui_sections']:assert key not in changed
key='__prison02_01AM04_giulio_epxx_CTRL'
ctrl=source[op[key][0]:op[key][1]].decode()
assert [json.loads(m[1])['id'] for m in re.finditer(r'^@@call(\{[^\n]*\})',ctrl,re.M)]==['__prison02_01AM04_giulio_epxx','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison02_02PM01_intro_CTRL']
assert '"LuckyPoint":"+10"' in ctrl and '"Flag_P_Giulio_01":"=1"' in ctrl
key='__prison02_01AM06_guard_ep03'
old=source[op[key][0]:op[key][1]].decode();new=patched[pp[key][0]:pp[key][1]].decode()
assert new.count('"id":"__prison02_01AM06_guard_ep03_MemPart"')==1
assert new.index('"StandardPlay":"=1"')<new.index('"id":"__prison02_01AM06_guard_ep03_MemPart"')
assert old.index('"id":"__prison02_01AM06_guard_ep03_MemPart"')>list(pat.finditer(old))[-1].end()
for val in (0,1):
 state={'TextControl_Bernardo_EP03':val}
 ids=visible(old,state,'block')
 assert ids==list(range(1,26))+([26] if val else [27,28,29])+[30,31]
 expect=[]
 for bi in ids:expect.extend('\n'.join('\t'+l for l in page.splitlines()) for page in lookup[key,bi]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 dm=list(pat.finditer(new))
 assert [dm[i-1][0] for i in visible(new,state,'block')]==expect
# StandardPlay chooses presentation only, all25 spoken blocks stay present in both modes.
key='__prison02_01AM06_guard_ep03_MemPart'
for val in (0,1):
 for content,pts in [(source,op),(patched,pp)]:
  assert visible(content[pts[key][0]:pts[key][1]].decode(),{'StandardPlay':val},'block')==list(range(1,26))
assert all(c['branch_translated_013'] for c in r['localized_choices'])
oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_012/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(oldrows)==1509
for row in oldrows:assert lookup[row['scene'],int(row['source_block'])]==row
newrows=[row for row in rows if row['scene'] not in prior_keys]
expectedvoices={f'{name}_{i:04}.mp3' for name,start,end in [('gian',185,234),('giulio',36,60),('ivan',60,69),('luchino',38,50),('brooks',1,10),('norman',1,15)] for i in range(start,end+1)}
assert len(expectedvoices)==123
assert {x['voice'] for x in newrows if x['voice']}==expectedvoices
reading=Path('LuckyDog_RU_013_reading.md').read_text()
previous=Path('LuckyDog_Prologue_01-18_RU_009.md').read_text()
assert reading[reading.index('## Сцена 01'):reading.index('## Сцена 19')].strip()==previous[previous.index('## Сцена 01'):].strip()
assert re.findall(r'^## Сцена (\d+)$',reading,re.M)==[f'{i:02}' for i in range(1,21)]
oldreader=Path('LuckyDog_Prologue_and_Day1_RU_011.md').read_text()
def without_notes(s):return '\n'.join(l for l in s.splitlines() if not l.startswith('>')).strip()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## Ветка второго выбора: Иван')])==without_notes(oldreader[oldreader.index('## Сцена 01'):])
# Preserve the entire012 reader body (only explanatory >notes may change).
oldreader12=Path('LuckyDog_RU_012_reading.md').read_text()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 2 — ветка Лукино')])==without_notes(oldreader12[oldreader12.index('## Сцена 01'):])
assert reading.count('## День 2 — ветка ')==6
assert '63 блока после пометки' in reading and 'а не ночь дня 1' in reading
refs=json.loads((mat/'reading_references.json').read_text())
assert refs==[{'after_scene':'__prison02_01AM04_giulio_epxx','after_block':21,'reuse_scene':'__prison01_02PM04_giulio_ep02_subcommonpart','source_blocks':63,'rendering':'explicit_reference_to_existing_text','next_control':'__prison02_02PM01_intro_CTRL'}]
screens=(mat/'translation_screens.md').read_text()
screen_ids=[(scene,int(b),int(page)) for scene,b,page in re.findall(r'^### (__\S+) · блок (\d+), экран (\d+)',screens,re.M)]
assert len(screen_ids)==2518 and len(set(screen_ids))==2518
expected_ids={(x['scene'],int(x['source_block']),p) for x in rows for p in range(1,len(x['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))+1)}
assert set(screen_ids)==expected_ids
assert screen_ids.index(('__prison02_01AM06_guard_ep03_MemPart',1,1))==screen_ids.index(('__prison02_01AM06_guard_ep03',31,2))+1
assert 'TextControl_Bernardo_EP03 = 1' in reading and 'TextControl_Bernardo_EP03 не равен 1' in reading
assert reading.count('## Ветка первого выбора:')==5
assert reading.count('## Ветка второго выбора:')==5 and 'АЛЬТЕРНАТИВНЫХ' in reading
assert not re.search('Дейбан|холлмен',reading,re.I)
assert reading.index('## Ветка второго выбора: Заключённый')<reading.index('Продолжение той же встречи')<reading.index('## Ветка второго выбора: Надзиратель')<reading.index('## День 1 — ночь')<reading.index('## День 2 — утреннее вступление')<reading.index('## День 2 — ветка Бернардо')
for token in ['Maestro','Cazzo','cavolo','Fanculo','Signore']:assert token in reading
assert 'Ciao' in lookup['__prison01_02PM02_bernardo_ep02',25]['russian']
assert 'Comandante' in lookup['__prison01_02PM03_luchino_ep02',35]['russian']
assert all('Cavolo' in lookup['__prison01_02PM03_luchino_ep02',i]['russian'] for i in [24,34])
assert 'Fanculo' in lookup['__prison01_01AM03_luchino_ep01',23]['russian']
assert lookup['__prison01_01AM03_luchino_ep01',23]['voice']=='luchino_0022.mp3'
assert 'Signore' in lookup['__prison01_01AM02_bernardo_ep01',22]['russian']
assert lookup['__prison01_01AM02_bernardo_ep01',22]['voice']=='gian_0073.mp3'
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
for x in csv.DictReader((mat/'layout_audit.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
 assert int(x['line'])<=3
 limit=(700 if int(x['line'])==3 else 900) if x['voice'] else 570
 assert font.getlength(x['text'])<=limit
 if not x['voice']:assert len(x['text'])<=41
assert (root/'README_RU.md').is_file()
assert (mat/'translation_reading.md').read_text()==reading
assert (mat/'translation_style.md').read_bytes()==Path('translation_work/translation_style.md').read_bytes()
assert (mat/'names_approved.tsv').read_bytes()==Path('translation_work/names_approved.tsv').read_bytes()
assert (mat/'italian_notes.md').read_bytes()==Path('LuckyDog_RU_patch_012/materials/italian_notes.md').read_bytes()
# Re-read every archive entry, not just its CRC.
archive=Path('LuckyDog_RU_patch_013.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(root))
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 for p in root.rglob('*'):
  if p.is_file():assert z.read(str(p.relative_to(root)))==p.read_bytes()
print('All final regression checks passed.')
print('ZIP bytes:',archive.stat().st_size)
print('ZIP SHA256:',hashlib.sha256(archive.read_bytes()).hexdigest())
print('Packages:',json.dumps(r['sha256'],indent=2))
