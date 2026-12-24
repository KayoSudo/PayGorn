import pathlib, re, json
src = pathlib.Path('translation_work/verify_patch_040.py').read_text(encoding='utf-8')
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)
info = json.load(open('/tmp/b41.json'))
stems = info['sections']; TOT_B = 23200 + info['blocks']; TOT_V = 9796 + info['voiced']
B = info['blocks']; V = info['voiced']; S = info['pages']
DIV41_SET = "{" + ",".join("'__%s'" % s for s in stems) + "}"
rep('"""Independent final regression checks + release ZIP. Run after build_patch_040.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_041.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_040');mat=root/'materials'", "root=Path('LuckyDog_RU_patch_041');mat=root/'materials'")
rep("assert (r['total_source_blocks'],r['new_source_blocks'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(23200,1479,9796,798)",
    "assert (r['total_source_blocks'],r['new_source_blocks'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(%d,%d,%d,%d)" % (TOT_B, B, TOT_V, V))
rep("assert not r['runtime_tested_040']", "assert not r['runtime_tested_041']")
rep("r['all_previous_sections_match_039_except_localized_memo_display_and_divan040_added_sections']",
    "r['all_previous_sections_match_040_except_localized_memo_display_and_divan041_added_sections']")
rep("prior=list(Path('LuckyDog_RU_patch_039/materials').glob('*_ru_script.txt'))\nassert len(prior)==581",
    "prior=list(Path('LuckyDog_RU_patch_040/materials').glob('*_ru_script.txt'))\nassert len(prior)==615")
rep("r['sha256'][name]['patch040']", "r['sha256'][name]['patch041']")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_039/materials/translation_ja_ru.tsv')",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_040/materials/translation_ja_ru.tsv')")
rep("reading=Path('LuckyDog_RU_040_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_039/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_041_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_040/materials/translation_reading.md').read_text()")
# Release041 block replaces Release040.
i = src.index("# Release040:")
j = src.index("assert (root/'README_RU.md').is_file()", i)
RELEASE = f"""# Release041: Divan branch batch 041 — divan02_05gamba03..divan03_02force (32 text sections) newly translated from JP.
DIV41=__SET__
assert len(DIV41)=={len(stems)}
assert DIV41<=changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==({B},{V})
assert r['divan_041'] and r['divan_sections_041']=={len(stems)} and r['divan_blocks_041']=={B} and r['divan_voiced_041']=={V} and r['divan_screens_041']=={S}
assert not any('Бакси' in x['russian'] or 'Бакси' in x['speaker'] for x in rows)
assert 'Бакши' in lookup['__prison06_01AM05_scrapyard_ep04',36]['russian']
assert not any('Дейбан' in x['russian'] for x in rows)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in DIV41)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(), list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label','')) for x in rows if x['scene'] in DIV41)
"""
RELEASE = RELEASE.replace('__SET__', DIV41_SET)
src = src[:i] + RELEASE.strip() + "\n" + src[j:]
# Continuation counts recomputed from the freshly built validation.json.
import json as _json
_nc40 = _json.loads(pathlib.Path('LuckyDog_RU_patch_040/validation.json').read_text(encoding='utf-8'))['named_dialogue_continuations']
_d40 = len({(x['scene'], x['source_block'], x['speaker']) for x in _nc40})
_e40 = sum(x['screens'] - 1 for x in _nc40)
_nc = _json.loads(pathlib.Path('LuckyDog_RU_patch_041/validation.json').read_text(encoding='utf-8'))['named_dialogue_continuations']
_distinct = len({(x['scene'], x['source_block'], x['speaker']) for x in _nc})
_extra = sum(x['screens'] - 1 for x in _nc)
rep("len(set(continuations))==%d and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==%d" % (_d40, _e40),
    "len(set(continuations))==%d and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==%d" % (_distinct, _extra))
rep("assert len(set(continuations))==%d" % _d40, "assert len(set(continuations))==%d" % _distinct)
rep("archive=Path('LuckyDog_RU_patch_040.zip')", "archive=Path('LuckyDog_RU_patch_041.zip')")
rep("assert r['modified_sections']==615 and r['untouched_sections_verified']==1252",
    "assert r['modified_sections']==647 and r['untouched_sections_verified']==1220")
rep("assert len(r['scene_statistics'])==585 and r['voiced_blocks_split']==0",
    "assert len(r['scene_statistics'])==616 and r['voiced_blocks_split']==0")
rep("MEMO_RU.update({('Memo_Daivan_Flag_P_RagGian_divan02_02town01_b_rag',chr(0x2010)+'\\u6383\\u9664\\u5c4b\\u306e\\u540d\\u523a'):chr(0x2010)+'Визитка уборщика'})\nassert len(MEMO_RU)==55",
    "MEMO_RU.update({('Memo_Daivan_Flag_P_RagGian_divan02_02town01_b_rag',chr(0x2010)+'\\u6383\\u9664\\u5c4b\\u306e\\u540d\\u523a'):chr(0x2010)+'Визитка уборщика'})\n"
    "MEMO_RU.update({('Memo_Daivan_Flag_P_VegasEnd_01_divan02_08utopia06_b_b_giulio',chr(0x2010)+'\\u5922\\uff1a\\u8996\\u7dda'):chr(0x2010)+'Сон: взгляд'})\n"
    "assert len(MEMO_RU)==56")
rep("assert len(rows)==23200 and sum(bool(x['voice']) for x in rows)==9796",
    "assert len(rows)==%d and sum(bool(x['voice']) for x in rows)==%d" % (TOT_B, TOT_V))
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==23200",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==%d" % TOT_B)
rep("names.update({'屋台の人々'+chr(0xFF10+i):'Люди у забегаловок '+str(i) for i in range(1,4)})",
    "names.update({'屋台の人々'+chr(0xFF10+i):'Люди у забегаловок '+str(i) for i in range(1,4)})\n"
    "names.update({'カンターレ支配人':'Управляющий «Кантере»','クラーク':'Кларк','ジェルソミーナ':'Джелсомина','パトカー':'Патрульная машина','レディ':'Леди','ロニー':'Ронни','司会者':'Конферансье','太ギャング':'Толстый гангстер','用心棒':'Телохранитель','細ギャング':'Худой гангстер'})\n"
    "names.update({'バラクーダ組'+chr(0xFF10+i):'Банда «Барракуда» '+str(i) for i in (2,3,4)})\n"
    "names.update({'マフィア'+chr(0xFF10+i):'Мафиози '+str(i) for i in range(1,5)})\n"
    "names.update({'客'+chr(0xFF10+i):'Посетитель '+str(i) for i in range(1,5)})\n"
    "names.update({'見張り'+chr(0xFF10+i):'Охранник '+str(i) for i in range(1,3)})\n"
    "names.update({'警官'+chr(0xFF10+i):'Полицейский '+str(i) for i in range(1,2)})")
rep("assert (newblocks,newvoices)==(1479,798)", "assert (newblocks,newvoices)==(%d,%d)" % (B, V))
rep("'デラウェア川……','そんなことより','ぴょこぴょこネズミ','キモい足音']", "'デラウェア川……','そんなことより','ぴょこぴょこネズミ','キモい足音','バクシーが見えた……','拳銃が見えた……']")
rep("else ['Топ-топ мышь','Мерзкий топот'] if ui=='__divan02_02town01_CTRL' else",
    "else ['Топ-топ мышь','Мерзкий топот'] if ui=='__divan02_02town01_CTRL' else ['Видел Бакши……','Видел пистолет……'] if ui=='__divan02_08utopia06_b_CTRL' else")
rep("assert len(r['localized_choices'])==75 and len(r['localized_ui_sections'])==28",
    "assert len(r['localized_choices'])==77 and len(r['localized_ui_sections'])==29")
rep("assert len(expectedvoices)==798 and len(set(expectedvoices.values()))==798",
    "assert len(expectedvoices)==%d and len(set(expectedvoices.values()))==%d" % (V, V))
rep("assert sum(vc.values())==798 and len(vc)==798", "assert sum(vc.values())==%d and len(vc)==%d" % (V, V))
rep("assert r['memo_display_localized'] and r['memo_display_entries']==55 and r['memo_display_replacements']==63",
    "assert r['memo_display_localized'] and r['memo_display_entries']==56 and r['memo_display_replacements']==64")
rep("assert r['memo_display_entries']==55 and r['memo_display_replacements']==63",
    "assert r['memo_display_entries']==56 and r['memo_display_replacements']==64")
rep("assert isinstance(memo_mat,list) and len(memo_mat)==55 and r['memo_display_material']=='memo_display_024.json'",
    "assert isinstance(memo_mat,list) and len(memo_mat)==56 and r['memo_display_material']=='memo_display_024.json'")
rep("assert sum(e['occurrences'] for e in memo_mat)==63",
    "assert sum(e['occurrences'] for e in memo_mat)==64")
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1479,798)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(%d,%d)" % (B, V), cnt=10)
rep("assert len(oldrows)==21721", "assert len(oldrows)==23200")
pathlib.Path('translation_work/verify_patch_041.py').write_text(src, encoding='utf-8')
print('verify_patch_041.py written', len(src.splitlines()))
