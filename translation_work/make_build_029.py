from pathlib import Path
src=Path('translation_work/build_patch_028.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ------------------------------------------------------
# Note: as02_luchino_047 (host, 0 message blocks: only @@params + @@call to
# its MemPart) is deliberately NOT registered, exactly like as02_luchino_009
# in build 028: its event-only body passes through from the original.
NEW029=(['as02_luchino_%03d'%i for i in range(19,38)]
 +['as02_luchino_038','as02_luchino_038_MemPart']
 +['as02_luchino_%03d'%i for i in range(39,47)]
 +['as02_luchino_047_MemPart'])
assert len(NEW029)==30,len(NEW029)
assert len(set(NEW029))==30
for k in NEW029:
    assert (Path('translation_work')/(k+'_ru_029.json')).is_file(),k
NEW029_REPR=('['+', '.join(repr(k) for k in NEW029)+']')

rep("for stem in NEW028:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_028.json')",
    "for stem in NEW028:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_028.json')\n"
    "NEW029="+NEW029_REPR+"\n"
    "for stem in NEW029:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_029.json')")
rep("OUT=Path('LuckyDog_RU_patch_028')","OUT=Path('LuckyDog_RU_patch_029')")

# --- speaker labels that first appear in Luchino's epilogue scenes 019-047 --
rep("label_map['ヤクザ'+chr(0xFF15)]='Бандит 5'",
    "label_map['ヤクザ'+chr(0xFF15)]='Бандит 5'\n"
    "label_map.update({'ギャング'+chr(0xFF21):'Бандит A','ギャング'+chr(0xFF22):'Бандит B','ギャング'+chr(0xFF23):'Бандит C'})\n"
    "label_map.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_027/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==271",
    "previous_files=list(Path('LuckyDog_RU_patch_028/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==289")

# --- report identity --------------------------------------------------------
rep("'patch':'028'","'patch':'029'")
rep("'new_source_blocks':1046","'new_source_blocks':1439")
rep("'new_voiced_blocks':456","'new_voiced_blocks':679")
rep("'revision_of':'027'","'revision_of':'028'")
rep("'all_previous_sections_match_027_except_localized_memo_display':True",
    "'all_previous_sections_match_028_except_localized_memo_display':True")
rep("'runtime_tested_028':False","'runtime_tested_029':False")
rep("'patch028':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch029':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_028')==8,src.count('branch_translated_028')
src=src.replace('branch_translated_028','branch_translated_029')

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==10930","assert len(flat)==len(table)==12369")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==3961",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==4640")

# --- release 029: Luchino epilogue scenes 019-047 (epilogue complete) -------
RELEASE29 = r'''
# Release029: Luchino epilogue scenes 019-047; the epilogue is now complete.
keys29={'__'+k for k in NEW029}
assert len(keys29)==30
def blocks29(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks29(k) for k in keys29)==1439
assert sum(len(translations[k]) for k in keys29)==1439
assert sum(sum(map(len,translations[k])) for k in keys29)==2156
assert sum(1 for s in scene_stats if s['scene'] in keys29)==30
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys29)==679
def source_commands29(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect29={}
for n in range(19,47):
 expect29['__as02_luchino_%03d_CTRL'%n]=chaina25('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1))
expect29['__as02_luchino_047_CTRL']=chaina25('__as02_luchino_047','__as02_luchino_END_CTRL')
expect29['__as02_luchino_END_CTRL']=[debuga25('__as02_luchino_END_CTRL'),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
assert len(expect29)==30,len(expect29)
for key,expected in expect29.items():
 assert key in points,key
 assert source_commands29(key)==expected,(key,source_commands29(key))
 assert key not in new_scenes,key
def body_events29(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif29={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hostev29=body_events29('__as02_luchino_038')
assert [(x['after_source_block'],x['command']) for x in hostev29]==[(77,'params'),(77,'call')]
assert hostev29[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert hostev29[1]['data']=={'clearAfter':False,'id':'__as02_luchino_038_MemPart'}
mpev29=body_events29('__as02_luchino_038_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev29]==[(0,'if'),(0,'else'),(0,'endif')]
assert all(x['data']==stdif29 for x in mpev29 if x['command']=='if')
hostev47=body_events29('__as02_luchino_047')
assert [(x['after_source_block'],x['command']) for x in hostev47]==[(0,'params'),(0,'call')]
assert hostev47[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert hostev47[1]['data']=={'clearAfter':False,'id':'__as02_luchino_047_MemPart'}
assert body_events29('__as02_luchino_047_MemPart')==[]
assert all(body_events29(k)==[] for k in keys29-{'__as02_luchino_038','__as02_luchino_038_MemPart','__as02_luchino_047_MemPart'})
order.append(('chapter','Эпилог Лукино — сцена 019: самоуправство'))
order.append(('note','Кавалли называет самоуправство бандитов возмутительным; штаб CR:5 переходит в наступление.'))
order.extend(walk_section('__as02_luchino_019'))
order.append(('chapter','Эпилог Лукино — сцена 020: больница'))
order.append(('note','Больница Святой Клары: Лукино идёт на поправку после покушения.'))
order.extend(walk_section('__as02_luchino_020'))
order.append(('chapter','Эпилог Лукино — сцена 021: отель'))
order.append(('note','Возвращение в отель «Дайван» с его неизменным качеством воздуха.'))
order.extend(walk_section('__as02_luchino_021'))
order.append(('chapter','Эпилог Лукино — сцена 022: звонок в темноте'))
order.append(('note','В темноте раздаётся звонок вызова; неспокойная ночь в отеле.'))
order.extend(walk_section('__as02_luchino_022'))
order.append(('chapter','Эпилог Лукино — сцена 023: ошеломление'))
order.append(('note','Джан стоит ошеломлённый известием.'))
order.extend(walk_section('__as02_luchino_023'))
order.append(('chapter','Эпилог Лукино — сцена 024: телефон'))
order.append(('note','Телефонный звонок будит Джана от неглубокого сна.'))
order.extend(walk_section('__as02_luchino_024'))
order.append(('chapter','Эпилог Лукино — сцена 025: лобби'))
order.append(('note','В лобби ожидаемо много солдат CR:5.'))
order.extend(walk_section('__as02_luchino_025'))
order.append(('chapter','Эпилог Лукино — сцена 026: машина'))
order.append(('note','Лукино без жалоб садится с Джаном на заднее сиденье машины, присланной Бернардо.'))
order.extend(walk_section('__as02_luchino_026'))
order.append(('chapter','Эпилог Лукино — сцена 027: управление полиции'))
order.append(('note','Управление городской полиции Дайвана; этаж с ограниченным доступом для посторонних.'))
order.extend(walk_section('__as02_luchino_027'))
order.append(('chapter','Эпилог Лукино — сцена 028: вторая переговорная'))
order.append(('note','Штаб CR:5, вторая переговорная комната.'))
order.extend(walk_section('__as02_luchino_028'))
order.append(('chapter','Эпилог Лукино — сцена 029: ночной город'))
order.append(('note','Ночной Дайван во тьме; нападения на город продолжаются.'))
order.extend(walk_section('__as02_luchino_029'))
order.append(('chapter','Эпилог Лукино — сцена 030: охрана ребёнка'))
order.append(('note','Джан по телефону подтверждает: охрану ребёнка продолжать.'))
order.extend(walk_section('__as02_luchino_030'))
order.append(('chapter','Эпилог Лукино — сцена 031: звонок'))
order.append(('note','Внезапно раздаётся телефонный звонок.'))
order.extend(walk_section('__as02_luchino_031'))
order.append(('chapter','Эпилог Лукино — сцена 032: Иван с книгами'))
order.append(('note','Иван действительно появляется — с коробкой, битком набитой бухгалтерскими книгами.'))
order.extend(walk_section('__as02_luchino_032'))
order.append(('chapter','Эпилог Лукино — сцена 033: «Дом мечты Анны»'))
order.append(('note','Оставшись один в комнате Джана, Лукино читает «Дом мечты Анны» с самого начала.'))
order.extend(walk_section('__as02_luchino_033'))
order.append(('chapter','Эпилог Лукино — сцена 034: книги до рассвета'))
order.append(('note','Иван и Джан до рассвета разбирают его бухгалтерские книги.'))
order.extend(walk_section('__as02_luchino_034'))
order.append(('chapter','Эпилог Лукино — сцена 035: объяснение'))
order.append(('note','В ожидании Кавалли Джан собирает всех и заново объясняет события прошлой ночи.'))
order.extend(walk_section('__as02_luchino_035'))
order.append(('chapter','Эпилог Лукино — сцена 036: стук в дверь'))
order.append(('note','Торопливый стук — и дверь переговорной открывается.'))
order.extend(walk_section('__as02_luchino_036'))
order.append(('chapter','Эпилог Лукино — сцена 037: серия нападений'))
order.append(('note','После госпожи Штрайф в городе друг за другом происходят нападения.'))
order.extend(walk_section('__as02_luchino_037'))
order.append(('chapter','Эпилог Лукино — сцена 038 (воспоминание): отель'))
order.append(('note','Хост сцены 038 после последнего блока вызывает вложенное воспоминание: ресторан отеля «Дайван» и ночь, о которой Лукино молчал.'))
order.extend(walk_section('__as02_luchino_038'))
order.append(('chapter','Эпилог Лукино — сцена 039: утро'))
order.append(('note','Утро после ночи с Лукино; его признание и сон о Шарлин, Джине и Аличе — «ずっと、お前と».'))
order.extend(walk_section('__as02_luchino_039'))
order.append(('chapter','Эпилог Лукино — сцена 040: звонки Бернардо'))
order.append(('note','Бернардо обзванивает офицеров; Штрайф не вышел на работу — кто-то вызвал его телефонным звонком. Джан срывается с места.'))
order.extend(walk_section('__as02_luchino_040'))
order.append(('chapter','Эпилог Лукино — сцена 041: штурм'))
order.append(('note','«Приказ капо! Идём на штурм!» — Джан бросается к дому, с которого звонили Штрайфу.'))
order.extend(walk_section('__as02_luchino_041'))
order.append(('chapter','Эпилог Лукино — сцена 042: засада'))
order.append(('note','Пулемётная угроза задерживает Штрайфа со сменой магазина; появившийся Норман называет себя главарём.'))
order.extend(walk_section('__as02_luchino_042'))
order.append(('chapter','Эпилог Лукино — сцена 043: гибель Штрайфа'))
order.append(('note','Бой в здании; умирающий Штрайф называет дочь Аличе. Норман расстрелян — «сценарий» для газет продиктован на месте.'))
order.extend(walk_section('__as02_luchino_043'))
order.append(('chapter','Эпилог Лукино — сцена 044: газеты'))
order.append(('note','Спецрепортаж «Дайван Трибюн»: герои и чудесно спасённый младенец; версия согласована Бернардо.'))
order.extend(walk_section('__as02_luchino_044'))
order.append(('chapter','Эпилог Лукино — сцена 045: церковь Святой Лючии'))
order.append(('note','Объявление у церкви: пенсия CR:5, фонд Грегоретти и Джанкарло Дель Монте — впервые крёстный отец Аличе.'))
order.extend(walk_section('__as02_luchino_045'))
order.append(('chapter','Эпилог Лукино — сцена 046: после крещения'))
order.append(('note','Поздравления четы Бандини; шутка Алессандро о беременности мисс Нью-Йорк дорого обходится. Лукино возвращается в часовню.'))
order.extend(walk_section('__as02_luchino_046'))
order.append(('chapter','Эпилог Лукино — сцена 047 (воспоминание): Киара'))
order.append(('note','Хост сцены 047 (без единого блока текста) вызывает вложенное воспоминание: пустая часовня, спящая Киара и клятва двух крёстных отцов — «Пока Господь не призовёт нас».'))
order.extend(walk_section('__as02_luchino_047'))
'''
rep("order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён до сцены 018 включительно; as02_luchino_019 и дальше остаются японскими и в этой сборке не приведены.'))",
    RELEASE29+"\norder.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047.'))")

# --- release 029 tail: reading-order adjacency, materials, report ----------
RELEASE29_TAIL = r'''
# Linear reading chain for Luchino scenes 019-047 and coverage materials.
seq29=['__as02_luchino_018']+['__as02_luchino_%03d'%i for i in range(19,39)]
for x,y in zip(seq29,seq29[1:]):adj25(x,y)
assert pos25[('__as02_luchino_038_MemPart',1)]==pos25[('__as02_luchino_038',77)]+1
adj25('__as02_luchino_038_MemPart','__as02_luchino_039')
seq29b=['__as02_luchino_%03d'%i for i in range(39,47)]+['__as02_luchino_047_MemPart']
for x,y in zip(seq29b,seq29b[1:]):adj25(x,y)
linear29=[('__as02_luchino_018','__as02_luchino_019_CTRL')]+[('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)) for n in range(19,47)]+[('__as02_luchino_047','__as02_luchino_END_CTRL')]
assert len(linear29)==30
linear29=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear29]
as02cov29={'prefix':'__as02_luchino_','sections':['__'+k for k in NEW028+NEW029],'source_blocks':2485,
 'voiced_blocks':1135,'screens':3393,'complete':True,'next_untranslated':None,
 'route_name':'ルキーノ：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as02_coverage_029.json').write_text(json.dumps(as02cov29,ensure_ascii=False,indent=2))
(MAT/'as02_linear_transitions_029.json').write_text(json.dumps(linear29,ensure_ascii=False,indent=2))
report.update({'as02_029_sections':30,'as02_029_source_blocks':1439,'as02_029_voiced_blocks':679,
 'as02_029_screens':2156,'as02_afterstory_sections':48,'as02_afterstory_complete':True,
 'as02_next_untranslated':None})
'''
rep(" 'as02_next_untranslated':'__as02_luchino_019'})",
    " 'as02_next_untranslated':'__as02_luchino_019'})\n"+RELEASE29_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, весь эпилог Бернардо и начало эпилога Лукино\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_028_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо и Лукино полностью\\n\\n"
 "Русский перевод, сборка 029. Утверждённые имена; город Дайван. Пролог, дни 1–7 и оба эпилога — Бернардо (001–049) "
 "и Лукино (001–047, включая вложенные воспоминания 009, 038 и 047) — переведены полностью: приём Бандини, "
 "покушение и больница Святой Клары, война с бандитами, засада DOI и гибель инспектора Штрайфа, газеты "
 "и крещение Аличе-Киары в церкви Святой Лючии. Фамилия Ортолани унифицирована во всех сборках 024–029 "
 "по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. "
 "Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_028_reading.md')","Path('LuckyDog_RU_029_reading.md')")
assert src.count("LuckyDog_RU_028_reading")==0

# --- italian notes ----------------------------------------------------------
assert src.count("## Дополнение 028")==1
_i=src.index("## Дополнение 028")
_j=src.index("with (MAT/'choice_labels.tsv').open",_i)
_it= ("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write('\\\\n\\\\n## Дополнение 029\\\\n\\\\nСборка 029 завершает перевод эпилога Лукино (сцены 019–047). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как цитата или восклицание: «Grazie mille!» (as02_luchino_031) и «cazzo» (as02_luchino_043); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Свадебная формула «something new, something old, something blue» (as02_luchino_047_MemPart) передана кириллической транслитерацией «Самсинг нью, самсинг олд, самсинг блю», поскольку в оригинале она дана японской катаканой. Служебные аббревиатуры CR:5, DOI, DDN и VIP оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\\\n')\n")
src=src[:_j]+_it+src[_j:]

Path('translation_work/build_patch_029.py').write_text(src)
print('build_patch_029.py written',len(src))
