from pathlib import Path
src=Path('translation_work/build_patch_034.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

assert src.count('branch_translated_034')>=8,src.count('branch_translated_034')
src=src.replace('branch_translated_034','branch_translated_035')

NEW035=(['rockwell04_01town','rockwell04_02casablanca01','rockwell04_02casablanca02','rockwell04_02casablanca02_sub_necklace','rockwell04_02casablanca03','rockwell04_02casablanca03_MemPart','rockwell04_02casablanca04','rockwell04_02casablanca04_a01','rockwell04_02casablanca04_a02','rockwell04_02casablanca04_a03','rockwell04_02casablanca04_a03_MemPart','rockwell04_02casablanca04_b','rockwell04_02casablanca05','rockwell04_02casablanca05_sub_ethan','rockwell04_02casablanca06_01','rockwell04_02casablanca06_02','rockwell04_02casablanca06_sub_nightmare','rockwell04_02casablanca06_sub_nightmare_MemPart','rockwell04_02casablanca07','rockwell04_03town','rockwell04_03town_a','rockwell04_03town_b','rockwell04_04casablanca'])
assert len(NEW035)==23,len(NEW035)
assert len(set(NEW035))==23
for k in NEW035:
    assert (Path('translation_work')/(k+'_ru_035.json')).is_file(),k
NEW035_REPR=('['+', '.join(repr(k) for k in NEW035)+']')

rep("for stem in NEW034:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_034.json')",
    "for stem in NEW034:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_034.json')\n"
    "NEW035="+NEW035_REPR+"\n"
    "for stem in NEW035:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_035.json')")
rep("OUT=Path('LuckyDog_RU_patch_034')","OUT=Path('LuckyDog_RU_patch_035')")

rep("label_map.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(1,5)})",
    "label_map.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(1,5)})\n"
    "label_map.update({'マックス':'Макс','リリー':'Лили','デイヴの部下'+chr(0xFF12):'Подчинённый Дейва 2'})")

rep("\nassert len(DISPLAY)==52",
    "\n_d('Memo_Rockwell_Count_CR5_rockwell04_03town_a',chr(0x2010)+'脳内市長',chr(0x2010)+'Мэр в собственной голове')\n"
    "assert len(DISPLAY)==53")
rep("assert len(memo_display)==52","assert len(memo_display)==53")
rep("assert sum(e['occurrences'] for e in memo_display)==60","assert sum(e['occurrences'] for e in memo_display)==61")

rep("'__rockwell03_03dianapalace20_CTRL']",
    "'__rockwell03_03dianapalace20_CTRL','__rockwell04_03town_CTRL']")
rep("CHOICE_MAP.update({'デイバンには戻らねえ':'Не вернусь','殺す価値もねぇ、ってのか？':'Убить не стоит?'})",
    "CHOICE_MAP.update({'デイバンには戻らねえ':'Не вернусь','殺す価値もねぇ、ってのか？':'Убить не стоит?'})\n"
    "CHOICE_MAP.update({'デラウェア川……':'Река Делавэр……','そんなことより':'Лучше другое'})")
rep("25:['Не вернусь','Убить не стоит?']}",
    "25:['Не вернусь','Убить не стоит?'],26:['Река Делавэр……','Лучше другое']}")

rep("previous_files=list(Path('LuckyDog_RU_patch_033/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==488",
    "previous_files=list(Path('LuckyDog_RU_patch_034/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==514")

rep("'patch':'034'","'patch':'035'")
rep("'new_source_blocks':471","'new_source_blocks':787")
rep("'new_voiced_blocks':311","'new_voiced_blocks':314")
rep("'revision_of':'033'","'revision_of':'034'")
rep("'all_previous_sections_match_033_except_localized_memo_display':True",
    "'all_previous_sections_match_034_except_localized_memo_display':True")
rep("'runtime_tested_034':False","'runtime_tested_035':False")
rep("'patch034':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch035':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")

rep("assert len(flat)==len(table)==18840","assert len(flat)==len(table)==19627")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==7665",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==7979")

RELEASE35 = r'''
# Release035: Rockwell04 — Casablanca, Max the necklace, Norman's phone deal.
keys35={'__'+k for k in NEW035}
assert len(keys35)==23
def blocks35(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks35(k) for k in keys35)==787
assert sum(len(translations[k]) for k in keys35)==787
assert sum(sum(map(len,translations[k])) for k in keys35)==972
assert sum(1 for s in scene_stats if s['scene'] in keys35)==23
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys35)==314
def source_commands35(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _gd35(bv,cv):
 return {'query':[{'value':str(bv),'exp':'>=','name':'Count_Baxy'},{'value':str(cv),'exp':'<=','name':'Count_CR5'}],'type':'and'}
expect35={}
P35='__rockwell04_'
def _ch35(a,b):expect35[P35+a+'_CTRL']=chain25(P35+a,P35+b)
_ch35('01town','02casablanca01_CTRL')
_ch35('02casablanca01','02casablanca02_CTRL')
expect35[P35+'02casablanca02_CTRL']=_gate33(P35+'02casablanca02',_gd35(6,7),P35+'02casablanca02_sub_necklace_CTRL',P35+'02casablanca03_CTRL')
_ch35('02casablanca02_sub_necklace','02casablanca03_CTRL')
_ch35('02casablanca03','02casablanca04_CTRL')
_bx35={'query':[{'value':'3','exp':'>=','name':'Count_Baxy'}],'type':'and'}
expect35[P35+'02casablanca04_CTRL']=_gate33(P35+'02casablanca04',_bx35,P35+'02casablanca04_a01_CTRL',P35+'02casablanca04_b_CTRL')
_ch35('02casablanca04_a01','02casablanca04_a02_CTRL')
_ch35('02casablanca04_a02','02casablanca04_a03_CTRL')
_ch35('02casablanca04_a03','02casablanca05_CTRL')
_ch35('02casablanca04_b','02casablanca05_CTRL')
expect35[P35+'02casablanca05_CTRL']=_gate33(P35+'02casablanca05',_gd35(6,7),P35+'02casablanca05_sub_ethan_CTRL',P35+'02casablanca06_01_CTRL')
_ch35('02casablanca05_sub_ethan','02casablanca06_01_CTRL')
_ch35('02casablanca06_01','02casablanca06_02_CTRL')
_nm35={'query':[{'value':'5','exp':'<=','name':'Count_Baxy'},{'value':'8','exp':'>=','name':'Count_CR5'}],'type':'and'}
expect35[P35+'02casablanca06_02_CTRL']=_gate33(P35+'02casablanca06_02',_nm35,P35+'02casablanca06_sub_nightmare_CTRL',P35+'02casablanca07_CTRL')
_ch35('02casablanca06_sub_nightmare','02casablanca07_CTRL')
_ch35('02casablanca07','03town_CTRL')
expect35[P35+'03town_CTRL']=_sel34(P35+'03town',(('デラウェア川……',P35+'03town_a_CTRL'),('そんなことより',P35+'03town_b_CTRL')))
expect35[P35+'03town_a_CTRL']=[debug25(P35+'03town_a'),_p33(Count_CR5='-2'),('call',{'clearAfter':False,'id':P35+'03town_a'}),('call',{'clearAfter':True,'id':P35+'04casablanca_CTRL'})]
_ch35('03town_b','04casablanca_CTRL')
expect35[P35+'04casablanca_CTRL']=chain25(P35+'04casablanca','__rockwell05_01casablanca01_CTRL')
assert len(expect35)==20,len(expect35)
for key,expected in expect35.items():
 assert key in points,key
 assert source_commands35(key)==expected,(key,source_commands35(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif35={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
for k,nb in ((P35+'02casablanca03_MemPart',25),(P35+'02casablanca04_a03_MemPart',6),(P35+'02casablanca06_sub_nightmare_MemPart',8)):
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif35 for x in ev if x['command']=='if'),k
for hn,mp,hp in ((P35+'02casablanca03',P35+'02casablanca03_MemPart',29),(P35+'02casablanca04_a03',P35+'02casablanca04_a03_MemPart',43),(P35+'02casablanca06_sub_nightmare',P35+'02casablanca06_sub_nightmare_MemPart',15)):
 ev=body_events31(hn)
 assert [(x['after_source_block'],x['command']) for x in ev[:2]]==[(hp,'params'),(hp,'call')],hn
 assert ev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert ev[1]['data']=={'clearAfter':False,'id':mp},hn
ev03=body_events31(P35+'02casablanca03')
assert [(x['after_source_block'],x['command']) for x in ev03]==[(29,'params'),(29,'call'),(44,'if'),(45,'endif')],ev03
assert ev03[2]['data']=={'query':[{'value':1,'name':'TextControl_MaxNecklace','exp':'=='}],'type':'or'},ev03[2]
evnk=body_events31(P35+'02casablanca02_sub_necklace')
assert [(x['after_source_block'],x['command']) for x in evnk]==[(18,'params')],evnk
assert evnk[0]['data']=={'randomFlg':False,'parameter':{'TextControl_MaxNecklace':'+1'},'global':False},evnk[0]
evma=body_events31(P35+'03town_a')
assert [(x['after_source_block'],x['command']) for x in evma]==[(18,'params')],evma
assert list(evma[0]['data']['parameter'].items())==[('Memo_Rockwell_Count_CR5_rockwell04_03town_a',chr(0x2010)+'脳内市長')],evma[0]
special35={P35+'02casablanca02_sub_necklace',P35+'02casablanca03',P35+'02casablanca03_MemPart',P35+'02casablanca04_a03',P35+'02casablanca04_a03_MemPart',P35+'02casablanca06_sub_nightmare',P35+'02casablanca06_sub_nightmare_MemPart',P35+'03town_a'}
assert all(body_events31(k)==[] for k in keys35-special35),[k for k in keys35-special35 if body_events31(k)]
order.append(('chapter','Роквелл — «Касабланка»: бордель Лили и Макс'))
order.append(('note','Джан и Бакши ночуют в бывшем борделе Лили-Ураган; Макс с медальоном удачи из журнала «Атлантис» оскорбляет Дейван и CR:5, за что получает по лицу от Джана и становится его «младшим братом». При Count_Baxy>=6 и Count_CR5<=7 Макс получает ожерелье (TextControl_MaxNecklace), от чего зависит одна строка в casablanca03.'))
order.extend(walk_section(P35+'01town'))
order.extend(walk_section(P35+'02casablanca01'))
order.extend(walk_section(P35+'02casablanca02'))
order.extend(walk_section(P35+'02casablanca02_sub_necklace'))
order.extend(walk_section(P35+'02casablanca03'))
order.append(('chapter','Роквелл — «Касабланка»: кухня Бакши и звонок Нормана'))
order.append(('note','Джан избивает Макса, но Бакши перевязывает ему разорванную руку и кормит «блинчиками» из капусты, картошки, бекона, муки и пива с вустерским соусом Ли-Перрин (ветка a при Count_Baxy>=3 длиннее, ветка b короче). Дейву звонит следователь Норман Эйнсуорт и предлагает сделку: бухгалтерию в обмен на арест Итана. При Count_Baxy<=5 и Count_CR5>=8 Джан видит кошмар с голосами братьев из семейства (sub_nightmare с MemPart).'))
order.extend(walk_section(P35+'02casablanca04'))
order.extend(walk_section(P35+'02casablanca04_a01'))
order.extend(walk_section(P35+'02casablanca04_a02'))
order.extend(walk_section(P35+'02casablanca04_a03'))
order.extend(walk_section(P35+'02casablanca04_b'))
order.extend(walk_section(P35+'02casablanca05'))
order.extend(walk_section(P35+'02casablanca05_sub_ethan'))
order.extend(walk_section(P35+'02casablanca06_01'))
order.extend(walk_section(P35+'02casablanca06_02'))
order.extend(walk_section(P35+'02casablanca06_sub_nightmare'))
order.extend(walk_section(P35+'02casablanca07'))
order.append(('chapter','Роквелл — город и возвращение в «Касабланку»'))
order.append(('note','Джан находит на столе пистолет, 50 долларов и записку Итана «Это дарю. Остальное как хочешь — E.M» и уходит бродить по умирающему Роквеллу. Выбор у Делавэра: ветка a (Count_CR5−2, журнал ‐Мэр в собственной голове, размышления о водных правах) или ветка b («Лучше другое» — сразу к Итану). Финал участка: Джан возвращается в «Касабланку» и Лили кормит его саламинным хлебом с чили и кукурузным сиропом; дальше — rockwell05_01casablanca01.'))
order.extend(walk_section(P35+'03town'))
order.extend(walk_section(P35+'03town_a'))
order.extend(walk_section(P35+'03town_b'))
order.extend(walk_section(P35+'04casablanca'))
'''
rep("order.append(('note','Роквелл переведён частично: rockwell01, rockwell02 и rockwell03 до dianapalace22 включительно (отель «Дайана Палас»: карточная игра с Марго, выборы костей и револьвера, ветка bad-end при Count_CR5>=10, переговоры с Чикаго и четыре выбора перед Итаном), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell04_01town.'))",
    RELEASE35+
    "\norder.append(('note','Роквелл переведён частично: rockwell01, rockwell02, rockwell03 (сейфхаус и отель «Дайана Палас» целиком) и rockwell04 целиком (город, «Касабланка», звонок Нормана Эйнсуорта и записка Итана), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell05_01casablanca01.'))")

RELEASE35_TAIL = r'''
# Linear reading chain for Rockwell04 and coverage materials.
seq35=[P35+'01town',P35+'02casablanca01',P35+'02casablanca02',P35+'02casablanca02_sub_necklace',P35+'02casablanca03',P35+'02casablanca04',P35+'02casablanca04_a01',P35+'02casablanca04_a02',P35+'02casablanca04_a03',P35+'02casablanca04_b',P35+'02casablanca05',P35+'02casablanca05_sub_ethan',P35+'02casablanca06_01',P35+'02casablanca06_02',P35+'02casablanca06_sub_nightmare',P35+'02casablanca06_sub_nightmare_MemPart',P35+'02casablanca07',P35+'03town',P35+'03town_a',P35+'03town_b',P35+'04casablanca']
for x,y in zip(seq35,seq35[1:]):adj25(x,y)
assert pos25[(P35+'02casablanca03_MemPart',1)]==pos25[(P35+'02casablanca03',29)]+1
assert pos25[(P35+'02casablanca03',30)]==pos25[(P35+'02casablanca03_MemPart',25)]+1
assert pos25[(P35+'02casablanca04_a03_MemPart',1)]==pos25[(P35+'02casablanca04_a03',43)]+1
assert pos25[(P35+'02casablanca04_a03',44)]==pos25[(P35+'02casablanca04_a03_MemPart',6)]+1
assert pos25[(P35+'02casablanca06_sub_nightmare_MemPart',1)]==pos25[(P35+'02casablanca06_sub_nightmare',15)]+1
transitions35=[]
for _k,_exp in expect35.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions35.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions35)==20
rockwellcov35={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034+NEW035],'source_blocks':4143,
 'voiced_blocks':1664,'screens':4889,'complete':False,'next_untranslated':'__rockwell05_01casablanca01',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_035.json').write_text(json.dumps(rockwellcov35,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_035.json').write_text(json.dumps(transitions35,ensure_ascii=False,indent=2))
report.update({'rockwell_035_sections':23,'rockwell_035_source_blocks':787,'rockwell_035_voiced_blocks':314,
 'rockwell_035_screens':972,'rockwell_035_complete':False,
 'rockwell_next_untranslated':'__rockwell05_01casablanca01',
 'rockwell_afterstory_sections':127})
'''
rep("'rockwell_afterstory_sections':104})","'rockwell_afterstory_sections':104})\n"+RELEASE35_TAIL)

old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_034_reading.md')",i)
header_text=("# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\n\n"
 "Русский перевод, сборка 035. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047), Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) и Ивана (001–041, включая вложенные воспоминания 009, 017 и 041) переведены полностью в прежних сборках. Сборка 032 открывает ветку Роквелла: rockwell01 (засада чикагских гангстеров и Бакши Кристенсен), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Сборка 033 продолжает rockwell03: отель «Дайана Палас» (dianapalace01–12) — карточная игра с Марго, выборы костей и револьвера и ветка bad-end при Count_CR5≥10. Сборка 034 завершает «Дайана Палас» (dianapalace13–22): переговоры с Чикаго, маска Гонсалеса, четыре выбора перед Итаном и признание Джана Лаки-Догом. Сборка 035 завершает rockwell04: город Роквелл, бордель «Касабланка», Макс с медальоном удачи, звонок следователя Нормана Эйнсуорта Дейву и записка Итана «E.M». Фамилия Ортолани унифицирована во всех сборках 024–035 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\n\n")
new_header="header="+repr(header_text)+"\n"
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_034_reading.md')","Path('LuckyDog_RU_035_reading.md')")
assert src.count("LuckyDog_RU_034_reading")==0

_anchor2="with (MAT/'choice_labels.tsv').open"
assert src.count(_anchor2)==1
_it35=("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write("+repr("\n\n## Дополнение 035\n\nСборка 035 продолжает ветку Роквелла (rockwell04). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (02casablanca05), «Fanculo» (04casablanca), «Cazzo» (02casablanca01, 03town), «Cavolo» (02casablanca07), «Cosa Nostra» (03town_a), «Che palle» (03town, блок 20). Служебные аббревиатуры CR:5, GD и BOI оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\n")+")\n")
_i=src.index(_anchor2)
src=src[:_i]+_it35+src[_i:]

Path('translation_work/build_patch_035.py').write_text(src)
print('build_patch_035.py written',len(src))
