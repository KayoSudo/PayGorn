from pathlib import Path
src=Path('translation_work/build_patch_024.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# --- scene registration ----------------------------------------------------
day7=['prison07_01escape%02d'%i for i in range(1,31)]
for m in (4,10,14,21,23):
    day7.insert(day7.index('prison07_01escape%02d'%m)+1,'prison07_01escape%02d_MemPart'%m)
day7.append('prison07_01escape99_badend_hit')
as01=['as01_bernardo_00%d'%i for i in range(1,5)]
NEW025=day7+as01
assert len(NEW025)==40,len(NEW025)
assert len(set(NEW025))==40
for k in NEW025:
    assert (Path('translation_work')/(k+'_ru_025.json')).is_file(),k
NEW025_REPR=('['+', '.join(repr(k) for k in NEW025)+']')

rep("for stem in NEW024:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_024.json')",
    "for stem in NEW024:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_024.json')\n"
    "NEW025="+NEW025_REPR+"\n"
    "for stem in NEW025:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_025.json')")
rep("OUT=Path('LuckyDog_RU_patch_024')","OUT=Path('LuckyDog_RU_patch_025')")

# --- speaker labels that first appear on day 7 and in the afterstory -------
rep("label_map['州兵２']='Гвардеец 2'",
    "label_map['州兵２']='Гвардеец 2'\n"
    "label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(69,83)})\n"
    "label_map['囚人たち']='Заключённые'\n"
    "label_map.update({'看守'+chr(0xFF23+i):'Надзиратель '+L for i,L in enumerate('CDEFGH')})\n"
    "label_map['トラック運転手']='Водитель'\n"
    "label_map.update({'ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_023/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==143",
    "previous_files=list(Path('LuckyDog_RU_patch_024/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==184")

# --- report identity --------------------------------------------------------
rep("'patch':'024'","'patch':'025'")
rep("'new_source_blocks':1550","'new_source_blocks':1429")
rep("'new_voiced_blocks':359","'new_voiced_blocks':598")
rep("'revision_of':'023'","'revision_of':'024'")
rep("'all_previous_sections_match_023_except_localized_memo_display':True",
    "'all_previous_sections_match_024_except_localized_memo_display':True")
rep("'runtime_tested_024':False","'runtime_tested_025':False")
rep("'patch024':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch025':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")
assert src.count('branch_translated_024')==8,src.count('branch_translated_024')
src=src.replace('branch_translated_024','branch_translated_025')

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==6485","assert len(flat)==len(table)==7914")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==1951",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==2549")

# --- release 025: the escape plus the first afterstory scenes ---------------
RELEASE = r'''
# Release025: the whole of day 7 — the escape — and the first four afterstory scenes.
e=lambda n:'__prison07_01escape%02d'%n
em=lambda n:e(n)+'_MemPart'
bad='__prison07_01escape99_badend_hit'
a=lambda n:'__as01_bernardo_%03d'%n
keys25={'__'+k for k in NEW025}
assert len(keys25)==40
all_d7={k for k,(aa,zz) in points.items() if k.startswith('__prison07_') and pattern.search(orig[aa:zz].decode())}
assert all_d7=={k for k in keys25 if k.startswith('__prison07_')}
assert all(len(translations[k])>0 for k in keys25)
def blocks25(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks25(k) for k in keys25)==1429
assert sum(len(translations[k]) for k in keys25)==1429
assert sum(sum(map(len,translations[k])) for k in keys25)==2736
assert sum(1 for s in scene_stats if s['scene'] in keys25)==40
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys25)==598
def source_commands25(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def debug25(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
def debuga25(k):return ('params',{'parameter':{'DebugIDView':k[2:]},'global':False})
def chain25(key,nxt):return [debug25(key),('call',{'clearAfter':False,'id':key}),('call',{'clearAfter':True,'id':nxt})]
def chaina25(key,nxt):return [debuga25(key),('call',{'clearAfter':False,'id':key}),('call',{'clearAfter':True,'id':nxt})]
qB1={'query':[{'value':1,'name':'Flag_P_Baxy_01','exp':'=='}],'type':'or'}
qB2={'query':[{'value':1,'name':'Flag_P_Baxy_02','exp':'=='}],'type':'or'}
qX3={'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}
expect25={}
for n in range(1,31):
 if n==22:continue
 expect25[e(n)+'_CTRL']=chain25(e(n),e(n+1)+'_CTRL' if n<30 else '__prison99_clear_CTRL')
expect25[e(22)+'_CTRL']=[debug25(e(22)),('call',{'clearAfter':False,'id':e(22)}),
 ('if',qB1),('call',{'id':e(23)+'_CTRL','clearAfter':True}),('else',{}),
 ('call',{'id':e(22)+'_CTRL_SUB','clearAfter':True}),('endif',{})]
expect25[e(22)+'_CTRL_SUB']=[('if',qB2),('call',{'id':e(22)+'_CTRL_SUB02','clearAfter':True}),
 ('else',{}),('call',{'id':bad+'_CTRL','clearAfter':True}),('endif',{})]
expect25[e(22)+'_CTRL_SUB02']=[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',qX3),('call',{'id':e(23)+'_CTRL','clearAfter':True}),('else',{}),
 ('call',{'id':bad+'_CTRL','clearAfter':True}),('endif',{})]
expect25[bad+'_CTRL']=[debug25(bad),('call',{'clearAfter':False,'id':bad}),('call',{'clearAfter':True,'id':'__GameOver'})]
expect25[a(1)+'_CTRL']=[('params',{'parameter':{'RouteName':'ベルナルド：アフター'},'global':False}),debuga25(a(1)),
 ('call',{'clearAfter':False,'id':a(1)}),('call',{'clearAfter':True,'id':a(2)+'_CTRL'})]
for n in range(2,5):expect25[a(n)+'_CTRL']=chaina25(a(n),a(n+1)+'_CTRL')
assert len(expect25)==37,len(expect25)
for key,expected in expect25.items():
 assert key in points,key
 assert source_commands25(key)==expected,(key,source_commands25(key))
 assert key not in new_scenes,key
# Bodies: only the five MemPart hosts carry control events; as01 bodies carry none.
body25={}
for key in sorted(keys25):
 aa,zz=points[key];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body25[key]=ev
stdif={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hosts={e(4):16,e(10):0,e(14):25,e(21):19,e(23):0}
mpos={em(4):33,em(10):29,em(14):22,em(21):13,em(23):22}
for k,pos in hosts.items():
 assert [(x['after_source_block'],x['command']) for x in body25[k]]==[(pos,'params'),(pos,'call')],k
 assert body25[k][0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
 assert body25[k][1]['data']=={'clearAfter':False,'id':k+'_MemPart'}
for k,pos in mpos.items():
 assert [(x['after_source_block'],x['command']) for x in body25[k]]==[(0,'if'),(0,'else'),(0,'endif'),(pos,'if'),(pos,'else'),(pos,'endif')],k
 assert all(x['data']==stdif for x in body25[k] if x['command']=='if')
assert all(body25[k]==[] for k in keys25-set(hosts)-set(mpos))
# Reading order follows the controller chain; MemParts sit at their call position.
order.append(('chapter','День 7 — побег: вступление'))
order.append(('note','Общее начало седьмого дня: Джошуа и Ллойд выводят Джана из камеры, отряд собирается у ворот, начинается бунт. Ветвей и флагов здесь нет — сцены идут подряд.'))
for k in (e(1),e(2),e(3)):order.extend(walk_section(k))
order.append(('chapter','День 7 — бунт'))
order.append(('note','Тюремный бунт: пожарная тревога, заложники, первые потери. После 16-го блока четвёртой сцены вызывается вложенное воспоминание; служебный флаг StandardPlay не менялся, обе части воспроизведения текстом не расходятся.'))
for k in (e(4),e(5),e(6),e(7),e(8),e(9)):order.extend(walk_section(k))
order.append(('chapter','День 7 — огонь и выезд'))
order.append(('note','Пожар в мастерской, огнетушители и грузовик у ворот. В десятой и четырнадцатой сценах воспоминание вызывается в начале и в середине тела сцены соответственно — порядок блоков следует позиции вызова, а не файлу.'))
for k in (e(10),e(11),e(12),e(13),e(14),e(15),e(16)):order.extend(walk_section(k))
order.append(('chapter','День 7 — штурм'))
order.append(('note','Банда Рокуэлла атакует корпус: драка, обвал, отступление к тоннелю. Итальянские междометия Cazzo и Cavolo оставлены по-итальянски.'))
for k in (e(17),e(18),e(19),e(20)):order.extend(walk_section(k))
order.append(('chapter','День 7 — решение Бакши'))
order.append(('note','Бакши держит крышу обрушенного тоннеля, пока товарищи уходят. После 22-й сцены контроллер ветвится по флагам Бакши: при Flag_P_Baxy_01 = 1 путь идёт дальше; иначе ветка через Flag_P_Baxy_02 и случайное значение (Xaicologic = 8, порог <= 3) ведёт либо к продолжению, либо к плохому концу ниже. Распределение вероятности не подразумевается.'))
order.extend(walk_section(e(21)))
order.extend(walk_section(e(22)))
order.append(('chapter','День 7 — плохой конец: у выхода'))
order.append(('note','Альтернатива продолжению: при ненулевых флагах Бакши, ведущих мимо тоннеля, Джана расстреливают у выхода. Это плохой конец, а не пропущенная сцена пути.'))
order.extend(walk_section(bad))
order.append(('chapter','День 7 — тоннель'))
order.append(('note','Путь к свободе: обвалы, задержавшиеся товарищи, выход на поверхность. В двадцать третьей сцене воспоминание вызывается до первого блока тела.'))
for k in (e(23),e(24),e(25),e(26),e(27)):order.extend(walk_section(k))
order.append(('chapter','День 7 — выход'))
order.append(('note','Финал побега: обвал тоннеля, вынос раненого, выход к свету. Контроллер следующей сцены (__prison99_clear_CTRL) не изменён и в этой сборке не приведён.'))
for k in (e(28),e(29),e(30)):order.extend(walk_section(k))
order.append(('chapter','Эпилог Бернардо — сцена 001'))
order.append(('note','Октябрь 1933 года, после истории побега: Джан приносит бумаги Бернардо в комнату связи. Начало послеигрового эпилога; читается после дня 7.'))
order.extend(walk_section(a(1)))
order.append(('chapter','Эпилог Бернардо — сцена 002'))
order.append(('note','Телефонные звонки: Иван на патруле, Джулио и Алессандро возвращаются из Нью-Йорка, Лукино напоминает про четверг. Итальянская вставка Лукино сохранена.'))
order.extend(walk_section(a(2)))
order.append(('chapter','Эпилог Бернардо — сцена 003'))
order.append(('note','Джан выбирает наряд и строит планы на вечер — бытовая сцена без ветвлений.'))
order.extend(walk_section(a(3)))
order.append(('chapter','Эпилог Бернардо — сцена 004'))
order.append(('note','Четверг: ужин у Алессандро. Папа непосредственно режет ростбиф, Джан распределяет куски, Ивану достаются окорочка — шутка про мальчика из трущоб с трубой.'))
order.extend(walk_section(a(4)))
order.append(('note','День 7 переведён полностью. Эпилог Бернардо переведён до сцены 004 включительно; as01_bernardo_005 и дальше остаются японскими и в этой сборке не приведены.'))
def positions25():
 pos={}
 for i,(k,b) in enumerate(x for x in order if x[0] not in ('chapter','note','heading')):
  pos[(k,b)]=i
 return pos
pos25=positions25()
def first25(k):
 if k in hosts and hosts[k]==0:return (k+'_MemPart',1)
 return (k,1)
def last25(k):
 if k in hosts and hosts[k]==len(translations[k]):return (k+'_MemPart',len(translations[k+'_MemPart']))
 return (k,len(translations[k]))
def adj25(prev,nxt):
 i1=pos25[last25(prev)];i2=pos25[first25(nxt)]
 assert i1<i2,(prev,nxt)
 assert i2==i1+1,(prev,nxt)
# Linear reading chain; MemPart-first and MemPart-last hosts are anchored by their MemPart.
seq25=[e(n) for n in range(1,23)]+[bad]+[e(n) for n in range(23,31)]+[a(n) for n in range(1,5)]
for x,y in zip(seq25,seq25[1:]):adj25(x,y)
for k,pos in hosts.items():
 if pos==0:
  assert pos25[(k+'_MemPart',len(translations[k+'_MemPart']))]+1==pos25[(k,1)],k
 elif pos==len(translations[k]):
  assert pos25[(k+'_MemPart',1)]==pos25[(k,pos)]+1,k
 else:
  assert pos25[(k+'_MemPart',1)]==pos25[(k,pos)]+1,k
  assert pos25[(k,pos+1)]==pos25[(k+'_MemPart',len(translations[k+'_MemPart']))]+1,k
# Every day-7 and afterstory block appears exactly once, ascending.
_seen25={}
for key,bi in order:
 if key in ('chapter','note','heading'):continue
 _seen25.setdefault(key,[]).append(bi)
assert all(v==list(range(1,len(v)+1)) for v in _seen25.values())
assert {k:len(v) for k,v in _seen25.items() if k in keys25}=={k:len(translations[k]) for k in keys25}
assert set(_seen25)==set(translations)
linear25=[(e(n),e(n+1)+'_CTRL') for n in range(1,22)]+[(e(22),e(23)+'_CTRL'),(bad,'__GameOver')]+ \
          [(e(n),e(n+1)+'_CTRL') for n in range(23,30)]+[(e(30),'__prison99_clear_CTRL')]+ \
          [(a(n),a(n+1)+'_CTRL') for n in range(1,5)]
assert len(linear25)==35
linear25=[{'scene':s,'next_control':n,'control_unchanged':True} for s,n in linear25]
coverage25={'prefix':'__prison07_01escape','text_sections':sorted(all_d7),'source_blocks':1243,
 'all_text_sections_translated':True,'day7_complete':True,'includes_all_alternatives':True,
 'day7_bad_ends':[bad],'next_control':'__prison99_clear_CTRL',
 'mem_part_hosts':sorted(hosts),'mem_part_call_positions':{k:hosts[k] for k in sorted(hosts)}}
gate25={'section':e(22)+'_CTRL_SUB02','random_parameter':{'Xaicologic':'=8'},
 'condition':{'value':'3','name':'Xaicologic','exp':'<='},'then_call':e(23)+'_CTRL',
 'other_branch':bad+'_CTRL','affects_text':False,'rng_distribution_not_assumed':True,
 'flag_branches':[e(22)+'_CTRL',e(22)+'_CTRL_SUB'],'no_loop_without_the_gate':True}
controllers25={k:[{'command':c,'data':d} for c,d in source_commands25(k)] for k in expect25}
logic25={'controllers':controllers25,'body_control_events':body25,'day7_entry_control':e(1)+'_CTRL',
 'day7_exit_control':'__prison99_clear_CTRL','badend_entry':bad+'_CTRL',
 'as01_entry_control':a(1)+'_CTRL','as01_next_control':a(5)+'_CTRL',
 'luck_helper_not_executed':True,'all_text_sections_translated':True}
as01cov={'prefix':'__as01_bernardo_','sections':[a(n) for n in range(1,5)],'source_blocks':186,
 'complete':False,'next_untranslated':'__as01_bernardo_005',
 'route_name':'ベルナルド：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
for name,data in [('linear_transitions_025',linear25),('day7_logic_025',logic25),
 ('day7_coverage_025',coverage25),('day7_random_gate_025',gate25),
 ('as01_coverage_025',as01cov)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_024':report.pop('new_linear_transitions'),
 'prior_day6_menus':report.pop('day6_menus'),'prior_day6_logic':report.pop('day6_logic'),
 'prior_day6_coverage':report.pop('day6_coverage'),'prior_day6_journals':report.pop('day6_journals'),
 'prior_day6_night':report.pop('day6_night'),'prior_day6_random_gate':report.pop('day6_random_gate'),
 'new_linear_transitions':linear25,'day7_logic':logic25,'day7_coverage':coverage25,
 'day7_random_gate':gate25,'day7_complete':True,'day7_all_alternatives_translated':True,
 'day7_bad_ends':[bad],'as01_afterstory_sections':4,'as01_afterstory_complete':False,
 'as01_next_untranslated':'__as01_bernardo_005','day7_italian_retained':['Cazzo','Cavolo','Стронцо'],
 'route_name_left_japanese':True})
'''
rep("order.append(('note','День 6 полностью переведён. Дальше идёт побег (__prison07_01escape01): его сцены в этой сборке не приведены и остаются японскими.'))",
    RELEASE)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог и первые шесть дней полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_024_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, шесть дней и день 7 полностью\\n\\n"
 "Русский перевод, сборка 025. Утверждённые имена; город Дайван. Полностью переведены пролог, дни 1–7 "
 "и первые четыре сцены эпилога Бернардо (октябрь 1933 года). Седьмой день закрыт целиком: начало побега, "
 "бунт, пожар и грузовик, штурм банды Рокуэлла, решение Бакши с ветвлением по флагам и случайным воротами, "
 "плохой конец у выхода, тоннель и выход на поверхность. Эпилог переведён до сцены 004 включительно; "
 "as01_bernardo_005 и дальше остаются японскими. Альтернативы, условные варианты и смены точки зрения "
 "отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и "
 "меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_024_reading.md')","Path('LuckyDog_RU_025_reading.md')")
assert src.count("LuckyDog_RU_024_reading")==0

# --- italian notes ----------------------------------------------------------
old_it="""with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 024\\n\\nШестой день итальянских вставок не содержит: Лукино в нём вообще не появляется, а Джулио и Иван говорят только по-японски, поэтому в русском тексте нет ни Cazzo, ни Cavolo, ни l’uomo. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')"""
assert src.count(old_it)==1
new_it=old_it+"""
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 025\\n\\nДень 7 насыщен итальянскими междометиями: Cazzo (escape12 блоки 9 и 28, escape16 блок 26, escape18 блок 20, escape20 блок 15, escape21 блок 28 и его MemPart блок 8, escape25 блок 11) и Cavolo (escape20 блоки 13 и 33) оставлены по-итальянски, как и в прежних сборках. В escape18 блок 22 русский текст даёт «Стронцо» — то же итальянское слово (ストронцо), набранное кириллицей по решению этой сборки. «Коза Ностра» (コーサ・ノストра) везде передано кириллицей: «Коза Ностра». В эпилоге по телефону говорит Cavolo (as01_bernardo_002, блок 32, Лукино) — его итальянские вставки сохранены. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')"""
src=src.replace(old_it,new_it)

Path('translation_work/build_patch_025.py').write_text(src)
print('build_patch_025.py written',len(src))
