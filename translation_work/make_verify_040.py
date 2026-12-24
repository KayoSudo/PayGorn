import pathlib, re, json
src = pathlib.Path('translation_work/verify_patch_039.py').read_text(encoding='utf-8')
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)
info = json.load(open('/tmp/b40.json'))
stems = info['stems']; B = info['blocks']; V = info['voiced']; S = info['screens']
DIV40_SET = "{" + ",".join("'__%s'" % s for s in stems) + "}"
rep('"""Independent final regression checks + release ZIP. Run after build_patch_039.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_040.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_039');mat=root/'materials'", "root=Path('LuckyDog_RU_patch_040');mat=root/'materials'")
rep("assert (r['total_source_blocks'],r['new_source_blocks'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,0,8998,0)",
    "assert (r['total_source_blocks'],r['new_source_blocks'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(23200,1479,9796,798)")
rep("assert not r['runtime_tested_039']", "assert not r['runtime_tested_040']")
rep("r['all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections']",
    "r['all_previous_sections_match_039_except_localized_memo_display_and_divan040_added_sections']")
rep("prior=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))\nassert len(prior)==581",
    "prior=list(Path('LuckyDog_RU_patch_039/materials').glob('*_ru_script.txt'))\nassert len(prior)==581")
src2, n = re.subn(r"^_revfile39=\{.*\}$", "_revfile39=set()", src, count=1, flags=re.M); assert n == 1; src = src2
rep("assert _skippedfile39==163,_skippedfile39", "assert _skippedfile39==0,_skippedfile39")
rep("r['sha256'][name]['patch039']", "r['sha256'][name]['patch040']")
src2, n = re.subn(r"^REV039V=\{.*\}$", "REV039V=set()", src, count=1, flags=re.M); assert n == 1; src = src2
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_038/materials/translation_ja_ru.tsv')",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_039/materials/translation_ja_ru.tsv')")
rep("reading=Path('LuckyDog_RU_039_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_038/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_040_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_039/materials/translation_reading.md').read_text()")
# Release040 block replaces Release039.
i = src.index("# Release039:")
j = src.index("assert (root/'README_RU.md').is_file()", i)
RELEASE = f"""# Release040: Divan branch batch 040 — divan00_start..divan02_05gamba02 (33 text sections) newly translated from JP.
DIV40=__SET__
assert len(DIV40)=={len(stems)}
assert DIV40<=changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==({B},{V})
assert r['divan_040'] and r['divan_sections_040']=={len(stems)} and r['divan_blocks_040']=={B} and r['divan_voiced_040']=={V} and r['divan_screens_040']=={S}
assert not any('Бакси' in x['russian'] or 'Бакси' in x['speaker'] for x in rows)
assert 'Бакши' in lookup['__prison06_01AM05_scrapyard_ep04',36]['russian']
assert not any('Дейбан' in x['russian'] for x in rows)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in DIV40)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(), list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label','')) for x in rows if x['scene'] in DIV40)
"""
RELEASE = RELEASE.replace('__SET__', DIV40_SET)
src = src[:i] + RELEASE.strip() + "\n" + src[j:]
# Continuation counts recomputed from the freshly built validation.json.
import json as _json
_nc = _json.loads(pathlib.Path('LuckyDog_RU_patch_040/validation.json').read_text(encoding='utf-8'))['named_dialogue_continuations']
_distinct = len({(x['scene'], x['source_block'], x['speaker']) for x in _nc})
_extra = sum(x['screens'] - 1 for x in _nc)
rep("len(set(continuations))==303 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==338",
    "len(set(continuations))==%d and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==%d" % (_distinct, _extra))
rep("assert len(set(continuations))==303", "assert len(set(continuations))==%d" % _distinct)
rep("archive=Path('LuckyDog_RU_patch_039.zip')", "archive=Path('LuckyDog_RU_patch_040.zip')")
rep("assert r['modified_sections']==581 and r['untouched_sections_verified']==1286",
    "assert r['modified_sections']==615 and r['untouched_sections_verified']==1252")
rep("assert len(r['scene_statistics'])==552 and r['voiced_blocks_split']==0",
    "assert len(r['scene_statistics'])==585 and r['voiced_blocks_split']==0")
rep("MEMO_RU.update({('Memo_Rockwell_Count_CR5_rockwell04_03town_a','‐脳内市長'):'‐Мэр в собственной голове'})\nassert len(MEMO_RU)==53",
    "MEMO_RU.update({('Memo_Rockwell_Count_CR5_rockwell04_03town_a','‐脳内市長'):'‐Мэр в собственной голове'})\n"
    "MEMO_RU.update({('Memo_Daivan_Flag_P_DivanEnd_01_divan02_02town01_a_member',chr(0x2010)+'\\u8ffd\\u8de1\\u8005'):chr(0x2010)+'Преследователь'})\n"
    "MEMO_RU.update({('Memo_Daivan_Flag_P_RagGian_divan02_02town01_b_rag',chr(0x2010)+'\\u6383\\u9664\\u5c4b\\u306e\\u540d\\u523a'):chr(0x2010)+'Визитка уборщика'})\n"
    "assert len(MEMO_RU)==55")
rep("assert len(rows)==21721 and sum(bool(x['voice']) for x in rows)==8998",
    "assert len(rows)==23200 and sum(bool(x['voice']) for x in rows)==9796")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==21721",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==23200")
rep("names['農夫']='Фермер'",
    "names['農夫']='Фермер'\n"
    "names.update({'アルベルト':'Альберт','ガンバ店主':'Хозяин «Гамбы»','シカゴマフィア27':'Чикагский мафиози 27','シスター':'Сестра','テシカガ':'Тешикага','テレサ':'Тереза','バラクーダ組１':'Банда «Барракуда» 1','バローネ':'Бароне','ホーナス':'Хонас','ボナビータ':'Бонавита','ボンドーネ':'Бондоне','マックス':'Макс','ラグトリフ':'Рагтриф','ランドルフォ':'Ландольфо','リッカルド':'Риккардо','ヴァルター':'Вальтер','失業者':'Безработный','密売業者':'Контрабандист','小僧':'Мальчишка','屋台のおっさん':'Хозяин забегаловки','屋台のおばちゃん':'Хозяйка забегаловки','群衆':'Толпа','若い男':'Молодой мужчина'})\n"
    "names.update({'チンピラ'+chr(0xFF10+i):'Шпана '+str(i) for i in range(1,5)})\n"
    "names.update({'ホーナスの部下'+chr(0xFF10+i):'Подчинённый Хонаса '+str(i) for i in range(1,3)})\n"
    "names.update({'失業者'+chr(0xFF10+i):'Безработный '+str(i) for i in range(1,4)})\n"
    "names.update({'屋台の人々'+chr(0xFF10+i):'Люди у забегаловок '+str(i) for i in range(1,4)})")
rep("assert (newblocks,newvoices)==(0,0)", "assert (newblocks,newvoices)==(1479,798)")
rep("'デラウェア川……','そんなことより']", "'デラウェア川……','そんなことより','ぴょこぴょこネズミ','キモい足音']")
rep("else ['Река Делавэр……','Лучше другое'] if ui=='__rockwell04_03town_CTRL' else",
    "else ['Река Делавэр……','Лучше другое'] if ui=='__rockwell04_03town_CTRL' else ['Топ-топ мышь','Мерзкий топот'] if ui=='__divan02_02town01_CTRL' else")
rep("assert len(r['localized_choices'])==73 and len(r['localized_ui_sections'])==27",
    "assert len(r['localized_choices'])==75 and len(r['localized_ui_sections'])==28")
rep("assert len(expectedvoices)==0 and len(set(expectedvoices.values()))==0",
    "assert len(expectedvoices)==798 and len(set(expectedvoices.values()))==798")
rep("assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')",
    "assert 'Ветка Дайван — начало (батч 040)' in reading", cnt=9)
rep("assert sum(vc.values())==0 and len(vc)==0", "assert sum(vc.values())==798 and len(vc)==798")
rep("assert r['memo_display_localized'] and r['memo_display_entries']==53 and r['memo_display_replacements']==61",
    "assert r['memo_display_localized'] and r['memo_display_entries']==55 and r['memo_display_replacements']==63")
rep("assert r['memo_display_entries']==53 and r['memo_display_replacements']==61",
    "assert r['memo_display_entries']==55 and r['memo_display_replacements']==63")
rep("assert isinstance(memo_mat,list) and len(memo_mat)==53 and r['memo_display_material']=='memo_display_024.json'",
    "assert isinstance(memo_mat,list) and len(memo_mat)==55 and r['memo_display_material']=='memo_display_024.json'")
rep("assert sum(e['occurrences'] for e in memo_mat)==61",
    "assert sum(e['occurrences'] for e in memo_mat)==63")
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1479,798)", cnt=10)
pathlib.Path('translation_work/verify_patch_040.py').write_text(src, encoding='utf-8')
print('verify_patch_040.py written', len(src.splitlines()))
