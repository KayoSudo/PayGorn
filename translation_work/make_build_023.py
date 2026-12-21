from pathlib import Path
src=Path('translation_work/build_patch_022.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

NEW023="""NEW023=['prison05_01AM01_intro', 'prison05_01AM02_canteen_ep03_01on', 'prison05_01AM02_canteen_ep03_02off', 'prison05_01AM03_cellblock_baksi_ep03', 'prison05_01AM03_cellblock_baksi_ep03_MemPart', 'prison05_01AM04_woodwork_ep03_off', 'prison05_01AM04_woodwork_ep03_on', 'prison05_02PM01_intro', 'prison05_02PM02_canteen_ep04_01', 'prison05_02PM02_canteen_ep04_02', 'prison05_02PM02_canteen_ep04_03', 'prison05_02PM03_woodwork_baksi_ep04_01', 'prison05_02PM03_woodwork_baksi_ep04_02', 'prison05_02PM04_scrapyard_ep03', 'prison05_03Night']"""
rep("NEW022=['prison04_02PM06_cellblock_baksi_ep02_01', 'prison04_02PM06_cellblock_baksi_ep02_02', 'prison04_02PM07_woodwork_ep02_01on', 'prison04_02PM07_woodwork_ep02_02off_01', 'prison04_02PM07_woodwork_ep02_02off_02', 'prison04_03Night']",
    "NEW022=['prison04_02PM06_cellblock_baksi_ep02_01', 'prison04_02PM06_cellblock_baksi_ep02_02', 'prison04_02PM07_woodwork_ep02_01on', 'prison04_02PM07_woodwork_ep02_02off_01', 'prison04_02PM07_woodwork_ep02_02off_02', 'prison04_03Night']\n"+NEW023)
rep("for stem in NEW022:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_022.json')",
    "for stem in NEW022:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_022.json')\nfor stem in NEW023:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_023.json')")
rep("OUT=Path('LuckyDog_RU_patch_022')","OUT=Path('LuckyDog_RU_patch_023')")

# report identity
rep("'patch':'022'","'patch':'023'")
rep("'new_source_blocks':214","'new_source_blocks':541")
rep("'new_voiced_blocks':65","'new_voiced_blocks':197")
rep("'revision_of':'021'","'revision_of':'022'")
rep("'all_previous_sections_match_021_exactly'","'all_previous_sections_match_022_exactly'")
rep("'runtime_tested_022'","'runtime_tested_023'")
rep("'luchino_italian_retained':['Maestro','Cazzo','cavolo','Fanculo']",
    "'luchino_italian_retained':['Maestro','Cazzo','Cavolo','cavolo','Fanculo','l’uomo']")

# two more menu sections
rep("UI_KEYS=['__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL','__prison02_01AM01_intro_CTRL','__prison02_02PM01_intro_CTRL','__prison03_02PM01_intro12_CTRL','__prison04_01AM01_intro02_CTRL','__prison04_02PM04_intro02_CTRL']",
    "UI_KEYS=['__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL','__prison02_01AM01_intro_CTRL','__prison02_02PM01_intro_CTRL','__prison03_02PM01_intro12_CTRL','__prison04_01AM01_intro02_CTRL','__prison04_02PM04_intro02_CTRL','__prison05_01AM01_intro_CTRL','__prison05_02PM01_intro_CTRL']")
rep("assert [x['ru'] for x in local_choices]==(['Столовая','Камерный корпус','Столярная мастерская'] if UI_KEY==UI_KEYS[6] else ['Столовая','Камерный корпус','Свалка металлолома'] if UI_KEY==UI_KEYS[5] else ['Камерный корпус','Столярная мастерская','Свалка металлолома'] if UI_KEY==UI_KEYS[4] else ['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель'] if UI_KEY==UI_KEYS[3] else ['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'] if UI_KEY==UI_KEYS[2] else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])",
    """ expected_labels={0:['Бернардо','Лукино','Иван','Заключённый','Надзиратель'],1:['Бернардо','Лукино','Иван','Заключённый','Надзиратель'],2:['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'],3:['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель'],4:['Камерный корпус','Столярная мастерская','Свалка металлолома'],5:['Столовая','Камерный корпус','Свалка металлолома'],6:['Столовая','Камерный корпус','Столярная мастерская'],7:['Столовая','Камерный корпус','Столярная мастерская','Столярная мастерская'],8:['Столовая','Столярная мастерская','Свалка металлолома']}
 assert [x['ru'] for x in local_choices]==expected_labels[UI_KEYS.index(UI_KEY)]""")
rep("'branch_translated_022'","'branch_translated_023'",7)

# day5 branch readiness for the two new menus
rep(" if call in complete:return all(k in new_scenes for k in complete[call])",
    """ complete['__prison05_01AM01_intro_CTRL_SUB']=['__prison05_01AM02_canteen_ep03_01on','__prison05_01AM02_canteen_ep03_02off']
 complete['__prison05_01AM03_cellblock_baksi_ep03_CTRL']=['__prison05_01AM03_cellblock_baksi_ep03','__prison05_01AM03_cellblock_baksi_ep03_MemPart']
 complete['__prison05_01AM04_woodwork_ep03_off_CTRL']=['__prison05_01AM04_woodwork_ep03_off']
 complete['__prison05_01AM04_woodwork_ep03_on_CTRL']=['__prison05_01AM04_woodwork_ep03_on']
 if call in complete:return all(k in new_scenes for k in complete[call])""")

# historical boundary note
rep("order.append(('note','День 4 полностью переведён. Дальше начинается день 5: его сцены в этой сборке не приведены и пока остаются японскими.'))",
    "order.append(('note','День 4 полностью переведён. Дальше начинается день 5.'))")

rep("'patch022':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()","'patch023':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
rep("label_map['囚人53']='Заключённый 53'","label_map['囚人53']='Заключённый 53'\nlabel_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(54,58)})\nassert approval['N032']['ru']=='Хомер'\nlabel_map['ホーマー']='Хомер'")
# headline numbers
rep("assert len(flat)==len(table)==4394","assert len(flat)==len(table)==4935")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==1395","assert sum(s['voiced_blocks'] for s in scene_stats)==1592")

RELEASE = r'''
# Release023: the whole of day 5 — morning choice, afternoon choice, common night.
d5='__prison05_'
intro23=d5+'01AM01_intro';introctrl23=intro23+'_CTRL';sub23=introctrl23+'_SUB'
canon23=d5+'01AM02_canteen_ep03_01on';canoff23=d5+'01AM02_canteen_ep03_02off'
cell23=d5+'01AM03_cellblock_baksi_ep03';mem23=cell23+'_MemPart'
woodon23=d5+'01AM04_woodwork_ep03_on';woodoff23=d5+'01AM04_woodwork_ep03_off'
introP=d5+'02PM01_intro';introPctrl=introP+'_CTRL'
canA=d5+'02PM02_canteen_ep04_01';canB=d5+'02PM02_canteen_ep04_02';canC=d5+'02PM02_canteen_ep04_03'
wbA=d5+'02PM03_woodwork_baksi_ep04_01';wbB=d5+'02PM03_woodwork_baksi_ep04_02'
scrap=d5+'02PM04_scrapyard_ep03';scrapOn=scrap+'_CTRL_SUB_Giulio_ON';scrapOff=scrap+'_CTRL_SUB_Giulio_OFF'
night23=d5+'03Night';night23ctrl=night23+'_CTRL'
keys23={'__'+k for k in NEW023}
assert len(keys23)==15
assert keys23=={intro23,canon23,canoff23,cell23,mem23,woodon23,woodoff23,introP,canA,canB,canC,wbA,wbB,scrap,night23}
assert not (keys23 & {'__'+k for k in NEW022})
all_d5={k for k,(a,z) in points.items() if k.startswith(d5) and pattern.search(orig[a:z].decode())}
assert all_d5==keys23
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in keys23)==541
assert sum(len(translations[k]) for k in keys23)==541
assert sum(sum(map(len,translations[k])) for k in keys23)==790
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys23)==197
assert sum(s['added_unvoiced_pages'] for s in scene_stats if s['scene'] in keys23)==249
def source_commands23(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
qg23={'query':[{'value':1,'name':'Flag_P_Gonzalez_02','exp':'=='}],'type':'or'}
qn23={'query':[{'value':0,'name':'Flag_P_Simon_02','exp':'=='},{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}
qg1_23={'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'}
qtun={'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='}],'type':'and'}
# Morning entry controller: body first, then three tunnel transfers, then the menu.
assert source_commands23(introctrl23)==[('params',{'randomFlg':False,'parameter':{'DebugIDView':intro23[2:]},'global':False}),('call',{'clearAfter':False,'id':intro23}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':0,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}),('call',{'id':woodon23+'_CTRL','clearAfter':True}),('endif',{}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':1,'name':'Flag_P_Simon_02','exp':'=='}],'type':'and'}),('call',{'id':woodon23+'_CTRL','clearAfter':True}),('endif',{}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':0,'name':'Flag_P_Simon_02','exp':'=='},{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}),('call',{'id':woodoff23+'_CTRL','clearAfter':True}),('endif',{}),
 ('select',{}),('selectlabel',{'label':'食堂','call':sub23}),('selectlabel',{'label':'独房棟','call':cell23+'_CTRL'}),
 ('if',qn23),('selectlabel',{'label':'木工作業場','call':woodoff23+'_CTRL'}),('else',{}),('selectlabel',{'label':'木工作業場','call':woodon23+'_CTRL'}),('endif',{}),('endselect',{})]
assert source_commands23(sub23)==[('if',qg23),('call',{'id':canon23+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':canoff23+'_CTRL','clearAfter':True}),('endif',{})]
assert [d for c,d in get_commands(new_scenes[introctrl23]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',sub23),('Камерный корпус',cell23+'_CTRL'),('Столярная мастерская',woodoff23+'_CTRL'),('Столярная мастерская',woodon23+'_CTRL')]]
assert [d for c,d in get_commands(new_scenes[introPctrl]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',canA+'_CTRL'),('Столярная мастерская',wbA+'_CTRL'),('Свалка металлолома',scrap+'_CTRL')]]
# Luck and flag order in the four morning controllers.
for key,pars,nextc in [
 (canon23,[{'Flag_P_Tunnel':'=1'},{'LuckyPoint':'+10'}],introPctrl),
 (canoff23,[{'Flag_P_Tunnel':'=1'},{'LuckyPoint':'+10'}],introPctrl),
 (cell23,[{'Flag_P_Baxy_01':'=1'},{'Flag_P_Tunnel':'=1'},{'LuckyPoint':'+30'}],introPctrl),
 (woodoff23,[{'Flag_P_Simon_02':'=1'},{'LuckyPoint':'+10'}],introPctrl)]:
 cmd=source_commands23(key+'_CTRL')
 assert [d['id'] for c,d in cmd if c=='call']==[key,'__LuckyProcess',nextc],key
 assert [d['parameter'] for c,d in cmd if c=='params']==[{'DebugIDView':key[2:]}]+pars,key
assert [d['id'] for c,d in source_commands23(woodon23+'_CTRL') if c=='call']==[woodon23,introPctrl]
assert [d['id'] for c,d in source_commands23(night23ctrl) if c=='call']==[night23,'__prison06_01AM01_intro_CTRL']
assert source_commands23(scrapOn)==[('params',{'parameter':{'Flag_P_Tool_01':'=1'},'global':False}),
 ('params',{'randomFlg':False,'global':False,'parameter':{'Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03':'‐${DayPrison}${ActionPrison}スクラップ置場：針金を手配'}}),
 ('params',{'global':False,'randomFlg':False,'parameter':{'LuckyPoint':'+10'}}),('call',{'id':'__LuckyProcess','clearAfter':False})]
assert source_commands23(scrapOff)==[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',{'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}),('call',{'clearAfter':False,'id':scrapOn}),('endif',{})]
assert source_commands23(scrap+'_CTRL')==[('params',{'randomFlg':False,'parameter':{'DebugIDView':scrap[2:]},'global':False}),('call',{'clearAfter':False,'id':scrap}),('call',{'clearAfter':True,'id':night23ctrl})]
# Bodies: no text sits inside an if-branch anywhere in day 5.
for key in sorted(keys23):
 a,z=points[key];text=orig[a:z].decode();depth=0;prev=''
 for line in text.splitlines():
  if line.startswith('\t'):
   if not prev.startswith('\t') and depth>0:raise AssertionError((key,'text inside conditional'))
  elif line.startswith('@@if'):depth+=1
  elif line.startswith('@@endif'):depth-=1
  prev=line
 assert depth==0
body23={}
for key in sorted(keys23):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body23[key]=ev
assert body23[intro23]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'５日目／'},'global':False}},{'after_source_block':29,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
assert body23[introP]==[{'after_source_block':1,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動２／'},'global':False}}]
journals23=[]
for key,bi,flag,text_ja in [
 (canon23,24,'Flag_P_Tunnel','‐${DayPrison}${ActionPrison}食堂：８番房のトンネルを確認'),
 (canoff23,49,'Flag_P_Tunnel','‐${DayPrison}${ActionPrison}食堂：８番房のトンネルを確認'),
 (cell23,27,'Flag_P_Tunnel','‐${DayPrison}${ActionPrison}独房棟：８番房のトンネルを確認'),
 (cell23,54,'Flag_P_Baxy_01','‐${DayPrison}${ActionPrison}独房棟：バクシーの有効利用'),
 (woodoff23,32,'Flag_P_Simon_02','‐${DayPrison}${ActionPrison}木工作業場：シモン爺の移動を手配'),
 (wbA,30,'Flag_P_Baxy_02','‐${DayPrison}${ActionPrison}木工作業場：バクシーを観察')]:
 ev=[e for e in body23[key] if e['command']=='params' and any(k.startswith('Memo_') or k.startswith('Memo_p') for k in e['data'].get('parameter',{}))]
 assert len(ev)==1 or len([e for e in ev if e['after_source_block']==bi])==1,(key,bi)
 e=[e for e in ev if e['after_source_block']==bi][0]
 assert e['data']['parameter']['X' if False else list(e['data']['parameter'])[0]].endswith(text_ja)
 journals23.append({'section':key,'after_source_block':bi,'parameter':list(e['data']['parameter'])[0],'japanese_value':list(e['data']['parameter'].values())[0],'text_moved_into_russian':False})
assert body23[cell23][1]=={'after_source_block':43,'command':'params','data':{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}}
assert body23[cell23][2]=={'after_source_block':43,'command':'call','data':{'clearAfter':False,'id':mem23}}
assert [ (e['after_source_block'],e['command']) for e in body23[scrap]]==[(35,'if'),(35,'call'),(35,'else'),(35,'call'),(35,'endif')]
assert body23[mem23]==[{'after_source_block':0,'command':'if','data':{'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}},{'after_source_block':0,'command':'else','data':{}},{'after_source_block':0,'command':'endif','data':{}},{'after_source_block':43,'command':'if','data':{'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}},{'after_source_block':43,'command':'else','data':{}},{'after_source_block':43,'command':'endif','data':{}}]
for key in [woodon23,canA,canB,canC,wbB,night23]:
 assert body23[key]==[],key
controllers23={}
assert introctrl23 in new_scenes and introPctrl in new_scenes and introctrl23 not in translations and introPctrl not in translations
assert introctrl23 in set(UI_KEYS) and introPctrl in set(UI_KEYS)
for key in [sub23,canon23+'_CTRL',canoff23+'_CTRL',cell23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL',canA+'_CTRL',canB+'_CTRL',canC+'_CTRL',wbA+'_CTRL',wbB+'_CTRL',scrap+'_CTRL',scrapOff,scrapOn,night23ctrl]:
 assert key not in new_scenes
 controllers23[key]=[{'command':c,'data':d} for c,d in source_commands23(key)]
linear23=[{'scene':intro23,'next_control':None,'menu_control':introctrl23,'control_unchanged':True}]+[{'scene':s,'next_control':n,'control_unchanged':True} for s,n in [
 (canon23,introPctrl),(canoff23,introPctrl),(cell23,introPctrl),(woodoff23,introPctrl),(woodon23,introPctrl),
 (introP,introPctrl),(canA,canB+'_CTRL'),(canB,canC+'_CTRL'),(canC,night23ctrl),
 (wbA,wbB+'_CTRL'),(wbB,night23ctrl),(scrap,night23ctrl),(night23,'__prison06_01AM01_intro_CTRL')]]
menu23am={'section':introctrl23,'menu_shown_when_tunnel_unconfirmed':True,'tunnel_transfers_precede_menu':[woodon23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL'],'choices':[{'ja':'食堂','ru':'Столовая','call':sub23,'canteen_variant_condition':qg23,'variants':[canon23,canoff23]},{'ja':'独房棟','ru':'Камерный корпус','call':cell23+'_CTRL'},{'ja':'木工作業場','ru':'Столярная мастерская','call_when_help_pending':woodoff23+'_CTRL','call_otherwise':woodon23+'_CTRL','condition':qn23}],'woodwork_dispatcher_unchanged':True,'every_choice_ends_in_afternoon_intro':True}
menu23pm={'section':introPctrl,'choices':[{'ja':'食堂','ru':'Столовая','call':canA+'_CTRL'},{'ja':'木工作業場','ru':'Столярная мастерская','call':wbA+'_CTRL'},{'ja':'スクラップ置場','ru':'Свалка металлолома','call':scrap+'_CTRL'}],'every_choice_ends_in_night':True}
coverage23={'prefix':d5,'text_sections':sorted(all_d5),'source_blocks':541,'morning_blocks':295,'afternoon_blocks':240,'night_blocks':6,'all_text_sections_translated':True,'day5_complete':True,'includes_all_alternatives':True,'next_control':'__prison06_01AM01_intro_CTRL'}
gate23={'section':scrapOff,'random_parameter':{'Xaicologic':'=8'},'condition':{'value':'3','name':'Xaicologic','exp':'<='},'then_call':scrapOn,'otherwise_nothing':True,'affects_text':False,'rng_distribution_not_assumed':True,'flag_set_only_in_on_branch':'Flag_P_Tool_01'}
night23record={'section':night23,'source_blocks':6,'screens':9,'voiced_blocks':0,'next_control':'__prison06_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
logic23={'controllers':controllers23,'body_control_events':body23,'journals':journals23,'morning_menu':menu23am,'afternoon_menu':menu23pm,'giulio_random_gate':gate23,'day5_entry_control':introctrl23,'luck_helper_not_executed':True,'luck_calls_not_combined':True,'tunnel_flag_set_by_every_morning_branch':True}
# Cross-build reuse: day5 workshop repeats day4's Simon request word for word, with the same voices.
old_wood='__prison04_02PM07_woodwork_ep02_01on'
reuse23=[]
pairs=[(7,10)]+[(a,a+3) for a in range(11,31)]+[(32,35),(33,36),(34,37)]
for si,oi in pairs:
 assert re.sub(r'\s','',lookup[(woodoff23,si)][4])==re.sub(r'\s','',lookup[(old_wood,oi)][4]),(si,oi)
 assert translations[woodoff23][si-1]==translations[old_wood][oi-1],(si,oi)
 reuse23.append({'scene':woodoff23[2:],'source_block':si,'matches_scene':old_wood[2:],'matches_block':oi})
assert len(reuse23)==24
assert len(set(map(lambda e:(e['source_block'],e['matches_block']),reuse23)))==24
for name,data in [('linear_transitions_023',linear23),('day5_menus_023',{'morning':menu23am,'afternoon':menu23pm}),('day5_logic_023',logic23),('day5_coverage_023',coverage23),('day5_journals_023',journals23),('text_reuse_023',reuse23),('day5_random_gate_023',gate23),('day5_night_023',night23record)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_022':report.pop('new_linear_transitions'),'prior_day4_night':report.pop('day4_night'),'prior_day4_pm_remaining_logic':report.pop('day4_pm_remaining_logic'),'prior_day4_coverage':report.pop('day4_coverage'),'prior_text_reuse_pairs_022':report.pop('text_reuse_pairs_found'),'new_linear_transitions':linear23,'day5_menus':{'morning':menu23am,'afternoon':menu23pm},'day5_logic':logic23,'day5_coverage':coverage23,'day5_journals':journals23,'day5_night':night23record,'day5_random_gate':gate23,'day5_complete':True,'day5_all_alternatives_translated':True,'day5_day6_entry_control':'__prison06_01AM01_intro_CTRL','text_reuse_pairs_found':len(reuse23)})
order.append(('chapter','День 5 — утреннее вступление'))
order.append(('note','Общее утро пятого дня. Если тоннель из восьмой камеры уже найден (Flag_P_Tunnel = 1), исходный контроллер по своим условиям уводит игру в мастерскую, и меню не показывается; меню ниже относится к случаю, когда тоннель ещё не подтверждён.'))
order.extend(walk_section(intro23))
order.append(('chapter','День 5 — утренний выбор'))
order.append(('note','Столовая · Камерный корпус · Столярная мастерская. Это альтернативы, а не последовательные встречи: каждая заканчивается переходом к дневному вступлению. Пункт «Столовая» внутри делится по Flag_P_Gonzalez_02, пункт «Столярная мастерская» ведёт в разные сцены в зависимости от флагов Саймона. Удача: +10 в столовой и мастерской, +30 в камерном корпусе; служебный расчёт удачи при проверке не исполняется.'))
order.append(('chapter','День 5 — утренняя ветка: Столовая — вариант после встречи с Гонсалесом'))
order.append(('note','Flag_P_Gonzalez_02 = 1. В игре показывается только один из двух вариантов столовой; ниже приведена альтернатива, а не продолжение.'))
order.extend(walk_section(canon23))
order.append(('chapter','День 5 — утренняя ветка: Столовая — альтернативный вариант'))
order.append(('note','Flag_P_Gonzalez_02 не равен 1. Здесь Джан уже видит, что тоннель занят людьми Гонсалеса, и решает, что козырь всё равно жив.'))
order.extend(walk_section(canoff23))
order.append(('chapter','День 5 — утренняя ветка: Камерный корпус'))
order.append(('note','Вторая альтернатива утреннего меню. В середине сцены, после 43-го исходного блока, вызывается отдельная сцена-воспоминание о Бакши; она приведена здесь же, в порядке вызова, и не является отдельным событием дня.'))
order.extend(walk_section(cell23))
order.append(('chapter','День 5 — утренняя ветка: Столярная мастерская — просьба о Симоне'))
order.append(('note','Flag_P_Simon_01 = 1 и Flag_P_Simon_02 = 0: Джан уже знает о беде старика, но перевод ещё не устроен. Контроллер ставит Flag_P_Simon_02 = 1 и добавляет +10 к удаче. Диалог тот же, что в четвёртый день в варианте с просьбой, и повторяется с теми же голосовыми файлами: обе сцены взаимоисключающие, поэтому аудио не дублируется в одном прохождении.'))
order.extend(walk_section(woodoff23))
order.append(('chapter','День 5 — утренняя ветка: Столярная мастерская — разговор без просьбы'))
order.append(('note','Все остальные комбинации флагов Саймона. Это альтернатива предыдущей сцене, а не её продолжение.'))
order.extend(walk_section(woodon23))
order.append(('chapter','День 5 — день: вступление'))
order.extend(walk_section(introP))
order.append(('chapter','День 5 — дневной выбор'))
order.append(('note','Столовая · Столярная мастерская · Свалка металлолома. Три альтернативы; каждая заканчивается общей ночью пятого дня.'))
order.append(('chapter','День 5 — дневная ветка: Столовая — общая часть'))
order.extend(walk_section(canA))
order.append(('chapter','День 5 — дневная ветка: Столовая — агенты BOI'))
order.append(('note','Продолжение той же ветки. В комнате свиданий Хомер, Ллойд и Джошуа; Джан при этом стоит в коридоре и этого разговора не слышит. Часть сведений здесь — утверждения персонажей, а не подтверждённые факты.'))
order.extend(walk_section(canB))
order.append(('chapter','День 5 — дневная ветка: Столовая — окончание разговора'))
order.append(('note','Непосредственное продолжение предыдущей части. После неё игра переходит к общей ночи пятого дня.'))
order.extend(walk_section(canC))
order.append(('chapter','День 5 — дневная ветка: Столярная мастерская — наблюдение за Бакши, часть 1'))
order.append(('note','Альтернатива дневного меню. Джан ищет годные материалы и видит, как свои же гэдэшники избивают Бакши. Он не вмешивается.'))
order.extend(walk_section(wbA))
order.append(('chapter','День 5 — дневная ветка: Столярная мастерская — часть 2'))
order.append(('note','Продолжение той же сцены: к Бакши подходит старик Саймон. После неё — общая ночь пятого дня.'))
order.extend(walk_section(wbB))
order.append(('chapter','День 5 — дневная ветка: Свалка металлолома'))
order.append(('note','Третья альтернатива дневного меню: Джан просит Джулио и Ивана сделать отмычки. Ветка Джулио в исходнике случайная: при Flag_P_Giulio_01 = 1 она срабатывает сразу, иначе — по случайному значению; флаг инструмента и +10 к удаче ставятся только в сработавшем варианте. Текст от этого не меняется.'))
order.extend(walk_section(scrap))
order.append(('chapter','День 5 — ночь'))
order.append(('note','Общий финал пятого дня после любой из трёх дневных веток; контроллер не изменён и ведёт к началу шестого дня.'))
order.extend(walk_section(night23))
order.append(('note','День 5 полностью переведён. Дальше начинается день 6 (__prison06_01AM01_intro): его сцены в этой сборке не приведены и пока остаются японскими.'))
'''

rep("\n\nflat=[x for x in order if x[0] not in ('heading','chapter','note')]", RELEASE+"\n\nflat=[x for x in order if x[0] not in ('heading','chapter','note')]")

# reading header / filenames / italian note / choice table column
rep("header='# Lucky Dog + bad egg — пролог и первые четыре дня полностью\\n\\nРусский перевод, сборка 022. Утверждённые имена; город Дайван. Полностью переведены пролог и первые четыре дня: все утренние и дневные ветки четвёртого дня, включая камерный корпус, столярную мастерскую и общую ночь. Альтернативы и смены точки зрения отмечены отдельно. Сцены пятого дня пока японские и в этой сборке не приведены. OP, журнал и служебные строки интерфейса не переводились.\\n\\n'",
    "header='# Lucky Dog + bad egg — пролог и первые пять дней полностью\\n\\nРусский перевод, сборка 023. Утверждённые имена; город Дайван. Полностью переведены пролог и первые пять дней: все утренние и дневные ветки пятого дня — столовая с агентами BOI, камерный корпус с воспоминанием о Бакши, мастерская и свалка металлолома, — а также общая ночь. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Сцены шестого дня пока японские и в этой сборке не приведены. OP, журнал и служебные строки интерфейса не переводились.\\n\\n'")
rep("Path('LuckyDog_RU_022_reading.md').write_text(header+'\\n'.join(reading))",
    "Path('LuckyDog_RU_023_reading.md').write_text(header+'\\n'.join(reading))")
rep("with (MAT/'choice_labels.tsv').open('w',encoding='utf-8-sig',newline='') as f:",
    """with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 023\\n\\nВ мастерской пятого дня (вариант с просьбой о Саймоне) Лукино говорит Cavolo (luchino_0145.mp3) и Cazzo (luchino_0150.mp3); в том же диалоге сохранено прежнее l’uomo из сборки 022, потому что это тот же самый разговор, повторённый в другой день. Джан по-прежнему вставляет Ciao и «Exactly». Новых итальянских слов переводчик не добавлял. Ночь, свалки и сцены с агентами BOI итальянских вставок не содержат; имена Ортолани и Грегоретти даны в русской транскрипции, «Коза Ностра» — как устойчивое название.\\n')
with (MAT/'choice_labels.tsv').open('w',encoding='utf-8-sig',newline='') as f:""")


# --- memo/status display localization (player-facing params values) ---------
def sub1(old,new):
    global src
    assert src.count(old)==1,(old[:90],src.count(old))
    src=src.replace(old,new)

DISPLAY_SRC=r"""# Player-facing memo/status text sits inside params values. Keys, flags and the
# command structure stay untouched; only the display string becomes Russian.
DISPLAY={};display_counts={};display_sections={}
def _d(key,ja,ru):
 assert (key,ja) not in DISPLAY,(key,ja)
 DISPLAY[(key,ja)]=ru
for _day in range(1,6):
 _d('DayPrison',chr(0xff10+_day)+'日目／','День %d / '%_day)
for _act in (1,2):
 _d('ActionPrison','行動'+chr(0xff10+_act)+'／','Ход %d / '%_act)
_P='‐${DayPrison}${ActionPrison}'
for _key,_suffix,_ru in [
 ('Memo_Prison_Flag_P_Tunnel_prison04_02PM05_canteen_ep02_01on_03','食堂：８番房のトンネルを確認','Столовая: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Tunnel_prison05_01AM02_canteen_ep03_01on','食堂：８番房のトンネルを確認','Столовая: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Tunnel_prison05_01AM02_canteen_ep03_02off','食堂：８番房のトンネルを確認','Столовая: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Tunnel_prison05_01AM03_cellblock_baksi_ep03','独房棟：８番房のトンネルを確認','Камерный корпус: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Bob_prison04_02PM05_canteen_ep02_01on_02','食堂：一生ボブの子分','Столовая: навеки шестёрка Боба'),
 ('Memo_Prison_Flag_P_Giulio_01_prisonXX_giulio_ep02_subcommonpart','囚人：ジュリオに遭遇','Заключённый: встреча с Джулио'),
 ('Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_01on_01','食堂：ゴンザレス一味に潜入','Столовая: внедрение в банду Гонсалеса'),
 ('Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_02off','食堂：ゴンザレス一味に潜入','Столовая: внедрение в банду Гонсалеса'),
 ('Memo_Prison_Flag_P_prison04_02PM02_on_01','食堂：ゴンザレス一味に接触','Столовая: контакт с бандой Гонсалеса'),
 ('Memo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01','木工作業場：構成員への通達','Столярная мастерская: весть для своих'),
 ('Memo_Prison_Flag_P_Lynch_01_prison03_02PM04_scrapyard_ep01_02','スクラップ置場：構成員への通達','Свалка металлолома: весть для своих'),
 ('Memo_Prison_Flag_P_Simon_01_prison02_02PM02_simon_ep01','シモン爺：シモン爺の窮状','Старик Саймон: бедственное положение'),
 ('Memo_Prison_Flag_P_Simon_01_prison04_01AM03_cellblock_simon_ep02','独房棟：シモン爺の窮状','Камерный корпус: бедственное положение старика Саймона'),
 ('Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on','木工作業場：シモン爺の移動を手配','Столярная мастерская: переброска старика Саймона'),
 ('Memo_Prison_Flag_P_Simon_02_prison05_01AM04_woodwork_ep03_off','木工作業場：シモン爺の移動を手配','Столярная мастерская: переброска старика Саймона'),
 ('Memo_Prison_Flag_P_Baxy_01_prison05_01AM03_cellblock_baksi_ep03','独房棟：バクシーの有効利用','Камерный корпус: Бакши при деле'),
 ('Memo_prison_Flag_P_Baxy_02_prison05_02PM03_woodwork_baksi_ep04_01','木工作業場：バクシーを観察','Столярная мастерская: наблюдение за Бакши'),
 ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта')]:
 _d(_key,_P+_suffix,_P+_ru)
assert len(DISPLAY)==25
VALUE_RE=re.compile(r'"([A-Za-z_][A-Za-z0-9_]*)":"([^"]*)"')
JP_DISPLAY=re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
def display_localize(text,key):
 def repl(m):
  k,v=m.group(1),m.group(2)
  if (k,v) in DISPLAY:
   display_counts[(k,v)]=display_counts.get((k,v),0)+1
   display_sections.setdefault((k,v),set()).add(key)
   return '"%s":"%s"'%(k,DISPLAY[(k,v)])
  return m.group(0)
 return VALUE_RE.sub(repl,text)
def display_unlocalize(text):
 for (k,ja),ru in DISPLAY.items():
  text=text.replace('"%s":"%s"'%(k,ru),'"%s":"%s"'%(k,ja))
 return text
def display_audit(text,key):
 for m in VALUE_RE.finditer(text):
  if m.group(1) in ('DayPrison','ActionPrison') or m.group(1).startswith('Memo_'):
   assert not JP_DISPLAY.search(m.group(2)),(key,m.group(1),m.group(2))
"""
sub1("for key,path in SCENES.items():\n",DISPLAY_SRC+"for key,path in SCENES.items():\n")
sub1(""" previous_keys={x['scene'] for x in json.loads(Path('LuckyDog_RU_patch_021/validation.json').read_text())['scene_statistics']}
 if key in previous_keys:
  previous=Path('LuckyDog_RU_patch_021/materials')/(key[2:]+'_ru_script.txt')
  assert previous.is_file(), 'Missing previous baseline script'
  assert new==previous.read_text(), 'All previous text sections must remain exactly020'""",
""" assembled=new
 new=display_localize(new,key)
 display_audit(new,key)
 assert display_unlocalize(new)==assembled,('Display localization touched non-display bytes',key)
 previous_keys={x['scene'] for x in json.loads(Path('LuckyDog_RU_patch_021/validation.json').read_text())['scene_statistics']}
 if key in previous_keys:
  previous=Path('LuckyDog_RU_patch_021/materials')/(key[2:]+'_ru_script.txt')
  assert previous.is_file(), 'Missing previous baseline script'
  assert display_unlocalize(new)==previous.read_text(), 'All previous text sections must remain exactly020'""")
sub1(" assert new_scenes[key].encode('utf8')==p.read_bytes(),('Changed previous section',key)",
     " assert display_unlocalize(new_scenes[key]).encode('utf8')==p.read_bytes(),('Changed previous section',key)")
sub1("'all_previous_sections_match_022_exactly':True","'all_previous_sections_match_022_except_localized_memo_display':True")
# day-5 journals now carry the Russian display text
sub1(""" journals23.append({'section':key,'after_source_block':bi,'parameter':list(e['data']['parameter'])[0],'japanese_value':list(e['data']['parameter'].values())[0],'text_moved_into_russian':False})""",
""" _pname=list(e['data']['parameter'])[0];_pja=list(e['data']['parameter'].values())[0]
 journals23.append({'section':key,'after_source_block':bi,'parameter':_pname,'japanese_value':_pja,'russian_value':DISPLAY[(_pname,_pja)],'text_moved_into_russian':True})""")
sub1("""for name,data in [('linear_transitions_023',linear23),""",
"""memo_display=[]
for (k,ja),ru in DISPLAY.items():
 _secs=sorted(s for s in display_sections.get((k,ja),()) if s in new_scenes)
 assert _secs,(k,ja)
 memo_display.append({'parameter':k,'japanese':ja,'russian':ru,'occurrences':len(_secs),'sections':_secs})
assert len(memo_display)==25
assert sum(e['occurrences'] for e in memo_display)==32
assert all(s in new_scenes for e in memo_display for s in e['sections'])
for name,data in [('linear_transitions_023',linear23),""")
sub1("('day5_random_gate_023',gate23),('day5_night_023',night23record)]",
     "('day5_random_gate_023',gate23),('day5_night_023',night23record),('memo_display_023',memo_display)]")
sub1("'day5_day6_entry_control':'__prison06_01AM01_intro_CTRL','text_reuse_pairs_found':len(reuse23)})",
     "'day5_day6_entry_control':'__prison06_01AM01_intro_CTRL','text_reuse_pairs_found':len(reuse23),'memo_display_localized':True,'memo_display_entries':len(memo_display),'memo_display_replacements':sum(e['occurrences'] for e in memo_display),'memo_display_material':'memo_display_023.json'})")


sub1("""# Replace in descending byte order so original offsets remain valid during edits.""",
"""# Display strings also appear in one control section (the scrapyard wire memo).
# Such a section may change ONLY in those display strings, nothing else.
display_only={}
for key,(aa,zz) in points.items():
 if key in new_scenes:continue
 text=orig[aa:zz].decode('utf8')
 if not any('"%s":"%s"'%(k,ja) in text for (k,ja) in DISPLAY):continue
 local=display_localize(text,key)
 assert display_unlocalize(local)==text,(key,'display-only section changed beyond display strings')
 display_audit(local,key)
 display_only[key]=local
all_display_only=sorted(display_only)
assert all_display_only==['__prison04_02PM01_intro','__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON','__prison06_01AM03_checkpoint'],all_display_only
# Day 6 still stays fully Japanese; its checkpoint keeps the Japanese action label.
display_only.pop('__prison06_01AM03_checkpoint')
for key,text in display_only.items():
 new_scenes[key]=text
 (MAT/(key[2:]+'_ru_script.txt')).write_text(text,encoding='utf8',newline='')
 (MAT/(key[2:]+'_ja_script.txt')).write_text(orig[points[key][0]:points[key][1]].decode('utf8'),encoding='utf8',newline='')
# Replace in descending byte order so original offsets remain valid during edits.""")
sub1("for key in [sub23,canon23+'_CTRL',canoff23+'_CTRL',cell23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL',canA+'_CTRL',canB+'_CTRL',canC+'_CTRL',wbA+'_CTRL',wbB+'_CTRL',scrap+'_CTRL',scrapOff,scrapOn,night23ctrl]:\n assert key not in new_scenes\n controllers23[key]=[{'command':c,'data':d} for c,d in source_commands23(key)]",
"""for key in [sub23,canon23+'_CTRL',canoff23+'_CTRL',cell23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL',canA+'_CTRL',canB+'_CTRL',canC+'_CTRL',wbA+'_CTRL',wbB+'_CTRL',scrap+'_CTRL',scrapOff,night23ctrl]:
 assert key not in new_scenes
 controllers23[key]=[{'command':c,'data':d} for c,d in source_commands23(key)]
assert scrapOn in new_scenes and display_unlocalize(new_scenes[scrapOn])==orig[points[scrapOn][0]:points[scrapOn][1]].decode('utf8')
assert 'Свалка металлолома: проволока раздобыта' in new_scenes[scrapOn]
controllers23[scrapOn]=[{'command':c,'data':d} for c,d in source_commands23(scrapOn)]""")

sub1("'memo_display_material':'memo_display_023.json'})","'memo_display_material':'memo_display_023.json','localized_display_only_sections':sorted(display_only),'display_only_sections_change_only_display_strings':True})")


sub1("assert pm4 not in new_scenes and pm4.removesuffix('_CTRL') not in new_scenes",
"""_pm4body=pm4.removesuffix('_CTRL')
assert _pm4body in display_only and pm4 not in new_scenes
assert display_unlocalize(new_scenes[_pm4body])==orig[points[_pm4body][0]:points[_pm4body][1]].decode('utf8')""")


sub1("assert entry21 not in new_scenes and entryctrl21 not in new_scenes and woodsub21 not in new_scenes",
     "assert entry21 in display_only and entryctrl21 not in new_scenes and woodsub21 not in new_scenes")


sub1("""reuse22=[]
old_jp={re.sub(r'\\s','',r[4]):(r[0],r[1]) for r in table if r[4] and r[0] not in keys22}
for key in sorted(keys22):
 for bi,pages in enumerate(translations[key],1):
  jp=re.sub(r'\\s','',lookup[(key,bi)][4])
  if jp in old_jp:reuse22.append({'scene':key[2:],'source_block':bi,'matches_scene':old_jp[jp][0][2:],'matches_block':old_jp[jp][1]})""",
"""# Historical record: at build 022 no other translated scene repeated these lines.
# Day-5 reuse is recorded separately in text_reuse_023.json.
reuse22=json.loads(Path('LuckyDog_RU_patch_022/materials/text_reuse_022.json').read_text())
assert reuse22==[]""")

Path('translation_work/build_patch_023.py').write_text(src)
print('build_patch_023.py written',len(src))
