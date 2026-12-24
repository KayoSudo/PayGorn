import pathlib, re, json
src = pathlib.Path('translation_work/build_patch_040.py').read_text(encoding='utf-8')
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)
info = json.load(open('/tmp/b41.json'))
stems = info['sections']; B = info['blocks']; V = info['voiced']; S = info['pages']
rep("OUT=Path('LuckyDog_RU_patch_040')", "OUT=Path('LuckyDog_RU_patch_041')")
rep("'patch':'040'", "'patch':'041'")
rep("'new_source_blocks':1479,'new_voiced_blocks':798", "'new_source_blocks':%d,'new_voiced_blocks':%d" % (B, V))
rep("'revision_of':'039'", "'revision_of':'040'")
rep("'all_previous_sections_match_039_except_localized_memo_display_and_divan040_added_sections'",
    "'all_previous_sections_match_040_except_localized_memo_display_and_divan041_added_sections'")
rep("'runtime_tested_040':False", "'runtime_tested_041':False")
rep("'patch040':hashlib", "'patch041':hashlib")
rep("LuckyDog_RU_040_reading.md", "LuckyDog_RU_041_reading.md")
rep("previous_files=list(Path('LuckyDog_RU_patch_039/materials').glob('*_ru_script.txt'))",
    "previous_files=list(Path('LuckyDog_RU_patch_040/materials').glob('*_ru_script.txt'))")
# New Divan batch group (suffix 041) after NEW040 registration.
anchor = "for stem in NEW040:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_040.json')"
assert src.count(anchor) == 1
new041 = "NEW041=" + repr(stems) + "\nfor stem in NEW041:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_041.json')"
src = src.replace(anchor, anchor + "\n" + new041)
# keys41 coverage block appended after the divan_coverage_040 report.update.
cov_anchor = "report.update({'divan_coverage_040':coverage40,'divan_batch_040_complete':True})"
assert src.count(cov_anchor) == 1
keys41 = (cov_anchor + "\n"
          + "keys41={'__'+k for k in NEW041}\n"
          + "assert len(keys41)==%d\n" % len(stems)
          + "assert sum(len(translations[k]) for k in keys41)==%d\n" % B
          + "assert sum(sum(map(len,translations[k])) for k in keys41)==%d\n" % S
          + "assert sum(1 for s in scene_stats if s['scene'] in keys41)==%d\n" % len(stems)
          + "assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys41)==%d\n" % V
          + "coverage41={'prefix':'__divan','text_sections':sorted(keys41),'source_blocks':%d,'voiced_blocks':%d,'screens':%d,'all_text_sections_translated':True,'batch':'041','includes_all_alternatives':True,'next_batch':'divan03_03portoffice onward (suffix 042)'}\n" % (B, V, S)
          + "(MAT/'divan_coverage_041.json').write_text(json.dumps(coverage41,ensure_ascii=False,indent=1),encoding='utf-8')\n"
          + "report.update({'divan_041':True,'divan_sections_041':%d,'divan_blocks_041':%d,'divan_voiced_041':%d,'divan_screens_041':%d,\n" % (len(stems), B, V, S)
          + " 'revision_note':'Divan branch batches 040-041: new translations from JP blocks (040: divan00_start..divan02_05gamba02, 1479 blocks; 041: divan02_05gamba03..divan03_02force, 1455 blocks). Natural pagination (rewrap_divan). All previous sections keep their 040 texts.'})\n"
          + "report.update({'divan_coverage_041':coverage41,'divan_batch_041_complete':True})")
src = src.replace(cov_anchor, keys41)
# Global totals now include batch 041.
rep("assert len(flat)==len(table)==23200", "assert len(flat)==len(table)==%d" % (23200 + B))
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==9796", "assert sum(s['voiced_blocks'] for s in scene_stats)==%d" % (9796 + V))
rep("Русский перевод, сборка 040.", "Русский перевод, сборка 041.")
rep("Сборка 040 — начало ветки Дайван: новые качественные переводы с японского, батч 040 (divan00_start–divan02_05gamba02, 33 секции, 1479 блоков; естественная вёрстка).",
    "Сборка 040 — начало ветки Дайван: новые качественные переводы с японского, батч 040 (divan00_start–divan02_05gamba02, 33 секции, 1479 блоков; естественная вёрстка). Сборка 041 продолжает ветку Дайван: батч 041 (divan02_05gamba03–divan03_02force, 32 секции, 1455 блоков; естественная вёрстка): штурм «Ла Кантере», основание банды Dog Grave, Рокфорт и логово в несуществующем на карте складе, дело о «бонусной армии», инспектор Штрейф и журналист Кларк. Ветка Дайван продолжается следующими сборками (042–049).")
rep("во всех сборках 024–040 по утверждённому глоссарию", "во всех сборках 024–041 по утверждённому глоссарию")
# New memo display string (batch 041).
rep("assert len(DISPLAY)==55",
    "_d('Memo_Daivan_Flag_P_VegasEnd_01_divan02_08utopia06_b_b_giulio',chr(0x2010)+'\\u5922\\uff1a\\u8996\\u7dda',chr(0x2010)+'Сон: взгляд')\n"
    "assert len(DISPLAY)==56")
rep("assert len(memo_display)==55\nassert sum(e['occurrences'] for e in memo_display)==63",
    "assert len(memo_display)==56\nassert sum(e['occurrences'] for e in memo_display)==64")
# Localize the utopia06_b dream-choice labels (UI CTRL).
rep("'__divan02_02town01_CTRL']", "'__divan02_02town01_CTRL','__divan02_08utopia06_b_CTRL']")
rep("CHOICE_MAP.update({'ぴょこぴょこネズミ':'Топ-топ мышь','キモい足音':'Мерзкий топот'})",
    "CHOICE_MAP.update({'ぴょこぴょこネズミ':'Топ-топ мышь','キモい足音':'Мерзкий топот'})\nCHOICE_MAP.update({'バクシーが見えた……':'Видел Бакши……','拳銃が見えた……':'Видел пистолет……'})")
rep("27:['Топ-топ мышь','Мерзкий топот']}", "27:['Топ-топ мышь','Мерзкий топот'],28:['Видел Бакши……','Видел пистолет……']}")
# Reading order: append batch-041 walks after the batch-040 loop.
_anchor = "for _s in NEW040:\n if not _s.endswith('_MemPart'):order.extend(walk_section('__'+_s))"
assert src.count(_anchor) == 1
src = src.replace(_anchor, _anchor + "\nfor _s in NEW041:\n if not _s.endswith('_MemPart'):order.extend(walk_section('__'+_s))\norder.extend(walk_section('__divan02_08utopia06_a_flashback'))")
# New speaker labels (batch 041).
_anchor2 = "label_map.update({'屋台の人々'+chr(0xFF10+i):'Люди у забегаловок '+str(i) for i in range(1,4)})"
assert src.count(_anchor2) == 1
src = src.replace(_anchor2, _anchor2 + "\nlabel_map.update({'カンターレ支配人':'Управляющий «Кантере»','クラーク':'Кларк','ジェルソミーナ':'Джелсомина','パトカー':'Патрульная машина','レディ':'Леди','ロニー':'Ронни','司会者':'Конферансье','太ギャング':'Толстый гангстер','用心棒':'Телохранитель','細ギャング':'Худой гангстер'})\nlabel_map.update({'バラクーダ組'+chr(0xFF10+i):'Банда «Барракуда» '+str(i) for i in (2,3,4)})\nlabel_map.update({'マフィア'+chr(0xFF10+i):'Мафиози '+str(i) for i in range(1,5)})\nlabel_map.update({'客'+chr(0xFF10+i):'Посетитель '+str(i) for i in range(1,5)})\nlabel_map.update({'見張り'+chr(0xFF10+i):'Охранник '+str(i) for i in range(1,3)})\nlabel_map.update({'警官'+chr(0xFF10+i):'Полицейский '+str(i) for i in range(1,2)})")
rep("assert len(previous_files)==581", "assert len(previous_files)==615")
pathlib.Path('translation_work/build_patch_041.py').write_text(src, encoding='utf-8')
print('written build_patch_041.py', len(src.splitlines()), 'NEW041 stems:', len(stems), 'blocks:', B, 'voiced:', V, 'screens:', S)

