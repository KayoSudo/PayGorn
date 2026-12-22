from pathlib import Path
src=Path('translation_work/build_patch_032.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

assert src.count('branch_translated_032')>=8,src.count('branch_translated_032')
src=src.replace('branch_translated_032','branch_translated_033')

NEW033=(['rockwell03_03dianapalace01','rockwell03_03dianapalace02','rockwell03_03dianapalace03','rockwell03_03dianapalace04_MemPart','rockwell03_03dianapalace04_sub_cr5','rockwell03_03dianapalace05','rockwell03_03dianapalace06','rockwell03_03dianapalace06_sub01_ethan','rockwell03_03dianapalace07_a','rockwell03_03dianapalace07_b','rockwell03_03dianapalace08','rockwell03_03dianapalace08_sub','rockwell03_03dianapalace09','rockwell03_03dianapalace09_a01','rockwell03_03dianapalace09_b01','rockwell03_03dianapalace09_b01_a01','rockwell03_03dianapalace09_b01_b01','rockwell03_03dianapalace09_b01_b02','rockwell03_03dianapalace10','rockwell03_03dianapalace10_sub_ethan','rockwell03_03dianapalace11','rockwell03_03dianapalace11_MemPart','rockwell03_03dianapalace11_sub_ethan','rockwell03_03dianapalace12','rockwell03_03dianapalace12_badend01','rockwell03_03dianapalace12_badend01_sub','rockwell03_03dianapalace12_badend02','rockwell03_03dianapalace12_badend03','rockwell03_03dianapalace12_badend03_MemPart'])
assert len(NEW033)==29,len(NEW033)
assert len(set(NEW033))==29
for k in NEW033:
    assert (Path('translation_work')/(k+'_ru_033.json')).is_file(),k
NEW033_REPR=('['+', '.join(repr(k) for k in NEW033)+']')

rep("for stem in NEW032:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_032.json')",
    "for stem in NEW032:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_032.json')\n"
    "NEW033="+NEW033_REPR+"\n"
    "for stem in NEW033:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_033.json')")
rep("OUT=Path('LuckyDog_RU_patch_032')","OUT=Path('LuckyDog_RU_patch_033')")

rep("label_map.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})",
    "label_map.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})\n"
    "label_map.update({'イーサン':'Итан','コロンビ':'Коломби','ディーラー':'Дилер','マーグロ':'Магро'})\n"
    "label_map.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(1,5)})")

_Q=chr(0x201C); _Q2=chr(0x201D); _H=chr(0x2010)
rep("\nassert len(DISPLAY)==40",
    "\n_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A',chr(0x2010)+'"+_Q+"9"+_Q2+"',chr(0x2010)+'"+_Q+"9"+_Q2+"')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B',chr(0x2010)+'"+_Q+"3"+_Q2+"',chr(0x2010)+'"+_Q+"3"+_Q2+"')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01',chr(0x2010)+'"+_Q+"12"+_Q2+"',chr(0x2010)+'"+_Q+"12"+_Q2+"')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02',chr(0x2010)+'"+_Q+"11"+_Q2+"',chr(0x2010)+'"+_Q+"11"+_Q2+"')\n"
    "_d('Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02',chr(0x2010)+'LUCKYDOG_1',chr(0x2010)+'LUCKYDOG_1')\n"
    "assert len(DISPLAY)==45")
rep("assert len(memo_display)==40","assert len(memo_display)==45")
rep("assert sum(e['occurrences'] for e in memo_display)==48","assert sum(e['occurrences'] for e in memo_display)==53")

rep("'__rockwell03_02safehouse05_CTRL','__rockwell03_02safehouse06_CTRL']",
    "'__rockwell03_02safehouse05_CTRL','__rockwell03_02safehouse06_CTRL','__rockwell03_03dianapalace09_CTRL','__rockwell03_03dianapalace09_b01_CTRL','__rockwell03_03dianapalace09_b01_b01_CTRL']")
rep("CHOICE_MAP.update({'……ヴァ・カガーレ……':'……Va a cagare……','お前に何がわかる':'Что ты понимаешь'})",
    "CHOICE_MAP.update({'……ヴァ・カガーレ……':'……Va a cagare……','お前に何がわかる':'Что ты понимаешь'})\n"
    "CHOICE_MAP.update({'めんどくせぇ':'Надоело','しょうがねぇ':'Нельзя иначе'})\n"
    "CHOICE_MAP.update({'飽きたな':'Надоело ведь','投げる':'Бросать'})\n"
    "CHOICE_MAP.update({'やめる':'Прекратить'})")
rep("18:['……Va a cagare……','Что ты понимаешь']}",
    "18:['……Va a cagare……','Что ты понимаешь'],19:['Надоело','Нельзя иначе'],20:['Надоело ведь','Бросать'],21:['Прекратить','Бросать']}")

rep("previous_files=list(Path('LuckyDog_RU_patch_031/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==394",
    "previous_files=list(Path('LuckyDog_RU_patch_032/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==456")

rep("'patch':'032'","'patch':'033'")
rep("'new_source_blocks':1513","'new_source_blocks':686")
rep("'new_voiced_blocks':541","'new_voiced_blocks':249")
rep("'revision_of':'031'","'revision_of':'032'")
rep("'all_previous_sections_match_031_except_localized_memo_display':True",
    "'all_previous_sections_match_032_except_localized_memo_display':True")
rep("'runtime_tested_032':False","'runtime_tested_033':False")
rep("'patch032':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch033':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")

rep("assert len(flat)==len(table)==17683","assert len(flat)==len(table)==18369")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==7105",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==7354")

RELEASE33 = r'''
# Release033: Diana Palace hotel — card game with Magro and the bad-end branch.
keys33={'__'+k for k in NEW033}
assert len(keys33)==29
def blocks33(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks33(k) for k in keys33)==686
assert sum(len(translations[k]) for k in keys33)==686
assert sum(sum(map(len,translations[k])) for k in keys33)==796
assert sum(1 for s in scene_stats if s['scene'] in keys33)==29
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys33)==249
def source_commands33(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _p33(**kw):return ('params',{'randomFlg':False,'parameter':kw,'global':False})
def _lp33():return ('call',{'clearAfter':False,'id':'__LuckyProcess'})
def _sel33(scene,labels,disabled=False):
 ev=[debug25(scene),('call',{'clearAfter':False,'id':scene}),('select',{})]
 for l,c in labels:
  d={'disabled':False,'label':l,'call':c} if disabled else {'label':l,'call':c}
  ev.append(('selectlabel',d))
 ev.append(('endselect',{}));return ev
def _cr533(v):return {'query':[{'value':str(v),'exp':'>=','name':'Count_CR5'}],'type':'and'}
def _gate33(scene,cond,thenid,elseid):
 return [debug25(scene),('call',{'clearAfter':False,'id':scene}),('if',cond),('call',{'id':thenid,'clearAfter':True}),('else',{}),('call',{'id':elseid,'clearAfter':True}),('endif',{})]
expect33={}
P33='__rockwell03_03dianapalace'
for _a,_b in ((P33+'01',P33+'02_CTRL'),(P33+'02',P33+'03_CTRL'),(P33+'03',P33+'04_CTRL')):
 expect33[_a+'_CTRL']=chain25(_a,_b)
expect33[P33+'04_CTRL']=_gate33(P33+'04',_cr533(4),P33+'04_sub_cr5_CTRL',P33+'05_CTRL')
expect33[P33+'04_sub_cr5_CTRL']=chain25(P33+'04_sub_cr5',P33+'05_CTRL')
expect33[P33+'05_CTRL']=chain25(P33+'05',P33+'06_CTRL')
expect33[P33+'06_CTRL']=[debug25(P33+'06'),('call',{'clearAfter':False,'id':P33+'06'}),_p33(LuckyPoint='+10'),_lp33(),('if',_cr533(3)),('call',{'id':P33+'07_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'06_sub01_ethan_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'06_sub01_ethan_CTRL']=chain25(P33+'06_sub01_ethan',P33+'07_CTRL')
expect33[P33+'07_CTRL']=_gate33(P33+'07',_cr533(4),P33+'07_b_CTRL',P33+'07_a_CTRL')
expect33[P33+'07_a_CTRL']=[debug25(P33+'07_a'),('call',{'clearAfter':False,'id':P33+'07_a'}),_p33(LuckyPoint='+15'),_lp33(),('call',{'clearAfter':True,'id':P33+'08_CTRL'})]
expect33[P33+'07_b_CTRL']=[debug25(P33+'07_b'),('call',{'clearAfter':False,'id':P33+'07_b'}),_p33(LuckyPoint='+50'),_lp33(),('call',{'clearAfter':True,'id':P33+'08_CTRL'})]
expect33[P33+'08_CTRL']=_gate33(P33+'08',_cr533(5),P33+'08_sub_CTRL',P33+'09_CTRL')
expect33[P33+'08_sub_CTRL']=chain25(P33+'08_sub',P33+'09_CTRL')
expect33[P33+'09_CTRL']=_sel33(P33+'09',(('めんどくせぇ',P33+'09_a01_CTRL'),('しょうがねぇ',P33+'09_b01_CTRL')))
expect33[P33+'09_a01_CTRL']=chain25(P33+'09_a01',P33+'10_CTRL')
expect33[P33+'09_b01_CTRL']=[debug25(P33+'09_b01'),_p33(Count_CR5='+1'),_p33(LuckyPoint='+10'),_lp33()]+_sel33(P33+'09_b01',(('飽きたな',P33+'09_b01_a01_CTRL'),('投げる',P33+'09_b01_b01_CTRL')))[1:]
expect33[P33+'09_b01_a01_CTRL']=chain25(P33+'09_b01_a01',P33+'10_CTRL')
expect33[P33+'09_b01_b01_CTRL']=[debug25(P33+'09_b01_b01'),_p33(Count_CR5='+1'),_p33(LuckyPoint='+10'),_lp33()]+_sel33(P33+'09_b01_b01',(('やめる',P33+'09_b01_a01_CTRL'),('投げる',P33+'09_b01_b02_CTRL')))[1:]
expect33[P33+'09_b01_b02_CTRL']=[debug25(P33+'09_b01_b02'),_p33(Count_CR5='+1'),_p33(Flag_P_Dice_01='=1'),_p33(LuckyPoint='+10'),_lp33(),('call',{'clearAfter':False,'id':P33+'09_b01_b02'}),_p33(LuckyPoint='+80'),_lp33(),('call',{'clearAfter':True,'id':P33+'10_CTRL'})]
expect33[P33+'10_CTRL']=[debug25(P33+'10'),('call',{'clearAfter':False,'id':P33+'10'}),_p33(LuckyPoint='+25'),_lp33(),('if',_cr533(5)),('call',{'id':P33+'11_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'10_sub_ethan_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'10_sub_ethan_CTRL']=chain25(P33+'10_sub_ethan',P33+'11_CTRL')
expect33[P33+'11_CTRL']=_gate33(P33+'11',_cr533(5),P33+'12_CTRL',P33+'11_sub_ethan_CTRL')
expect33[P33+'11_sub_ethan_CTRL']=chain25(P33+'11_sub_ethan',P33+'12_CTRL')
expect33[P33+'12_CTRL']=_gate33(P33+'12',_cr533(10),P33+'12_badend01_CTRL',P33+'12_CTRL_SUB')
_hotel33={'query':[{'value':'1','exp':'==','name':'Flag_P_Hotel_01'},{'value':'1','exp':'==','name':'Flag_P_Hotel_03'}],'type':'or'}
expect33[P33+'12_CTRL_SUB']=[('if',_hotel33),('call',{'id':P33+'13_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'12_CTRL_SUB02','clearAfter':True}),('endif',{})]
_rand33=('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False})
_xaic33={'query':[{'value':'3','exp':'<=','name':'Xaicologic'}],'type':'and'}
expect33[P33+'12_CTRL_SUB02']=[_rand33,('if',_xaic33),('call',{'id':P33+'12_CTRL_SUB02_dice','clearAfter':True}),('else',{}),('call',{'id':P33+'12_badend01_CTRL','clearAfter':True}),('endif',{})]
_dice33={'query':[{'value':1,'exp':'==','name':'Flag_P_Dice_01'}],'type':'or'}
expect33[P33+'12_CTRL_SUB02_dice']=[('if',_dice33),('call',{'id':P33+'12_CTRL_SUB02_dice_sub','clearAfter':True}),('else',{}),('call',{'id':P33+'13_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'12_CTRL_SUB02_dice_sub']=[_rand33,('if',_xaic33),('call',{'id':P33+'13_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'12_badend01_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'12_badend01_CTRL']=_gate33(P33+'12_badend01',_dice33,P33+'12_badend01_sub_CTRL',P33+'12_badend02_CTRL')
expect33[P33+'12_badend01_sub_CTRL']=[debug25(P33+'12_badend01_sub'),('call',{'clearAfter':False,'id':P33+'12_badend01_sub'}),_p33(LuckyPoint='+150'),_lp33(),('call',{'clearAfter':True,'id':P33+'12_badend02_CTRL'})]
expect33[P33+'12_badend02_CTRL']=chain25(P33+'12_badend02',P33+'12_badend03_CTRL')
expect33[P33+'12_badend03_CTRL']=chain25(P33+'12_badend03','__EndingNormal')
assert len(expect33)==32,len(expect33)
for key,expected in expect33.items():
 assert key in points,key
 assert source_commands33(key)==expected,(key,source_commands33(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif33={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mp33={P33+'04_MemPart':30,P33+'11_MemPart':11,P33+'12_badend03_MemPart':14}
for k,nb in mp33.items():
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif33 for x in ev if x['command']=='if'),k
for hn,mp,hp in ((P33+'04',P33+'04_MemPart',0),(P33+'11',P33+'11_MemPart',14),(P33+'12_badend03',P33+'12_badend03_MemPart',55)):
 ev=body_events31(hn)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(hp,'params'),(hp,'call')],hn
 assert ev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert ev[1]['data']=={'clearAfter':False,'id':mp},hn
ev8=body_events31(P33+'08')
assert [(x['after_source_block'],x['command']) for x in ev8]==[(44,'params'),(44,'call')]
assert ev8[0]['data']=={'randomFlg':False,'parameter':{'LuckyPoint':'+20'},'global':False}
assert ev8[1]['data']=={'clearAfter':False,'id':'__LuckyProcess'}
memo33={P33+'09_b01':[(20,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A'),(24,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B')],P33+'09_b01_b01':[(2,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01')],P33+'09_b01_b02':[(5,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02'),(16,'Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02')]}
for k,mems in memo33.items():
 ev=body_events31(k)
 for pos,mk in mems:
  assert any(x['after_source_block']==pos and x['command']=='params' and list(x['data']['parameter'].keys())[0]==mk for x in ev),(k,pos)
special33=set(mp33)|{P33+'08',P33+'11',P33+'12_badend03'}|set(memo33)
assert all(body_events31(k)==[] for k in keys33-special33)
order.append(('chapter','Роквелл — отель «Дайана Палас»'))
order.append(('note','История Роквелла и отеля: бывшая гордость города стала базой GD. Дейв приводит Джана перед чикагскими гостями и Итаном Маккроа и называет его настоящим Лаки-Догом. Хозяин dianapalace04 — событийная оболочка без блоков: текст целиком в MemPart.'))
order.extend(walk_section(P33+'01'))
order.extend(walk_section(P33+'02'))
order.extend(walk_section(P33+'03'))
order.extend(walk_section(P33+'04'))
order.extend(walk_section(P33+'04_sub_cr5'))
order.extend(walk_section(P33+'05'))
order.append(('chapter','Роквелл — карточная игра с Марго'))
order.append(('note','Марго играет с Джаном в закрытый дро-покер на пальцы; дилер Дейва подтасовывает колоду, но Джан выигрывает и с пары двоек, и с фора из двух. В 07_a — короткая ветка, в 07_b (Count_CR5>=4) — полная.'))
order.extend(walk_section(P33+'06'))
order.extend(walk_section(P33+'06_sub01_ethan'))
order.extend(walk_section(P33+'07_a'))
order.extend(walk_section(P33+'07_b'))
order.extend(walk_section(P33+'08'))
order.extend(walk_section(P33+'08_sub'))
order.append(('chapter','Роквелл — кости и револьвер: выборы'))
order.append(('note','Три выбора подряд: «Надоело» сразу ведёт к угрозе Марго, «Нельзя иначе» — к игре в кости; внутри неё «Надоело ведь» останавливает игру, «Бросать» продолжает подтасованные броски. Финал ветки — рулетка револьвера с одним пустым патронником.'))
order.extend(walk_section(P33+'09'))
order.extend(walk_section(P33+'09_a01'))
order.extend(walk_section(P33+'09_b01'))
order.extend(walk_section(P33+'09_b01_a01'))
order.extend(walk_section(P33+'09_b01_b01'))
order.extend(walk_section(P33+'09_b01_b02'))
order.extend(walk_section(P33+'10'))
order.extend(walk_section(P33+'10_sub_ethan'))
order.extend(walk_section(P33+'11'))
order.extend(walk_section(P33+'11_sub_ethan'))
order.extend(walk_section(P33+'12'))
order.append(('chapter','Роквелл — «Дайана Палас»: плохая концовка'))
order.append(('note','При Count_CR5>=10 после dianapalace12 начинается ветка bad-end: Джан выигрывает кошелёк Марго, чикагцы гибнут в лифте и от пожара, а сам Джан срывает наручники и уходит в противопожарную дверь. При Count_CR5<10 управление уходит в 12_CTRL_SUB и далее к dianapalace13.'))
order.extend(walk_section(P33+'12_badend01'))
order.extend(walk_section(P33+'12_badend01_sub'))
order.extend(walk_section(P33+'12_badend02'))
order.extend(walk_section(P33+'12_badend03'))
'''
rep("order.append(('note','Роквелл переведён частично: rockwell01 (засада и Бакши), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace01.'))",
    "order.append(('note','Роквелл переведён частично: rockwell01 (засада и Бакши), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace01.'))\n"
    +RELEASE33+
    "\norder.append(('note','Роквелл переведён частично: rockwell01, rockwell02 и rockwell03 до dianapalace12 включительно (отель «Дайана Палас»: карточная игра, выборы костей и револьвера и ветка bad-end при Count_CR5>=10), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace13.'))")

RELEASE33_TAIL = r'''
# Linear reading chain for Diana Palace and coverage materials.
seq33=[P33+'01',P33+'02',P33+'03',P33+'04_MemPart',P33+'04_sub_cr5',P33+'05',P33+'06',P33+'06_sub01_ethan',P33+'07_a',P33+'07_b',P33+'08',P33+'08_sub',P33+'09',P33+'09_a01',P33+'09_b01',P33+'09_b01_a01',P33+'09_b01_b01',P33+'09_b01_b02',P33+'10',P33+'10_sub_ethan',P33+'11',P33+'11_sub_ethan',P33+'12',P33+'12_badend01',P33+'12_badend01_sub',P33+'12_badend02',P33+'12_badend03']
for x,y in zip(seq33,seq33[1:]):adj25(x,y)
assert pos25[(P33+'11_MemPart',1)]==pos25[(P33+'11',14)]+1
assert pos25[(P33+'11',15)]==pos25[(P33+'11_MemPart',11)]+1
assert pos25[(P33+'12_badend03_MemPart',1)]==pos25[(P33+'12_badend03',55)]+1
transitions33=[]
for _k,_exp in expect33.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions33.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions33)==32
rockwellcov33={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033],'source_blocks':2199,
 'voiced_blocks':790,'screens':2606,'complete':False,'next_untranslated':'__rockwell03_03dianapalace13',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_033.json').write_text(json.dumps(rockwellcov33,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_033.json').write_text(json.dumps(transitions33,ensure_ascii=False,indent=2))
report.update({'rockwell_033_sections':29,'rockwell_033_source_blocks':686,'rockwell_033_voiced_blocks':249,
 'rockwell_033_screens':796,'rockwell_033_complete':False,
 'rockwell_next_untranslated':'__rockwell03_03dianapalace13',
 'rockwell_afterstory_sections':82})
'''
rep("'rockwell_afterstory_sections':53})","'rockwell_afterstory_sections':53})\n"+RELEASE33_TAIL)

old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_032_reading.md')",i)
header_text=("# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\n\n"
 "Русский перевод, сборка 033. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047), Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) и Ивана (001–041, включая вложенные воспоминания 009, 017 и 041) переведены полностью в прежних сборках. Сборка 032 открывает ветку Роквелла: rockwell01 (засада чикагских гангстеров и Бакши Кристенсен), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Сборка 033 продолжает rockwell03: отель «Дайана Палас» (dianapalace01–12) — карточная игра с Марго, выборы костей и револьвера и ветка bad-end при Count_CR5≥10. Фамилия Ортолани унифицирована во всех сборках 024–033 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\n\n")
new_header="header="+repr(header_text)+"\n"
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_032_reading.md')","Path('LuckyDog_RU_033_reading.md')")
assert src.count("LuckyDog_RU_032_reading")==0

_anchor="with (MAT/'choice_labels.tsv').open"
assert src.count(_anchor)==1
_it33=("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write("+repr("\n\n## Дополнение 033\n\nСборка 033 продолжает ветку Роквелла (rockwell03_03dianapalace). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (dianapalace04_sub_cr5). Служебные аббревиатуры CR:5 и GD оставлены латиницей как идентификаторы; журнал «‐LUCKYDOG_1» (dianapalace09_b01_b02) — служебный идентификатор флага. Новых итальянских слов переводчик не добавлял.\n")+")\n")
_i=src.index(_anchor)
src=src[:_i]+_it33+src[_i:]

Path('translation_work/build_patch_033.py').write_text(src)
print('build_patch_033.py written',len(src))
