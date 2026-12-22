import pathlib
src = pathlib.Path('translation_work/build_patch_036.py').read_text(encoding='utf-8')
s = src

def rep(old, new, cnt=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, cnt)

# 1 OUT dir
rep("OUT=Path('LuckyDog_RU_patch_036')", "OUT=Path('LuckyDog_RU_patch_037')")
# 2 report header fields
rep("'patch':'036'", "'patch':'037'")
rep("'new_source_blocks':1256", "'new_source_blocks':838")
rep("'new_voiced_blocks':556", "'new_voiced_blocks':463")
rep("'revision_of':'035'", "'revision_of':'036'")
rep("'all_previous_sections_match_035_except_localized_memo_display'", "'all_previous_sections_match_036_except_localized_memo_display'")
rep("'runtime_tested_036':False", "'runtime_tested_037':False")
rep("'patch036':hashlib", "'patch037':hashlib")
rep("assert len(flat)==len(table)==20883", "assert len(flat)==len(table)==21721")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==8535", "assert sum(s['voiced_blocks'] for s in scene_stats)==8998")
# reading filename
s = s.replace("LuckyDog_RU_036_reading.md", "LuckyDog_RU_037_reading.md")
# 3 NEW037 registration after NEW036 registration
anchor = "for stem in NEW036:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_036.json')\n"
new037 = ("NEW037=['rockwell06_01casablanca01','rockwell06_01casablanca02','rockwell06_01casablanca02_MemPart','rockwell06_01casablanca03','rockwell06_01casablanca04_MemPart','rockwell06_01casablanca05','rockwell06_01casablanca06_MemPart','rockwell06_01casablanca07','rockwell06_01casablanca08','rockwell06_01casablanca08_sub_MemPart','rockwell06_01casablanca09','rockwell06_02book','rockwell07_01casablanca01','rockwell07_01casablanca02','rockwell07_01casablanca03','rockwell08_02bowick']\n"
          "for stem in NEW037:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_037.json')\n")
rep(anchor, anchor + new037)
# 4 label_map additions for new speaker labels
anchor2 = "label_map['デモ隊リーダー']='Лидер демонстрантов'\n"
add2 = ("label_map['エルネスト']='Эрнесто'\n"
        "label_map['ハーヴェイ']='Харви'\n"
        "label_map['老婆']='Старуха'\n"
        "label_map['農夫']='Фермер'\n")
rep(anchor2, anchor2 + add2)
# 5 remove old final note line (036 partial note)
lines = s.split('\n')
out_lines = []
removed = 0
for ln in lines:
    if 'Роквелл переведён частично' in ln and 'Далее — rockwell06_01casablanca01' in ln:
        removed += 1
        continue
    out_lines.append(ln)
assert removed == 1, removed
s = '\n'.join(out_lines)
# 6 insert Release037 order block after 036 walks
anchor3 = "order.extend(walk_section(P36+'04canal04_normalend'))\n"
block6 = (
"order.append(('chapter','Роквелл — «Касабланка»: татуировка GD'))\n"
"order.append(('note','Джан соглашается вступить в GD: Бакши раскалённым ножом вырезает ему татуировку «GD» на животе (при Count_Baxy>=8 — ветка 08_sub с душем у Боуика, иначе Джан сразу засыпает в «Касабланке»). Итан отдаёт чикагцам бухгалтерскую книгу и поручает Джану и Бакши идти в Дэ́йван войной на CR:5 под прикрытием старого контракта с Капоне.'))\n"
"order.extend(walk_section(P37+'01casablanca01'))\n"
"order.extend(walk_section(P37+'01casablanca02'))\n"
"order.extend(walk_section(P37+'01casablanca03'))\n"
"order.extend(walk_section(P37+'01casablanca04'))\n"
"order.extend(walk_section(P37+'01casablanca05'))\n"
"order.extend(walk_section(P37+'01casablanca06'))\n"
"order.extend(walk_section(P37+'01casablanca07'))\n"
"order.extend(walk_section(P37+'01casablanca08'))\n"
"order.extend(walk_section(P37+'01casablanca08_sub'))\n"
"order.extend(walk_section(P37+'01casablanca09'))\n"
"order.extend(walk_section(P37+'02book'))\n"
"order.append(('chapter','Роквелл — Дэ́йван: новый план Итана'))\n"
"order.extend(walk_section('__rockwell07_01casablanca01'))\n"
"order.extend(walk_section('__rockwell07_01casablanca02'))\n"
"order.extend(walk_section('__rockwell07_01casablanca03'))\n"
"order.append(('chapter','Роквелл — Боуик: ловушка Нормана'))\n"
"order.extend(walk_section('__rockwell08_02bowick'))\n"
"order.append(('note','Роквелл переведён целиком: rockwell01–rockwell08, включая ветку душа у Боуика (Count_Baxy>=8), бухгалтерскую книгу Итана, поход в Дэ́йван и сцену в Боуике, где следователь Норман Эйнсуорт убивает семью фермеров и подставляет Джана. Далее — ветка divan (__divan00_start).'))\n"
)
rep(anchor3, anchor3 + block6)
# 7 Release037 expect block
s = s.replace(anchor3 + block6, anchor3 + "P37='__rockwell06_'\n" + block6, 1)
expect_block = (
"# Release037: Rockwell06-08 -- GD tattoo, Ethan book, Dawan plan, Bowick trap.\n"
"keys37={'__'+k for k in NEW037}\n"
"assert len(keys37)==16\n"
"def blocks37(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))\n"
"assert sum(blocks37(k) for k in keys37)==838\n"
"assert sum(len(translations[k]) for k in keys37)==838\n"
"assert sum(sum(map(len,translations[k])) for k in keys37)==1044\n"
"assert sum(1 for s in scene_stats if s['scene'] in keys37)==16\n"
"assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys37)==463\n"
"def source_commands37(k):\n"
" aa,zz=points[k];return get_commands(orig[aa:zz].decode())\n"
"expect37={}\n"
"def _ch37(a,b):expect37[P37+a+'_CTRL']=chain25(P37+a,P37+b)\n"
"_ch37('01casablanca01','01casablanca02_CTRL')\n"
"_ch37('01casablanca02','01casablanca03_CTRL')\n"
"_ch37('01casablanca03','01casablanca04_CTRL')\n"
"def _lck37(a,b,v='-10'):expect37[P37+a+'_CTRL']=[debug25(P37+a),('call',{'clearAfter':False,'id':P37+a}),('params',{'global':False,'randomFlg':False,'parameter':{'LuckyPoint':v}}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':P37+b})]\n"
"_lck37('01casablanca04','01casablanca05_CTRL')\n"
"_ch37('01casablanca05','01casablanca06_CTRL')\n"
"_lck37('01casablanca06','01casablanca07_CTRL')\n"
"_ch37('01casablanca07','01casablanca08_CTRL')\n"
"_bx8={'query':[{'value':'8','exp':'>=','name':'Count_Baxy'}],'type':'and'}\n"
"expect37[P37+'01casablanca08_CTRL']=_gate33(P37+'01casablanca08',_bx8,P37+'01casablanca08_sub_CTRL',P37+'01casablanca09_CTRL')\n"
"_lck37('01casablanca08_sub','01casablanca09_CTRL','-20')\n"
"_ch37('01casablanca09','02book_CTRL')\n"
"expect37[P37+'02book_CTRL']=chain25(P37+'02book','__rockwell07_01casablanca01_CTRL')\n"
"expect37['__rockwell07_01casablanca01_CTRL']=chain25('__rockwell07_01casablanca01','__rockwell07_01casablanca02_CTRL')\n"
"expect37['__rockwell07_01casablanca02_CTRL']=chain25('__rockwell07_01casablanca02','__rockwell07_01casablanca03_CTRL')\n"
"expect37['__rockwell07_01casablanca03_CTRL']=chain25('__rockwell07_01casablanca03','__rockwell08_02bowick_CTRL')\n"
"expect37['__rockwell08_02bowick_CTRL']=chain25('__rockwell08_02bowick','__rockwell99_clear_CTRL')\n"
"expect37['__rockwell99_clear_CTRL']=chain25('__rockwell99_clear','__divan00_start_CTRL')\n"
"assert len(expect37)==16,len(expect37)\n"
"for key,expected in expect37.items():\n"
" assert key in points,key\n"
" assert source_commands37(key)==expected,(key,source_commands37(key))\n"
" if key not in UI_KEYS:assert key not in new_scenes,key\n"
"stdif37={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}\n"
"for k,nb in ((P37+'01casablanca02_MemPart',14),(P37+'01casablanca04_MemPart',69),(P37+'01casablanca06_MemPart',103),(P37+'01casablanca08_sub_MemPart',86)):\n"
" ev=body_events31(k)\n"
" assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k\n"
" assert all(x['data']==stdif37 for x in ev if x['command']=='if'),k\n"
"for hn,mp,hp in ((P37+'01casablanca02',P37+'01casablanca02_MemPart',41),(P37+'01casablanca04',P37+'01casablanca04_MemPart',0),(P37+'01casablanca06',P37+'01casablanca06_MemPart',0),(P37+'01casablanca08_sub',P37+'01casablanca08_sub_MemPart',0)):\n"
" ev=body_events31(hn)\n"
" assert (hp,'params') in [(x['after_source_block'],x['command']) for x in ev],hn\n"
" assert (hp,'call') in [(x['after_source_block'],x['command']) for x in ev],hn\n"
"special37={P37+'01casablanca02',P37+'01casablanca02_MemPart',P37+'01casablanca04_MemPart',P37+'01casablanca06_MemPart',P37+'01casablanca08_sub_MemPart',P37+'01casablanca09'}\n"
"assert all(body_events31(k)==[] for k in keys37-special37),[k for k in keys37-special37 if body_events31(k)]\n"
)
rep(anchor3 + "P37='__rockwell06_'\n" + block6, anchor3 + "P37='__rockwell06_'\n" + block6 + expect_block)
# 8 seq37/coverage after rockwell_036 report.update
anchor8 = " 'rockwell_afterstory_sections':154})\n"
block8 = (
"# Linear reading chain for Rockwell06-08 and coverage materials.\n"
"seq37=[P37+'01casablanca01',P37+'01casablanca02',P37+'01casablanca03',P37+'01casablanca04_MemPart',P37+'01casablanca05',P37+'01casablanca06_MemPart',P37+'01casablanca07',P37+'01casablanca08',P37+'01casablanca08_sub_MemPart',P37+'01casablanca09',P37+'02book','__rockwell07_01casablanca01','__rockwell07_01casablanca02','__rockwell07_01casablanca03','__rockwell08_02bowick']\n"
"for x,y in zip(seq37,seq37[1:]):adj25(x,y)\n"
"assert pos25[(P37+'01casablanca02_MemPart',1)]==pos25[(P37+'01casablanca02',41)]+1\n"
"assert pos25[(P37+'01casablanca02',42)]==pos25[(P37+'01casablanca02_MemPart',14)]+1\n"
"transitions37=[]\n"
"for _k,_exp in expect37.items():\n"
" _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]\n"
" transitions37.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})\n"
"assert len(transitions37)==16\n"
"rockwellcov37={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034+NEW035+NEW036+NEW037],'source_blocks':6237,\n"
" 'voiced_blocks':2683,'screens':7580,'complete':True,'next_untranslated':'__divan00_start',\n"
" 'route_name':'ロックウェル編','route_name_localized':False,\n"
" 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}\n"
"(MAT/'rockwell_coverage_037.json').write_text(json.dumps(rockwellcov37,ensure_ascii=False,indent=2))\n"
"(MAT/'rockwell_transitions_037.json').write_text(json.dumps(transitions37,ensure_ascii=False,indent=2))\n"
"report.update({'rockwell_037_sections':16,'rockwell_037_source_blocks':838,'rockwell_037_voiced_blocks':463,\n"
" 'rockwell_037_screens':1044,'rockwell_037_complete':True,\n"
" 'rockwell_next_untranslated':'__divan00_start',\n"
" 'rockwell_afterstory_sections':170})\n"
)
rep(anchor8, anchor8 + block8)
# 9 header updates
rep("Русский перевод, сборка 036.", "Русский перевод, сборка 037.")
rep("записка Итана «E.M». Сборка 036 завершает rockwell05: осада «Касабланки», погоня с Бакши, штурм штаба GD и драка с Итаном у канала. Фамилия", "записка Итана «E.M». Сборка 037 завершает ветку Роквелла целиком: rockwell06 (татуировка GD в «Касабланке» и бухгалтерская книга Итана), rockwell07 (план похода в Дэ́йван) и rockwell08 (Боуик, ловушка Нормана). Фамилия")
rep("во всех сборках 024–036 по утверждённому глоссарию", "во всех сборках 024–037 по утверждённому глоссарию")
# 10 italian notes 037 after 036 supplement line
lines = s.split('\n')
out = []
done = False
for ln in lines:
    out.append(ln)
    if (not done) and ('## Дополнение 036' in ln):
        out.append("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n f.write('\\\\n\\\\n## Дополнение 037\\\\n\\\\nСборка 037 завершает ветку Роквелла (rockwell06–08). Латинские итальянские вставки оригинала сохранены латиницей: «Fanculo» (01casablanca04_MemPart, 01casablanca08_sub_MemPart), «Cazzo» (01casablanca02, 01casablanca03, 01casablanca08_sub_MemPart, 01casablanca09, 02book), «Va» (сокращение Vaffanculo; 01casablanca08_sub_MemPart). Служебные аббревиатуры CR:5 и GD оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\\\n')")
        done = True
assert done
s = '\n'.join(out)

pathlib.Path('translation_work/build_patch_037.py').write_text(s, encoding='utf-8')
print('written build_patch_037.py', len(s.splitlines()))
