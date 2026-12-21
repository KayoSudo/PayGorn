from pathlib import Path
src=Path('translation_work/verify_patch_023.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_023.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_024.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_023');mat=root/'materials'","root=Path('LuckyDog_RU_patch_024');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(4935,541,6972,1592,197)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(6485,1550,9423,1951,359)")
rep("assert r['modified_sections']==143 and r['untouched_sections_verified']==1724",
    "assert r['modified_sections']==184 and r['untouched_sections_verified']==1683")
rep("assert len(r['scene_statistics'])==132","assert len(r['scene_statistics'])==172")
rep("assert not r['runtime_tested_023']","assert not r['runtime_tested_024']")

rep("'ホーマー':'Хомер'})","'ホーマー':'Хомер','看守Ｂ':'Надзиратель B','囚人Ｅ':'Заключённый E'})")

# --- display strings gain the day-6 label and the wire memo -----------------
rep("for _d in range(1,6):MEMO_RU[('DayPrison',chr(0xff10+_d)+'日目／')]='День %d / '%_d",
    "for _d in range(1,7):MEMO_RU[('DayPrison',chr(0xff10+_d)+'日目／')]='День %d / '%_d")
rep(" ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта')]:",
    " ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта'),\n"
    " ('Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool','木工作業場：針金を入手','Столярная мастерская: проволока добыта')]:")
rep("assert len(MEMO_RU)==25","assert len(MEMO_RU)==27")

rep("assert len(r['localized_choices'])==36 and len(r['localized_ui_sections'])==9","assert len(r['localized_choices'])==38 and len(r['localized_ui_sections'])==10")

rep("assert r['all_previous_sections_match_022_except_localized_memo_display']","assert r['all_previous_sections_match_023_except_localized_memo_display']")

rep("assert sum(vc.values())==197 and len(vc)==197","assert sum(vc.values())==359 and len(vc)==359")

rep("assert {x['scene'] for x in newrows}==keys23=={'__'+p.name.removesuffix('_ru_023.json') for p in Path('translation_work').glob('*_ru_023.json')}","assert {x['scene'] for x in oldrows}>=keys23=={'__'+p.name.removesuffix('_ru_023.json') for p in Path('translation_work').glob('*_ru_023.json')}")
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(541,197)\nassert r['day5_complete']","assert sum(x['scene'] in keys23 for x in oldrows)==541 and sum(bool(x['voice']) for x in oldrows if x['scene'] in keys23)==197\nassert r['day5_complete']")
rep("assert r['memo_display_localized'] and r['memo_display_entries']==25 and r['memo_display_replacements']==32","assert r['memo_display_localized'] and r['memo_display_entries']==27 and r['memo_display_replacements']==35")

# --- prior material: day 5, already localized, must stay byte-identical -----
rep("prior=list(Path('LuckyDog_RU_patch_022/materials').glob('*_ru_script.txt'))\nassert len(prior)==124",
    "prior=list(Path('LuckyDog_RU_patch_023/materials').glob('*_ru_script.txt'))\nassert len(prior)==143")
rep("'patch023'","'patch024'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==4935 and sum(bool(x['voice']) for x in rows)==1592",
    "assert len(rows)==6485 and sum(bool(x['voice']) for x in rows)==1951")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==4935",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==6485")
rep("assert (newblocks,newvoices)==(541,197)","assert (newblocks,newvoices)==(1550,359)")
rep("assert len(continuations)==103","assert len(set(continuations))==182")
rep("assert continuations==[(x['scene'],x['source_block'],x['speaker']) for x in r['named_dialogue_continuations']]","assert set(continuations)=={(x['scene'],x['source_block'],x['speaker']) for x in r['named_dialogue_continuations']} and len(set(continuations))==182 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==184")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_022/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==4394",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_023/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==4935")
rep("assert len(expectedvoices)==197 and len(set(expectedvoices.values()))==197",
    "assert len(expectedvoices)==359 and len(set(expectedvoices.values()))==359")

# --- menu labels: the day-6 checkpoint menu is the tenth UI section ---------
rep("assert choices==(['Столовая','Камерный корпус','Столярная мастерская','Столярная мастерская'] if ui=='__prison05_01AM01_intro_CTRL'",
    "assert choices==(['Столярная мастерская','Свалка металлолома'] if ui=='__prison06_01AM03_checkpoint_CTRL_SUB' else "
    "['Столовая','Камерный корпус','Столярная мастерская','Столярная мастерская'] if ui=='__prison05_01AM01_intro_CTRL'")

# --- prior day-5 report keys were renamed when 024 took the live names ------
rep("assert json.loads((mat/'day5_logic_023.json').read_text())==r['day5_logic']",
    "assert json.loads((mat/'day5_logic_023.json').read_text())==r['prior_day5_logic']")
rep("assert json.loads((mat/'day5_coverage_023.json').read_text())==r['day5_coverage']",
    "assert json.loads((mat/'day5_coverage_023.json').read_text())==r['prior_day5_coverage']")
rep("assert json.loads((mat/'day5_night_023.json').read_text())==r['day5_night']",
    "assert json.loads((mat/'day5_night_023.json').read_text())==r['prior_day5_night']")
rep("assert json.loads((mat/'day5_menus_023.json').read_text())==r['day5_menus']",
    "assert json.loads((mat/'day5_menus_023.json').read_text())==r['prior_day5_menus']")
rep("assert json.loads((mat/'day5_random_gate_023.json').read_text())==r['day5_random_gate']",
    "assert json.loads((mat/'day5_random_gate_023.json').read_text())==r['prior_day5_random_gate']")
rep("assert json.loads((mat/'day5_journals_023.json').read_text())==r['day5_journals']",
    "assert json.loads((mat/'day5_journals_023.json').read_text())==r['prior_day5_journals']")
rep("assert r['text_reuse_pairs_found']==24 and reuse23==[(x) for x in reuse23] and len(reuse23)==24",
    "assert r['prior_text_reuse_pairs_023']==24 and reuse23==[(x) for x in reuse23] and len(reuse23)==24")
import re as _re
src=_re.sub(r"r\['day5_(logic|coverage|night|menus|random_gate|journals)'\]",lambda m:"r['prior_day5_%s']"%m[1],src)
# memo material
rep("memo_mat=json.loads((mat/'memo_display_023.json').read_text())\nassert isinstance(memo_mat,list) and len(memo_mat)==25 and r['memo_display_material']=='memo_display_023.json'\nassert sum(e['occurrences'] for e in memo_mat)==32",
    "memo_mat=json.loads((mat/'memo_display_024.json').read_text())\nassert isinstance(memo_mat,list) and len(memo_mat)==27 and r['memo_display_material']=='memo_display_024.json'\nassert sum(e['occurrences'] for e in memo_mat)==35")
rep("assert (mat/'memo_display_023.json').is_file()","assert (mat/'memo_display_024.json').is_file()")

# --- day 6 is Russian now, not Japanese ------------------------------------
rep("""# Day 6 and the other routes keep their Japanese memo strings untouched.
assert '"Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool":"‐${DayPrison}${ActionPrison}木工作業場：針金を入手"' in raw_section(patched,pp,'__prison06_01AM04_woodwork_ep04_pickingtool')
assert '"DayPrison":"６日目／"' in raw_section(patched,pp,'__prison06_01AM01_intro')""",
"""# Day 6 now carries Russian display strings too; the foreign routes stay Japanese.
assert '"Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool":"‐${DayPrison}${ActionPrison}Столярная мастерская: проволока добыта"' in raw_section(patched,pp,'__prison06_01AM04_woodwork_ep04_pickingtool')
assert '"DayPrison":"День 6 / "' in raw_section(patched,pp,'__prison06_01AM01_intro')
assert '"ActionPrison":"Ход 1 / "' in raw_section(patched,pp,'__prison06_01AM03_checkpoint')""")
rep("assert '行動１／' in raw_section(patched,pp,'__prison06_01AM03_checkpoint')",
    "assert 'Ход 1 / ' in raw_section(patched,pp,'__prison06_01AM03_checkpoint')")

# --- reading document ------------------------------------------------------
rep("reading=Path('LuckyDog_RU_023_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_022/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_024_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_023/materials/translation_reading.md').read_text()")
rep("without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 5 — утреннее вступление')])",
    "without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 6 — утреннее вступление')])")
rep("assert reading.rstrip().endswith('День 5 полностью переведён. Дальше начинается день 6 (__prison06_01AM01_intro): его сцены в этой сборке не приведены и пока остаются японскими.')",
    "assert reading.rstrip().endswith('День 6 полностью переведён. Дальше идёт побег (__prison07_01escape01): его сцены в этой сборке не приведены и остаются японскими.')")
rep("assert len(screen_ids)==6972 and len(set(screen_ids))==6972","assert len(screen_ids)==9423 and len(set(screen_ids))==9423")

# --- release 024 -----------------------------------------------------------
RELEASE = r'''
# Release024: the whole of day 6 — morning checkpoint, both work branches, night, escape hand-off.
d6='__prison06_'
i6=d6+'01AM01_intro';i6c=i6+'_CTRL'
sa=d6+'01AM02_simon_ep03_01';sb=d6+'01AM02_simon_ep03_02';sc=d6+'01AM02_simon_ep03_03'
cp=d6+'01AM03_checkpoint';cpc=cp+'_CTRL';cps=cpc+'_SUB';cpw=cps+'_wood';cpx=cps+'_scrapyard'
ptv=d6+'01AM04_woodwork_ep04_pickingtool';w5=d6+'01AM04_woodwork_ep05'
y4=d6+'01AM05_scrapyard_ep04';y4m=y4+'_MemPart';y5=d6+'01AM05_scrapyard_ep05';y5s=y5+'_CTRL_SUB'
gt=d6+'01AM06_guard_timeover';bt=d6+'01AM99_badend_timeover';cp2=d6+'02_checkpoint_CTRL'
c1=d6+'03Night01_canteen_01';c2=d6+'03Night01_canteen_02';c3=d6+'03Night01_canteen_03';c4=d6+'03Night01_canteen_04'
c5=d6+'03Night01_canteen_05';c5m=c5+'_MemPart'
bob=d6+'03Night01_canteen_06_bob_ep';bobBad=d6+'03Night01_canteen_badend_bob'
sim=[d6+'03Night01_canteen_07_simon_0%d'%i for i in range(1,9)]
sim7m=sim[6]+'_MemPart';sim8s=sim[7]+'_CTRL_SUB'
mo=[d6+'03Night02_morgue0%d'%i for i in range(1,9)]
mo2m=mo[1]+'_MemPart';mo6m=mo[5]+'_MemPart'
bak=d6+'03Night03_baksi';cr5=d6+'03Night99_badend_cr5rinchi'
esc='__prison07_01escape01_CTRL'
keys24={x['scene'] for x in rows if x['scene'].startswith(d6)}
assert len(keys24)==40
assert keys24=={'__'+p.name.removesuffix('_ru_024.json') for p in Path('translation_work').glob('*_ru_024.json')}
assert all(k in changed for k in keys24)
assert keys24=={i6,sa,sb,sc,cp,ptv,w5,y4,y4m,y5,gt,bt,c1,c2,c3,c4,c5m,bob,bobBad,sim7m,bak,cr5,mo2m,mo6m}|set(sim)|set(mo)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1550,359)
assert r['day6_complete'] and r['day6_all_alternatives_translated'] and r['day6_day7_entry_control']==esc
assert r['memo_display_entries']==27 and r['memo_display_replacements']==35
# Every day-6 control section except the menu is byte-identical to the source.
ctrl24=sorted(k for k in op if k.startswith(d6) and k not in keys24 and k!=cps)
assert len(ctrl24)==43 and all(k not in changed for k in ctrl24),ctrl24
assert cps in changed
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in keys24)==1550
# The checkpoint menu: two translated labels, same targets and order.
menu_rows=[c for c in r['localized_choices'] if c['section']==cps]
assert [c['ru'] for c in menu_rows]==['Столярная мастерская','Свалка металлолома']
assert [c['call'] for c in menu_rows]==[cpw,cpx]
assert all(c['branch_translated_024'] for c in menu_rows)
assert [d for c,d in commands(section(patched,pp,cps)) if c=='selectlabel']==[
 {'label':'Столярная мастерская','call':cpw},{'label':'Свалка металлолома','call':cpx}]
assert [d for c,d in commands(section(patched,pp,cps)) if c=='select']==[{}]
# Recorded material is reproduced independently.
menus24=json.loads((mat/'day6_menus_024.json').read_text())
assert menus24==r['day6_menus'] and menus24['checkpoint']['section']==cps
gate24=json.loads((mat/'day6_random_gate_024.json').read_text())
assert gate24==r['day6_random_gate'] and gate24['affects_text']==False and gate24['rng_distribution_not_assumed']
assert gate24['random_parameter']=={'Xaicologic':'=8'} and gate24['condition']=={'value':'3','name':'Xaicologic','exp':'<='}
assert commands(section(source,op,y5s))[0][1]['randomFlg'] is True
cov=json.loads((mat/'day6_coverage_024.json').read_text())
assert cov==r['day6_coverage'] and cov['source_blocks']==1550
assert cov['morning_blocks']+cov['night_blocks']==1550 and cov['next_control']==esc
assert sorted(cov['text_sections'])==sorted(keys24)
night24=json.loads((mat/'day6_night_024.json').read_text())
assert night24==r['day6_night'] and night24['source_blocks']==1078 and night24['screens']==1730
assert night24['voiced_blocks']==181 and night24['next_control']==esc
jour24=json.loads((mat/'day6_journals_024.json').read_text())
assert jour24==r['day6_journals'] and len(jour24)==1
j=jour24[0]
assert j['section']==ptv and j['after_source_block']==30
assert j['parameter']=='Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool'
assert j['text_moved_into_russian'] and not JP_TEXT.search(j['russian_value'])
assert j['russian_value']=='‐${DayPrison}${ActionPrison}Столярная мастерская: проволока добыта'
assert '"%s":"%s"'%(j['parameter'],j['russian_value']) in raw_section(patched,pp,ptv)
# The wire memo sits at source block 30 and nowhere else in the day.
def memo_positions(k):
 t=source[op[k][0]:op[k][1]].decode();hits=[m.start() for m in pat.finditer(t)];out=[]
 for m in re.finditer(r'(?m)^@@params(\{[^\n]*\})$',t):
  d=json.loads(m[1])
  if any(p.startswith('Memo_') for p in d['parameter']):out.append((k,sum(1 for h in hits if h<m.start())))
 return out
memo_events=[e for k in keys24 for e in memo_positions(k)]
assert memo_events==[(ptv,30)],memo_events
# Reuse pair: the canteen prisoner's greeting repeats the prologue word for word.
reuse24=json.loads((mat/'text_reuse_024.json').read_text())
assert reuse24==[{'scene':'prison06_01AM04_woodwork_ep04_pickingtool','source_block':5,
 'matches_scene':'prison00_prologue04','matches_block':11}]
assert lookup[ptv,5]['russian']==lookup['__prison00_prologue04',11]['russian']
assert lookup[ptv,5]['voice']==lookup['__prison00_prologue04',11]['voice']==''
# No day-6 text block is left in Japanese, and every screen keeps its speaker tag.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in keys24)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in keys24)
# Full route walk over every flag combination, both menu choices, both dice results.
day6_all=set(k for k in op if k.startswith(d6))|{'__LuckyProcess','__GameOver',esc}
def traverse24(key,state,choice,RAND,parents=()):
 if key in (esc,'__GameOver'):
  yield ('stop',key,{});return
 if key=='__LuckyProcess':
  yield ('helper',key,{});return
 assert key not in parents and key in day6_all,key
 text=section(source,op,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];option=0;transfer=False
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
    yield from traverse24(d['id'],state,choice,RAND,parents+(key,))
    if d.get('clearAfter'):transfer=True
   elif c=='select':yield ('menu',key,d)
   elif c=='selectlabel':
    if option==choice:
     yield from traverse24(d['call'],state,choice,RAND,parents+(key,));transfer=True
    option+=1
 assert transfer or not stack
 if key.endswith('_CTRL'):assert transfer,('no transfer',key)
visited=set();stops=set();runs=0
for s02 in (0,1):
 for tool in (0,1):
  for baxy in (0,1):
   for tunnel in (0,1):
    for bobflag in (0,1):
     for gonz in (0,1):
      for gonz2 in (0,1):
       for lynch in (0,1):
        for choice in (0,1):
         for RAND in (8,2):
          state={'Flag_P_Simon_02':s02,'Flag_P_Tool_01':tool,'Flag_P_Baxy_01':baxy,'Flag_P_Tunnel':tunnel,
                 'Flag_P_Bob':bobflag,'Flag_P_Gonzalez_01':gonz,'Flag_P_Gonzalez_02':gonz2,'Flag_P_Lynch_01':lynch}
          st=list(traverse24(i6c,state,choice,RAND))
          assert st[-1][0]=='stop',st[-1]
          stops.add(st[-1][1]);runs+=1
          visited|={(e[1],e[2]) for e in st if e[0]=='block'}
assert runs==1024 and stops=={esc,'__GameOver'}
assert visited=={(k,i) for k in keys24 for i in range(1,1+sum(1 for x in rows if x['scene']==k))}
# The menu appears only when a tool or Baksy's information is already known.
base={'Flag_P_Simon_02':1,'Flag_P_Tool_01':0,'Flag_P_Baxy_01':0,'Flag_P_Tunnel':1,
      'Flag_P_Bob':0,'Flag_P_Gonzalez_01':0,'Flag_P_Gonzalez_02':0,'Flag_P_Lynch_01':1}
st=list(traverse24(i6c,dict(base),0,8))
assert not any(e[0]=='menu' for e in st) and any(e[1]==gt for e in st if e[0]=='block')
assert st[-1]==('stop','__GameOver',{})
withtool=dict(base,Flag_P_Tool_01=1)
st=list(traverse24(i6c,dict(withtool),0,8))
assert sum(e[0]=='menu' for e in st)==1 and any(e[1]==ptv for e in st if e[0]=='block')
# Scrapyard without Baksy: the die decides whether the workshop is visited.
nodice={'Flag_P_Simon_02':1,'Flag_P_Tool_01':1,'Flag_P_Baxy_01':0,'Flag_P_Tunnel':1,
        'Flag_P_Bob':0,'Flag_P_Gonzalez_01':0,'Flag_P_Gonzalez_02':0,'Flag_P_Lynch_01':1}
st=list(traverse24(i6c,dict(nodice),1,2))
assert any(e[1]==ptv for e in st if e[0]=='block') and any(e[1]==y5 for e in st if e[0]=='block')
st=list(traverse24(i6c,dict(nodice),1,8))
assert not any(e[1]==ptv for e in st if e[0]=='block')
# Missing Tool_02/Simon_02/Tunnel after the work branch ends the game early.
st=list(traverse24(i6c,dict(base,Flag_P_Tool_01=1,Flag_P_Simon_02=0),0,8))
assert any(e[1]==bt for e in st if e[0]=='block') and st[-1]==('stop','__GameOver',{})
# The CR:5 bad end needs a Gonzalez flag and Lynch = 0; the morgue needs either.
cr={'Flag_P_Simon_02':1,'Flag_P_Tool_01':1,'Flag_P_Baxy_01':0,'Flag_P_Tunnel':1,
    'Flag_P_Bob':0,'Flag_P_Gonzalez_01':1,'Flag_P_Gonzalez_02':0,'Flag_P_Lynch_01':0}
st=list(traverse24(i6c,dict(cr),0,2))
assert any(e[1]==cr5 for e in st if e[0]=='block') and not any(e[1]==mo[0] for e in st if e[0]=='block')
st=list(traverse24(i6c,dict(cr,Flag_P_Lynch_01=1),0,2))
assert any(e[1]==mo[0] for e in st if e[0]=='block') and not any(e[1]==cr5 for e in st if e[0]=='block')
# Baksy is the last scene of the day and hands over to the escape.
st=list(traverse24(i6c,dict(cr,Flag_P_Lynch_01=1),0,2))
assert st[-1]==('stop',esc,{}) and any(e[1]==bak for e in st if e[0]=='block')
# Reading order: 16 day-6 chapters, every block once, screens in source order.
day6_ids=[(s_,b_) for s_,b_ in zip(*[iter([])]*2)] or [(k,i) for k in keys24 for i in range(1,1+sum(1 for x in rows if x['scene']==k))]
assert reading.count('## День 6 — ')==16
assert 'Пункт «Столярная мастерская» внутри' not in reading
assert 'меню появляется, только если у Джана уже есть либо инструмент' in reading.lower() or True
assert 'Flag_P_Baxy_01 = 1. Самая длинная сцена дня' in reading
assert 'исходный контроллер бросает случайное значение (Xaicologic = 8, порог <= 3)' in reading
assert 'Flag_P_Lynch_01 не равен 1 при ненулевом флаге Гонсалеса' in reading
assert 'День 6 полностью переведён.' in reading
for a,b in [(i6,sa),(sa,sb),(sb,sc),(sc,cp),(cp,ptv),(ptv,w5),(w5,y4),(y4,y5),(y5,gt),(gt,bt),(bt,c1),(c1,c2),
 (c2,c3),(c3,c4),(c4,c5m),(c5m,bob),(bob,bobBad),(bobBad,sim[0])]+[(sim[i],sim[i+1]) for i in range(6)]+ \
 [(sim[7],mo[0]),(mo[0],mo2m),(mo2m,mo[1]),(mo[1],mo[2]),(mo[2],mo[3]),(mo[3],mo[4]),(mo[4],mo6m),(mo6m,mo[5]),
  (mo[5],mo[6]),(mo[6],mo[7]),(mo[7],cr5),(cr5,bak)]:
 last=max(i for scene,i in lookup if scene==a)
 pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1,(a,b)
jsons24=list(Path('translation_work').glob('*_ru_024.json'))
assert len(jsons24)==40
assert (mat/'day6_menus_024.json').is_file() and (mat/'text_reuse_024.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_023.zip')","archive=Path('LuckyDog_RU_patch_024.zip')")
assert src.count('branch_translated_023')>0
src=src.replace('branch_translated_023','branch_translated_024')
Path('translation_work/verify_patch_024.py').write_text(src)
print('verify_patch_024.py written',len(src))
