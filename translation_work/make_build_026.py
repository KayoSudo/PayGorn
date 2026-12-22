from pathlib import Path
src=Path('translation_work/build_patch_025.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ----------------------------------------------------
NEW026=['as01_bernardo_%03d'%i for i in range(5,26)]
assert len(NEW026)==21,len(NEW026)
assert len(set(NEW026))==21
for k in NEW026:
    assert (Path('translation_work')/(k+'_ru_026.json')).is_file(),k
NEW026_REPR=('['+', '.join(repr(k) for k in NEW026)+']')

rep("for stem in NEW025:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_025.json')",
    "for stem in NEW025:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_025.json')\n"
    "NEW026="+NEW026_REPR+"\n"
    "for stem in NEW026:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_026.json')")
rep("OUT=Path('LuckyDog_RU_patch_025')","OUT=Path('LuckyDog_RU_patch_026')")

# --- speaker labels that first appear in afterstory scenes 005-025 ---------
rep("label_map.update({'ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})",
    "label_map.update({'ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})\n"
    "label_map.update({'ウェイター':'Официант','ボーイ':'Мальчик','アル':'Алвин','エルネスト':'Эрнесто',\n"
    " 'ザネリ':'Дзанни','ナスターシャ':'Настасья','ボンドーネ':'Бондоне'})\n"
    "label_map.update({'エルネストの部下'+chr(0xFF10+i):'Подчинённый Эрнесто '+str(i) for i in range(1,4)})\n"
    "label_map.update({'ヤクザ'+chr(0xFF10+i):'Бандит '+str(i) for i in range(1,5)})\n"
    "label_map.update({'役員私兵'+chr(0xFF10+i):'Частник '+str(i) for i in range(1,3)})\n"
    "label_map.update({'重役'+chr(0xFF10+i):'Член правления '+str(i) for i in range(1,4)})\n"
    "label_map['ＣＲ：５役員'+chr(0xFF11)]='Член правления CR:5 1'\n"
    "label_map['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_024/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==184",
    "previous_files=list(Path('LuckyDog_RU_patch_025/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==224")

# --- report identity --------------------------------------------------------
rep("'patch':'025'","'patch':'026'")
rep("'new_source_blocks':1429","'new_source_blocks':1013")
rep("'new_voiced_blocks':598","'new_voiced_blocks':497")
rep("'revision_of':'024'","'revision_of':'025'")
rep("'all_previous_sections_match_024_except_localized_memo_display':True",
    "'all_previous_sections_match_025_except_localized_memo_display':True")
rep("'runtime_tested_025':False","'runtime_tested_026':False")
rep("'patch025':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch026':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_025')==8,src.count('branch_translated_025')
src=src.replace('branch_translated_025','branch_translated_026')
# RELEASE025's report.update runs after the 026 tail; repoint its as01 keys here.
rep("'as01_afterstory_sections':4,'as01_afterstory_complete':False,",
    "'as01_afterstory_sections':25,'as01_afterstory_complete':False,")
rep("'as01_next_untranslated':'__as01_bernardo_005','day7_italian_retained'",
    "'as01_next_untranslated':'__as01_bernardo_026','day7_italian_retained'")

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==7914","assert len(flat)==len(table)==8927")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==2549",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==3046")

# --- release 026: afterstory scenes 005-025 --------------------------------
RELEASE26 = r'''
# Release026: afterstory scenes 005-025 — the hunt for Ernesto and the fall of Capone.
keys26={'__'+k for k in NEW026}
assert len(keys26)==21
assert all(len(translations[k])>0 for k in keys26)
def blocks26(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks26(k) for k in keys26)==1013
assert sum(len(translations[k]) for k in keys26)==1013
assert sum(sum(map(len,translations[k])) for k in keys26)==1292
assert sum(1 for s in scene_stats if s['scene'] in keys26)==21
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys26)==497
def source_commands26(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
# Controllers: every afterstory controller is the uniform debug+call chain.
expect26={}
for n in range(5,26):expect26[a(n)+'_CTRL']=chaina25(a(n),a(n+1)+'_CTRL')
assert len(expect26)==21,len(expect26)
for key,expected in expect26.items():
 assert key in points,key
 assert source_commands26(key)==expected,(key,source_commands26(key))
 assert key not in new_scenes,key
assert a(26)+'_CTRL' in points
assert source_commands26(a(26)+'_CTRL')==chaina25(a(26),a(27)+'_CTRL')
# Bodies: no params/if/call/select events anywhere in scenes 005-025.
body26={}
for key in sorted(keys26):
 aa,zz=points[key];text=orig[aa:zz].decode()
 body26[key]=[{'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1]}
  for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text)]
assert all(v==[] for v in body26.values())
order.append(('chapter','Эпилог Бернардо — сцена 005: побег'))
order.append(('note','Выход из тюрьмы: вечеринка у ворот, погоня в горах, переход через хребет к дому смотрителя. Начало послеигрового сюжета охоты на Эрнесто.'))
order.extend(walk_section(a(5)))
order.append(('chapter','Эпилог Бернардо — сцена 006: преследование'))
order.append(('note','Охота на даче: пастухи, повар-наблюдатель и наёмники Эрнесто. Бернардо и Иван уходят к своим; солдаты получают приказ зачищать следы.'))
order.extend(walk_section(a(6)))
order.append(('chapter','Эпилог Бернардо — сцена 007: совет Капоне'))
order.append(('note','Совет правления: Эрнесто объявлен враждебным активом, Бернардо — главный агент по его поимке. Условное ветвление по тексту сцены не требуется.'))
order.extend(walk_section(a(7)))
order.append(('chapter','Эпилог Бернардо — сцена 008: пастух'))
order.append(('note','Пастух заходит следом к дому смотрителя; Бернардо уходит к Ивану на встречу с Капоне.'))
order.extend(walk_section(a(8)))
order.append(('chapter','Эпилог Бернардо — сцена 009: крыша'))
order.append(('note','Крыша дома: повар оказался заговорщиком, Эльвин отчитывает солдат за потерянный след.'))
order.extend(walk_section(a(9)))
order.append(('chapter','Эпилог Бернардо — сцена 010: Настасья'))
order.append(('note','Настасья идёт по следу Бернардо; солдаты Эрнесто прибывают на место. Сцена без ветвлений.'))
order.extend(walk_section(a(10)))
order.append(('chapter','Эпилог Бернардо — сцена 011: свидание'))
order.append(('note','Свидание Бернардо и Лукино: CR:5 перехватывает Эрнесто, Капоне остаётся у власти. Итальянские вставки отсутствуют.'))
order.extend(walk_section(a(11)))
order.append(('chapter','Эпилог Бернардо — сцена 012: вилла'))
order.append(('note','Вилла Коза Ностры: план убийства Капоне. «Коза Ностра» оставлено кириллицей как устойчивое название.'))
order.extend(walk_section(a(12)))
order.append(('chapter','Эпилог Бернардо — сцена 013: дом доктора'))
order.append(('note','Дом доктора: бармен-наблюдатель, подброшенные улики и отравленный напиток.'))
order.extend(walk_section(a(13)))
order.append(('chapter','Эпилог Бернардо — сцена 014: нападение'))
order.append(('note','Нападение на дом: Казначейство врывается в бункер, Эрнесто выходит наверх. Термин Казначейство соответствует принятому переводу названия Казначейства.'))
order.extend(walk_section(a(14)))
order.append(('chapter','Эпилог Бернардо — сцена 015: бой в подвале'))
order.append(('note','Бой в подвале: Дзанни и солдаты Эрнесто против охраны. Сцена без ветвлений.'))
order.extend(walk_section(a(15)))
order.append(('chapter','Эпилог Бернардо — сцена 016: дорога домой'))
order.append(('note','Дорога домой: Капоне отстранён от власти, Лукино ранен. Бернардо возвращается в тюрьму.'))
order.extend(walk_section(a(16)))
order.append(('chapter','Эпилог Бернардо — сцена 017: путь Эрнесто'))
order.append(('note','Эрнесто идёт к тюрьме Мэдисон через ограбленный банк; солдаты получают приказ не трогать тело.'))
order.extend(walk_section(a(17)))
order.append(('chapter','Эпилог Бернардо — сцена 018: письмо Ивана'))
order.append(('note','Письмо Ивана: снайперы Казначейства у стен тюрьмы, Иван ранен. Сцена без ветвлений.'))
order.extend(walk_section(a(18)))
order.append(('chapter','Эпилог Бернардо — сцена 019: диверсия'))
order.append(('note','Диверсия в тюрьме: Бернардо устраивает потасовку, Эрнесто врывается в отсек. Служебные флаги ActionPrison не менялись — порядок блоков следует файлу.'))
order.extend(walk_section(a(19)))
order.append(('chapter','Эпилог Бернардо — сцена 020: визит'))
order.append(('note','Эрнесто в отсеке Бернардо: визит, допрос, память о Капоне и Бруксе. Сцена без ветвлений.'))
order.extend(walk_section(a(20)))
order.append(('chapter','Эпилог Бернардо — сцена 021: плац'))
order.append(('note','Разборка на плацу: Эрнесто разоблачён как убийца Капоне, толпа требует крови.'))
order.extend(walk_section(a(21)))
order.append(('chapter','Эпилог Бернардо — сцена 022: бой у ограды'))
order.append(('note','Лукино против Эрнесто: бой у ограды, вмешательство Бернардо и Джана. Итальянская ругань оставлена по-итальянски.'))
order.extend(walk_section(a(22)))
order.append(('chapter','Эпилог Бернардо — сцена 023: выстрел'))
order.append(('note','Выстрел в Эрнесто: Капоне наверху с винтовкой, раненый умирает в снегу.'))
order.extend(walk_section(a(23)))
order.append(('chapter','Эпилог Бернардо — сцена 024: разговор'))
order.append(('note','Разговор с Эрнесто: смерть Капоне по радио, омерта и кодекс Коза Ностры. Служебные флаги ActionPrison не менялись.'))
order.extend(walk_section(a(24)))
order.append(('chapter','Эпилог Бернардо — сцена 025: расстрел'))
order.append(('note','Расстрел Эрнесто: Казначейство отступает, Бернардо остаётся в тюрьме. Финал переведённой части эпилога.'))
order.extend(walk_section(a(25)))
order.append(('note','Эпилог Бернардо переведён до сцены 025 включительно; as01_bernardo_026 и дальше остаются японскими и в этой сборке не приведены.'))
'''
rep("order.append(('note','День 7 переведён полностью. Эпилог Бернардо переведён до сцены 004 включительно; as01_bernardo_005 и дальше остаются японскими и в этой сборке не приведены.'))",
    RELEASE26)

# --- release 026 tail: reading-order adjacency, materials, report ----------
RELEASE26_TAIL = r'''
# Linear reading chain for scenes 005-025 and coverage materials.
seq26=[a(n) for n in range(4,26)]
for x,y in zip(seq26,seq26[1:]):adj25(x,y)
linear26=[(a(n),a(n+1)+'_CTRL') for n in range(5,25)]
assert len(linear26)==20
linear26=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear26]
as01cov26={'prefix':'__as01_bernardo_','sections':[a(n) for n in range(5,26)],'source_blocks':1013,
 'voiced_blocks':497,'screens':1292,'complete':False,'next_untranslated':'__as01_bernardo_026',
 'route_name':'ベルナルド：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as01_coverage_026.json').write_text(json.dumps(as01cov26,ensure_ascii=False,indent=2))
(MAT/'as01_linear_transitions_026.json').write_text(json.dumps(linear26,ensure_ascii=False,indent=2))
report.update({'as01_026_sections':21,'as01_026_source_blocks':1013,'as01_026_voiced_blocks':497,
 'as01_026_screens':1292})
'''
rep("assert set(_seen25)==set(translations)",
    "assert set(_seen25)==set(translations)\n"+RELEASE26_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, шесть дней и день 7 полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_025_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней и эпилог Бернардо полностью\\n\\n"
 "Русский перевод, сборка 026. Утверждённые имена; город Дайван. Полностью переведены пролог, дни 1–7 "
 "и эпилог Бернардо (октябрь 1933 года) — сцены 001–025: побег, охота на Эрнесто, падение Капоне, "
 "штурм тюрьмы Мэдисон и гибель Эрнесто. Сцена as01_bernardo_026 и дальше остаются японскими. "
 "Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, "
 "а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_025_reading.md')","Path('LuckyDog_RU_026_reading.md')")
assert src.count("LuckyDog_RU_025_reading")==0

# --- italian notes ----------------------------------------------------------
old_it_tail="Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')\nwith (MAT/'choice_labels.tsv').open"
assert src.count(old_it_tail)==1,src.count(old_it_tail)
new_it_tail=("Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')\n"
"with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
" f.write('\\n\\n## Дополнение 026\\n\\nСцены эпилога 005–025 содержат два итальянских вхождения. "
"«Омерта» (オメルタ, as01_bernardo_024, блок 24) передано кириллицей без кавычек: «Нет. Омерта: нельзя трогать женщину товарища.» — "
"итальянское слово omertà, набранное русскими буквами по решению этой сборки. "
"«Коза Ностра» (コーサ・ノストラ) оставлено кириллицей: as01_bernardo_012 блоки 19, 20, 21, 50 и 58, "
"as01_bernardo_024 блок 23, as01_bernardo_025 блок 58. Cazzo и Cavolo в этих сценах не встречаются. "
"Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')\n"
"with (MAT/'choice_labels.tsv').open")
src=src.replace(old_it_tail,new_it_tail)

Path('translation_work/build_patch_026.py').write_text(src)
print('build_patch_026.py written',len(src))
