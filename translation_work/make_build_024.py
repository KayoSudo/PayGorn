from pathlib import Path
src=Path('translation_work/build_patch_023.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

NEW024_KEYS=['01AM01_intro','01AM02_simon_ep03_01','01AM02_simon_ep03_02','01AM02_simon_ep03_03','01AM03_checkpoint',
 '01AM04_woodwork_ep04_pickingtool','01AM04_woodwork_ep05','01AM05_scrapyard_ep04','01AM05_scrapyard_ep04_MemPart',
 '01AM05_scrapyard_ep05','01AM06_guard_timeover','01AM99_badend_timeover','03Night01_canteen_01','03Night01_canteen_02',
 '03Night01_canteen_03','03Night01_canteen_04','03Night01_canteen_05_MemPart','03Night01_canteen_06_bob_ep',
 '03Night01_canteen_badend_bob']+['03Night01_canteen_07_simon_0%d'%i for i in range(1,9)]+['03Night01_canteen_07_simon_07_MemPart']+ \
 ['03Night02_morgue0%d'%i for i in range(1,9)]+['03Night02_morgue02_MemPart','03Night02_morgue06_MemPart','03Night03_baksi','03Night99_badend_cr5rinchi']
assert len(NEW024_KEYS)==40
assert len(set(NEW024_KEYS))==40
NEW024_REPR=('['+', '.join(repr('prison06_'+k) for k in NEW024_KEYS)+']')
for k in NEW024_KEYS:
    assert (Path('translation_work')/('prison06_'+k+'_ru_024.json')).is_file(),k

# --- scene registration and output identity ---------------------------------
rep("for stem in NEW023:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_023.json')",
    "for stem in NEW023:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_023.json')\n"
    "NEW024="+NEW024_REPR+"\n"
    "for stem in NEW024:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_024.json')")
rep("OUT=Path('LuckyDog_RU_patch_023')","OUT=Path('LuckyDog_RU_patch_024')")

# --- speaker labels that first appear on day 6 ------------------------------
rep("label_map['囚人Ｄ']='Заключённый D'",
    "label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(58,69)})\n"
    "label_map['囚人Ｅ']='Заключённый E'\n"
    "label_map['囚人Ｄ']='Заключённый D'")

rep("label_map['囚人Ｄ']='Заключённый D'", "label_map['囚人Ｄ']='Заключённый D'\nlabel_map['看守Ｂ']='Надзиратель B'")

# --- player-facing display strings: day 6 label and the wire memo -----------
rep("for _day in range(1,6):","for _day in range(1,7):")
rep(" ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта')]:",
    " ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта'),\n"
    " ('Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool','木工作業場：針金を入手','Столярная мастерская: проволока добыта')]:")
rep("assert len(DISPLAY)==25","assert len(DISPLAY)==27")

# --- the day-6 checkpoint menu becomes a localized UI section ---------------
rep(",'__prison05_01AM01_intro_CTRL','__prison05_02PM01_intro_CTRL']",
    ",'__prison05_01AM01_intro_CTRL','__prison05_02PM01_intro_CTRL','__prison06_01AM03_checkpoint_CTRL_SUB']")
rep(",8:['Столовая','Столярная мастерская','Свалка металлолома']}",
    ",8:['Столовая','Столярная мастерская','Свалка металлолома'],"
    "9:['Столярная мастерская','Свалка металлолома']}")
rep(" complete['__prison05_01AM04_woodwork_ep03_on_CTRL']=['__prison05_01AM04_woodwork_ep03_on']",
    " complete['__prison05_01AM04_woodwork_ep03_on_CTRL']=['__prison05_01AM04_woodwork_ep03_on']\n"
    " complete['__prison06_01AM03_checkpoint_CTRL_SUB_wood']=['__prison06_01AM04_woodwork_ep04_pickingtool','__prison06_01AM04_woodwork_ep05']\n"
    " complete['__prison06_01AM03_checkpoint_CTRL_SUB_scrapyard']=['__prison06_01AM05_scrapyard_ep04','__prison06_01AM05_scrapyard_ep05']")

# --- day-5 material is preserved byte for byte, display strings included ----
rep("""previous_files=list(Path('LuckyDog_RU_patch_021/materials').glob('*_ru_script.txt'))
assert len(previous_files)==118
for p in previous_files:
 key='__'+p.name.removesuffix('_ru_script.txt')
 assert display_unlocalize(new_scenes[key]).encode('utf8')==p.read_bytes(),('Changed previous section',key)""",
"""previous_files=list(Path('LuckyDog_RU_patch_023/materials').glob('*_ru_script.txt'))
assert len(previous_files)==143
def _prior_text(key):
 if key in new_scenes:return new_scenes[key]
 a,z=points[key];return display_localize(orig[a:z].decode('utf8'),key)
for p in previous_files:
 key='__'+p.name.removesuffix('_ru_script.txt')
 assert _prior_text(key).encode('utf8')==p.read_bytes(),('Changed previous section',key)
# The checkpoint was display-only in 023 and is a translated body here; the
# Japanese text of every 022 section is still reproduced exactly.
prior22=list(Path('LuckyDog_RU_patch_022/materials').glob('*_ru_script.txt'))
assert len(prior22)==124
for p in prior22:
 key='__'+p.name.removesuffix('_ru_script.txt')
 assert display_unlocalize(_prior_text(key)).encode('utf8')==p.read_bytes(),('Changed 022 section',key)""")

# --- display-only sections: day 6 no longer keeps Japanese there ------------
rep("""assert all_display_only==['__prison04_02PM01_intro','__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON','__prison06_01AM03_checkpoint'],all_display_only
# Day 6 still stays fully Japanese; its checkpoint keeps the Japanese action label.
display_only.pop('__prison06_01AM03_checkpoint')""",
"""assert all_display_only==['__prison04_02PM01_intro','__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON'],all_display_only""")

# --- report identity --------------------------------------------------------
rep("'patch':'023'","'patch':'024'")
rep("'new_source_blocks':541","'new_source_blocks':1550")
rep("'new_voiced_blocks':197","'new_voiced_blocks':359")
rep("'revision_of':'022'","'revision_of':'023'")
rep("'all_previous_sections_match_022_except_localized_memo_display'","'all_previous_sections_match_023_except_localized_memo_display'")
rep("'runtime_tested_023':False","'runtime_tested_024':False")
rep("'patch023':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch024':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_023')==7
src=src.replace('branch_translated_023','branch_translated_024')

# --- memo material ----------------------------------------------------------
rep("assert len(memo_display)==25","assert len(memo_display)==27")
rep("assert sum(e['occurrences'] for e in memo_display)==32","assert sum(e['occurrences'] for e in memo_display)==35")
rep("('memo_display_023',memo_display)","('memo_display_024',memo_display)")
rep("'memo_display_material':'memo_display_023.json'","'memo_display_material':'memo_display_024.json'")

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==4935","assert len(flat)==len(table)==6485")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==1592","assert sum(s['voiced_blocks'] for s in scene_stats)==1951")

# --- release 024 ------------------------------------------------------------
RELEASE = r'''
# Release024: the whole of day 6 — morning, both work branches, night and the escape hand-off.
d6='__prison06_'
i6=d6+'01AM01_intro';i6c=i6+'_CTRL'
sa=d6+'01AM02_simon_ep03_01';sb=d6+'01AM02_simon_ep03_02';sc=d6+'01AM02_simon_ep03_03'
cp=d6+'01AM03_checkpoint';cpc=cp+'_CTRL';cps=cpc+'_SUB';cpw=cps+'_wood';cpx=cps+'_scrapyard'
pt=d6+'01AM04_woodwork_ep04_pickingtool';w5=d6+'01AM04_woodwork_ep05'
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
keys24={'__'+k for k in NEW024}
assert len(keys24)==40
assert keys24=={i6,sa,sb,sc,cp,pt,w5,y4,y4m,y5,gt,bt,c1,c2,c3,c4,c5m,bob,bobBad,sim7m,bak,cr5,mo2m,mo6m}|set(sim)|set(mo)
all_d6={k for k,(a,z) in points.items() if k.startswith(d6) and pattern.search(orig[a:z].decode())}
assert all_d6==keys24
assert not (all_d6 & {k for k in new_scenes if k.startswith('__prison0') and k not in keys24})
def blocks24(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks24(k) for k in keys24)==1550
assert sum(len(translations[k]) for k in keys24)==1550
assert sum(sum(map(len,translations[k])) for k in keys24)==2451
assert sum(1 for s in scene_stats if s['scene'] in keys24)==40
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys24)==359
assert sum(s['added_unvoiced_pages'] for s in scene_stats if s['scene'] in keys24)==901
def source_commands24(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
def debug24(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
qsim={'query':[{'value':1,'name':'Flag_P_Simon_02','exp':'=='}],'type':'or'}
qtool={'query':[{'value':1,'name':'Flag_P_Tool_01','exp':'=='}],'type':'or'}
qbaxy={'query':[{'value':1,'name':'Flag_P_Baxy_01','exp':'=='}],'type':'or'}
qcp={'query':[{'value':'1','name':'Flag_P_Tool_01','exp':'=='},{'value':'1','name':'Flag_P_Baxy_01','exp':'=='}],'type':'or'}
qready={'query':[{'value':'1','name':'Flag_P_Tool_02','exp':'=='},{'value':'1','name':'Flag_P_Simon_02','exp':'=='},{'value':'1','name':'Flag_P_Tunnel','exp':'=='}],'type':'and'}
qplain={'query':[{'value':'0','name':'Flag_P_Bob','exp':'=='},{'value':'0','name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'and'}
qbob={'query':[{'value':'0','name':'Flag_P_Bob','exp':'=='},{'value':'1','name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'and'}
qmorgue={'query':[{'value':'0','name':'Flag_P_Gonzalez_01','exp':'=='},{'value':'0','name':'Flag_P_Gonzalez_02','exp':'=='}],'type':'and'}
qlynch={'query':[{'value':1,'name':'Flag_P_Lynch_01','exp':'=='}],'type':'or'}
def chain24(key,nxt):return [debug24(key),('call',{'clearAfter':False,'id':key}),('call',{'clearAfter':True,'id':nxt})]
expect24={}
expect24[i6c]=[debug24(i6),('call',{'clearAfter':False,'id':i6}),('if',qsim),
 ('call',{'id':sa+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':cpc,'clearAfter':True}),('endif',{})]
expect24[sa+'_CTRL']=chain24(sa,sb+'_CTRL');expect24[sb+'_CTRL']=chain24(sb,sc+'_CTRL');expect24[sc+'_CTRL']=chain24(sc,cpc)
expect24[cpc]=[debug24(cp),('if',qcp),('call',{'id':cps,'clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':gt+'_CTRL'}),('endif',{})]
expect24[cps]=[('call',{'clearAfter':False,'id':cp}),('select',{}),
 ('selectlabel',{'label':'木工作業場','call':cpw}),('selectlabel',{'label':'スクラップ置場','call':cpx}),('endselect',{})]
expect24[cpw]=[('if',qtool),('call',{'id':pt+'_CTRL','clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':w5+'_CTRL'}),('endif',{})]
expect24[cpx]=[('if',qbaxy),('call',{'id':y4+'_CTRL','clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':y5+'_CTRL'}),('endif',{})]
expect24[pt+'_CTRL']=[debug24(pt),('params',{'randomFlg':False,'parameter':{'Flag_P_Tool_02':'=1'},'global':False}),
 ('call',{'clearAfter':False,'id':pt}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),
 ('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':cp2})]
expect24[w5+'_CTRL']=chain24(w5,cp2);expect24[y4+'_CTRL']=chain24(y4,cp2)
expect24[y5+'_CTRL']=[debug24(y5),('call',{'clearAfter':False,'id':y5}),('if',qtool),
 ('call',{'id':y5s,'clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':cp2}),('endif',{})]
expect24[y5s]=[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',{'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}),
 ('call',{'id':pt+'_CTRL','clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':cp2}),('endif',{})]
expect24[gt+'_CTRL']=chain24(gt,bt+'_CTRL')
expect24[bt+'_CTRL']=chain24(bt,'__GameOver')
expect24[cp2]=[('params',{'randomFlg':False,'parameter':{'DebugIDView':'prison06_02_checkpoint'},'global':False}),
 ('call',{'clearAfter':False,'id':'__prison06_02_checkpoint'}),('if',qready),
 ('call',{'clearAfter':True,'id':c1+'_CTRL'}),('else',{}),('call',{'clearAfter':True,'id':bt+'_CTRL'}),('endif',{})]
for a,b in [(c1,c2),(c2,c3),(c3,c4)]:expect24[a+'_CTRL']=chain24(a,b+'_CTRL')
expect24[c4+'_CTRL']=chain24(c4,c5+'_CTRL')
expect24[c5+'_CTRL']=[debug24(c5),('call',{'clearAfter':False,'id':c5}),('if',qplain),
 ('call',{'clearAfter':True,'id':sim[0]+'_CTRL'}),('endif',{}),('if',qbob),
 ('call',{'clearAfter':True,'id':bob+'_CTRL'}),('else',{}),('call',{'clearAfter':True,'id':bobBad+'_CTRL'}),('endif',{})]
expect24[bob+'_CTRL']=chain24(bob,sim[0]+'_CTRL')
expect24[bobBad+'_CTRL']=chain24(bobBad,'__GameOver')
for i in range(7):expect24[sim[i]+'_CTRL']=chain24(sim[i],sim[i+1]+'_CTRL')
expect24[sim[7]+'_CTRL']=[debug24(sim[7]),('call',{'clearAfter':False,'id':sim[7]}),('if',qmorgue),
 ('call',{'clearAfter':True,'id':mo[0]+'_CTRL'}),('else',{}),('call',{'clearAfter':True,'id':sim8s}),('endif',{})]
expect24[sim8s]=[('if',qlynch),('call',{'id':mo[0]+'_CTRL','clearAfter':True}),('else',{}),
 ('call',{'clearAfter':True,'id':cr5+'_CTRL'}),('endif',{})]
for i in range(7):expect24[mo[i]+'_CTRL']=chain24(mo[i],mo[i+1]+'_CTRL')
expect24[mo[7]+'_CTRL']=chain24(mo[7],bak+'_CTRL')
expect24[bak+'_CTRL']=chain24(bak,esc)
expect24[cr5+'_CTRL']=chain24(cr5,'__GameOver')
for key,expected in expect24.items():
 assert key in points,key
 assert source_commands24(key)==expected,(key,source_commands24(key))
 # Only the checkpoint menu is a localized section; every other controller is unchanged bytes.
 if key!=cps:assert key not in new_scenes,key
# Bodies hold no text inside conditionals and no control commands beyond the known ones.
for key in sorted(keys24):
 a,z=points[key];text=orig[a:z].decode();depth=0;prev=''
 for line in text.splitlines():
  if line.startswith('\t'):
   if not prev.startswith('\t') and depth>0:raise AssertionError((key,'text inside conditional'))
  elif line.startswith('@@if'):depth+=1
  elif line.startswith('@@endif'):depth-=1
  prev=line
 assert depth==0
body24={}
for key in sorted(keys24|{c5}):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body24[key]=ev
assert body24[i6]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'６日目／'},'global':False}}]
assert body24[cp]==[{'after_source_block':1,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
memo_ev=[e for e in body24[pt] if e['command']=='params' and any(p.startswith('Memo_') for p in e['data'].get('parameter',{}))]
assert len(memo_ev)==1 and memo_ev[0]['after_source_block']==30
mname=list(memo_ev[0]['data']['parameter'])[0];mja=list(memo_ev[0]['data']['parameter'].values())[0]
assert mname=='Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool'
assert mja=='‐${DayPrison}${ActionPrison}木工作業場：針金を入手'
assert DISPLAY[(mname,mja)]=='‐${DayPrison}${ActionPrison}Столярная мастерская: проволока добыта'
journals24=[{'section':pt,'after_source_block':30,'parameter':mname,'japanese_value':mja,
 'russian_value':DISPLAY[(mname,mja)],'text_moved_into_russian':True}]
assert [(e['after_source_block'],e['command']) for e in body24[y4]]==[(100,'params'),(100,'call')]
assert body24[y4][1]['data']=={'clearAfter':False,'id':y4m}
assert [(e['after_source_block'],e['command']) for e in body24[y4m]]==[(0,'if'),(0,'else'),(0,'endif'),(21,'if'),(21,'else'),(21,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[c5]]==[(0,'params'),(0,'call')]
assert body24[c5][1]['data']=={'clearAfter':False,'id':c5m}
assert [(e['after_source_block'],e['command']) for e in body24[c5m]]==[(0,'if'),(0,'else'),(0,'endif'),(14,'if'),(14,'else'),(14,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[sim[6]]]==[(0,'params'),(6,'params'),(6,'call')]
assert body24[sim[6]][2]['data']=={'clearAfter':False,'id':sim7m}
assert [(e['after_source_block'],e['command']) for e in body24[sim7m]]==[(0,'if'),(0,'else'),(0,'endif'),(22,'if'),(22,'else'),(22,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[mo[1]]]==[(0,'params'),(0,'call')]
assert body24[mo[1]][1]['data']=={'clearAfter':False,'id':mo2m}
# morgue02_MemPart carries only the closing mode triple; the others bracket the body twice.
assert [(e['after_source_block'],e['command']) for e in body24[mo2m]]==[(34,'if'),(34,'else'),(34,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[mo[5]]]==[(0,'params'),(0,'call')]
assert body24[mo[5]][1]['data']=={'clearAfter':False,'id':mo6m}
assert [(e['after_source_block'],e['command']) for e in body24[mo6m]]==[(0,'if'),(0,'else'),(0,'endif'),(40,'if'),(40,'else'),(40,'endif')]
_known={i6,cp,pt,y4,y4m,c5m,sim[6],sim7m,mo[1],mo2m,mo[5],mo6m}
assert all(body24[k]==[] for k in keys24-_known)
assert all(e['data']['parameter']['StandardPlay']=='=1' for k in (y4,c5,sim[6],mo[1],mo[5]) for e in body24[k] if e['command']=='params')
assert '__LuckyProcess' not in new_scenes
# The checkpoint menu is localized; its targets and order are untouched.
menu24={'section':cps,'shown_only_when_tool_or_baxy_known':True,'choices':[
 {'ja':'木工作業場','ru':'Столярная мастерская','call':cpw,'condition':qtool,'variants':[pt,w5]},
 {'ja':'スクラップ置場','ru':'Свалка металлолома','call':cpx,'condition':qbaxy,'variants':[y4,y5]}],
 'both_choices_end_in_the_afternoon_checkpoint':True,'tool_route_may_repeat_after_scrapyard':True}
assert [d for c,d in get_commands(new_scenes[cps]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столярная мастерская',cpw),('Свалка металлолома',cpx)]]
assert [d for c,d in get_commands(new_scenes[cps]) if c=='select']==[{}]
assert [d for c,d in get_commands(new_scenes[cps]) if c=='call']==[{'clearAfter':False,'id':cp}]
assert all(x['branch_translated_024'] for x in ui_choices if x['section']==cps)
gate24={'section':y5s,'random_parameter':{'Xaicologic':'=8'},'condition':{'value':'3','name':'Xaicologic','exp':'<='},
 'then_call':pt+'_CTRL','other_branch':cp2,'affects_text':False,'rng_distribution_not_assumed':True,
 'flag_set_only_in_the_tool_branch':'Flag_P_Tool_02','no_loop_without_the_gate':True}
morning_keys=[i6,sa,sb,sc,cp,pt,w5,y4,y4m,y5,gt,bt]
night_keys=sorted(keys24-set(morning_keys))
assert sum(blocks24(k) for k in morning_keys)==472
assert sum(blocks24(k) for k in night_keys)==1078
assert set(night_keys)=={c1,c2,c3,c4,c5m,bob,bobBad,sim7m,bak,cr5,mo2m,mo6m}|set(sim)|set(mo)
coverage24={'prefix':d6,'text_sections':sorted(all_d6),'source_blocks':1550,'morning_blocks':472,'night_blocks':1078,
 'all_text_sections_translated':True,'day6_complete':True,'includes_all_alternatives':True,'day6_bad_ends':[bt,bobBad,cr5],
 'next_control':esc}
night24={'sections':len(night_keys),'source_blocks':1078,'screens':sum(sum(map(len,translations[k])) for k in night_keys),
 'voiced_blocks':sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in night_keys),'next_control':esc,
 'all_night_branches_translated':True,'bad_ends_included':[bobBad,cr5],'early_bad_end':bt}
assert night24['screens']==2451-sum(sum(map(len,translations[k])) for k in morning_keys)
linear24=[{'scene':s,'next_control':n,'control_unchanged':True} for s,n in [
 (i6,cpc),(sa,sb+'_CTRL'),(sb,sc+'_CTRL'),(sc,cpc),(cp,cps),(pt,cp2),(w5,cp2),(y4,cp2),(y5,y5s),
 (gt,bt+'_CTRL'),(bt,'__GameOver'),(c1,c2+'_CTRL'),(c2,c3+'_CTRL'),(c3,c4+'_CTRL'),(c4,c5+'_CTRL'),
 (bob,sim[0]+'_CTRL'),(bobBad,'__GameOver'),(sim[7],sim8s),
 (mo[7],bak+'_CTRL'),(bak,esc),(cr5,'__GameOver')]]
controllers24={k:[{'command':c,'data':d} for c,d in source_commands24(k)] for k in expect24 if k!=cps}
logic24={'controllers':controllers24,'body_control_events':body24,'checkpoint_menu':menu24,'journals':journals24,
 'scrapyard_random_gate':gate24,'day6_entry_control':i6c,'day7_entry_control':esc,
 'luck_helper_not_executed':True,'luck_calls_not_combined':True,'all_text_sections_translated':True}
# One cross-build reuse pair: the canteen prisoner's greeting is prologue text.
reuse24=[]
for si,oi in [(5,11)]:
 assert re.sub(r'\s','',lookup[(pt,si)][4])==re.sub(r'\s','',lookup[('__prison00_prologue04',oi)][4]),(si,oi)
 assert translations[pt][si-1]==translations['__prison00_prologue04'][oi-1],(si,oi)
 assert lookup[(pt,si)][3]==lookup[('__prison00_prologue04',oi)][3],(si,oi)
 reuse24.append({'scene':pt[2:],'source_block':si,'matches_scene':'prison00_prologue04','matches_block':oi})
assert len(reuse24)==1
for name,data in [('linear_transitions_024',linear24),('day6_menus_024',{'checkpoint':menu24}),
 ('day6_logic_024',logic24),('day6_coverage_024',coverage24),('day6_journals_024',journals24),
 ('text_reuse_024',reuse24),('day6_random_gate_024',gate24),('day6_night_024',night24)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_023':report.pop('new_linear_transitions'),
 'prior_day5_menus':report.pop('day5_menus'),'prior_day5_logic':report.pop('day5_logic'),
 'prior_day5_coverage':report.pop('day5_coverage'),'prior_day5_journals':report.pop('day5_journals'),
 'prior_day5_night':report.pop('day5_night'),'prior_day5_random_gate':report.pop('day5_random_gate'),
 'prior_text_reuse_pairs_023':report.pop('text_reuse_pairs_found'),
 'new_linear_transitions':linear24,'day6_menus':{'checkpoint':menu24},'day6_logic':logic24,
 'day6_coverage':coverage24,'day6_journals':journals24,'day6_night':night24,'day6_random_gate':gate24,
 'day6_complete':True,'day6_all_alternatives_translated':True,'day6_day7_entry_control':esc,
 'text_reuse_pairs_found':len(reuse24),'text_reuse_material':'text_reuse_024.json'})
order.append(('chapter','День 6 — утреннее вступление'))
order.append(('note','Общее утро шестого дня: сирена, коридор, умывальник. Метка дня в журнале теперь русская («День 6 /»).'))
order.extend(walk_section(i6))
order.append(('chapter','День 6 — утро: старик Саймон'))
order.append(('note','Сцена показывается только при Flag_P_Simon_02 = 1, то есть когда переброска Саймона в мастерскую уже устроена. При другом значении флага игра сразу переходит к проверке ниже; это альтернатива, а не пропущенное продолжение.'))
for k in (sa,sb,sc):order.extend(walk_section(k))
order.append(('chapter','День 6 — проверка и выбор работы'))
order.append(('note','Контрольная реплика и меню «Столярная мастерская» / «Свалка металлолома». Меню появляется, только если у Джана уже есть либо инструмент (Flag_P_Tool_01), либо сведения Бакши (Flag_P_Baxy_01); иначе исходный контроллер сразу уводит к досрочному концу «время вышло». Это проверка флагов, а не выбор игрока.'))
order.extend(walk_section(cp))
order.append(('chapter','День 6 — ветка: Столярная мастерская — инструмент от Джулио'))
order.append(('note','Flag_P_Tool_01 = 1. Джан получает от Джулио булавки, спрятанные в сигаретах; контроллер ставит Flag_P_Tool_02 = 1 и +10 к удаче. Журнал получает запись «Столярная мастерская: проволока добыта».'))
order.extend(walk_section(pt))
order.append(('chapter','День 6 — ветка: Столярная мастерская — без инструмента'))
order.append(('note','Flag_P_Tool_01 не равен 1: мастерская пуста, и Джан уходит ни с чем. Альтернатива предыдущей сцене, а не её продолжение.'))
order.extend(walk_section(w5))
order.append(('chapter','День 6 — ветка: Свалка металлолома — вместе с Бакши'))
order.append(('note','Flag_P_Baxy_01 = 1. Самая длинная сцена дня: свалка, драка и добытая арматура. Внутри, после 100-го исходного блока, вызывается отдельная сцена-воспоминание о Бакши; она приведена здесь же, в порядке вызова.'))
order.extend(walk_section(y4))
order.append(('chapter','День 6 — ветка: Свалка металлолома — без Бакши'))
order.append(('note','Flag_P_Baxy_01 не равен 1. Альтернатива предыдущей ветке. Если при этом инструмент уже есть, исходный контроллер бросает случайное значение (Xaicologic = 8, порог <= 3) и при удаче отправляет Джана в мастерскую за булавками. Текст от случайного выбора не зависит, распределение вероятности не подразумевается.'))
order.extend(walk_section(y5))
order.append(('chapter','День 6 — досрочный конец: время вышло'))
order.append(('note','Ни инструмента, ни сведений Бакши: Джан тянет до вечера, и его накрывает проверка. Общий плохой конец для обоих рабочих меню, а не отдельная ветка.'))
order.extend(walk_section(gt));order.extend(walk_section(bt))
order.append(('chapter','День 6 — ночь: столовая, части 1–4'))
order.append(('note','Общая ночь после любой рабочей ветки. Гэдэшники в столовой ждут сигнала; часы спрятаны за фальшивым нёбом.'))
for k in (c1,c2,c3,c4):order.extend(walk_section(k))
order.append(('chapter','День 6 — ночь: столовая, воспоминание'))
order.append(('note','Вложенная сцена в обоих режимах воспроизведения; текст одинаков, служебный флаг StandardPlay не менялся.'))
order.extend(walk_section(c5))
order.append(('chapter','День 6 — ночь: Боб'))
order.append(('note','Только при Flag_P_Bob = 0 и Flag_P_Gonzalez_01 = 1: Боб зовёт Джана с собой. После этого разговора игра всё равно показывает сцену с Саймоном ниже.'))
order.extend(walk_section(bob))
order.append(('chapter','День 6 — ночь: плохой конец — Боб'))
order.append(('note','Flag_P_Bob не равен 0. Альтернатива предыдущему разговору: Боб раскрывает Джана, и всё кончается в углу столовой.'))
order.extend(walk_section(bobBad))
order.append(('chapter','День 6 — ночь: старик Саймон, части 1–8'))
order.append(('note','Сцена идёт после столовой и при Flag_P_Gonzalez_01 = 0, и после разговора с Бобом. Седьмая часть вызывает вложенное воспоминание; восьмая проверяет флаги Гонсалеса и готовности тоннеля.'))
for k in sim:order.extend(walk_section(k))
order.append(('chapter','День 6 — ночь: морг, части 1–8'))
order.append(('note','Если Flag_P_Gonzalez_01 и Flag_P_Gonzalez_02 равны 0, Джан попадает в морг сразу; иначе только при Flag_P_Lynch_01 = 1, а при нуле — в плохой конец CR:5 ниже. Первая часть морга — продолжение пути, дальше Джан находит тело Саймона, убивает двух надзирателей за золотые зубы и уходит в форме.'))
for k in mo:order.extend(walk_section(k))
order.append(('chapter','День 6 — ночь: плохой конец — расправа CR:5'))
order.append(('note','Flag_P_Lynch_01 не равен 1 при ненулевом флаге Гонсалеса: Джана вталкивают в камеру CR:5 и убивают. Это альтернатива моргу, а не его продолжение.'))
order.extend(walk_section(cr5))
order.append(('chapter','День 6 — ночь: камерный корпус GD'))
order.append(('note','Общий финал шестого дня после морга. Контроллер не изменён и ведёт к побегу седьмого дня.'))
order.extend(walk_section(bak))
order.append(('note','День 6 полностью переведён. Дальше идёт побег (__prison07_01escape01): его сцены в этой сборке не приведены и остаются японскими.'))
# Every day-6 block appears exactly once, in ascending order, in the reading order.
_seen={}
for key,bi in order:
 if key in ('chapter','note','heading'):continue
 _seen.setdefault(key,[]).append(bi)
assert all(v==list(range(1,len(v)+1)) for v in _seen.values())
assert {k:len(v) for k,v in _seen.items() if k in keys24}=={k:len(translations[k]) for k in keys24}
def positions24():
 pos={}
 for i,(k,b) in enumerate(x for x in order if x[0] not in ('chapter','note','heading')):
  pos[(k,b)]=i
 return pos
pos24=positions24()
_chain=[(i6,sa),(sa,sb),(sb,sc),(sc,cp),(cp,pt),(pt,w5),(w5,y4),(y4,y5),(y5,gt),(gt,bt),(bt,c1),(c1,c2),(c2,c3),
 (c3,c4),(c4,c5m),(c5m,bob),(bob,bobBad),(bobBad,sim[0])]+[(sim[i],sim[i+1]) for i in range(6)]+[(sim[7],mo[0]),
 (mo[0],mo2m),(mo2m,mo[1]),(mo[1],mo[2]),(mo[2],mo[3]),(mo[3],mo[4]),(mo[4],mo6m),(mo6m,mo[5]),(mo[5],mo[6]),
 (mo[6],mo[7]),(mo[7],cr5),(cr5,bak)]
for a,b in _chain:
 assert pos24[(a,1)]<pos24[(b,1)],(a,b)
 assert pos24[(b,1)]==pos24[(a,len(translations[a]))]+1,(a,b)
'''
rep("order.append(('note','День 5 полностью переведён. Дальше начинается день 6 (__prison06_01AM01_intro): его сцены в этой сборке не приведены и пока остаются японскими.'))",
    RELEASE)

# --- release header and notes ----------------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог и первые пять дней полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_023_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог и первые шесть дней полностью\\n\\n"
 "Русский перевод, сборка 024. Утверждённые имена; город Дайван. Полностью переведены пролог и дни 1–6. "
 "Шестой день закрыт целиком: утренний разговор с Саймоном, проверка и выбор работы, обе ветки мастерской и свалки, "
 "досрочный конец по времени, ночная столовая с Бобом и Саймоном, морг и выход в камерный корпус GD. "
 "Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Побег седьмого дня пока не переведён и в этой сборке не приведён. "
 "Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_023_reading.md')","Path('LuckyDog_RU_024_reading.md')")

rep("""f.write('\\n\\n## Дополнение 023\\n\\nВ мастерской пятого дня (вариант с просьбой о Саймоне) Лукино говорит Cavolo (luchino_0145.mp3) и Cazzo (luchino_0150.mp3); в том же диалоге сохранено прежнее l’uomo из сборки 022, потому что это тот же самый разговор, повторённый в другой день. Джан по-прежнему вставляет Ciao и «Exactly». Новых итальянских слов переводчик не добавлял. Ночь, свалки и сцены с агентами BOI итальянских вставок не содержат; имена Ортолани и Грегоретти даны в русской транскрипции, «Коза Ностра» — как устойчивое название.\\n')""",
"""f.write('\\n\\n## Дополнение 023\\n\\nВ мастерской пятого дня (вариант с просьбой о Саймоне) Лукино говорит Cavolo (luchino_0145.mp3) и Cazzo (luchino_0150.mp3); в том же диалоге сохранено прежнее l’uomo из сборки 022, потому что это тот же самый разговор, повторённый в другой день. Джан по-прежнему вставляет Ciao и «Exactly». Новых итальянских слов переводчик не добавлял. Ночь, свалки и сцены с агентами BOI итальянских вставок не содержат; имена Ортолани и Грегоретти даны в русской транскрипции, «Коза Ностра» — как устойчивое название.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 024\\n\\nШестой день итальянских вставок не содержит: Лукино в нём вообще не появляется, а Джулио и Иван говорят только по-японски, поэтому в русском тексте нет ни Cazzo, ни Cavolo, ни l’uomo. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')""")

Path('translation_work/build_patch_024.py').write_text(src)
print('build_patch_024.py written',len(src))
