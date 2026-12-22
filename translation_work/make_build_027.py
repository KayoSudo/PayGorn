from pathlib import Path
src=Path('translation_work/build_patch_026.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ----------------------------------------------------
NEW027=(['as01_bernardo_%03d'%i for i in range(26,42)]
 +['as01_bernardo_042','as01_bernardo_042_A_MemPart','as01_bernardo_042_B_MemPart']
 +['as01_bernardo_%03d'%i for i in range(43,49)]
 +['as01_bernardo_049_MemPart'])
assert len(NEW027)==26,len(NEW027)
assert len(set(NEW027))==26
for k in NEW027:
    assert (Path('translation_work')/(k+'_ru_027.json')).is_file(),k
NEW027_REPR=('['+', '.join(repr(k) for k in NEW027)+']')

rep("for stem in NEW026:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_026.json')",
    "for stem in NEW026:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_026.json')\n"
    "NEW027="+NEW027_REPR+"\n"
    "for stem in NEW027:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_027.json')")
rep("OUT=Path('LuckyDog_RU_patch_026')","OUT=Path('LuckyDog_RU_patch_027')")

# --- speaker labels that first appear in afterstory scenes 026-049 ---------
rep("label_map['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'",
    "label_map['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'\n"
    "label_map.update({'ジャンマルコ':'Джанмарко','バンビ店主':'Хозяин Бамби','ベニヤミン':'Бенджамин',\n"
    " 'ベルボーイ':'Швейцар','ホーマー':'Хомер','ボンドーネの私兵':'Частник Бондоне','マダム':'Мадам',\n"
    " 'レヴィ':'Леви','支配人':'Управляющий','財務局員':'Агент Казначейства'})\n"
    "label_map.update({'浮浪児'+chr(0xFF10+i):'Беспризорник '+str(i) for i in range(1,3)})\n"
    "label_map['ヤクザ'+chr(0xFF15)]='Бандит 5'")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_025/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==224",
    "previous_files=list(Path('LuckyDog_RU_patch_026/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==245")

# --- report identity --------------------------------------------------------
rep("'patch':'026'","'patch':'027'")
rep("'new_source_blocks':1013","'new_source_blocks':957")
rep("'new_voiced_blocks':497","'new_voiced_blocks':459")
rep("'revision_of':'025'","'revision_of':'026'")
rep("'all_previous_sections_match_025_except_localized_memo_display':True",
    "'all_previous_sections_match_026_except_localized_memo_display':True")
rep("'runtime_tested_026':False","'runtime_tested_027':False")
rep("'patch026':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch027':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_026')==8,src.count('branch_translated_026')
src=src.replace('branch_translated_026','branch_translated_027')
# RELEASE025's report.update runs after the 027 tail; repoint its as01 keys here.
rep("'as01_afterstory_sections':25,'as01_afterstory_complete':False,",
    "'as01_afterstory_sections':51,'as01_afterstory_complete':True,")
rep("'as01_next_untranslated':'__as01_bernardo_026','day7_italian_retained'",
    "'as01_next_untranslated':'','day7_italian_retained'")

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==8927","assert len(flat)==len(table)==9884")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==3046",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==3505")

# --- release 027: afterstory scenes 026-049 --------------------------------
RELEASE27 = r'''
# Release027: afterstory scenes 026-049 — the end of Bernardo's epilogue.
keys27={'__'+k for k in NEW027}
assert len(keys27)==26
assert all(len(translations[k])>0 for k in keys27)
def blocks27(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks27(k) for k in keys27)==957
assert sum(len(translations[k]) for k in keys27)==957
assert sum(sum(map(len,translations[k])) for k in keys27)==974
assert sum(1 for s in scene_stats if s['scene'] in keys27)==26
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys27)==459
def source_commands27(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
R27=['as01_bernardo_%03d'%i for i in range(26,42)]+['as01_bernardo_042','as01_bernardo_042_A_MemPart','as01_bernardo_042_B_MemPart']+['as01_bernardo_%03d'%i for i in range(43,49)]+['as01_bernardo_049_MemPart']
assert R27==NEW027
C27=['as01_bernardo_%03d'%i for i in range(26,49)]
assert len(C27)==23
expect27={}
for x,y in zip(C27,C27[1:]):expect27['__'+x+'_CTRL']=chaina25('__'+x,'__'+y+'_CTRL')
expect27['__as01_bernardo_048_CTRL']=chaina25('__as01_bernardo_048','__as01_bernardo_049_CTRL')
expect27['__as01_bernardo_049_CTRL']=chaina25('__as01_bernardo_049','__as01_bernardo_END_CTRL')
assert len(expect27)==24,len(expect27)
for key,expected in expect27.items():
 assert key in points,key
 assert source_commands27(key)==expected,(key,source_commands27(key))
 assert key not in new_scenes,key
body27={}
for key in sorted(keys27):
 aa,zz=points[key];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body27[key]=ev
stdif27={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hosts27={'__as01_bernardo_042':61}
mpos27={'__as01_bernardo_042_A_MemPart':25,'__as01_bernardo_042_B_MemPart':26}
for k,pos in hosts27.items():
 assert [(x['after_source_block'],x['command']) for x in body27[k]]==[(pos,'params'),(pos,'call'),(pos,'call')],k
 assert body27[k][0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
 assert body27[k][1]['data']=={'clearAfter':False,'id':k+'_A_MemPart'}
 assert body27[k][2]['data']=={'clearAfter':False,'id':k+'_B_MemPart'}
for k,pos in mpos27.items():
 assert [(x['after_source_block'],x['command']) for x in body27[k]]==[(0,'if'),(0,'else'),(0,'endif'),(pos,'if'),(pos,'else'),(pos,'endif')],k
 assert all(x['data']==stdif27 for x in body27[k] if x['command']=='if')
assert [(x['after_source_block'],x['command']) for x in body27['__as01_bernardo_049_MemPart']]==[(0,'if'),(0,'else'),(0,'endif')]
assert all(x['data']==stdif27 for x in body27['__as01_bernardo_049_MemPart'] if x['command']=='if')
assert all(body27[k]==[] for k in keys27-set(hosts27)-set(mpos27)-{'__as01_bernardo_049_MemPart'})
order.append(('chapter','Эпилог Бернардо — сцена 026: утро'))
order.append(('note','Утро после попойки: Бернардо в вине, Настасья в смятении, вокруг суетятся люди.'))
order.extend(walk_section('__'+R27[0]))
order.append(('chapter','Эпилог Бернардо — сцена 027: снаружи'))
order.append(('note','Иван и его люди снаружи у Бернардо: тревога, переходящая в гнев.'))
order.extend(walk_section('__'+R27[1]))
order.append(('chapter','Эпилог Бернардо — сцена 028: правление'))
order.append(('note','Утро и переговоры: обыски, „проверенные“ адвокаты и частная армия правления Бондоне.'))
order.extend(walk_section('__'+R27[2]))
order.append(('chapter','Эпилог Бернардо — сцена 029: комната связи'))
order.append(('note','Сообщения из города и указания по телефону; Джан уходит собирать информацию в комнату связи.'))
order.extend(walk_section('__'+R27[3]))
order.append(('chapter','Эпилог Бернардо — сцена 030: лавка Бамби'))
order.append(('note','Чикагцы разгромили магазин Бамби; хозяин лавки скрипит зубами от злости.'))
order.extend(walk_section('__'+R27[4]))
order.append(('chapter','Эпилог Бернардо — сцена 031: Чикаго'))
order.append(('note','Комната отеля в Чикаго: Алессандро и переговоры.'))
order.extend(walk_section('__'+R27[5]))
order.append(('chapter','Эпилог Бернардо — сцена 032: ночной город'))
order.append(('note','Ночной Дайван: беспризорники, улицы и чикагская мафия.'))
order.extend(walk_section('__'+R27[6]))
order.append(('chapter','Эпилог Бернардо — сцена 033: чистильщик'))
order.append(('note','Беспризорник с щётками для обуви окликает идущего чикагского мафиози.'))
order.extend(walk_section('__'+R27[7]))
order.append(('chapter','Эпилог Бернардо — сцена 034: телефонный король'))
order.append(('note','Джан, временный телефонный король, раздаёт указания по городу, как прежде Бернардо.'))
order.extend(walk_section('__'+R27[8]))
order.append(('chapter','Эпилог Бернардо — сцена 035: грохот'))
order.append(('note','Грохот в городе: страх жителей и новые налёты чикагцев.'))
order.extend(walk_section('__'+R27[9]))
order.append(('chapter','Эпилог Бернардо — сцена 036: координация'))
order.append(('note','В невидимости рождается координация против „Колледы Нелло“.'))
order.extend(walk_section('__'+R27[10]))
order.append(('chapter','Эпилог Бернардо — сцена 037: окружение'))
order.append(('note','Джанмарко возвращается в сжимающееся окружение и выводит раненых и девочку; Леви на грузовике прорывает кольцо.'))
order.extend(walk_section('__'+R27[11]))
order.append(('chapter','Эпилог Бернардо — сцена 038: телефонная комната'))
order.append(('note','Телефонная комната на верхнем этаже отеля Дайван: звонки и решения.'))
order.extend(walk_section('__'+R27[12]))
order.append(('chapter','Эпилог Бернардо — сцена 039: посетитель'))
order.append(('note','Гость у Джана: Бенджамин и швейцар.'))
order.extend(walk_section('__'+R27[13]))
order.append(('chapter','Эпилог Бернардо — сцена 040: звонок'))
order.append(('note','Джанмарко выходит на связь; разговоры о плане и сроках.'))
order.extend(walk_section('__'+R27[14]))
order.append(('chapter','Эпилог Бернардо — сцена 041: укрытие'))
order.append(('note','Бернардо из укрытия: связь со штабом поддерживается через Ивана.'))
order.extend(walk_section('__'+R27[15]))
order.append(('chapter','Эпилог Бернардо — сцена 042: ночь'))
order.append(('note','Ночь перед днём рождения: Бернардо на свободе, объяснения и близость. После 61-го блока вызываются оба вложенных воспоминания (части A и B) — порядок блоков следует позиции вызова, как в хостовых сценах дня 7.'))
order.extend(walk_section('__'+R27[16]))
order.append(('chapter','Эпилог Бернардо — сцена 043: второй раунд'))
order.append(('note','Утро после ночи: отец в Чикаго и обещания „второго раунда“ на годы вперёд.'))
order.extend(walk_section('__'+R27[19]))
order.append(('chapter','Эпилог Бернардо — сцена 044: канун дня рождения'))
order.append(('note','Погода, десятое октября и признание Бернардо: куда делись деньги на подарок.'))
order.extend(walk_section('__'+R27[20]))
order.append(('chapter','Эпилог Бернардо — сцена 045: бальный зал'))
order.append(('note','Особняк Бондоне: Эрнесто требует вечеринку на день рождения — ловушка затягивается.'))
order.extend(walk_section('__'+R27[21]))
order.append(('chapter','Эпилог Бернардо — сцена 046: арест'))
order.append(('note','Федералы и Казначейство арестовывают Эрнесто за уклонение от налогов; правление разбегается.'))
order.extend(walk_section('__'+R27[22]))
order.append(('chapter','Эпилог Бернардо — сцена 047: больница'))
order.append(('note','Иван и Лукино с цветами у раненых якудза в мемориальной больнице Святого Андрея.'))
order.extend(walk_section('__'+R27[23]))
order.append(('chapter','Эпилог Бернардо — сцена 048: ракета'))
order.append(('note','Ночь перед днём рождения: дорога к морю, квитанции Годдарда и жидкостная ракета.'))
order.extend(walk_section('__'+R27[24]))
order.append(('chapter','Эпилог Бернардо — сцена 049 (финал): запуск'))
order.append(('note','Полночь, день рождения Джана: совместный пуск ракеты — „наш ребёнок“. Эпилог завершён.'))
order.extend(walk_section('__'+R27[25]))
'''
rep("order.append(('note','Эпилог Бернардо переведён до сцены 025 включительно; as01_bernardo_026 и дальше остаются японскими и в этой сборке не приведены.'))",
    RELEASE27+"\norder.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart.'))")

# --- release 027 tail: reading-order adjacency, materials, report ----------
RELEASE27_TAIL = r'''
# Linear reading chain for scenes 026-049 and coverage materials.
seq27=['__as01_bernardo_025']+['__'+k for k in C27]+['__as01_bernardo_049_MemPart']
for x,y in zip(seq27,seq27[1:]):adj25(x,y)
linear27=[('__'+x,'__'+y+'_CTRL') for x,y in zip(C27,C27[1:])]+[('__as01_bernardo_048','__as01_bernardo_049_CTRL')]
assert len(linear27)==23
linear27=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear27]
as01cov27={'prefix':'__as01_bernardo_','sections':['__'+k for k in R27],'source_blocks':957,
 'voiced_blocks':459,'screens':974,'complete':True,'next_untranslated':'',
 'route_name':'ベルナルド：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as01_coverage_027.json').write_text(json.dumps(as01cov27,ensure_ascii=False,indent=2))
(MAT/'as01_linear_transitions_027.json').write_text(json.dumps(linear27,ensure_ascii=False,indent=2))
report.update({'as01_027_sections':26,'as01_027_source_blocks':957,'as01_027_voiced_blocks':459,
 'as01_027_screens':974})
'''
rep("assert set(_seen25)==set(translations)",
    "assert set(_seen25)==set(translations)\n"+RELEASE27_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней и эпилог Бернардо полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_026_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней и весь эпилог Бернардо полностью\\n\\n"
 "Русский перевод, сборка 027. Утверждённые имена; город Дайван. Полностью переведены пролог, дни 1–7 "
 "и весь эпилог Бернардо (октябрь 1933 года) — сцены 001–049, включая воспоминания MemPart: побег, "
 "охота на Эрнесто, падение Капоне, штурм тюрьмы Мэдисон, арест Эрнесто в Дайване и запуск ракеты "
 "в ночь дня рождения Джана. Эпилог завершён; непереведённых сцен ветки не осталось. "
 "Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, "
 "а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_026_reading.md')","Path('LuckyDog_RU_027_reading.md')")
assert src.count("LuckyDog_RU_026_reading")==0

# --- italian notes ----------------------------------------------------------
assert src.count("## Дополнение 026")==1
_i=src.index("## Дополнение 026")
_j=src.index("with (MAT/'choice_labels.tsv').open",_i)
_it= ("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write('\\n\\n## Дополнение 027\\n\\nСцены 026–049 содержат итальянские обращения, переданные кириллицей: "
 "«Грацие» (グラッチェ, as01_bernardo_048, блок 17) — grazie; "
 "«синьор» (シニョーレ, as01_bernardo_046, блок 22) — signore. "
 "Имена вина Петрюс и «Каол Ила» — собственные имена, а не итальянская лексика. "
 "Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')\n")
src=src[:_j]+_it+src[_j:]

Path('translation_work/build_patch_027.py').write_text(src)
print('build_patch_027.py written',len(src))
