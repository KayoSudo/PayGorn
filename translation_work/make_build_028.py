from pathlib import Path
src=Path('translation_work/build_patch_027.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ----------------------------------------------------
NEW028=(['as02_luchino_%03d'%i for i in range(1,9)]
 +['as02_luchino_009_MemPart']
 +['as02_luchino_%03d'%i for i in range(10,19)])
assert len(NEW028)==18,len(NEW028)
assert len(set(NEW028))==18
for k in NEW028:
    assert (Path('translation_work')/(k+'_ru_028.json')).is_file(),k
NEW028_REPR=('['+', '.join(repr(k) for k in NEW028)+']')

rep("for stem in NEW027:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_027.json')",
    "for stem in NEW027:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_027.json')\n"
    "NEW028="+NEW028_REPR+"\n"
    "for stem in NEW028:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_028.json')")
rep("OUT=Path('LuckyDog_RU_patch_027')","OUT=Path('LuckyDog_RU_patch_028')")

# --- speaker labels that first appear in Luchino's epilogue scenes 001-018 --
rep("label_map['ヤクザ'+chr(0xFF15)]='Бандит 5'",
    "label_map['ヤクザ'+chr(0xFF15)]='Бандит 5'\n"
    "label_map.update({'ストレイフ':'Штрайф','バンディーニ':'Бандини',\n"
    " 'バンディーニ夫人':'госпожа Бандини','フーヴァー':'Гувер','ベアトリーチェ':'Беатриче'})\n"
    "label_map.update({'運転手':'Шофёр','助役':'Вице-мэр','医者':'Врач','市議':'Член горсовета','部下':'Подчинённый'})\n"
    "label_map.update({'捜査員'+chr(0xFF10+i):'Следователь '+str(i) for i in range(1,3)})\n"
    "label_map.update({'看護婦'+chr(0xFF10+i):'Медсестра '+str(i) for i in range(1,3)})\n"
    "label_map.update({'紳士'+chr(0xFF10+i):'Джентльмен '+str(i) for i in range(1,5)})\n"
    "label_map.update({'レディ'+chr(0xFF10+i):'Леди '+str(i) for i in range(1,3)})\n"
    "label_map.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_026/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==245",
    "previous_files=list(Path('LuckyDog_RU_patch_027/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==271")

# --- report identity --------------------------------------------------------
rep("'patch':'027'","'patch':'028'")
rep("'new_source_blocks':957","'new_source_blocks':1046")
rep("'new_voiced_blocks':459","'new_voiced_blocks':456")
rep("'revision_of':'026'","'revision_of':'027'")
rep("'all_previous_sections_match_026_except_localized_memo_display':True",
    "'all_previous_sections_match_027_except_localized_memo_display':True")
rep("'runtime_tested_027':False","'runtime_tested_028':False")
rep("'patch027':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch028':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_027')==8,src.count('branch_translated_027')
src=src.replace('branch_translated_027','branch_translated_028')

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==9884","assert len(flat)==len(table)==10930")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==3505",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==3961")

# --- release 028: Luchino epilogue scenes 001-018 ---------------------------
RELEASE28 = r'''
# Release028: Luchino epilogue scenes 001-018 (surname unified to Ortolani).
keys28={'__'+k for k in NEW028}
assert len(keys28)==18
assert all(len(translations[k])>0 for k in keys28)
def blocks28(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks28(k) for k in keys28)==1046
assert sum(len(translations[k]) for k in keys28)==1046
assert sum(sum(map(len,translations[k])) for k in keys28)==1237
assert sum(1 for s in scene_stats if s['scene'] in keys28)==18
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys28)==456
def source_commands28(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
C28=['as02_luchino_%03d'%i for i in range(1,19)]
assert len(C28)==18
expect28={}
expect28['__as02_luchino_001_CTRL']=[('params',{'parameter':{'RouteName':'ルキーノ：アフター'},'global':False}),debuga25('__as02_luchino_001'),('call',{'clearAfter':False,'id':'__as02_luchino_001'}),('call',{'clearAfter':True,'id':'__as02_luchino_002_CTRL'})]
for n in range(2,18):
 expect28['__as02_luchino_%03d_CTRL'%n]=chaina25('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1))
expect28['__as02_luchino_018_CTRL']=chaina25('__as02_luchino_018','__as02_luchino_019_CTRL')
assert len(expect28)==18,len(expect28)
for key,expected in expect28.items():
 assert key in points,key
 assert source_commands28(key)==expected,(key,source_commands28(key))
 assert key not in new_scenes,key
def body_events28(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif28={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hostev28=body_events28('__as02_luchino_009')
assert [(x['after_source_block'],x['command']) for x in hostev28]==[(0,'params'),(0,'call')]
assert hostev28[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert hostev28[1]['data']=={'clearAfter':False,'id':'__as02_luchino_009_MemPart'}
mpev28=body_events28('__as02_luchino_009_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev28]==[(0,'if'),(0,'else'),(0,'endif'),(150,'if'),(150,'else'),(150,'endif')]
assert all(x['data']==stdif28 for x in mpev28 if x['command']=='if')
assert all(body_events28(k)==[] for k in keys28-{'__as02_luchino_009_MemPart'})
order.append(('chapter','Эпилог Лукино — сцена 001: прибытие'))
order.append(('note','Джан прибывает в Дайван; встречает его Лукино. Вечер перед приёмом супругов Бандини.'))
order.extend(walk_section('__as02_luchino_001'))
order.append(('chapter','Эпилог Лукино — сцена 002: конференция'))
order.append(('note','Конференция Восточного союза: Лукино и отец времён ученичества, вице-мэр и члены горсовета.'))
order.extend(walk_section('__as02_luchino_002'))
order.append(('chapter','Эпилог Лукино — сцена 003: капо'))
order.append(('note','Разговор о капо и капо-режиме; Лукино объясняет устройство организации.'))
order.extend(walk_section('__as02_luchino_003'))
order.append(('chapter','Эпилог Лукино — сцена 004: ожидание'))
order.append(('note','Джан ждёт прибытия Бандини; водитель и Лукино рядом.'))
order.extend(walk_section('__as02_luchino_004'))
order.append(('chapter','Эпилог Лукино — сцена 005: вечер'))
order.append(('note','Вечерний приём в «Дайване»: госпожа Бандини и Беатриче.'))
order.extend(walk_section('__as02_luchino_005'))
order.append(('chapter','Эпилог Лукино — сцена 006: комплимент'))
order.append(('note','Неудачный комплимент Мисс Нью-Йорк оборачивается триумфом.'))
order.extend(walk_section('__as02_luchino_006'))
order.append(('chapter','Эпилог Лукино — сцена 007: звонок'))
order.append(('note','Вечерний звонок Бернардо: «хани» и «дарлинг»; приём прошёл успешно.'))
order.extend(walk_section('__as02_luchino_007'))
order.append(('chapter','Эпилог Лукино — сцена 008: душ'))
order.append(('note','Возвращение в штаб: душ и мысли о прошлом Лукино.'))
order.extend(walk_section('__as02_luchino_008'))
order.append(('chapter','Эпилог Лукино — сцена 009 (воспоминание): ванная'))
order.append(('note','Хост сцены 009 вызывает вложенное воспоминание в самом начале: ночь после приёма, ванная комната и зеркало.'))
order.extend(walk_section('__as02_luchino_009'))
order.append(('chapter','Эпилог Лукино — сцена 010: ссора'))
order.append(('note','После близости Лукино внезапно уходит; Джин пьёт один и вспоминает первую совместную ночь.'))
order.extend(walk_section('__as02_luchino_010'))
order.append(('chapter','Эпилог Лукино — сцена 011: бар'))
order.append(('note','Лукино один в баре мадам: ни вино, ни женщины не заполняют пустоту. На выходе — обстрел из пулемёта.'))
order.extend(walk_section('__as02_luchino_011'))
order.append(('chapter','Эпилог Лукино — сцена 012: пять часов утра'))
order.append(('note','Утро: Бернардо будит Джана; Лукино подстрелили, он в больнице Святой Клары.'))
order.extend(walk_section('__as02_luchino_012'))
order.append(('chapter','Эпилог Лукино — сцена 013: палата'))
order.append(('note','Палата Лукино и инспектор Штрайф городской полиции Дайвана.'))
order.extend(walk_section('__as02_luchino_013'))
order.append(('chapter','Эпилог Лукино — сцена 014: Бугатти'))
order.append(('note','Ночная поездка с Кавалли: правда о Штрайфе как выжившем полицейском той трагедии и чёрное подозрение.'))
order.extend(walk_section('__as02_luchino_014'))
order.append(('chapter','Эпилог Лукино — сцена 015: женитьба'))
order.append(('note','Разговор о женитьбе на Мисс Нью-Йорк; намёк на вторую жену Алессандро.'))
order.extend(walk_section('__as02_luchino_015'))
order.append(('chapter','Эпилог Лукино — сцена 016: Вашингтон'))
order.append(('note','Вашингтон: Гувер и Норман выбирают «Лакки Дога» Джанкарло целью; Хомер возражает.'))
order.extend(walk_section('__as02_luchino_016'))
order.append(('chapter','Эпилог Лукино — сцена 017: газеты'))
order.append(('note','Утренние газеты: «Дайван Дейли Ньюз» фабрикует сращивание Греголетти с полицией.'))
order.extend(walk_section('__as02_luchino_017'))
order.append(('chapter','Эпилог Лукино — сцена 018: вторжение DOI'))
order.append(('note','Отдел расследований врывается в DSP: Норман предъявляет газете обвинения; Бернардо прикрывает Джана.'))
order.extend(walk_section('__as02_luchino_018'))
'''
rep("order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart.'))",
    RELEASE28+"\norder.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён до сцены 018 включительно; as02_luchino_019 и дальше остаются японскими и в этой сборке не приведены.'))")

# --- release 028 tail: reading-order adjacency, materials, report ----------
RELEASE28_TAIL = r'''
# Linear reading chain for Luchino scenes 001-018 and coverage materials.
seq28=['__as01_bernardo_049_MemPart']+['__as02_luchino_%03d'%i for i in range(1,9)]+['__as02_luchino_009_MemPart']+['__as02_luchino_%03d'%i for i in range(10,19)]
for x,y in zip(seq28,seq28[1:]):adj25(x,y)
linear28=[('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)) for n in range(1,18)]+[('__as02_luchino_018','__as02_luchino_019_CTRL')]
assert len(linear28)==18
linear28=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear28]
as02cov28={'prefix':'__as02_luchino_','sections':['__'+k for k in NEW028],'source_blocks':1046,
 'voiced_blocks':456,'screens':1237,'complete':False,'next_untranslated':'__as02_luchino_019',
 'route_name':'ルキーノ：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as02_coverage_028.json').write_text(json.dumps(as02cov28,ensure_ascii=False,indent=2))
(MAT/'as02_linear_transitions_028.json').write_text(json.dumps(linear28,ensure_ascii=False,indent=2))
report.update({'as02_028_sections':18,'as02_028_source_blocks':1046,'as02_028_voiced_blocks':456,
 'as02_028_screens':1237,'as02_afterstory_sections':18,'as02_afterstory_complete':False,
 'as02_next_untranslated':'__as02_luchino_019'})
'''
rep("assert set(_seen25)==set(translations)",
    "assert set(_seen25)==set(translations)\n"+RELEASE28_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней и весь эпилог Бернардо полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_027_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней, весь эпилог Бернардо и начало эпилога Лукино\\n\\n"
 "Русский перевод, сборка 028. Утверждённые имена; город Дайван. Пролог, дни 1–7 и весь эпилог Бернардо "
 "переведены полностью; переведён также эпилог Лукино, сцены 001–018, включая вложенное воспоминание сцены 009: "
 "приём Бандини, покушение на Лукино, инспектор Штрайф, Вашингтон и вторжение DOI. "
 "Фамилия Ортолани унифицирована во всех сборках 024–028 по утверждённому глоссарию. "
 "Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, "
 "а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_027_reading.md')","Path('LuckyDog_RU_028_reading.md')")
assert src.count("LuckyDog_RU_027_reading")==0

# --- italian notes ----------------------------------------------------------
assert src.count("## Дополнение 027")==1
_i=src.index("## Дополнение 027")
_j=src.index("with (MAT/'choice_labels.tsv').open",_i)
_it= ("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write('\\\\n\\\\n## Дополнение 028\\\\n\\\\nСборка 028 унифицирует фамилию Бернардо Ортолани (オルトラーニ) по утверждённому глоссарию (N003): во всех сборках 024–028 единообразно «Ортолани»; варианты прежних сборок — «Ольтрани» (026–027) и «Ортрани» (024) — устранены пересборкой соответствующих пакетов. «Отрани» в проекте никогда не встречалось. "
 "Сцены эпилога Лукино 001–018 латинских итальянских вставок не содержат; обращения «хани» (ハニー) и «дарлинг» (ダーリン) в as02_luchino_007 переданы кириллицей как прозвища. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\\\n')\n")
src=src[:_j]+_it+src[_j:]

Path('translation_work/build_patch_028.py').write_text(src)
print('build_patch_028.py written',len(src))
