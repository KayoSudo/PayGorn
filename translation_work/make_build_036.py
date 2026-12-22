import pathlib
src = pathlib.Path('translation_work/build_patch_035.py').read_text(encoding='utf-8')
s = src

def rep(old, new, cnt=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, cnt)

# 1 OUT dir
rep("OUT=Path('LuckyDog_RU_patch_035')", "OUT=Path('LuckyDog_RU_patch_036')")
# 2 report header fields (line 650)
rep("'patch':'035'", "'patch':'036'")
rep("'new_source_blocks':787", "'new_source_blocks':1256")
rep("'new_voiced_blocks':314", "'new_voiced_blocks':556")
rep("'revision_of':'034'", "'revision_of':'035'")
rep("'all_previous_sections_match_034_except_localized_memo_display'", "'all_previous_sections_match_035_except_localized_memo_display'")
rep("'runtime_tested_035':False", "'runtime_tested_036':False")
rep("'patch035':hashlib", "'patch036':hashlib")
rep("assert len(flat)==len(table)==19627", "assert len(flat)==len(table)==20883")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==7979", "assert sum(s['voiced_blocks'] for s in scene_stats)==8535")
# reading filename
s = s.replace("LuckyDog_RU_035_reading.md", "LuckyDog_RU_036_reading.md")
# 3 NEW036 registration after NEW035 registration
anchor = "for stem in NEW035:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_035.json')\n"
new036 = ("NEW036=['rockwell05_01casablanca01','rockwell05_01casablanca02','rockwell05_01casablanca03','rockwell05_01casablanca04','rockwell05_02baksi01','rockwell05_02baksi02','rockwell05_02baksi02_MemPart','rockwell05_02baksi03','rockwell05_02baksi04','rockwell05_02baksi05','rockwell05_03gdhq01','rockwell05_03gdhq02','rockwell05_03gdhq03','rockwell05_03gdhq04','rockwell05_03gdhq05','rockwell05_03gdhq06','rockwell05_03gdhq07','rockwell05_03gdhq08','rockwell05_03gdhq08_MemPart','rockwell05_03gdhq09','rockwell05_04canal01','rockwell05_04canal01_A_MemPart','rockwell05_04canal01_B_MemPart','rockwell05_04canal02','rockwell05_04canal03','rockwell05_04canal04','rockwell05_04canal04_normalend_MemPart']\n"
          "for stem in NEW036:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_036.json')\n")
rep(anchor, anchor + new036)
# 4 label_map additions after Dave subordinate 2 line
anchor2 = "label_map.update({'マックス':'Макс','リリー':'Лили','デイヴの部下'+chr(0xFF12):'Подчинённый Дейва 2'})\n"
add2 = ("label_map.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(5,10)})\n"
        "label_map.update({'シカゴマフィア'+str(i):'Чикагская мафия '+str(i) for i in range(10,27)})\n"
        "label_map.update({'デイヴの部下'+chr(0xFF10+i):'Подчинённый Дейва '+str(i) for i in range(3,6)})\n"
        "label_map.update({'ゴロツキ'+chr(0xFF10+i):'Громила '+str(i) for i in range(1,3)})\n"
        "label_map['デモ隊リーダー']='Лидер демонстрантов'\n")
rep(anchor2, anchor2 + add2)
# 5 remove old final note line (035 partial note)
lines = s.split('\n')
out_lines = []
removed = 0
for ln in lines:
    if 'Роквелл переведён частично' in ln and 'Далее — rockwell05_01casablanca01' in ln:
        removed += 1
        continue
    out_lines.append(ln)
assert removed == 1, removed
s = '\n'.join(out_lines)
# 6 insert Release036 order block after 035 walks
anchor3 = "order.extend(walk_section(P35+'04casablanca'))\n"
block6 = (
"order.append(('chapter','Роквелл — «Касабланка» и погоня с Бакши'))\n"
"order.append(('note','Джан и Бакши живут в «Касабланке» у Лили, когда чикагцы Дейва находят девочку Лили и открывают огонь; Макс привозит их на грузовике, и начинается погоня: Бакши, Макс и Джан уходят от чикагских машин по заводской зоне Роквелла.'))\n"
"order.extend(walk_section(P36+'01casablanca01'))\n"
"order.extend(walk_section(P36+'01casablanca02'))\n"
"order.extend(walk_section(P36+'01casablanca03'))\n"
"order.extend(walk_section(P36+'01casablanca04'))\n"
"order.extend(walk_section(P36+'02baksi01'))\n"
"order.extend(walk_section(P36+'02baksi02'))\n"
"order.append(('chapter','Роквелл — штурм штаба GD'))\n"
"order.append(('note','Грузовик Макса таранит здание штаба GD; Джан и Бакши врываются внутрь, поднимаются на четвёртый этаж и застают Дейва и Коломби, держащих Итана с ножом в столе. Джан показывает бухгалтерскую книгу и «стриптизом» отвлекает Коломби, а Бакши возвращает ему пулю, проглоченную в тюрьме.'))\n"
"order.extend(walk_section(P36+'02baksi03'))\n"
"order.extend(walk_section(P36+'02baksi04'))\n"
"order.extend(walk_section(P36+'02baksi05'))\n"
"order.extend(walk_section(P36+'03gdhq01'))\n"
"order.extend(walk_section(P36+'03gdhq02'))\n"
"order.extend(walk_section(P36+'03gdhq03'))\n"
"order.extend(walk_section(P36+'03gdhq04'))\n"
"order.extend(walk_section(P36+'03gdhq05'))\n"
"order.extend(walk_section(P36+'03gdhq06'))\n"
"order.extend(walk_section(P36+'03gdhq07'))\n"
"order.extend(walk_section(P36+'03gdhq08'))\n"
"order.append(('chapter','Роквелл — канал: драка с Итаном'))\n"
"order.append(('note','Итан вырывает нож из своей руки и приковывает им Дейва к столу, затем вместе с Джаном и Бакши прыгает из горящего офиса в канал. Джан и Итан дерутся на бетонной набережной канала, пока Бакши не поднимает раненого Джана на плечо. При Count_Baxy>=6 дальше — rockwell06, иначе — нормальный финал (normalend).'))\n"
"order.extend(walk_section(P36+'03gdhq09'))\n"
"order.extend(walk_section(P36+'04canal01'))\n"
"order.extend(walk_section(P36+'04canal02'))\n"
"order.extend(walk_section(P36+'04canal03'))\n"
"order.extend(walk_section(P36+'04canal04'))\n"
"order.extend(walk_section(P36+'04canal04_normalend'))\n"
"order.append(('note','Роквелл переведён частично: rockwell01, rockwell02, rockwell03 (сейфхаус и отель «Дайана Палас» целиком), rockwell04 целиком (город, «Касабланка», звонок Нормана Эйнсуорта и записка Итана) и rockwell05 целиком («Касабланка», погоня с Бакши, штурм штаба GD и драка с Итаном у канала), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell06_01casablanca01 (при Count_Baxy>=6) или нормальный финал.'))\n"
)
rep(anchor3, anchor3 + block6)
# 7 Release036 expect block: insert before generic position machinery (after 035 order walks? expect needs points/chain25 defined; chain25 defined line ~1641 before Release035 block at 2850, helpers _gd35 defined in Release035 block). Insert expect36 right after anchor3 block6? It must execute before seq36 block (which is after seq35 ~line3124). Simplest: insert expect block immediately BEFORE "# Linear reading chain for Rockwell04" seq35 comment? seq35 uses adj25/pos25 defined ~2950. expect36 asserts use source_commands36 defined in block. Place expect block right after block6 insertion point is fine (execution order: order extended, then expect asserts, then positions25 defined later). But P36 definition needed in block6 walks above! Add P36 definition before block6.
s = s.replace(anchor3 + block6, anchor3 + "P36='__rockwell05_'\n" + block6, 1)
expect_block = (
"# Release036: Rockwell05 — Casablanca siege, Baksi chase, GD HQ assault, canal fight.\n"
"keys36={'__'+k for k in NEW036}\n"
"assert len(keys36)==27\n"
"def blocks36(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))\n"
"assert sum(blocks36(k) for k in keys36)==1256\n"
"assert sum(len(translations[k]) for k in keys36)==1256\n"
"assert sum(sum(map(len,translations[k])) for k in keys36)==1647\n"
"assert sum(1 for s in scene_stats if s['scene'] in keys36)==27\n"
"assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys36)==556\n"
"def source_commands36(k):\n"
" aa,zz=points[k];return get_commands(orig[aa:zz].decode())\n"
"expect36={}\n"
"def _ch36(a,b):expect36[P36+a+'_CTRL']=chain25(P36+a,P36+b)\n"
"_ch36('01casablanca01','01casablanca02_CTRL')\n"
"_ch36('01casablanca02','01casablanca03_CTRL')\n"
"_ch36('01casablanca03','01casablanca04_CTRL')\n"
"_ch36('01casablanca04','02baksi01_CTRL')\n"
"_ch36('02baksi01','02baksi02_CTRL')\n"
"_ch36('02baksi02','02baksi03_CTRL')\n"
"_ch36('02baksi03','02baksi04_CTRL')\n"
"_ch36('02baksi04','02baksi05_CTRL')\n"
"_ch36('02baksi05','03gdhq01_CTRL')\n"
"_ch36('03gdhq01','03gdhq02_CTRL')\n"
"_ch36('03gdhq02','03gdhq03_CTRL')\n"
"_ch36('03gdhq03','03gdhq04_CTRL')\n"
"_ch36('03gdhq04','03gdhq05_CTRL')\n"
"_ch36('03gdhq05','03gdhq06_CTRL')\n"
"_ch36('03gdhq06','03gdhq07_CTRL')\n"
"_ch36('03gdhq07','03gdhq08_CTRL')\n"
"_ch36('03gdhq08','03gdhq09_CTRL')\n"
"_ch36('03gdhq09','04canal01_CTRL')\n"
"_ch36('04canal01','04canal02_CTRL')\n"
"_ch36('04canal02','04canal03_CTRL')\n"
"_ch36('04canal03','04canal04_CTRL')\n"
"_bx36={'query':[{'value':'6','exp':'>=','name':'Count_Baxy'}],'type':'and'}\n"
"expect36[P36+'04canal04_CTRL']=_gate33(P36+'04canal04',_bx36,'__rockwell06_01casablanca01_CTRL',P36+'04canal04_normalend_CTRL')\n"
"expect36[P36+'04canal04_normalend_CTRL']=chain25(P36+'04canal04_normalend','__EndingNormal')\n"
"assert len(expect36)==23,len(expect36)\n"
"for key,expected in expect36.items():\n"
" assert key in points,key\n"
" assert source_commands36(key)==expected,(key,source_commands36(key))\n"
" if key not in UI_KEYS:assert key not in new_scenes,key\n"
"stdif36={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}\n"
"for k,nb in ((P36+'02baksi02_MemPart',62),(P36+'03gdhq08_MemPart',9),(P36+'04canal01_A_MemPart',4),(P36+'04canal01_B_MemPart',13)):\n"
" ev=body_events31(k)\n"
" assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k\n"
" assert all(x['data']==stdif36 for x in ev if x['command']=='if'),k\n"
"for hn,mp,hp in ((P36+'02baksi02',P36+'02baksi02_MemPart',23),(P36+'03gdhq08',P36+'03gdhq08_MemPart',47),(P36+'04canal01',P36+'04canal01_A_MemPart',11),(P36+'04canal01',P36+'04canal01_B_MemPart',39)):\n"
" ev=body_events31(hn)\n"
" assert (hp,'params') in [(x['after_source_block'],x['command']) for x in ev],hn\n"
" assert (hp,'call') in [(x['after_source_block'],x['command']) for x in ev],hn\n"
"special36={P36+'02baksi02',P36+'02baksi02_MemPart',P36+'03gdhq08',P36+'03gdhq08_MemPart',P36+'04canal01',P36+'04canal01_A_MemPart',P36+'04canal01_B_MemPart'}\n"
"assert all(body_events31(k)==[] for k in keys36-special36),[k for k in keys36-special36 if body_events31(k)]\n"
)
rep(anchor3 + "P36='__rockwell05_'\n" + block6, anchor3 + "P36='__rockwell05_'\n" + block6 + expect_block)
# 8 seq36/coverage after rockwell_035 report.update
anchor8 = " 'rockwell_afterstory_sections':127})\n"
block8 = (
"# Linear reading chain for Rockwell05 and coverage materials.\n"
"seq36=[P36+'01casablanca01',P36+'01casablanca02',P36+'01casablanca03',P36+'01casablanca04',P36+'02baksi01',P36+'02baksi02',P36+'02baksi02_MemPart',P36+'02baksi03',P36+'02baksi04',P36+'02baksi05',P36+'03gdhq01',P36+'03gdhq02',P36+'03gdhq03',P36+'03gdhq04',P36+'03gdhq05',P36+'03gdhq06',P36+'03gdhq07',P36+'03gdhq08',P36+'03gdhq08_MemPart',P36+'03gdhq09',P36+'04canal01',P36+'04canal02',P36+'04canal03',P36+'04canal04',P36+'04canal04_normalend_MemPart']\n"
"for x,y in zip(seq36,seq36[1:]):adj25(x,y)\n"
"assert pos25[(P36+'04canal01_A_MemPart',1)]==pos25[(P36+'04canal01',11)]+1\n"
"assert pos25[(P36+'04canal01',12)]==pos25[(P36+'04canal01_A_MemPart',4)]+1\n"
"assert pos25[(P36+'04canal01_B_MemPart',1)]==pos25[(P36+'04canal01',39)]+1\n"
"assert pos25[(P36+'04canal01',40)]==pos25[(P36+'04canal01_B_MemPart',13)]+1\n"
"transitions36=[]\n"
"for _k,_exp in expect36.items():\n"
" _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]\n"
" transitions36.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})\n"
"assert len(transitions36)==23\n"
"rockwellcov36={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034+NEW035+NEW036],'source_blocks':5399,\n"
" 'voiced_blocks':2220,'screens':6536,'complete':False,'next_untranslated':'__rockwell06_01casablanca01',\n"
" 'route_name':'ロックウェル編','route_name_localized':False,\n"
" 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}\n"
"(MAT/'rockwell_coverage_036.json').write_text(json.dumps(rockwellcov36,ensure_ascii=False,indent=2))\n"
"(MAT/'rockwell_transitions_036.json').write_text(json.dumps(transitions36,ensure_ascii=False,indent=2))\n"
"report.update({'rockwell_036_sections':27,'rockwell_036_source_blocks':1256,'rockwell_036_voiced_blocks':556,\n"
" 'rockwell_036_screens':1647,'rockwell_036_complete':False,\n"
" 'rockwell_next_untranslated':'__rockwell06_01casablanca01',\n"
" 'rockwell_afterstory_sections':154})\n"
)
rep(anchor8, anchor8 + block8)
# 9 header updates
rep("Русский перевод, сборка 035.", "Русский перевод, сборка 036.")
rep("записка Итана «E.M». Фамилия", "записка Итана «E.M». Сборка 036 завершает rockwell05: осада «Касабланки», погоня с Бакши, штурм штаба GD и драка с Итаном у канала. Фамилия")
rep("во всех сборках 024–035 по утверждённому глоссарию", "во всех сборках 024–036 по утверждённому глоссарию")
# 10 italian notes 036 after 035 supplement line: find line containing '## Дополнение 035'
lines = s.split('\n')
out = []
done = False
for ln in lines:
    out.append(ln)
    if (not done) and ('## Дополнение 035' in ln):
        out.append("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n f.write('\\n\\n## Дополнение 036\\n\\nСборка 036 продолжает ветку Роквелла (rockwell05). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (04canal04, normalend_MemPart), «Cazzo» (04canal04), «Cavolo» (03gdhq08), «Stronzo» (04canal04, 03gdhq04), «Che palle» (03gdhq04), «Porca puttana» и «Merda» (03gdhq01). Служебные аббревиатуры CR:5, GD, DOI и BOI оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\n')")
        done = True
assert done
s = '\n'.join(out)

pathlib.Path('translation_work/build_patch_036.py').write_text(s, encoding='utf-8')
print('written build_patch_036.py', len(s.splitlines()))
