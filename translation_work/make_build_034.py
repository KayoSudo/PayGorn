from pathlib import Path
src=Path('translation_work/build_patch_033.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

assert src.count('branch_translated_033')>=8,src.count('branch_translated_033')
src=src.replace('branch_translated_033','branch_translated_034')

NEW034=(['rockwell03_03dianapalace13','rockwell03_03dianapalace14','rockwell03_03dianapalace14_MemPart','rockwell03_03dianapalace15','rockwell03_03dianapalace16','rockwell03_03dianapalace17','rockwell03_03dianapalace17_a','rockwell03_03dianapalace17_b','rockwell03_03dianapalace17_c','rockwell03_03dianapalace18','rockwell03_03dianapalace18_a','rockwell03_03dianapalace18_b','rockwell03_03dianapalace19','rockwell03_03dianapalace19_a','rockwell03_03dianapalace19_b','rockwell03_03dianapalace20','rockwell03_03dianapalace20_a','rockwell03_03dianapalace20_b','rockwell03_03dianapalace21','rockwell03_03dianapalace21_a','rockwell03_03dianapalace21_b','rockwell03_03dianapalace22'])
assert len(NEW034)==22,len(NEW034)
assert len(set(NEW034))==22
for k in NEW034:
    assert (Path('translation_work')/(k+'_ru_034.json')).is_file(),k
NEW034_REPR=('['+', '.join(repr(k) for k in NEW034)+']')

rep("for stem in NEW033:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_033.json')",
    "for stem in NEW033:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_033.json')\n"
    "NEW034="+NEW034_REPR+"\n"
    "for stem in NEW034:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_034.json')")
rep("OUT=Path('LuckyDog_RU_patch_033')","OUT=Path('LuckyDog_RU_patch_034')")

_H=chr(0x2010)
rep("\nassert len(DISPLAY)==45",
    "\n_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a',chr(0x2010)+'タレコミ',chr(0x2010)+'Наводка')\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b',chr(0x2010)+'タレコミ',chr(0x2010)+'Наводка')\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a',chr(0x2010)+'ゴミクズ',chr(0x2010)+'Отброс')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b',chr(0x2010)+'有名人',chr(0x2010)+'Знаменитость')\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a',chr(0x2010)+'秘密厳守',chr(0x2010)+'Хранить тайну')\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a',chr(0x2010)+'野良犬',chr(0x2010)+'Бродячий пёс')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b',chr(0x2010)+'負け犬',chr(0x2010)+'Проигравший пёс')\n"
    "assert len(DISPLAY)==52")
rep("assert len(memo_display)==45","assert len(memo_display)==52")
rep("assert sum(e['occurrences'] for e in memo_display)==53","assert sum(e['occurrences'] for e in memo_display)==60")

rep("'__rockwell03_03dianapalace09_b01_b01_CTRL']",
    "'__rockwell03_03dianapalace09_b01_b01_CTRL','__rockwell03_03dianapalace17_CTRL','__rockwell03_03dianapalace18_CTRL','__rockwell03_03dianapalace19_CTRL','__rockwell03_03dianapalace20_CTRL']")
rep("CHOICE_MAP.update({'やめる':'Прекратить'})",
    "CHOICE_MAP.update({'やめる':'Прекратить'})\n"
    "CHOICE_MAP.update({'イーサンに伝える':'Итану','バクシーに伝える':'Бакши','黙っておく':'Промолчать'})\n"
    "CHOICE_MAP.update({'俺はもうＣＲ：５じゃねえ':'Не CR:5 уже','用件言ってくれ':'Говори дело'})\n"
    "CHOICE_MAP.update({'言わねぇ':'Не скажу','知らねぇ':'Не знаю'})\n"
    "CHOICE_MAP.update({'デイバンには戻らねえ':'Не вернусь','殺す価値もねぇ、ってのか？':'Убить не стоит?'})")
rep("21:['Прекратить','Бросать']}",
    "21:['Прекратить','Бросать'],22:['Итану','Бакши','Промолчать'],23:['Не CR:5 уже','Говори дело'],24:['Не скажу','Не знаю'],25:['Не вернусь','Убить не стоит?']}")

rep("previous_files=list(Path('LuckyDog_RU_patch_032/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==456",
    "previous_files=list(Path('LuckyDog_RU_patch_033/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==488")

rep("'patch':'033'","'patch':'034'")
rep("'new_source_blocks':686","'new_source_blocks':471")
rep("'new_voiced_blocks':249","'new_voiced_blocks':311")
rep("'revision_of':'032'","'revision_of':'033'")
rep("'all_previous_sections_match_032_except_localized_memo_display':True",
    "'all_previous_sections_match_033_except_localized_memo_display':True")
rep("'runtime_tested_033':False","'runtime_tested_034':False")
rep("'patch033':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch034':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")

rep("assert len(flat)==len(table)==18369","assert len(flat)==len(table)==18840")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==7354",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==7665")

RELEASE34 = r'''
# Release034: Diana Palace — Chicago talks, Ethan reveals Gian as Lucky Dog, four choices.
keys34={'__'+k for k in NEW034}
assert len(keys34)==22
def blocks34(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks34(k) for k in keys34)==471
assert sum(len(translations[k]) for k in keys34)==471
assert sum(sum(map(len,translations[k])) for k in keys34)==515
assert sum(1 for s in scene_stats if s['scene'] in keys34)==22
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys34)==311
def source_commands34(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _p34(**kw):return ('params',{'randomFlg':False,'parameter':kw,'global':False})
def _lp34():return ('call',{'clearAfter':False,'id':'__LuckyProcess'})
def _sel34(scene,labels,disabled=False):
 ev=[debug25(scene),('call',{'clearAfter':False,'id':scene}),('select',{})]
 for l,c in labels:
  d={'disabled':False,'label':l,'call':c} if disabled else {'label':l,'call':c}
  ev.append(('selectlabel',d))
 ev.append(('endselect',{}));return ev
def _br34(scene,prms,nxt):
 return [debug25(scene)]+[_p34(**p) for p in prms]+[_lp34(),('call',{'clearAfter':False,'id':scene}),('call',{'clearAfter':True,'id':nxt})]
P34='__rockwell03_03dianapalace'
expect34={}
for _a,_b in ((P34+'13',P34+'14_CTRL'),(P34+'14',P34+'15_CTRL'),(P34+'15',P34+'16_CTRL'),(P34+'16',P34+'17_CTRL')):
 expect34[_a+'_CTRL']=chain25(_a,_b)
expect34[P34+'17_CTRL']=_sel34(P34+'17',(('イーサンに伝える',P34+'17_a_CTRL'),('バクシーに伝える',P34+'17_b_CTRL'),('黙っておく',P34+'17_c_CTRL')))
expect34[P34+'17_a_CTRL']=_br34(P34+'17_a',[{'Count_Baxy':'+3'},{'LuckyPoint':'+5'}],P34+'18_CTRL')
expect34[P34+'17_b_CTRL']=_br34(P34+'17_b',[{'Count_Baxy':'+3'},{'LuckyPoint':'+5'}],P34+'18_CTRL')
expect34[P34+'17_c_CTRL']=chain25(P34+'17_c',P34+'18_CTRL')
expect34[P34+'18_CTRL']=_sel34(P34+'18',(('俺はもうＣＲ：５じゃねえ',P34+'18_a_CTRL'),('用件言ってくれ',P34+'18_b_CTRL')))
expect34[P34+'18_a_CTRL']=_br34(P34+'18_a',[{'Count_Baxy':'+1'},{'LuckyPoint':'+5'}],P34+'19_CTRL')
expect34[P34+'18_b_CTRL']=_br34(P34+'18_b',[{'Count_CR5':'+1'},{'LuckyPoint':'+3'}],P34+'19_CTRL')
expect34[P34+'19_CTRL']=_sel34(P34+'19',(('言わねぇ',P34+'19_a_CTRL'),('知らねぇ',P34+'19_b_CTRL')))
expect34[P34+'19_a_CTRL']=_br34(P34+'19_a',[{'Count_Baxy':'+1'},{'LuckyPoint':'+5'}],P34+'20_CTRL')
expect34[P34+'19_b_CTRL']=chain25(P34+'19_b',P34+'20_CTRL')
expect34[P34+'20_CTRL']=_sel34(P34+'20',(('デイバンには戻らねえ',P34+'20_a_CTRL'),('殺す価値もねぇ、ってのか？',P34+'20_b_CTRL')))
expect34[P34+'20_a_CTRL']=_br34(P34+'20_a',[{'Count_Baxy':'+1'},{'LuckyPoint':'+5'}],P34+'21_CTRL')
expect34[P34+'20_b_CTRL']=_br34(P34+'20_b',[{'Count_CR5':'+1'},{'LuckyPoint':'+3'}],P34+'21_CTRL')
_cr5le34={'query':[{'value':'5','exp':'<=','name':'Count_CR5'}],'type':'and'}
expect34[P34+'21_CTRL']=_gate33(P34+'21',_cr5le34,P34+'21_a_CTRL',P34+'21_b_CTRL')
expect34[P34+'21_a_CTRL']=chain25(P34+'21_a',P34+'22_CTRL')
expect34[P34+'21_b_CTRL']=chain25(P34+'21_b',P34+'22_CTRL')
expect34[P34+'22_CTRL']=chain25(P34+'22','__rockwell04_01town_CTRL')
assert len(expect34)==21,len(expect34)
for key,expected in expect34.items():
 assert key in points,key
 assert source_commands34(key)==expected,(key,source_commands34(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif34={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
evmp=body_events31(P34+'14_MemPart')
assert [(x['after_source_block'],x['command']) for x in evmp]==[(0,'if'),(0,'else'),(0,'endif'),(21,'if'),(21,'else'),(21,'endif')],evmp
assert all(x['data']==stdif34 for x in evmp if x['command']=='if'),evmp
ev14=body_events31(P34+'14')
assert [(x['after_source_block'],x['command']) for x in ev14]==[(11,'params'),(11,'if'),(11,'params'),(11,'endif'),(11,'call'),(11,'params'),(11,'call')],ev14
assert ev14[0]['data']=={'randomFlg':False,'parameter':{'LuckyExceed':'=0'},'global':False},ev14[0]
assert ev14[1]['data']=={'query':[{'value':70,'name':'LuckyPoint','exp':'>'}],'type':'or'},ev14[1]
assert ev14[2]['data']=={'randomFlg':False,'parameter':{'LuckyPoint':'=70'},'global':False},ev14[2]
assert ev14[4]['data']=={'clearAfter':False,'id':'__LuckyProcess'},ev14[4]
assert ev14[5]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},ev14[5]
assert ev14[6]['data']=={'clearAfter':False,'id':P34+'14_MemPart'},ev14[6]
memo34={P34+'17_a':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a')],P34+'17_b':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b')],P34+'18_a':[(5,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a')],P34+'18_b':[(1,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b')],P34+'19_a':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a')],P34+'20_a':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a')],P34+'20_b':[(7,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b')]}
for k,mems in memo34.items():
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev if x['command']!='message']==[(p,'params') for p,_m in mems],(k,ev)
 for pos,mk in mems:
  assert any(x['after_source_block']==pos and x['command']=='params' and list(x['data']['parameter'].keys())[0]==mk for x in ev),(k,pos)
special34={P34+'14',P34+'14_MemPart'}|set(memo34)
assert all(body_events31(k)==[] for k in keys34-special34),[k for k in keys34-special34 if body_events31(k)]
order.append(('chapter','Роквелл — «Дайана Палас»: переговоры с Чикаго'))
order.append(('note','После плохой концовки-альтернативы Дейв приводит Джана к Итану; Бакши пугает чикагских боссов маской содранного лица Гонсалеса и удерживает бухгалтерию как залог. В dianapalace14 после 11-го блока LuckyPoint обрезается до 70 и идёт вложенное воспоминание MemPart.'))
order.extend(walk_section(P34+'13'))
order.extend(walk_section(P34+'14'))
order.extend(walk_section(P34+'15'))
order.extend(walk_section(P34+'16'))
order.append(('chapter','Роквелл — «Дайана Палас»: Итан и Лаки-Дог'))
order.append(('note','Четыре выбора подряд: рассказать Итану или Бакши про Дейва (или промолчать), заявить «Не CR:5 уже» или спросить дело, «Не скажу» или «Не знаю», «Не вернусь» в Дайван или «Убить не стоит?». Итан освобождает Джана, называет его Лаки-Догом Алессандро и предлагает любой путь; при Count_CR5<=5 Бакши получает щенка поиграть подольше (21_a), иначе — короче (21_b). Финал: бухгалтерия спрятана в холстере на груди Джана, выход по пожарной лестнице к rockwell04_01town.'))
order.extend(walk_section(P34+'17'))
order.extend(walk_section(P34+'17_a'))
order.extend(walk_section(P34+'17_b'))
order.extend(walk_section(P34+'17_c'))
order.extend(walk_section(P34+'18'))
order.extend(walk_section(P34+'18_a'))
order.extend(walk_section(P34+'18_b'))
order.extend(walk_section(P34+'19'))
order.extend(walk_section(P34+'19_a'))
order.extend(walk_section(P34+'19_b'))
order.extend(walk_section(P34+'20'))
order.extend(walk_section(P34+'20_a'))
order.extend(walk_section(P34+'20_b'))
order.extend(walk_section(P34+'21'))
order.extend(walk_section(P34+'21_a'))
order.extend(walk_section(P34+'21_b'))
order.extend(walk_section(P34+'22'))
'''
rep("order.append(('note','Роквелл переведён частично: rockwell01, rockwell02 и rockwell03 до dianapalace12 включительно (отель «Дайана Палас»: карточная игра, выборы костей и револьвера и ветка bad-end при Count_CR5>=10), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace13.'))",
    RELEASE34+
    "\norder.append(('note','Роквелл переведён частично: rockwell01, rockwell02 и rockwell03 до dianapalace22 включительно (отель «Дайана Палас»: карточная игра с Марго, выборы костей и револьвера, ветка bad-end при Count_CR5>=10, переговоры с Чикаго и четыре выбора перед Итаном), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell04_01town.'))")

RELEASE34_TAIL = r'''
# Linear reading chain for Diana Palace continuation and coverage materials.
seq34=[P34+'13',P34+'14',P34+'15',P34+'16',P34+'17',P34+'17_a',P34+'17_b',P34+'17_c',P34+'18',P34+'18_a',P34+'18_b',P34+'19',P34+'19_a',P34+'19_b',P34+'20',P34+'20_a',P34+'20_b',P34+'21',P34+'21_a',P34+'21_b',P34+'22']
for x,y in zip(seq34,seq34[1:]):adj25(x,y)
assert pos25[(P34+'14_MemPart',1)]==pos25[(P34+'14',11)]+1
assert pos25[(P34+'14',12)]==pos25[(P34+'14_MemPart',21)]+1
transitions34=[]
for _k,_exp in expect34.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions34.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions34)==21
rockwellcov34={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034],'source_blocks':3356,
 'voiced_blocks':1350,'screens':3917,'complete':False,'next_untranslated':'__rockwell04_01town',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_034.json').write_text(json.dumps(rockwellcov34,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_034.json').write_text(json.dumps(transitions34,ensure_ascii=False,indent=2))
report.update({'rockwell_034_sections':22,'rockwell_034_source_blocks':471,'rockwell_034_voiced_blocks':311,
 'rockwell_034_screens':515,'rockwell_034_complete':False,
 'rockwell_next_untranslated':'__rockwell04_01town',
 'rockwell_afterstory_sections':104})
'''
rep("'rockwell_afterstory_sections':82})","'rockwell_afterstory_sections':82})\n"+RELEASE34_TAIL)

old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_033_reading.md')",i)
header_text=("# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\n\n"
 "Русский перевод, сборка 034. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047), Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) и Ивана (001–041, включая вложенные воспоминания 009, 017 и 041) переведены полностью в прежних сборках. Сборка 032 открывает ветку Роквелла: rockwell01 (засада чикагских гангстеров и Бакши Кристенсен), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Сборка 033 продолжает rockwell03: отель «Дайана Палас» (dianapalace01–12) — карточная игра с Марго, выборы костей и револьвера и ветка bad-end при Count_CR5≥10. Сборка 034 завершает «Дайана Палас» (dianapalace13–22): переговоры с Чикаго, маска Гонсалеса, четыре выбора перед Итаном и признание Джана Лаки-Догом. Фамилия Ортолани унифицирована во всех сборках 024–034 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\n\n")
new_header="header="+repr(header_text)+"\n"
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_033_reading.md')","Path('LuckyDog_RU_034_reading.md')")
assert src.count("LuckyDog_RU_033_reading")==0

_anchor="with (MAT/'italian_notes.md').open"
assert src.count(_anchor)>=1,src.count(_anchor)
_it34=("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write("+repr("\n\n## Дополнение 034\n\nСборка 034 продолжает ветку Роквелла (rockwell03_03dianapalace). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (dianapalace20_b), «Cazzo» (dianapalace20, как катакана-транслитерация у Джана). Служебные аббревиатуры CR:5 и GD оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\n")+")\n")
_i=src.index(_anchor)
_i=src.index(_anchor,_i+1)
src=src[:_i]+_it34+src[_i:]

Path('translation_work/build_patch_034.py').write_text(src)
print('build_patch_034.py written',len(src))
