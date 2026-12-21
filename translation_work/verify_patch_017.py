"""Independent final regression checks + release ZIP. Run after build_patch_017.py from /home/user."""
from pathlib import Path
import json,csv,re,hashlib,zipfile,unicodedata
import UnityPy
from PIL import ImageFont
root=Path('LuckyDog_RU_patch_017');mat=root/'materials'
r=json.loads((root/'validation.json').read_text())
assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(3046,293,4301,908,109)
assert r['modified_sections']==85 and r['untouched_sections_verified']==1782
assert len(r['scene_statistics'])==81 and r['voiced_blocks_split']==0
assert r['ui_source_exactly_reconstructed'] and r['source_structure_exactly_reconstructed']
assert not r['runtime_tested_017']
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
prior=list(Path('LuckyDog_RU_patch_016/materials').glob('*_ru_script.txt'))
assert len(prior)==78
for p in prior:assert p.read_bytes()==(mat/p.name).read_bytes()
for name,sha in [('scriptdatas','47d98e9ab79a96f83d2d06e2b8018b97d1b36682da6f888090b88136a8afcf59'),('scriptpoints','533635dc0926c2f2e4fcf8abeea5561836d210959fd49624cba6a2b88fc6fc4c')]:
 assert hashlib.sha256((Path('repo')/name).read_bytes()).hexdigest()==sha==r['sha256'][name]['original']
 assert hashlib.sha256((root/'package'/name).read_bytes()).hexdigest()==r['sha256'][name]['patch017']
rows=list(csv.DictReader((mat/'translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(rows)==3046 and sum(bool(x['voice']) for x in rows)==908
assert not any(re.search(r'[\u3040-\u30ff\u3400-\u9fff]',x['russian']+x['speaker']) for x in rows)
lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==3046
names={'ジャン':'Джан','ロイド':'Ллойд','シモン':'Саймон','イヴァン':'Иван','ベルナルド':'Бернардо','ルキーノ':'Лукино','ジョシュア':'Джошуа','ジュリオ':'Джулио','顧問弁護士':'Адвокат','ブルックス':'Брукс','ノーマン':'Норман','保安官助手':'Помощник шерифа','囚人Ｂ':'Заключённый B','囚人Ｃ':'Заключённый C','？？？':'???'}
def ru_name(name):
 if not name:return ''
 if name in names:return names[name]
 for prefix,ru in [('囚人','Заключённый'),('看守','Надзиратель'),('運転手','Водитель'),('州警察','Полицейский штата'),('州兵','Гвардеец'),('連絡員','Связной')]:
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
assert (newblocks,newvoices)==(293,109)
assert continuations==[(x['scene'],x['source_block'],x['speaker']) for x in r['named_dialogue_continuations']]
assert len(continuations)==65
# Prologue text coverage is complete, including called MemParts; movie untouched.
assert sum(len(pat.findall(source[a:z].decode())) for k,(a,z) in op.items() if k.startswith('__prison00_prologue'))==693
assert sum(1 for x in rows if x['scene'].startswith('__prison00_prologue'))==693
movie='__prison00_prologue20_movie_MemPart';assert movie not in changed
# Four menus: five/five/six/four stored labels; ALL non-label bytes remain exact.
for ui in r['localized_ui_sections']:
 old=source[op[ui][0]:op[ui][1]].decode();new=patched[pp[ui][0]:pp[ui][1]].decode()
 oldlines=old.splitlines(keepends=True);newlines=new.splitlines(keepends=True);assert len(oldlines)==len(newlines)
 choices=[]
 for ol,nl in zip(oldlines,newlines):
  if ol.startswith('@@selectlabel'):
   od=json.loads(ol[13:]);nd=json.loads(nl[13:]);assert od.pop('label') in ['ベルナルド','ルキーノ','イヴァン','囚人','看守','ジュリオ','シモン爺','ＣＲ：５囚人']
   choices.append(nd.pop('label'));assert od==nd and nd['call'] in pp
  else:assert ol==nl
 assert choices==(['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель'] if ui=='__prison02_02PM01_intro_CTRL' else ['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'] if ui=='__prison02_01AM01_intro_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])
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
 for m in re.finditer(r'(?m)^@@(if|else|endif|selectlabel|call)(\{[^\n]*\})?$',text):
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
assert all(c['branch_translated_017'] for c in r['localized_choices'])
# The entire second-day PM section (all four routes + two conditional inserts) is covered.
all_pm2={k for k,(a,z) in op.items() if k.startswith('__prison02_02PM') and pat.search(source[a:z].decode())}
assert all_pm2<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_pm2)==314
assert sum(x['scene'].startswith('__prison02_02PM') for x in rows)==314
for st in r['scene_statistics']:
 if not st['scene'].startswith('__prison02_02PM'):continue
 key=st['scene']+'_CTRL'
 if key in op and key not in r['localized_ui_sections']:assert key not in changed
# Independent source and output bounded path traversal: exactly one of ON/OFF per state.
pm_guard='__prison02_02PM05_guard_ep04'
def trace(content,pts,key,state,parents=()):
 assert key not in parents
 text=content[pts[key][0]:pts[key][1]].decode();hits=list(pat.finditer(text));stack=[]
 for _,cmd,d in events(text):
  if cmd=='if':
   assert d['type'] in ('and','or') and all(q['exp']=='==' for q in d['query'])
   checks=[str(state[q['name']])==str(q['value']) for q in d['query']]
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif cmd=='else':stack[-1]=not stack[-1]
  elif cmd=='endif':stack.pop()
  elif all(stack) and cmd=='block':yield key,d,hits[d-1][0]
  elif all(stack) and cmd=='call':
   assert key==pm_guard and d['id'] in [pm_guard+'_Giulio_ON',pm_guard+'_Giulio_OFF']
   assert d['clearAfter'] is False
   yield from trace(content,pts,d['id'],state,parents+(key,))
 assert not stack
for flag in (0,1):
 state={'Flag_P_Giulio_01':flag};sub=pm_guard+('_Giulio_ON' if flag else '_Giulio_OFF')
 seq=list(trace(source,op,pm_guard,state))
 assert [(k,i) for k,i,t in seq]==[(pm_guard,i) for i in range(1,97)]+[(sub,i) for i in range(1,5)]+[(pm_guard,i) for i in range(97,128)]
 expected=[]
 for k,i,_ in seq:
  expected.extend((k,'\n'.join('\t'+l for l in page.splitlines())) for page in lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 actual=[(k,t) for k,i,t in trace(patched,pp,pm_guard,state)]
 assert actual==expected and len(actual)==183
 assert 'Джулио' in lookup[pm_guard+'_Giulio_ON',3]['russian']
 assert 'Джулио' not in lookup[pm_guard+'_Giulio_OFF',3]['russian']
assert json.loads((mat/'conditional_calls.json').read_text())==[{'section':pm_guard,'after_source_block':96,'condition':{'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'},'then_call':pm_guard+'_Giulio_ON','else_call':pm_guard+'_Giulio_OFF','resume_block':97}]
for key in ['__prison02_02PM02_simon_ep01_CTRL','__prison02_02PM03_prisoner_ep01_CTRL','__prison02_02PM04_cr5_ep01_CTRL',pm_guard+'_CTRL']:
 assert key not in changed
 text=source[op[key][0]:op[key][1]].decode()
 calls=[json.loads(m[1])['id'] for m in re.finditer(r'^@@call(\{[^\n]*\})',text,re.M)]
 simon='simon' in key
 assert calls==[key.removesuffix('_CTRL')]+(['__LuckyProcess'] if simon else [])+['__prison02_03Night01_CTRL']
 if simon:assert '"LuckyPoint":"+10"' in text and '"Flag_P_Simon_01":"=1"' in text
key='__prison02_02PM01_intro_CTRL'
old=visible(source[op[key][0]:op[key][1]].decode(),{},'selectlabel')
new=visible(patched[pp[key][0]:pp[key][1]].decode(),{},'selectlabel')
assert len(old)==len(new)==4 and [d['call'] for d in old]==[d['call'] for d in new]
assert all(set(d)=={'label','call'} for d in old+new)
assert [d['label'] for d in new]==['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель']
assert json.loads((mat/'day2_pm_menu_availability.json').read_text())==new
assert len(r['localized_choices'])==20 and len(r['localized_ui_sections'])==4
# Entire second day is now covered, including all three night sections.
all_day2={k for k,(a,z) in op.items() if k.startswith('__prison02_') and pat.search(source[a:z].decode())}
assert all_day2<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_day2)==878
assert sum(x['scene'].startswith('__prison02_') for x in rows)==878
linear=['__prison02_03Night01','__prison02_03Night02','__prison02_03Night03','__prison03_01AM01','__prison03_01AM02','__prison03_01AM03','__prison03_01AM04']
assert sum(x['scene'].startswith('__prison03_') for x in rows)==739
newkeys={'__'+p.name.removesuffix('_ru_016.json') for p in Path('translation_work').glob('*_ru_016.json')}
assert len(newkeys)==9
keys17={'__'+p.name.removesuffix('_ru_017.json') for p in Path('translation_work').glob('*_ru_017.json')}
assert len(keys17)==7
assert {x['scene'] for x in rows if x['scene'].startswith('__prison03_')}==set(linear[3:])|newkeys|keys17
expected_transitions=[]
for key,nxt in zip(linear,linear[1:]+['__prison03_01AM05']):
 ctrl=key+'_CTRL';assert ctrl not in changed
 text=source[op[ctrl][0]:op[ctrl][1]].decode()
 calls=[json.loads(m[1]) for m in re.finditer(r'^@@call(\{[^\n]*\})',text,re.M)]
 assert calls==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 expected_transitions.append({'scene':key,'next':nxt,'control_unchanged':True})
assert json.loads((mat/'linear_transitions_015.json').read_text())==expected_transitions
assert '__prison03_02PM01_intro11' not in changed
# New inline IF uses a STRING "1" in the source, do not normalize source parameters.
key='__prison03_01AM03'
old=source[op[key][0]:op[key][1]].decode();new=patched[pp[key][0]:pp[key][1]].decode()
assert '"value":"1","name":"Flag_P_Giulio_01"' in old and '"value":"1","name":"Flag_P_Giulio_01"' in new
for state in [{'Flag_P_Giulio_01':0},{'Flag_P_Giulio_01':1}]:
 ids=visible(old,state,'block');known=state['Flag_P_Giulio_01']
 assert ids==list(range(1,18))+([18,19] if known else [20,21])+[22,23,24]
 expect=[]
 for bi in ids:expect.extend('\n'.join('\t'+l for l in page.splitlines()) for page in lookup[key,bi]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 dm=list(pat.finditer(new));got=[dm[i-1][0] for i in visible(new,state,'block')]
 assert got==expect and len(got)==32
conds=json.loads((mat/'conditional_blocks.json').read_text())
assert list(conds[key])==['18','19','20','21']
assert all(conds[key][i][0]['condition']['query'][0]['value']=='1' for i in conds[key])
assert [conds[key][i][0]['then_branch'] for i in conds[key]]==[True,True,False,False]
# Role and unknown nameplates must not disclose the voice speaker's personal name.
night3='__prison02_03Night03'
assert all(row['speaker']=='???' for row in rows if row['scene']==night3 and row['voice'])
assert 'Бакши' not in ' '.join(row['russian']+row['speaker'] for row in rows if row['scene'] in linear)
assert lookup[night3,32]['speaker']=='Заключённый B' and 'Certo' in lookup[night3,32]['russian']
assert lookup[night3,68]['russian'].count('Grave Digger')==1
# Identity-role metadata remains a letter, not a guessed name or Cyrillic lookalike.
assert lookup[night3,56]['speaker']=='Заключённый B' and lookup[night3,57]['speaker']=='Заключённый C'
oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_016/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(oldrows)==2753
for row in oldrows:assert lookup[row['scene'],int(row['source_block'])]==row
newrows=[row for row in rows if row['scene'] not in prior_keys]
expectedvoices={f'{name}_{i:04}.mp3' for name,start,end in [('gian',317,356),('bernardo',118,137),('luchino',80,96),('ivan',99,120),('giulio',81,90)] for i in range(start,end+1)}
assert len(expectedvoices)==109
assert {x['voice'] for x in newrows if x['voice']}==expectedvoices
reading=Path('LuckyDog_RU_017_reading.md').read_text()
previous=Path('LuckyDog_Prologue_01-18_RU_009.md').read_text()
assert reading[reading.index('## Сцена 01'):reading.index('## Сцена 19')].strip()==previous[previous.index('## Сцена 01'):].strip()
assert re.findall(r'^## Сцена (\d+)$',reading,re.M)==[f'{i:02}' for i in range(1,21)]
oldreader=Path('LuckyDog_Prologue_and_Day1_RU_011.md').read_text()
def without_notes(s):return '\n'.join(l for l in s.splitlines() if not l.startswith('>')).strip()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## Ветка второго выбора: Иван')])==without_notes(oldreader[oldreader.index('## Сцена 01'):])
# Preserve the entire012 reader body (only explanatory >notes may change).
oldreader12=Path('LuckyDog_RU_012_reading.md').read_text()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 2 — ветка Лукино')])==without_notes(oldreader12[oldreader12.index('## Сцена 01'):])
oldreader13=Path('LuckyDog_RU_013_reading.md').read_text()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 2 — перед вторым выбором')])==without_notes(oldreader13[oldreader13.index('## Сцена 01'):])
oldreader14=Path('LuckyDog_RU_014_reading.md').read_text()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 2 — ночь, часть 1')])==without_notes(oldreader14[oldreader14.index('## Сцена 01'):])
assert reading.count('## День 2 — ночь, часть ')==3
assert reading.count('## День 3 — утро, часть ')==8
assert 'исходные блоки 18–19' in reading and 'исходные блоки 20–21' in reading
assert reading.rstrip().endswith('Следующая часть дневного вступления (__prison03_02PM01_intro11) и дальнейшие сцены пока японские.')
assert reading.count('## День 2 — дневная ветка: ')==4
assert 'В игре показывается только одна вставка, не обе подряд' in reading
assert reading.count('## День 2 — ветка ')==6
assert '63 блока после пометки' in reading and 'а не ночь дня 1' in reading
refs=json.loads((mat/'reading_references.json').read_text())
assert refs==[{'after_scene':'__prison02_01AM04_giulio_epxx','after_block':21,'reuse_scene':'__prison01_02PM04_giulio_ep02_subcommonpart','source_blocks':63,'rendering':'explicit_reference_to_existing_text','next_control':'__prison02_02PM01_intro_CTRL'}]
screens=(mat/'translation_screens.md').read_text()
screen_ids=[(scene,int(b),int(page)) for scene,b,page in re.findall(r'^### (__\S+) · блок (\d+), экран (\d+)',screens,re.M)]
assert len(screen_ids)==4301 and len(set(screen_ids))==4301
expected_ids={(x['scene'],int(x['source_block']),p) for x in rows for p in range(1,len(x['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))+1)}
assert set(screen_ids)==expected_ids
assert screen_ids.index(('__prison02_01AM06_guard_ep03_MemPart',1,1))==screen_ids.index(('__prison02_01AM06_guard_ep03',31,2))+1
assert screen_ids.index((pm_guard+'_Giulio_ON',1,1))==screen_ids.index((pm_guard,96,1))+1
assert screen_ids.index((pm_guard+'_Giulio_OFF',1,1))==screen_ids.index((pm_guard+'_Giulio_ON',4,1))+1
assert screen_ids.index((pm_guard,97,1))==screen_ids.index((pm_guard+'_Giulio_OFF',4,1))+1
for a,b in zip(linear,linear[1:]):
 last=max(i for scene,i in lookup if scene==a)
 pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
assert screen_ids.index((linear[0],1,1))==screen_ids.index((pm_guard,127,2))+1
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
# Independent bounded traversal of both day3 routes, with luck call represented as
# a leaf. Never descend into __LuckyProcess or the next untranslated intro05.
pm='__prison03_02PM01_';known=pm+'intro02_01_giulio';unknown=pm+'intro02_02_nogiulio'
am=[f'__prison03_01AM{i:02}' for i in range(1,9)]
all_morning={k for k,(a,z) in op.items() if k.startswith('__prison03_01AM') and pat.search(source[a:z].decode())}
assert all_morning==set(am) and all_morning<=changed
assert sum(x['scene'].startswith('__prison03_01AM') for x in rows)==293
condition={'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'}
def commands(text):
 result=[]
 for line in text.splitlines():
  if line.startswith('@@'):
   k,sep,value=line[2:].partition('{')
   result.append((k,json.loads('{'+value) if sep else {}))
 return result
def section(data,pts,key):
 a,z=pts[key];return data[a:z].decode()
def walk_bound(data,pts,key,met,stack=()):
 if key==pm+'intro05_CTRL':return [('stop',key)]
 if key=='__LuckyProcess':return [('helper',key)]
 assert key not in stack
 if key in newkeys:
  return [('body',key)]
 assert key.endswith('_CTRL')
 result=[];active=[]
 for c,d in commands(section(data,pts,key)):
  if c=='if':
   assert d==condition and type(d['query'][0]['value']) is int
   active.append(met==1)
  elif c=='else':active[-1]=not active[-1]
  elif c=='endif':active.pop()
  elif all(active):
   if c=='params' and 'LuckyPoint' in d.get('parameter',{}):
    result.append(('luck',d['parameter']['LuckyPoint']))
   elif c=='call':result+=walk_bound(data,pts,d['id'],met,stack+(key,))
 assert not active
 return result
for met in (0,1):
 oldflow=walk_bound(source,op,am[4]+'_CTRL',met)
 newflow=walk_bound(patched,pp,am[4]+'_CTRL',met)
 want=[('body',key) for key in am[4:]+[pm+'intro01']]
 if not met:want += [('luck','-10'),('helper','__LuckyProcess')]
 want += [('body',known if met else unknown),('body',pm+'intro03'),('body',pm+'intro04'),('stop',pm+'intro05_CTRL')]
 assert oldflow==newflow==want
 pathkeys=[key for kind,key in want if kind=='body']
 assert sum(sum(row['scene']==key for row in rows) for key in pathkeys)==(303 if met else 310)
 assert sum(len(lookup[key,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for key in pathkeys for k,i in lookup if k==key)==(394 if met else 401)
for key in [k+'_CTRL' for k in newkeys]+['__LuckyProcess',pm+'intro05_CTRL']:
 assert key not in changed
 assert section(source,op,key)==section(patched,pp,key)
branch=commands(section(patched,pp,pm+'intro01_CTRL'))
assert [d for c,d in branch if c=='call']==[{'clearAfter':False,'id':pm+'intro01'},{'id':known+'_CTRL','clearAfter':True},{'id':unknown+'_CTRL','clearAfter':True}]
uc=commands(section(patched,pp,unknown+'_CTRL'))
assert uc[1:]==[('params',{'randomFlg':False,'parameter':{'LuckyPoint':'-10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':False,'id':unknown}),('call',{'clearAfter':True,'id':pm+'intro03_CTRL'})]
assert [d for c,d in commands(section(patched,pp,known+'_CTRL')) if c=='call']==[{'clearAfter':False,'id':known},{'clearAfter':True,'id':pm+'intro03_CTRL'}]
expected016=[{'scene':a,'next':b,'control_unchanged':True} for a,b in list(zip(am[4:],am[5:]+[pm+'intro01']))+[(known,pm+'intro03'),(pm+'intro03',pm+'intro04'),(pm+'intro04',pm+'intro05')]]
assert json.loads((mat/'linear_transitions_016.json').read_text())==expected016
for edge in expected016:
 calls=[d for c,d in commands(section(patched,pp,edge['scene']+'_CTRL')) if c=='call']
 assert calls==[{'clearAfter':False,'id':edge['scene']},{'clearAfter':True,'id':edge['next']+'_CTRL'}]
record=json.loads((mat/'day3_pm_branch_016.json').read_text())
assert record==r['day3_pm_branch']=={'section':pm+'intro01_CTRL','after_scene':pm+'intro01','condition':condition,'then_control':known+'_CTRL','else_control':unknown+'_CTRL','else_luck_parameter':'-10','else_luck_helper':'__LuckyProcess','luck_before_scene':unknown,'common_next_control':pm+'intro03_CTRL','stop_before_control':pm+'intro05_CTRL','controls_and_helper_unchanged':True}
# Reader preserves the previous prose, exposes alternatives and resumes only once.
oldreader15=Path('LuckyDog_RU_015_reading.md').read_text()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 3 — утро, часть 5')])==without_notes(oldreader15[oldreader15.index('## Сцена 01'):])
assert reading.count('## День 3 — появление Джулио: ')==2
assert reading.count('## День 3 — день: вступление, часть ')==9
assert reading.count('Общее продолжение после любого из двух вариантов появления Джулио.')==1
assert 'В игре показывается только один из этих двух вариантов.' in reading
for a,b in [(am[3],am[4])]+list(zip(am[4:],am[5:]+[pm+'intro01']))+[(pm+'intro01',known),(known,unknown),(unknown,pm+'intro03'),(pm+'intro03',pm+'intro04')]:
 last=max(i for key,i in lookup if key==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
# Italian remains attached to the original speaker and voice; no invented inserts.
for key,bi,token,voice,speaker in [('__prison03_01AM07',14,'Ciao','gian_0293.mp3','Джан'),('__prison03_01AM08',25,'Cavolo','luchino_0069.mp3','Лукино'),(pm+'intro04',56,'Cavolo','luchino_0079.mp3','Лукино')]:
 row=lookup[key,bi]
 assert token in row['russian'] and row['voice']==voice and row['speaker']==speaker
assert 'Козимо ди Бондоне' in lookup[pm+'intro04',51]['russian']
assert 'Джанкарло Бурбон дель Монте' in lookup[pm+'intro03',18]['russian']
assert 'Дайван' in lookup[pm+'intro03',19]['russian']
assert 'намерено одобрить' in lookup[pm+'intro04',44]['russian']
assert 'Намерено одобрить' in lookup[pm+'intro04',46]['russian']
for filename in ['conditional_blocks.json','conditional_calls.json','reading_references.json','linear_transitions_015.json','linear_transitions_016.json','day3_pm_branch_016.json']:
 assert (mat/filename).read_bytes()==(Path('LuckyDog_RU_patch_016/materials')/filename).read_bytes()
# New017 progression, source and package independently traversed up to intro11.
mem=pm+'intro06_MemPart';caller=pm+'intro06'
expected17=[{'scene':pm+f'intro{i:02}','next':pm+f'intro{i+1:02}','control_unchanged':True} for i in range(5,11)]
assert json.loads((mat/'linear_transitions_017.json').read_text())==expected17==r['new_linear_transitions']
for edge in expected17:
 ctrl=edge['scene']+'_CTRL';assert ctrl not in changed
 assert section(source,op,ctrl)==section(patched,pp,ctrl)
 assert [d for c,d in commands(section(patched,pp,ctrl)) if c=='call']==[{'clearAfter':False,'id':edge['scene']},{'clearAfter':True,'id':edge['next']+'_CTRL'}]
assert pm+'intro11' not in changed and pm+'intro11_CTRL' not in changed
assert keys17=={e['scene'] for e in expected17}|{mem}
for key in keys17:
 src=section(source,op,key);dst=section(patched,pp,key)
 assert [(c,d) for c,d in commands(src) if c!='message']==[(c,d) for c,d in commands(dst) if c!='message']
 # Original command bytes (outside message commands) must also match exactly.
 assert [l for l in src.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in dst.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in src.splitlines() if l.startswith('//')]==[l for l in dst.splitlines() if l.startswith('//')]
for data,pts,count in [(source,op,45),(patched,pp,76)]:
 txt=section(data,pts,caller)
 control=[]
 for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',txt):
  assert len(list(pat.finditer(txt[:m.start()])))==count
  control.append((m[1],json.loads(m[2])))
 assert control==[('params',{'randomFlg':False,'global':False,'parameter':{'StandardPlay':'=1'}}),('call',{'clearAfter':False,'id':mem})]
mode_condition={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mode_events=[]
for data,pts,end in [(source,op,41),(patched,pp,49)]:
 txt=section(data,pts,mem);ev=[]
 for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',txt):
  d=json.loads(m[2]) if m[2] else {}
  if m[1]=='if':assert d==mode_condition and type(d['query'][0]['value']) is int
  ev.append({'after_source_block':len(list(pat.finditer(txt[:m.start()]))),'command':m[1],'data':d})
 assert ev==[{'after_source_block':n,'command':c,'data':mode_condition if c=='if' else {}} for n in (0,end) for c in ('if','else','endif')]
 if data is source:mode_events=ev
record17={'caller':caller,'after_source_block':45,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem},'source_blocks':41,'mode_events':mode_events,'text_identical_in_both_modes':True,'next_scene':pm+'intro07','replay_is_not_narrative_flashback':True}
assert json.loads((mat/'mempart_017.json').read_text())==r['new_mempart']==record17

def traverse17(data,pts,key,state,parents=()):
 if key==pm+'intro11_CTRL':return
 assert key not in parents and key in keys17|{e['scene']+'_CTRL' for e in expected17}
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[]
 for _,c,d in sorted(ev):
  if c=='if':
   assert d==mode_condition
   stack.append(state['StandardPlay']==1)
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='params' and 'StandardPlay' in d.get('parameter',{}):
    assert d['parameter']=={'StandardPlay':'=1'};state['StandardPlay']=1
   elif c=='block':yield key,d,hits[d-1][0]
   elif c=='call':yield from traverse17(data,pts,d['id'],state,parents+(key,))
 assert not stack
sequence=[pm+'intro05',caller,mem,pm+'intro07',pm+'intro08',pm+'intro09',pm+'intro10']
for initial in (0,1):
 oldstate={'StandardPlay':initial};newstate={'StandardPlay':initial}
 oldflow=list(traverse17(source,op,pm+'intro05_CTRL',oldstate));newflow=list(traverse17(patched,pp,pm+'intro05_CTRL',newstate))
 assert oldstate==newstate=={'StandardPlay':1}
 assert len(oldflow)==293 and len(newflow)==410
 assert [(k,i) for k,i,t in oldflow]==[(k,i) for k in sequence for i in range(1,1+sum(row['scene']==k for row in rows))]
 expectedflow=[]
 for k,i,t in oldflow:
  expectedflow.extend((k,'\n'.join('\t'+line for line in page.splitlines())) for page in lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert [(k,t) for k,i,t in newflow]==expectedflow
 # Direct album replay does not apply the caller's StandardPlay assignment.
 assert len(list(traverse17(source,op,mem,{'StandardPlay':initial})))==41
 assert len(list(traverse17(patched,pp,mem,{'StandardPlay':initial})))==49

def mode_commands(text,value):
 stack=[];out=[]
 for c,d in commands(text):
  if c=='if':assert d==mode_condition;stack.append(value==1)
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack) and c!='message':out.append((c,d))
 assert not stack
 return out
for mode in (0,1):
 oldcmd=mode_commands(section(source,op,mem),mode)
 newcmd=mode_commands(section(patched,pp,mem),mode)
 assert oldcmd==newcmd
 fades=[d['time'] for c,d in newcmd if c=='alphafade']
 assert fades==([750,500,500,1000] if mode else [0,1000,500,500,1000,1000])
 assert ('sestop',{}) in newcmd if mode==0 else ('sestop',{}) not in newcmd
 assert visible(section(source,op,mem),{'StandardPlay':mode},'block')==list(range(1,42))
 assert visible(section(patched,pp,mem),{'StandardPlay':mode},'block')==list(range(1,50))
oldreader16=Path('LuckyDog_RU_016_reading.md').read_text()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 3 — день: вступление, часть 5')])==without_notes(oldreader16[oldreader16.index('## Сцена 01'):])
for a,b in zip([pm+'intro04']+sequence,sequence):
 last=max(i for k,i in lookup if k==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
assert 'Вложенный MemPart: непосредственное продолжение разговора, не флешбэк.' in reading
assert 'Смена точки зрения: Джулио после ухода остальных.' in reading
for key,bi,tokens,voice in [(pm+'intro05',23,['Vaffanculo'],'luchino_0082.mp3'),(caller,25,['Cavolo','Cazzo'],'luchino_0084.mp3'),(pm+'intro07',45,['Cavolo'],'luchino_0092.mp3')]:
 row=lookup[key,bi]
 assert row['speaker']=='Лукино' and row['voice']==voice and all(t in row['russian'] for t in tokens)
assert 'Попая' in lookup[pm+'intro07',22]['russian']
assert all('Гонсалес' in lookup[pm+'intro10',bi]['russian'] for bi in (10,21,47))
assert 'Счастливый пёс' in lookup[pm+'intro07',10]['russian']
assert 'как старший брат' in lookup[mem,35]['russian']
expected_named=[(pm+'intro09',10,'Надзиратель 11'),(pm+'intro10',21,'Заключённый 34'),(pm+'intro10',46,'Заключённый 37'),(pm+'intro10',54,'Заключённый 34'),(pm+'intro10',55,'Заключённый 37')]
assert [x for x in continuations if x[0] in keys17]==expected_named
assert (root/'README_RU.md').is_file()
assert (mat/'translation_reading.md').read_text()==reading
assert (mat/'translation_style.md').read_bytes()==Path('translation_work/translation_style.md').read_bytes()
assert (mat/'names_approved.tsv').read_bytes()==Path('translation_work/names_approved.tsv').read_bytes()
assert (mat/'italian_notes.md').read_bytes().startswith(Path('LuckyDog_RU_patch_016/materials/italian_notes.md').read_bytes())
assert 'Certo' in (mat/'italian_notes.md').read_text()
# Re-read every archive entry, not just its CRC.
archive=Path('LuckyDog_RU_patch_017.zip')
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
