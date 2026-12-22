from pathlib import Path
src=Path('translation_work/verify_patch_024.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_024.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_025.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_024');mat=root/'materials'","root=Path('LuckyDog_RU_patch_025');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(6485,1550,9423,1951,359)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(7914,1429,12159,2549,598)")
rep("assert r['modified_sections']==184 and r['untouched_sections_verified']==1683",
    "assert r['modified_sections']==224 and r['untouched_sections_verified']==1643")
rep("assert len(r['scene_statistics'])==172","assert len(r['scene_statistics'])==212")
rep("assert not r['runtime_tested_024']","assert not r['runtime_tested_025']")

# --- speaker names used on day 7 and in the afterstory ----------------------
rep("names.update({'ゴンザレス':'Гонсалес','ボブ':'Боб','バクシー':'Бакши'})",
    "names.update({'ゴンザレス':'Гонсалес','ボブ':'Боб','バクシー':'Бакши'})\n"
    "names.update({'看守Ｃ':'Надзиратель C','看守Ｄ':'Надзиратель D','看守Ｅ':'Надзиратель E','看守Ｆ':'Надзиратель F','看守Ｇ':'Надзиратель G','看守Ｈ':'Надзиратель H','囚人たち':'Заключённые','トラック運転手':'Водитель','ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})")

rep("assert r['all_previous_sections_match_023_except_localized_memo_display']",
    "assert r['all_previous_sections_match_024_except_localized_memo_display']")
rep("assert sum(vc.values())==359 and len(vc)==359","assert sum(vc.values())==598 and len(vc)==598")

# --- prior material: day 6, already localized, must stay byte-identical -----
rep("prior=list(Path('LuckyDog_RU_patch_023/materials').glob('*_ru_script.txt'))\nassert len(prior)==143",
    "prior=list(Path('LuckyDog_RU_patch_024/materials').glob('*_ru_script.txt'))\nassert len(prior)==184")
rep("'patch024'","'patch025'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==6485 and sum(bool(x['voice']) for x in rows)==1951",
    "assert len(rows)==7914 and sum(bool(x['voice']) for x in rows)==2549")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==6485",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==7914")
rep("assert (newblocks,newvoices)==(1550,359)","assert (newblocks,newvoices)==(1429,598)")
rep("and len(set(continuations))==182 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==184",
    "and len(set(continuations))==239 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==274")
rep("assert len(set(continuations))==182","assert len(set(continuations))==239")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_023/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==4935",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_024/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==6485")
rep("assert len(expectedvoices)==359 and len(set(expectedvoices.values()))==359",
    "assert len(expectedvoices)==598 and len(set(expectedvoices.values()))==598")

# --- day-6 report keys were renamed when 025 took the live names ------------
for k in ('menus','coverage','night','random_gate','journal'):
    pass
import re as _re
src=_re.sub(r"r\['day6_(menus|coverage|night|random_gate|journals)'\]",lambda m:"r['prior_day6_%s']"%m[1],src)

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_024_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_023/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_025_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_024/materials/translation_reading.md').read_text()")
rep("without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 6 — утреннее вступление')])",
    "without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 7 — побег: вступление')])")
rep("assert reading.rstrip().endswith('День 6 полностью переведён. Дальше идёт побег (__prison07_01escape01): его сцены в этой сборке не приведены и остаются японскими.')",
    "assert reading.rstrip().endswith('День 7 переведён полностью. Эпилог Бернардо переведён до сцены 004 включительно; as01_bernardo_005 и дальше остаются японскими и в этой сборке не приведены.')")
rep("assert 'День 6 полностью переведён.' in reading","assert 'День 7 переведён полностью.' in reading")
rep("assert len(screen_ids)==9423 and len(set(screen_ids))==9423",
    "assert len(screen_ids)==12159 and len(set(screen_ids))==12159")

# --- report counters inside the day-6 release block -------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1550,359)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1429,598)")

# --- release 025: the escape plus the first afterstory scenes ---------------
RELEASE = r'''
# Release025: day 7 — the escape — and the first four afterstory scenes.
d7='__prison07_01escape'
e=lambda n:d7+'%02d'%n
em=lambda n:e(n)+'_MemPart'
bad=d7+'99_badend_hit'
a1=lambda n:'__as01_bernardo_%03d'%n
keys25={x['scene'] for x in rows if x['scene'].startswith('__prison07_') or x['scene'].startswith('__as01_bernardo_')}
assert len(keys25)==40
assert keys25=={'__'+p.name.removesuffix('_ru_025.json') for p in Path('translation_work').glob('*_ru_025.json')}
assert all(k in changed for k in keys25)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1429,598)
assert r['day7_complete'] and r['day7_all_alternatives_translated'] and r['day7_bad_ends']==[bad]
assert r['as01_afterstory_sections']==4 and not r['as01_afterstory_complete'] and r['as01_next_untranslated']=='__as01_bernardo_005'
# Every day-7 control section and the four afterstory controllers stay byte-identical.
d7all={k for k in op if k.startswith('__prison07_')}
ctrl25=sorted(k for k in d7all if k not in keys25)
assert len(ctrl25)==33 and all(k not in changed for k in ctrl25),ctrl25
a1ctrl=['__as01_bernardo_00%d_CTRL'%i for i in range(1,5)]
assert all(k in op and k not in changed for k in a1ctrl)
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in keys25)==1429
def cmds25(k):return commands(section(source,op,k))
assert cmds25(e(30)+'_CTRL')==[('params',{'randomFlg':False,'parameter':{'DebugIDView':'prison07_01escape30'},'global':False}),
 ('call',{'clearAfter':False,'id':e(30)}),('call',{'clearAfter':True,'id':'__prison99_clear_CTRL'})]
assert cmds25(e(22)+'_CTRL_SUB02')[0]==('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False})
assert cmds25(bad+'_CTRL')[-1]==('call',{'clearAfter':True,'id':'__GameOver'})
assert cmds25(a1(1)+'_CTRL')[0]==('params',{'parameter':{'RouteName':'ベルナルド：アフター'},'global':False})
assert cmds25(a1(1)+'_CTRL')[-1]==('call',{'clearAfter':True,'id':a1(2)+'_CTRL'})
# Recorded material is reproduced independently.
cov25=json.loads((mat/'day7_coverage_025.json').read_text())
assert cov25==r['day7_coverage'] and cov25['source_blocks']==1243 and cov25['next_control']=='__prison99_clear_CTRL'
assert sorted(cov25['text_sections'])==sorted(k for k in keys25 if k.startswith('__prison07_'))
assert cov25['mem_part_call_positions']=={'__prison07_01escape04':16,'__prison07_01escape10':0,
 '__prison07_01escape14':25,'__prison07_01escape21':19,'__prison07_01escape23':0}
gate25=json.loads((mat/'day7_random_gate_025.json').read_text())
assert gate25==r['day7_random_gate'] and gate25['affects_text']==False and gate25['rng_distribution_not_assumed']
assert gate25['random_parameter']=={'Xaicologic':'=8'} and gate25['condition']=={'value':'3','name':'Xaicologic','exp':'<='}
assert gate25['section']==e(22)+'_CTRL_SUB02' and gate25['other_branch']==bad+'_CTRL'
logic25=json.loads((mat/'day7_logic_025.json').read_text())
assert logic25==r['day7_logic'] and logic25['day7_entry_control']==e(1)+'_CTRL' and logic25['badend_entry']==bad+'_CTRL'
assert logic25['as01_entry_control']==a1(1)+'_CTRL' and logic25['luck_helper_not_executed']
as01c=json.loads((mat/'as01_coverage_025.json').read_text())
assert as01c['source_blocks']==186 and not as01c['complete'] and as01c['next_untranslated']=='__as01_bernardo_005'
assert as01c['route_name']=='ベルナルド：アフター' and not as01c['route_name_localized']
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in keys25)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in keys25)
# Full route walk over both Baksy flags and both dice results.
day7_all=d7all|{'__prison99_clear_CTRL','__GameOver'}
def traverse25(key,state,RAND,parents=()):
 if key in ('__prison99_clear_CTRL','__GameOver'):
  yield ('stop',key,{});return
 assert key not in parents and key in day7_all,key
 text=section(source,op,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];transfer=False
 for _,c,d in sorted(ev):
  if transfer:continue
  if c=='if':
   checks=[]
   for q in d['query']:
    if q['exp']=='==':checks.append(str(state.get(q['name'],0))==str(q['value']))
    else:
     assert q['exp']=='<=' and q['name']=='Xaicologic';checks.append(RAND<=int(q['value']))
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d)
   elif c=='params':
    yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name=='Xaicologic':state[name]=RAND
     elif isinstance(value,str) and value.startswith('='):state[name]=int(value[1:])
   elif c=='call':
    yield from traverse25(d['id'],state,RAND,parents+(key,))
    if d.get('clearAfter'):transfer=True
   elif c in ('select','selectlabel'):raise AssertionError(('unexpected menu',key))
 assert transfer or not stack
 if key.endswith('_CTRL'):assert transfer,('no transfer',key)
visited=set();stops=set();runs=0
for b1 in (0,1):
 for b2 in (0,1):
  for RAND in (8,2):
   st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':b1,'Flag_P_Baxy_02':b2},RAND))
   assert st[-1][0]=='stop',st[-1]
   stops.add(st[-1][1]);runs+=1
   visited|={(x[1],x[2]) for x in st if x[0]=='block'}
assert runs==8 and stops=={'__prison99_clear_CTRL','__GameOver'}
assert visited=={(k,i) for k in keys25 if k.startswith('__prison07_') for i in range(1,1+sum(1 for x in rows if x['scene']==k))}
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':1,'Flag_P_Baxy_02':0},8))
assert st[-1]==('stop','__prison99_clear_CTRL',{}) and not any(x[1]==bad for x in st if x[0]=='block')
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':0,'Flag_P_Baxy_02':1},2))
assert st[-1]==('stop','__prison99_clear_CTRL',{})
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':0,'Flag_P_Baxy_02':1},8))
assert st[-1]==('stop','__GameOver',{}) and any(x[1]==bad for x in st if x[0]=='block')
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':0,'Flag_P_Baxy_02':0},2))
assert st[-1]==('stop','__GameOver',{}) and any(x[1]==bad for x in st if x[0]=='block')
# The afterstory chain is linear: 001 → 002 → 003 → 004 → 005 (005 untranslated).
a1all={a1(i)+'_CTRL' for i in range(1,6)}
bodies_a1=[];key=a1(1)+'_CTRL'
while key in a1all and key!=a1(5)+'_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies_a1.append(bd[0]);key=nx[0]
assert bodies_a1==[a1(i) for i in range(1,5)] and key==a1(5)+'_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies_a1)==186
# Reading document: eight escape chapters, four afterstory chapters, exact tail.
assert reading.count('## День 7 — ')==8
assert reading.count('## Эпилог Бернардо — ')==4
assert 'контроллер ветвится по флагам Бакши' in reading
assert 'случайное значение (Xaicologic = 8, порог <= 3)' in reading
assert 'В двадцать третьей сцене воспоминание вызывается до первого блока тела.' in reading
assert 'as01_bernardo_005 и дальше остаются японскими' in reading
# Reading chain: consecutive sections meet screen to screen, MemParts at their call position.
mhosts={e(4):16,e(10):0,e(14):25,e(21):19,e(23):0}
def pages_of(k,i):return len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
def scr_first(k):
 if mhosts.get(k)==0:return (k+'_MemPart',1,1)
 return (k,1,1)
def scr_last(k):
 last=max(i for scene,i in lookup if scene==k)
 if mhosts.get(k)==last:
  m=k+'_MemPart';mlast=max(i for scene,i in lookup if scene==m)
  return (m,mlast,pages_of(m,mlast))
 return (k,last,pages_of(k,last))
seq25=[e(n) for n in range(1,23)]+[bad]+[e(n) for n in range(23,31)]+[a1(n) for n in range(1,5)]
for x,y in zip(seq25,seq25[1:]):
 assert screen_ids.index(scr_first(y))==screen_ids.index(scr_last(x))+1,(x,y)
jsons25=list(Path('translation_work').glob('*_ru_025.json'))
assert len(jsons25)==40
assert (mat/'day7_coverage_025.json').is_file() and (mat/'day7_logic_025.json').is_file()
assert (mat/'day7_random_gate_025.json').is_file() and (mat/'as01_coverage_025.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_024.zip')","archive=Path('LuckyDog_RU_patch_025.zip')")
assert src.count('branch_translated_024')>0
src=src.replace('branch_translated_024','branch_translated_025')
Path('translation_work/verify_patch_025.py').write_text(src)
print('verify_patch_025.py written',len(src))
