from pathlib import Path
src=Path('translation_work/build_patch_030.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ------------------------------------------------------
# All 42 as04 text sections carry message blocks; the numbered hosts 009 and
# 041 are event-only (params+call to their MemPart, no blocks), so they are not
# registered, while their MemParts are.
NEW031=(['as04_ivan_%03d'%i for i in range(1,9)]+['as04_ivan_009_MemPart']
 +['as04_ivan_%03d'%i for i in range(10,18)]+['as04_ivan_017_MemPart']
 +['as04_ivan_%03d'%i for i in range(18,41)]+['as04_ivan_041_MemPart'])
assert len(NEW031)==42,len(NEW031)
assert len(set(NEW031))==42
for k in NEW031:
    assert (Path('translation_work')/(k+'_ru_031.json')).is_file(),k
NEW031_REPR=('['+', '.join(repr(k) for k in NEW031)+']')

rep("for stem in NEW030:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_030.json')",
    "for stem in NEW030:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_030.json')\n"
    "NEW031="+NEW031_REPR+"\n"
    "for stem in NEW031:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_031.json')")
rep("OUT=Path('LuckyDog_RU_patch_030')","OUT=Path('LuckyDog_RU_patch_031')")

# --- speaker labels that first appear in Ivan's epilogue scenes 001-041 -----
rep("label_map.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})",
    "label_map.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})\n"
    "label_map.update({'ロッシ':'Росси','ロザーリア':'Розалия','ピロータ':'Пилота','カミッラ':'Камилла','トーポ':'Топо','マリーア':'Мария','ボスコーノ':'Босконо'})\n"
    "label_map.update({'つやつやじじい':'Глянцевый дед','棺桶じじい':'Гробовой дед','ゴーレムじじい':'Голем-дед','ルキーノの部下':'Подчинённый Лукино','工場主':'Владелец фабрики','相談所窓口':'Окно консультации','警護隊長':'Начальник охраны','村長':'Староста деревни','村長夫人':'Жена старосты','ぼうず':'Малыш','紳士':'Джентльмен'})\n"
    "label_map.update({'チンピラ'+chr(0xFF21+i):'Пискля '+chr(65+i) for i in range(4)})\n"
    "label_map.update({'護衛'+chr(0xFF21):'Охранник A','護衛'+chr(0xFF22):'Охранник B','レディ'+chr(0xFF21):'Леди A','レディ'+chr(0xFF22):'Леди B'})\n"
    "label_map.update({'ボスコーノの部下'+chr(0xFF10+i):'Подчинённый Босконо '+str(i) for i in (1,2)})\n"
    "label_map.update({'村人'+chr(0xFF10+i):'Житель деревни '+str(i) for i in (1,2)})\n"
    "label_map.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員'+chr(0xFF13):'Член правления CR:5 3'})\n"
    "label_map.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_029/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==319",
    "previous_files=list(Path('LuckyDog_RU_patch_030/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==352")

# --- report identity --------------------------------------------------------
rep("'patch':'030'","'patch':'031'")
rep("'new_source_blocks':1694","'new_source_blocks':2107")
rep("'new_voiced_blocks':958","'new_voiced_blocks':966")
rep("'revision_of':'029'","'revision_of':'030'")
rep("'all_previous_sections_match_029_except_localized_memo_display':True",
    "'all_previous_sections_match_030_except_localized_memo_display':True")
rep("'runtime_tested_030':False","'runtime_tested_031':False")
rep("'patch030':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch031':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_030')==8,src.count('branch_translated_030')
src=src.replace('branch_translated_030','branch_translated_031')

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==14063","assert len(flat)==len(table)==16170")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==5598",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==6564")

# --- release 031: Ivan epilogue scenes 001-041 (epilogue complete) ---------
RELEASE31 = r'''
# Release031: Ivan epilogue scenes 001-041; the epilogue is now complete.
keys31={'__'+k for k in NEW031}
assert len(keys31)==42
def blocks31(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks31(k) for k in keys31)==2107
assert sum(len(translations[k]) for k in keys31)==2107
assert sum(sum(map(len,translations[k])) for k in keys31)==2448
assert sum(1 for s in scene_stats if s['scene'] in keys31)==42
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys31)==966
def source_commands31(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect31={}
for n in range(1,41):
 expect31['__as04_ivan_%03d_CTRL'%n]=chaina25('__as04_ivan_%03d'%n,'__as04_ivan_%03d_CTRL'%(n+1))
expect31['__as04_ivan_041_CTRL']=chaina25('__as04_ivan_041','__as04_ivan_END_CTRL')
expect31['__as04_ivan_END_CTRL']=[debuga25('__as04_ivan_END_CTRL'),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
expect31['__as04_ivan_001_CTRL']=[('params',{'parameter':{'RouteName':'イヴァン：アフター'},'global':False})]+expect31['__as04_ivan_001_CTRL']
assert len(expect31)==42,len(expect31)
for key,expected in expect31.items():
 assert key in points,key
 assert source_commands31(key)==expected,(key,source_commands31(key))
 assert key not in new_scenes,key
def body_events31(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif31={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
for hn,hp in ((9,0),(17,99),(41,0)):
 hostev=body_events31('__as04_ivan_%03d'%hn)
 assert [(x['after_source_block'],x['command']) for x in hostev]==[(hp,'params'),(hp,'call')],hn
 assert hostev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert hostev[1]['data']=={'clearAfter':False,'id':'__as04_ivan_%03d_MemPart'%hn},hn
mpev9=body_events31('__as04_ivan_009_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev9]==[(0,'if'),(0,'else'),(0,'endif')]
assert all(x['data']==stdif31 for x in mpev9 if x['command']=='if')
mpev17=body_events31('__as04_ivan_017_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev17]==[(0,'if'),(0,'else'),(0,'endif'),(8,'if'),(8,'else'),(8,'endif')]
assert all(x['data']==stdif31 for x in mpev17 if x['command']=='if')
assert body_events31('__as04_ivan_041_MemPart')==[]
assert all(body_events31(k)==[] for k in keys31-{'__as04_ivan_009_MemPart','__as04_ivan_017','__as04_ivan_017_MemPart','__as04_ivan_041_MemPart'})
order.append(('chapter','Эпилог Ивана — сцена 001: DOI и BOI'))
order.append(('note','Поздняя осень 1933 года: Иван рассказывает Джану об инспекторах DOI и их шутке про BOI.'))
order.extend(walk_section('__as04_ivan_001'))
order.append(('chapter','Эпилог Ивана — сцена 002: телефон и дела'))
order.append(('note','Звонки и текущие дела штаба CR:5.'))
order.extend(walk_section('__as04_ivan_002'))
order.append(('chapter','Эпилог Ивана — сцена 003: полное имя'))
order.append(('note','Джанкарло Бурбон дель Монте — полное имя как пароль и шутка.'))
order.extend(walk_section('__as04_ivan_003'))
order.append(('chapter','Эпилог Ивана — сцена 004: бумажная работа'))
order.append(('note','Документы до темноты за окном.'))
order.extend(walk_section('__as04_ivan_004'))
order.append(('chapter','Эпилог Ивана — сцена 005: бар старейшин'))
order.append(('note','Даунтаун за монастырём Святой Риты: совет старейшин, Кавалли собирается в Нью-Йорк, объявляют об освобождении Росси.'))
order.extend(walk_section('__as04_ivan_005'))
order.append(('chapter','Эпилог Ивана — сцена 006: клуб «Бьянканеве»'))
order.append(('note','Клуб «Бьянканеве»: Веспуччи за стойкой, глянцевый, гробовой и голем-деды; в углу одиноко сидит Росси.'))
order.extend(walk_section('__as04_ivan_006'))
order.append(('chapter','Эпилог Ивана — сцена 007: дело Росси'))
order.append(('note','Совет старейшин: Росси убил Фирелли при самообороне, двенадцать лет в Синг-Синге, помилование; Джан берётся принять его у себя.'))
order.extend(walk_section('__as04_ivan_007'))
order.append(('chapter','Эпилог Ивана — сцена 008: квартира Ивана'))
order.append(('note','Квартира Ивана в Даунтауне.'))
order.extend(walk_section('__as04_ivan_008'))
order.append(('chapter','Эпилог Ивана — сцена 009: вокзал (воспоминание)'))
order.append(('note','Вложенное воспоминание 009_MemPart: Центральный вокзал, прибытие дедушки Пилоты, экстренный вызов.'))
order.extend(walk_section('__as04_ivan_009'))
order.append(('chapter','Эпилог Ивана — сцена 010: продолжение'))
order.append(('note','Продолжение сцены в квартире Ивана.'))
order.extend(walk_section('__as04_ivan_010'))
order.append(('chapter','Эпилог Ивана — сцена 011: порт Локфорт'))
order.append(('note','Подготовка в порту; Бенджамин предупреждает одним словом.'))
order.extend(walk_section('__as04_ivan_011'))
order.append(('chapter','Эпилог Ивана — сцена 012: вокзал'))
order.append(('note','Центральный вокзал: Росси с картой «Эстремита» и пятидолларовой купюрой, ребёнок Топо; Росси избивает торговцев людьми.'))
order.extend(walk_section('__as04_ivan_012'))
order.append(('chapter','Эпилог Ивана — сцена 013: переулок'))
order.append(('note','Телефон Бернардо: неприятности в порту — дело рук Росси.'))
order.extend(walk_section('__as04_ivan_013'))
order.append(('chapter','Эпилог Ивана — сцена 014: сдача'))
order.append(('note','Росси сдаётся без выстрела; его ведут в особую приёмную — звукоизоляцию для допроса и казни. Джулио встревожен.'))
order.extend(walk_section('__as04_ivan_014'))
order.append(('chapter','Эпилог Ивана — сцена 015: гость'))
order.append(('note','Встреча с Росси и Топо: Джан принимает Росси своим гостем, комнату выделяют в Даунтауне; Джулио предупреждает — пуля Росси попадает прежде, чем спущен курок.'))
order.extend(walk_section('__as04_ivan_015'))
order.append(('chapter','Эпилог Ивана — сцена 016: правление против'))
order.append(('note','Кабинет советника Кавалли: Босконо и члены правления против приёма Росси; дедушку Пилоту уводят на вечеринку правления.'))
order.extend(walk_section('__as04_ivan_016'))
order.append(('chapter','Эпилог Ивана — сцена 017: лифт и виски'))
order.append(('note','Лифт: Пилота выжил из ума. Иван тайком возвращается с виски, они пьют; в конце сцены — вложенное воспоминание 017_MemPart.'))
order.extend(walk_section('__as04_ivan_017'))
order.append(('chapter','Эпилог Ивана — сцена 018: квартира Росси'))
order.append(('note','Временное жильё Росси в Даунтауне: чистка револьвера и молчаливый Топо.'))
order.extend(walk_section('__as04_ivan_018'))
order.append(('chapter','Эпилог Ивана — сцена 019: отель «Дайван»'))
order.append(('note','Утро: личный визит к дедушке Пилоте в отель «Дайван».'))
order.extend(walk_section('__as04_ivan_019'))
order.append(('chapter','Эпилог Ивана — сцена 020: звонок отца'))
order.append(('note','Заграничный звонок Алессандро: тётки, жара, две сотни миль ради телефонного кабеля.'))
order.extend(walk_section('__as04_ivan_020'))
order.append(('chapter','Эпилог Ивана — сцена 021: протест правления'))
order.append(('note','Босконо приносит протест совета правления; звонок Ивана — Росси вышел из квартиры.'))
order.extend(walk_section('__as04_ivan_021'))
order.append(('chapter','Эпилог Ивана — сцена 022: прогулка'))
order.append(('note','Прогулка с Росси по Даунтауну: разговор о плате за пыль и просьбы разыскать Камиллу и Марию.'))
order.extend(walk_section('__as04_ivan_022'))
order.append(('chapter','Эпилог Ивана — сцена 023: приём Пилоты'))
order.append(('note','Вечер в отеле «Дайван»: шестерых дам приводит Лукино, Пилота не реагирует.'))
order.extend(walk_section('__as04_ivan_023'))
order.append(('chapter','Эпилог Ивана — сцена 024: Камилла и Мария'))
order.append(('note','После приёма Кавалли рассказывает: жена Росси счастливо перебралась второй раз замуж, дочь Мария учится в школе Святой Патрисии.'))
order.extend(walk_section('__as04_ivan_024'))
order.append(('chapter','Эпилог Ивана — сцена 025: академия'))
order.append(('note','Академия Святой Патрисии в пятницу: Росси издали видит дочь Марию и Розалию.'))
order.extend(walk_section('__as04_ivan_025'))
order.append(('chapter','Эпилог Ивана — сцена 026: Камилла'))
order.append(('note','Камилла приходит в квартиру Росси: годы молчания, крик, Топо швыряет банки.'))
order.extend(walk_section('__as04_ivan_026'))
order.append(('chapter','Эпилог Ивана — сцена 027: «Пиккола Сирена»'))
order.append(('note','Клуб «Пиккола Сирена»: Пилота вянет на глазах; телефонный звонок Бернардо — женщина.'))
order.extend(walk_section('__as04_ivan_027'))
order.append(('chapter','Эпилог Ивана — сцена 028: ночная дорога'))
order.append(('note','Ночная поездка на мерседесе Ивана: разговор о том, что лучше бы умереть сейчас.'))
order.extend(walk_section('__as04_ivan_028'))
order.append(('chapter','Эпилог Ивана — сцена 029: суббота'))
order.append(('note','Суббота: короткий звонок Росси — «я здесь умру»; тревога по штабу.'))
order.extend(walk_section('__as04_ivan_029'))
order.append(('chapter','Эпилог Ивана — сцена 030: Босконо'))
order.append(('note','Пункт взимания платы на шоссе: Росси расстреливает охрану и избивает Босконо, требуя мести за брата.'))
order.extend(walk_section('__as04_ivan_030'))
order.append(('chapter','Эпилог Ивана — сцена 031: шестое дело'))
order.append(('note','Штаб: серия нападений на членов правления, уже шестое дело.'))
order.extend(walk_section('__as04_ivan_031'))
order.append(('chapter','Эпилог Ивана — сцена 032: особняк Бондоне'))
order.append(('note','Особняк Бондоне: Росси против Козиммо; раненый Джулио отказывается идти против приказа капо.'))
order.extend(walk_section('__as04_ivan_032'))
order.append(('chapter','Эпилог Ивана — сцена 033: кровавое воскресенье'))
order.append(('note','Кровавое воскресенье: правление требует ответственности капо и грозит отдать организацию Восточному берегу.'))
order.extend(walk_section('__as04_ivan_033'))
order.append(('chapter','Эпилог Ивана — сцена 034: Розалия и Росси'))
order.append(('note','Особняк Кавалли: Росси с ножом против Розалии — и объятие вместо убийства.'))
order.extend(walk_section('__as04_ivan_034'))
order.append(('chapter','Эпилог Ивана — сцена 035: вторжение'))
order.append(('note','Совещание в раздоре; Розалия врывается с посланием от Росси.'))
order.extend(walk_section('__as04_ivan_035'))
order.append(('chapter','Эпилог Ивана — сцена 036: вызов'))
order.append(('note','Особый приёмный покой: послание о дуэли в полночь на девятом пирсе Локфорта; побег на мерседесе под погоню.'))
order.extend(walk_section('__as04_ivan_036'))
order.append(('chapter','Эпилог Ивана — сцена 037: дуэль'))
order.append(('note','Девятый пирс Локфорта: дуэль Джан против Росси; Росси падает в море.'))
order.extend(walk_section('__as04_ivan_037'))
order.append(('chapter','Эпилог Ивана — сцена 038: крейсер'))
order.append(('note','Каюта крейсера Алессандро: Росси жив — пулю остановила карманная Библия; Топо наконец плачет.'))
order.extend(walk_section('__as04_ivan_038'))
order.append(('chapter','Эпилог Ивана — сцена 039: итоги'))
order.append(('note','Дело закрыто: Бондоне поглощает бизнесы погибших членов правления, Джулио — следующий хозяин дома Бондоне.'))
order.extend(walk_section('__as04_ivan_039'))
order.append(('chapter','Эпилог Ивана — сцена 040: вечер Бенджамина'))
order.append(('note','Вечер у Бенджамина: Пилота оживает; Иван приглашает его на хот-доги.'))
order.extend(walk_section('__as04_ivan_040'))
order.append(('chapter','Эпилог Ивана — сцена 041: деревня Боуик (воспоминание)'))
order.append(('note','Вложенное воспоминание 041_MemPart: две недели спустя, поездка в Нью-Йорк и праздник в деревне Боуик.'))
order.extend(walk_section('__as04_ivan_041'))
'''
rep("order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028.'))",
    RELEASE31+"\norder.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028. Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.'))")

# --- release 031 tail: reading-order adjacency, materials, report ----------
RELEASE31_TAIL = r'''
# Linear reading chain for Ivan scenes 001-041 and coverage materials.
seq31=['__as04_ivan_%03d'%i for i in range(1,9)]+['__as04_ivan_009_MemPart']+['__as04_ivan_%03d'%i for i in range(10,18)]
for x,y in zip(seq31,seq31[1:]):adj25(x,y)
assert pos25[('__as04_ivan_017_MemPart',1)]==pos25[('__as04_ivan_017',99)]+1
assert pos25[('__as04_ivan_017',100)]==pos25[('__as04_ivan_017_MemPart',8)]+1
adj25('__as04_ivan_017','__as04_ivan_018')
seq31b=['__as04_ivan_%03d'%i for i in range(18,41)]+['__as04_ivan_041_MemPart']
for x,y in zip(seq31b,seq31b[1:]):adj25(x,y)
linear31=[('__as04_ivan_%03d'%n,'__as04_ivan_%03d_CTRL'%(n+1)) for n in range(1,41)]+[('__as04_ivan_041','__as04_ivan_END_CTRL')]
assert len(linear31)==41
linear31=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear31]
as04cov31={'prefix':'__as04_ivan_','sections':['__'+k for k in NEW031],'source_blocks':2107,
 'voiced_blocks':966,'screens':2448,'complete':True,'next_untranslated':None,
 'route_name':'イヴァン：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as04_coverage_031.json').write_text(json.dumps(as04cov31,ensure_ascii=False,indent=2))
(MAT/'as04_linear_transitions_031.json').write_text(json.dumps(linear31,ensure_ascii=False,indent=2))
report.update({'as04_031_sections':42,'as04_031_source_blocks':2107,'as04_031_voiced_blocks':966,
 'as04_031_screens':2448,'as04_afterstory_sections':86,'as04_afterstory_complete':True,
 'as04_next_untranslated':None})
'''
rep(" 'as03_next_untranslated':None})",
    " 'as03_next_untranslated':None})\n"+RELEASE31_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино и Джулио полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_030_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью\\n\\n"
 "Русский перевод, сборка 031. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047), Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) и Ивана (001–041, включая вложенные воспоминания 009, 017 и 041) — переведены полностью: освобождённый Росси и его дочь в академии Святой Патрисии, кровавое воскресенье и дуэль на девятом пирсе Локфорта. Фамилия Ортолани унифицирована во всех сборках 024–031 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_030_reading.md')","Path('LuckyDog_RU_031_reading.md')")
assert src.count("LuckyDog_RU_030_reading")==0

# --- italian notes ----------------------------------------------------------
assert src.count("## Дополнение 030")==1
_i=src.index("## Дополнение 030")
_j=src.index("with (MAT/'choice_labels.tsv').open",_i)
_it= ("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write('\\\\n\\\\n## Дополнение 031\\\\n\\\\nСборка 031 завершает перевод эпилога Ивана (сцены 001–041). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как цитата или восклицание: «Cosa nostra» (as04_ivan_014, as04_ivan_015, as04_ivan_032, as04_ivan_034, as04_ivan_035), «Salute» (as04_ivan_017) и «Cazzo» (as04_ivan_030); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Служебные аббревиатуры CR:5, GD, DOI и BOI оставлены латиницей как идентификаторы; шутка «DOI с полицией никак не связаны» (as04_ivan_001) сохранена. Новых итальянских слов переводчик не добавлял.\\\\n')\n")
src=src[:_j]+_it+src[_j:]

Path('translation_work/build_patch_031.py').write_text(src)
print('build_patch_031.py written',len(src))
