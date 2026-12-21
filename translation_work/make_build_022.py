from pathlib import Path
src=Path('translation_work/build_patch_021.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:70],src.count(old))
    src=src.replace(old,new)

rep('"""Cumulative patch 021; run from /home/user. Requires UnityPy and Pillow.',
    '"""Cumulative patch 022; run from /home/user/PayGorn. Requires UnityPy and Pillow.')
rep("SRC=Path('repo');OUT=Path('LuckyDog_RU_patch_021');MAT=OUT/'materials'",
    "SRC=Path('originals');OUT=Path('LuckyDog_RU_patch_022');MAT=OUT/'materials'")
rep("""for stem in NEW021:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_021.json')""",
    """for stem in NEW021:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_021.json')

NEW022=['prison04_02PM06_cellblock_baksi_ep02_01', 'prison04_02PM06_cellblock_baksi_ep02_02', 'prison04_02PM07_woodwork_ep02_01on', 'prison04_02PM07_woodwork_ep02_02off_01', 'prison04_02PM07_woodwork_ep02_02off_02', 'prison04_03Night']
for stem in NEW022:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_022.json')""")
rep("""label_map['囚人52']='Заключённый 52'""",
    """label_map['囚人52']='Заключённый 52'
label_map['囚人53']='Заключённый 53'
label_map['囚人Ｄ']='Заключённый D'
label_map['州兵２']='Гвардеец 2'""")
src=src.replace('LuckyDog_RU_patch_020','LuckyDog_RU_patch_021')
rep('assert len(previous_files)==107','assert len(previous_files)==118')
rep("'all_previous_sections_match_020_exactly':True","'all_previous_sections_match_021_exactly':True")
rep("'revision_of':'020'","'revision_of':'021'")
rep("'new_source_blocks':329,'new_voiced_blocks':124","'new_source_blocks':214,'new_voiced_blocks':65")
rep("'runtime_tested_021':False","'runtime_tested_022':False")
rep("'patch021':hashlib.sha256","'patch022':hashlib.sha256")
src=src.replace('branch_translated_021','branch_translated_022')
rep("assert [x['branch_translated_022'] for x in choices21]==[True,False,False]",
    "assert [x['branch_translated_022'] for x in choices21]==[True,True,True]")
rep("untranslated21=sorted(allpm21-keys21);assert len(untranslated21)==5 and all(k not in new_scenes for k in untranslated21)",
    "untranslated21=sorted(allpm21-keys21-{'__'+k for k in NEW022});assert not untranslated21 and allpm21<=set(new_scenes)")
rep("assert night21 not in new_scenes and night21.removesuffix('_CTRL') not in new_scenes",
    "assert night21 not in new_scenes")
rep("'untranslated_text_sections':untranslated21,'canteen_complete':True,'pm_all_branches_complete':False,'night_untranslated_control':night21}",
    "'untranslated_text_sections':untranslated21,'canteen_complete':True,'pm_all_branches_complete':True,'night_text_translated':True,'night_control_unchanged':night21}")
rep("'untranslated_branches_remain_accessible':True}","'all_menu_branches_translated':True}")
rep("report={'patch':'021'","report={'patch':'022'")
rep("Три альтернативные ветки. В 021 полностью переведена только столовая. Другие пункты доступны, но ведут к японским сценам.","Три альтернативные ветки. Все три переведены; каждая заканчивается общей ночью четвёртого дня.")
rep('assert len(flat)==len(table)==4180','assert len(flat)==len(table)==4394')
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==1330","assert sum(s['voiced_blocks'] for s in scene_stats)==1395")
rep("""header='# Lucky Dog + bad egg — пролог, три полных дня и часть четвёртого\\n\\nРусский перевод, сборка 021. Утверждённые имена; город Дайван. Полностью переведены пролог, первые три дня и утро четвёртого. Добавлены оба варианта дневного вступления и вся дневная ветка столовой, включая оба продолжения. Дневные камерный корпус, столярная мастерская и ночь четвёртого дня пока японские. Альтернативы и смены точки зрения отмечены отдельно. OP, журнал и служебные строки интерфейса не переводились.\\n\\n'
Path('LuckyDog_RU_021_reading.md')""",
    """header='# Lucky Dog + bad egg — пролог и первые четыре дня полностью\\n\\nРусский перевод, сборка 022. Утверждённые имена; город Дайван. Полностью переведены пролог и первые четыре дня: все утренние и дневные ветки четвёртого дня, включая камерный корпус, столярную мастерскую и общую ночь. Альтернативы и смены точки зрения отмечены отдельно. Сцены пятого дня пока японские и в этой сборке не приведены. OP, журнал и служебные строки интерфейса не переводились.\\n\\n'
Path('LuckyDog_RU_022_reading.md')""")
rep("""f.write('\\n\\n## Дополнение 021\\n\\nВ общей дневной сцене столовой, блок 65, Джан произносит исходное ル・オモ — l’uomo. Итальянское слово сохранено рядом с исходным пояснением «мужчина среди мужчин». Это реплика Джана (gian_0440.mp3), не Лукино. Лукино в новой партии не говорит; все прежние его итальянские вставки сохранены.\\n')""",
    """f.write('\\n\\n## Дополнение 022\\n\\nЛукино в столярной мастерской один раз произносит ル・オモ — l’uomo (luchino_0114.mp3, блок 27 ветки с просьбой о Саймоне). В 021 это же слово говорил Джан; здесь оно принадлежит Лукино и сохранено по-итальянски без пояснения в скобках, потому что рядом стоит его же намёк на «мужчину». Там же Лукино говорит Cazzo (luchino_0115.mp3), а Джан — Ciao (gian_0478.mp3). Новых итальянских вставок переводчик не добавлял; сцена без утреннего Саймона итальянских слов не содержит.\\n')""")

release22=r'''
# Release022: the remaining day4 PM branches (cellblock, woodwork) and the common night.
pm22='__prison04_02PM'
cell22a=pm22+'06_cellblock_baksi_ep02_01';cell22b=pm22+'06_cellblock_baksi_ep02_02'
woodon22=pm22+'07_woodwork_ep02_01on'
woodoff22a=pm22+'07_woodwork_ep02_02off_01';woodoff22b=pm22+'07_woodwork_ep02_02off_02'
night22='__prison04_03Night';nightctrl22=night22+'_CTRL'
keys22={'__'+k for k in NEW022}
assert keys22=={cell22a,cell22b,woodon22,woodoff22a,woodoff22b,night22}
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in keys22)==214
assert sum(len(translations[k]) for k in keys22)==214
assert sum(sum(map(len,translations[k])) for k in keys22)==313
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys22)==65
allpm22={k for k,(a,z) in points.items() if k.startswith(pm22) and pattern.search(orig[a:z].decode())}
assert len(allpm22)==15 and allpm22<=set(new_scenes)
assert [x['branch_translated_022'] for x in ui_choices if x['section']==menu21]==[True,True,True]
assert woodsub21 not in new_scenes
def source_commands22(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
def debugid22(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
assert source_commands22(cell22a+'_CTRL')==[debugid22(cell22a),('call',{'clearAfter':False,'id':cell22a}),('call',{'clearAfter':True,'id':cell22b+'_CTRL'})]
assert source_commands22(cell22b+'_CTRL')==[debugid22(cell22b),('call',{'clearAfter':False,'id':cell22b}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(woodon22+'_CTRL')==[debugid22(woodon22),('params',{'randomFlg':False,'parameter':{'Flag_P_Simon_02':'=1'},'global':False}),('call',{'clearAfter':False,'id':woodon22}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(woodoff22a+'_CTRL')==[debugid22(woodoff22a),('call',{'clearAfter':False,'id':woodoff22a}),('call',{'clearAfter':True,'id':woodoff22b+'_CTRL'})]
assert source_commands22(woodoff22b+'_CTRL')==[debugid22(woodoff22b),('call',{'clearAfter':False,'id':woodoff22b}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(nightctrl22)==[debugid22(night22),('call',{'clearAfter':False,'id':night22}),('call',{'clearAfter':True,'id':'__prison05_01AM01_intro_CTRL'})]
for key in [cell22a+'_CTRL',cell22b+'_CTRL',woodon22+'_CTRL',woodoff22a+'_CTRL',woodoff22b+'_CTRL',nightctrl22]:
 assert key not in new_scenes
body22={}
for key in sorted(keys22):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body22[key]=ev
journal22={'after_source_block':35,'command':'params','data':{'randomFlg':False,'parameter':{'Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on':'‐${DayPrison}${ActionPrison}木工作業場：シモン爺の移動を手配'},'global':False}}
assert body22[woodon22]==[journal22]
assert all(not ev for k,ev in body22.items() if k!=woodon22)
assert '__LuckyProcess' not in new_scenes
linear22=[{'scene':a,'next':b,'control_unchanged':True} for a,b in [(cell22a,cell22b),(cell22b,night22),(woodon22,night22),(woodoff22a,woodoff22b),(woodoff22b,night22)]]
for edge in linear22:
 key=edge['scene'];calls=[d for c,d in source_commands22(key+'_CTRL') if c=='call']
 expected=[{'clearAfter':False,'id':key}]+([{'clearAfter':False,'id':'__LuckyProcess'}] if key==woodon22 else [])+[{'clearAfter':True,'id':edge['next']+'_CTRL'}]
 assert calls==expected
controllers22={k:[{'command':c,'data':d} for c,d in source_commands22(k)] for k in [cell22a+'_CTRL',cell22b+'_CTRL',woodon22+'_CTRL',woodoff22a+'_CTRL',woodoff22b+'_CTRL',nightctrl22]}
logic22={'controllers':controllers22,'body_control_events':body22,'woodwork_journal':journal22,'simon02_flag_before_body':True,'luck_request_after_body':True,'luck_helper_not_executed':True,'woodwork_dispatcher_unchanged':True,'day5_entry_control':'__prison05_01AM01_intro_CTRL'}
all_day4={k for k,(a,z) in points.items() if k.startswith('__prison04_') and pattern.search(orig[a:z].decode())}
assert len(all_day4)==24
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in all_day4)==819
assert all_day4<=set(new_scenes)
coverage22={'prefix':'__prison04_','text_sections':sorted(all_day4),'source_blocks':819,'all_text_sections_translated':True,'day4_complete':True,'pm_remaining_branches_complete':True,'night_translated':True,'next_control':'__prison05_01AM01_intro_CTRL'}
night22record={'section':night22,'source_blocks':15,'screens':25,'voiced_blocks':0,'next_control':'__prison05_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
reuse22=[]
old_jp={re.sub(r'\s','',r[4]):(r[0],r[1]) for r in table if r[4] and r[0] not in keys22}
for key in sorted(keys22):
 for bi,pages in enumerate(translations[key],1):
  jp=re.sub(r'\s','',lookup[(key,bi)][4])
  if jp in old_jp:reuse22.append({'scene':key[2:],'source_block':bi,'matches_scene':old_jp[jp][0][2:],'matches_block':old_jp[jp][1]})
for name,data in [('linear_transitions_022',linear22),('day4_pm_remaining_logic_022',logic22),('day4_pm_coverage_022',coverage22),('day4_night_022',night22record),('text_reuse_022',reuse22)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_021':linear21,'new_linear_transitions':linear22,'day4_pm_remaining_branches_complete':True,'day4_complete':True,'day4_night':night22record,'day4_pm_remaining_logic':logic22,'day4_coverage':coverage22,'text_reuse_pairs_found':len(reuse22)})
order.append(('chapter','День 4 — дневная ветка: Камерный корпус, часть 1'))
order.append(('note','Третья альтернатива дневного меню четвёртого дня, а не продолжение столовой. В коридоре корпуса Джан натыкается на больного заключённого и на бандитов GD. Имя Старк произносит один из них; рассказчик не знает больше, чем видит.'))
order.extend(walk_section(cell22a))
order.append(('chapter','День 4 — дневная ветка: Камерный корпус, часть 2'))
order.append(('note','Непосредственное продолжение предыдущей части: тот же коридор, те же люди. После неё игра переходит к общей ночи четвёртого дня, а не к мастерской.'))
order.extend(walk_section(cell22b))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант с просьбой о Саймоне'))
order.append(('note','Этот вариант показывается, когда Flag_P_Simon_01 = 1, то есть когда утром Джан застал Саймона в корпусе. Ниже приведена альтернатива, а не следующая встреча. Контроллер ставит Flag_P_Simon_02 = 1 и добавляет +10 к удаче; служебный расчёт удачи при проверке не исполняется.'))
order.extend(walk_section(woodon22))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть 1'))
order.append(('note','Flag_P_Simon_01 не равен 1. Просьбы о переводе Саймона здесь нет: Джан пришёл за сведениями о расписании обходов. Обе части относятся к одной ветке.'))
order.extend(walk_section(woodoff22a))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть 2'))
order.append(('note','Продолжение той же встречи, не вторая встреча. Здесь Лукино говорит l’uomo по-итальянски; слово сохранено, как и прежние его итальянские вставки.'))
order.extend(walk_section(woodoff22b))
order.append(('chapter','День 4 — ночь'))
order.append(('note','Общий финал четвёртого дня после любой из трёх дневных веток. Не продолжение конкретной мастерской.'))
order.extend(walk_section(night22))
order.append(('note','День 4 полностью переведён. Дальше начинается день 5: его сцены в этой сборке не приведены и пока остаются японскими.'))
'''
rep("order.append(('note','Здесь перевод 021 заканчивается. Дневные ветки камерного корпуса и столярной мастерской, общая ночь четвёртого дня и дальнейшие сцены пока японские.'))\n",
    release22+"\n")
Path('translation_work/build_patch_022.py').write_text(src)
print('build_patch_022.py written',len(src))
