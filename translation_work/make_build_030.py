from pathlib import Path
src=Path('translation_work/build_patch_029.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ------------------------------------------------------
# All 33 as03 text sections carry message blocks, including the three
# MemPart hosts 001/002/028 (calls sit after their final block), so every
# section is registered for translation.
NEW030=(['as03_giulio_001','as03_giulio_001_MemPart','as03_giulio_002','as03_giulio_002_MemPart']
 +['as03_giulio_%03d'%i for i in range(3,29)]
 +['as03_giulio_028_MemPart','as03_giulio_029','as03_giulio_030'])
assert len(NEW030)==33,len(NEW030)
assert len(set(NEW030))==33
for k in NEW030:
    assert (Path('translation_work')/(k+'_ru_030.json')).is_file(),k
NEW030_REPR=('['+', '.join(repr(k) for k in NEW030)+']')

rep("for stem in NEW029:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_029.json')",
    "for stem in NEW029:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_029.json')\n"
    "NEW030="+NEW030_REPR+"\n"
    "for stem in NEW030:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_030.json')")
rep("OUT=Path('LuckyDog_RU_patch_029')","OUT=Path('LuckyDog_RU_patch_030')")

# --- speaker labels that first appear in Giuliano's epilogue scenes 001-030 -
rep("label_map.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})",
    "label_map.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})\n"
    "label_map.update({'アメディオ':'Амедио','チエコ':'Тиэко','ベレット':'Беретто','メイヤーズ':'Майерс','ラグトリフ':'Рагтриф','ヴェスプッチ':'Веспуччи','子供たち':'Дети','ベルナルドの部下':'Подчинённый Бернардо','ベルナルドの部下'+chr(0xFF22):'Подчинённый Бернардо B'})\n"
    "label_map.update({'襲撃者'+chr(0xFF10+i):'Нападавший '+str(i) for i in range(1,8)})\n"
    "label_map.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_028/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==289",
    "previous_files=list(Path('LuckyDog_RU_patch_029/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==319")

# --- report identity --------------------------------------------------------
rep("'patch':'029'","'patch':'030'")
rep("'new_source_blocks':1439","'new_source_blocks':1694")
rep("'new_voiced_blocks':679","'new_voiced_blocks':958")
rep("'revision_of':'028'","'revision_of':'029'")
rep("'all_previous_sections_match_028_except_localized_memo_display':True",
    "'all_previous_sections_match_029_except_localized_memo_display':True")
rep("'runtime_tested_029':False","'runtime_tested_030':False")
rep("'patch029':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch030':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_029')==8,src.count('branch_translated_029')
src=src.replace('branch_translated_029','branch_translated_030')

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==12369","assert len(flat)==len(table)==14063")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==4640",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==5598")

# --- release 030: Giuliano epilogue scenes 001-030 (epilogue complete) -------
RELEASE30 = r'''
# Release030: Giuliano epilogue scenes 001-030; the epilogue is now complete.
keys30={'__'+k for k in NEW030}
assert len(keys30)==33
def blocks30(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks30(k) for k in keys30)==1694
assert sum(len(translations[k]) for k in keys30)==1694
assert sum(sum(map(len,translations[k])) for k in keys30)==4001
assert sum(1 for s in scene_stats if s['scene'] in keys30)==33
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys30)==958
def source_commands30(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect30={}
for n in range(1,30):
 expect30['__as03_giulio_%03d_CTRL'%n]=chaina25('__as03_giulio_%03d'%n,'__as03_giulio_%03d_CTRL'%(n+1))
expect30['__as03_giulio_030_CTRL']=chaina25('__as03_giulio_030','__as03_giulio_END_CTRL')
expect30['__as03_giulio_END_CTRL']=[debuga25('__as03_giulio_END_CTRL'),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
expect30['__as03_giulio_001_CTRL']=[('params',{'parameter':{'RouteName':'ジュリオ：アフター'},'global':False})]+expect30['__as03_giulio_001_CTRL']
assert len(expect30)==31,len(expect30)
for key,expected in expect30.items():
 assert key in points,key
 assert source_commands30(key)==expected,(key,source_commands30(key))
 assert key not in new_scenes,key
def body_events30(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif30={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mp_hosts30={1:(5,56),2:(20,28),28:(27,24)}
for hn,(hp,mlen) in mp_hosts30.items():
 hostev=body_events30('__as03_giulio_%03d'%hn)
 assert [(x['after_source_block'],x['command']) for x in hostev]==[(hp,'params'),(hp,'call')],hn
 assert hostev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert hostev[1]['data']=={'clearAfter':False,'id':'__as03_giulio_%03d_MemPart'%hn},hn
 mpev=body_events30('__as03_giulio_%03d_MemPart'%hn)
 expev=[(0,'if'),(0,'else'),(0,'endif')]
 if mlen==hp+51 or hn in (1,28):expev+=[(mlen,'if'),(mlen,'else'),(mlen,'endif')]
 assert [(x['after_source_block'],x['command']) for x in mpev]==expev,hn
 assert all(x['data']==stdif30 for x in mpev if x['command']=='if'),hn
assert all(body_events30(k)==[] for k in keys30-{'__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart','__as03_giulio_028','__as03_giulio_028_MemPart'})
order.append(('chapter','Эпилог Джулио — сцена 001: «Каракум»'))
order.append(('note','Май 1937 года: «Каракум» выходит из Санта-Марты, заходит в Майами и берёт нового пассажира — курс на Дайван. В конце сцены — вложенное воспоминание (001_MemPart).'))
order.extend(walk_section('__as03_giulio_001'))
order.append(('chapter','Эпилог Джулио — сцена 002: ванная комната'))
order.append(('note','Джан и Джулио в ванной «Каракума»; в конце сцены — вложенное воспоминание (002_MemPart).'))
order.extend(walk_section('__as03_giulio_002'))
order.append(('chapter','Эпилог Джулио — сцена 003: Майами'))
order.append(('note','Майами, лаунж отеля: разговоры в ожидании отплытия.'))
order.extend(walk_section('__as03_giulio_003'))
order.append(('chapter','Эпилог Джулио — сцена 004: прощание'))
order.append(('note','Прощание с Козимо: советник, последние распоряжения.'))
order.extend(walk_section('__as03_giulio_004'))
order.append(('chapter','Эпилог Джулио — сцена 005: кабинет Бернардо'))
order.append(('note','Кабинет Бернардо в штабе CR:5.'))
order.extend(walk_section('__as03_giulio_005'))
order.append(('chapter','Эпилог Джулио — сцена 006: на борту «Каракума»'))
order.append(('note','Путь на «Каракуме» к Дайвану.'))
order.extend(walk_section('__as03_giulio_006'))
order.append(('chapter','Эпилог Джулио — сцена 007: налёт'))
order.append(('note','Налёт Бюро: агент Харви и обыск.'))
order.extend(walk_section('__as03_giulio_007'))
order.append(('chapter','Эпилог Джулио — сцена 008: засада в порту'))
order.append(('note','Засада нападавших в порту Додж-Айленд.'))
order.extend(walk_section('__as03_giulio_008'))
order.append(('chapter','Эпилог Джулио — сцена 009: побег на сайдкаре'))
order.append(('note','Джулио увозит Джана на сайдкаре из-под огня.'))
order.extend(walk_section('__as03_giulio_009'))
order.append(('chapter','Эпилог Джулио — сцена 010: Нью-Йорк'))
order.append(('note','Нью-Йорк: Ллойд и Алессандро.'))
order.extend(walk_section('__as03_giulio_010'))
order.append(('chapter','Эпилог Джулио — сцена 011: осада штаба'))
order.append(('note','Штаб CR:5 окружён; у ворот — Харви и его люди.'))
order.extend(walk_section('__as03_giulio_011'))
order.append(('chapter','Эпилог Джулио — сцена 012: погоня'))
order.append(('note','Сайдкар Джулио несётся через Дайван под сиюминутную опасность.'))
order.extend(walk_section('__as03_giulio_012'))
order.append(('chapter','Эпилог Джулио — сцена 013: телефонная комната'))
order.append(('note','Телефонная комната штаба; Бернардо и телефонный розыгрыш с Рагтрифом.'))
order.extend(walk_section('__as03_giulio_013'))
order.append(('chapter','Эпилог Джулио — сцена 014: привал'))
order.append(('note','Остановка на отдыхе: доклад Джулио.'))
order.extend(walk_section('__as03_giulio_014'))
order.append(('chapter','Эпилог Джулио — сцена 015: «Юнкерс»'))
order.append(('note','Над Дайваном появляется «Юнкерс» — и начинает преследование.'))
order.extend(walk_section('__as03_giulio_015'))
order.append(('chapter','Эпилог Джулио — сцена 016: Пенн-Стейшн'))
order.append(('note','Нью-Йорк, стоянка у Пенсильвания-стейшн: Алессандро и Ллойд едят галетту в машине.'))
order.extend(walk_section('__as03_giulio_016'))
order.append(('chapter','Эпилог Джулио — сцена 017: конверт из Гуантанамо'))
order.append(('note','Джошуа находит конверт Майерса из Гуантанамо; звонок Веспуччи во Флориду.'))
order.extend(walk_section('__as03_giulio_017'))
order.append(('chapter','Эпилог Джулио — сцена 018: ночлег в лесу'))
order.append(('note','Ночь в лесу под дубом: рана Джулио, консервы и воспоминания о прошлом побеге на сайдкаре.'))
order.extend(walk_section('__as03_giulio_018'))
order.append(('chapter','Эпилог Джулио — сцена 019: ночной звонок'))
order.append(('note','Штаб CR:5 ночью: радиозвонок Дзанни и разведка о Гуантанамо.'))
order.extend(walk_section('__as03_giulio_019'))
order.append(('chapter','Эпилог Джулио — сцена 020: Флорида'))
order.append(('note','Майами, отель «Сансет»: рыбалка на рыбу-меч и известие из Дайвана; Веспуччи собирается в путь.'))
order.extend(walk_section('__as03_giulio_020'))
order.append(('chapter','Эпилог Джулио — сцена 021: сожжённая ферма'))
order.append(('note','Пепелище фермы после налёта самолёта; решение Джана — возвращаться в Дайван.'))
order.extend(walk_section('__as03_giulio_021'))
order.append(('chapter','Эпилог Джулио — сцена 022: звонок под прослушкой'))
order.append(('note','Джан звонит в штаб с заправки — и открыто бросает вызов прослушивающим.'))
order.extend(walk_section('__as03_giulio_022'))
order.append(('chapter','Эпилог Джулио — сцена 023: Гуантанамо'))
order.append(('note','Штурм санатория Святого Кристобаля: Майерс взят, за дверью палаты — правда о Козимо.'))
order.extend(walk_section('__as03_giulio_023'))
order.append(('chapter','Эпилог Джулио — сцена 024: грузовики и самолёт'))
order.append(('note','Засада двух грузовиков на шоссе и атака «Юнкерса» с воздуха.'))
order.extend(walk_section('__as03_giulio_024'))
order.append(('chapter','Эпилог Джулио — сцена 025: бутылка'))
order.append(('note','Пустая бутылка колы на асфальте: прыжок сайдкара — и «Юнкерс» разбит.'))
order.extend(walk_section('__as03_giulio_025'))
order.append(('chapter','Эпилог Джулио — сцена 026: итоги'))
order.append(('note','Встреча с Алмазной компанией состоялась; Козимо Бондоне задержан и будет доставлен в Дайван.'))
order.extend(walk_section('__as03_giulio_026'))
order.append(('chapter','Эпилог Джулио — сцена 027: смертное ложе'))
order.append(('note','Палата Козимо: Джулио не может простить — и не добивает; оставить жить и мучиться.'))
order.extend(walk_section('__as03_giulio_027'))
order.append(('chapter','Эпилог Джулио — сцена 028: Колумбия и фонд'))
order.append(('note','Изумрудный рудник продан Алмазной компании, концерн Бондоне распущен, фонд учрежден от имени дона Козимо. В конце сцены — вложенное воспоминание (028_MemPart): «Каракум» увезёт в Колумбию Тиэко с мальчишками.'))
order.extend(walk_section('__as03_giulio_028'))
order.append(('chapter','Эпилог Джулио — сцена 029: бар'))
order.append(('note','Бар отеля «Дайван»: старый дворецкий Беретто вспоминает пятьдесят лет службы.'))
order.extend(walk_section('__as03_giulio_029'))
order.append(('chapter','Эпилог Джулио — сцена 030: дети'))
order.append(('note','Больница Святой Клары: сироты из фонда Бондоне навещают дона Козимо и поют ему «Twinkle, twinkle, little star».'))
order.extend(walk_section('__as03_giulio_030'))
'''
rep("order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047.'))",
    RELEASE30+"\norder.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028.'))")

# --- release 030 tail: reading-order adjacency, materials, report ----------
RELEASE30_TAIL = r'''
# Linear reading chain for Giuliano scenes 001-030 and coverage materials.
assert pos25[('__as03_giulio_001_MemPart',1)]==pos25[('__as03_giulio_001',5)]+1
adj25('__as03_giulio_001_MemPart','__as03_giulio_002')
assert pos25[('__as03_giulio_002_MemPart',1)]==pos25[('__as03_giulio_002',20)]+1
adj25('__as03_giulio_002_MemPart','__as03_giulio_003')
seq30=['__as03_giulio_%03d'%i for i in range(3,29)]
for x,y in zip(seq30,seq30[1:]):adj25(x,y)
assert pos25[('__as03_giulio_028_MemPart',1)]==pos25[('__as03_giulio_028',27)]+1
adj25('__as03_giulio_028_MemPart','__as03_giulio_029')
adj25('__as03_giulio_029','__as03_giulio_030')
linear30=[('__as03_giulio_%03d'%n,'__as03_giulio_%03d_CTRL'%(n+1)) for n in range(1,30)]+[('__as03_giulio_030','__as03_giulio_END_CTRL')]
assert len(linear30)==30
linear30=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear30]
as03cov30={'prefix':'__as03_giulio_','sections':['__'+k for k in NEW030],'source_blocks':1694,
 'voiced_blocks':958,'screens':4001,'complete':True,'next_untranslated':None,
 'route_name':'ジュリオ：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as03_coverage_030.json').write_text(json.dumps(as03cov30,ensure_ascii=False,indent=2))
(MAT/'as03_linear_transitions_030.json').write_text(json.dumps(linear30,ensure_ascii=False,indent=2))
report.update({'as03_030_sections':33,'as03_030_source_blocks':1694,'as03_030_voiced_blocks':958,
 'as03_030_screens':4001,'as03_afterstory_sections':64,'as03_afterstory_complete':True,
 'as03_next_untranslated':None})
'''
rep(" 'as02_next_untranslated':None})",
    " 'as02_next_untranslated':None})\n"+RELEASE30_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо и Лукино полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_029_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино и Джулио полностью\\n\\n"
 "Русский перевод, сборка 030. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047) и Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) — переведены полностью: «Каракум» и Колумбия, налёт Бюро и Харви, погоня на сайдкаре и «Юнкерс», Гуантанамо и Майерс, Козимо Бондоне и фонд его имени. Фамилия Ортолани унифицирована во всех сборках 024–030 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_029_reading.md')","Path('LuckyDog_RU_030_reading.md')")
assert src.count("LuckyDog_RU_029_reading")==0

# --- italian notes ----------------------------------------------------------
assert src.count("## Дополнение 029")==1
_i=src.index("## Дополнение 029")
_j=src.index("with (MAT/'choice_labels.tsv').open",_i)
_it= ("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write('\\\\n\\\\n## Дополнение 030\\\\n\\\\nСборка 030 завершает перевод эпилога Джулио (сцены 001–030). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как цитата или восклицание: «Fanculo» (as03_giulio_021), «Cazzo» (as03_giulio_026), «Stronzo» (as03_giulio_021, as03_giulio_025), «Dio mio» (as03_giulio_020), «Eccellente» (as03_giulio_022) и «l’uomo» (as03_giulio_020); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Детская песенка «Twinkle, twinkle, little star» (as03_giulio_030) в оригинале дана японской катаканой и передана кириллической транслитерацией «Твинкл, твинкл, литтл стар». Служебные аббревиатуры CR:5, DSP и GD оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\\\n')\n")
src=src[:_j]+_it+src[_j:]

Path('translation_work/build_patch_030.py').write_text(src)
print('build_patch_030.py written',len(src))
