import pathlib, re, json
src = pathlib.Path('translation_work/build_patch_039.py').read_text(encoding='utf-8')
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old))
    src = src.replace(old, new)
info = json.load(open('/tmp/b40.json'))
stems = info['stems']; B = info['blocks']; V = info['voiced']; S = info['screens']
rep("OUT=Path('LuckyDog_RU_patch_039')", "OUT=Path('LuckyDog_RU_patch_040')")
rep("'patch':'039'", "'patch':'040'")
rep("'new_source_blocks':0,'new_voiced_blocks':0", "'new_source_blocks':%d,'new_voiced_blocks':%d" % (B, V))
rep("'revision_of':'038'", "'revision_of':'039'")
rep("'all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections'",
    "'all_previous_sections_match_039_except_localized_memo_display_and_divan040_added_sections'")
rep("'runtime_tested_039':False", "'runtime_tested_040':False")
rep("'patch039':hashlib", "'patch040':hashlib")
rep("LuckyDog_RU_039_reading.md", "LuckyDog_RU_040_reading.md")
rep("previous_files=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))",
    "previous_files=list(Path('LuckyDog_RU_patch_039/materials').glob('*_ru_script.txt'))")
# REV039 sections are already at their 039 texts in this build: no skips.
src2, n = re.subn(r"^REV039=\{.*\}\n", "REV039=set()\n", src, count=1, flags=re.M); assert n == 1; src = src2
rep("assert _skipped039==163,_skipped039", "assert _skipped039==0,_skipped039")
# New Divan batch group (suffix 040) after NEW037 registration.
anchor = "for stem in NEW037:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_037.json')"
assert src.count(anchor) == 1
new040 = "NEW040=" + repr(stems) + "\nfor stem in NEW040:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_040.json')"
src = src.replace(anchor, anchor + "\n" + new040)
# keys40 coverage block inserted before the revision_039 report.update.
old_block = ("report.update({'revision_039':True,'revised_sections':163,'giulio_rewritten_sections':33,'luchino_rewritten_sections':48,'ivan_rewritten_sections':42,'bernardo_rewritten_sections':40,'baksi_name_fix_sections':0,\n"
             " 'revision_note':'Quality rewrite from JP blocks of Giulio, Luchino, Ivan and Bernardo epilogue scenes in rev039_manifest.txt (rewrap_rev039: natural pagination, voiced 1 page <=3 lines, unvoiced <=41 chars/570px). Bakshi form confirmed in source JSONs (fixed in 038); no Baksi remains. Page counts are NOT preserved - screens are re-laid out naturally, so total_screens differs from 038. Remaining epilogue scenes keep their 038 texts.'})")
assert src.count(old_block) == 1
keys40 = ("keys40={'__'+k for k in NEW040}\n"
          "assert len(keys40)==%d\n" % len(stems)
          + "assert sum(len(translations[k]) for k in keys40)==%d\n" % B
          + "assert sum(sum(map(len,translations[k])) for k in keys40)==%d\n" % S
          + "assert sum(1 for s in scene_stats if s['scene'] in keys40)==%d\n" % len(stems)
          + "assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys40)==%d\n" % V
          + "coverage40={'prefix':'__divan','text_sections':sorted(keys40),'source_blocks':%d,'voiced_blocks':%d,'screens':%d,'all_text_sections_translated':True,'batch':'040','includes_all_alternatives':True,'next_batch':'divan02_05gamba03 onward (suffix 041)'}\n" % (B, V, S)
          + "(MAT/'divan_coverage_040.json').write_text(json.dumps(coverage40,ensure_ascii=False,indent=1),encoding='utf-8')\n")
new_block = (keys40
             + "report.update({'divan_040':True,'divan_sections_040':%d,'divan_blocks_040':%d,'divan_voiced_040':%d,'divan_screens_040':%d,\n" % (len(stems), B, V, S)
             + " 'revision_note':'Divan branch batch 040: new quality translations from JP blocks of divan00_start..divan02_05gamba02 (33 text sections, 1479 blocks; divan00_start is a zero-block host). Natural pagination (rewrap_divan: voiced 1 page <=3 lines 900/900/700px, unvoiced <=41 chars/570px). All previous sections keep their 039 texts.'})\n"
             + "report.update({'divan_coverage_040':coverage40,'divan_batch_040_complete':True})")
src = src.replace(old_block, new_block)
# Global totals now include the Divan batch.
rep("assert len(flat)==len(table)==21721", "assert len(flat)==len(table)==%d" % (21721 + B))
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==8998", "assert sum(s['voiced_blocks'] for s in scene_stats)==%d" % (8998 + V))
rep("Русский перевод, сборка 039.", "Русский перевод, сборка 040.")
rep("(остальные эпилоги — следующими сборками). Сборка 039 — ревизия качества: переписаны с японского сцены эпилога Джулио, Лукино, Ивана и Бернардо из манифеста rev039_manifest.txt (естественная вёрстка, без сохранения старых чисел страниц). Имя «Бакши» проверено по исходным JSON (исправлено в 038), «Бакси» в переводе не осталось. Фамилия",
    "(остальные эпилоги — следующими сборками). Сборка 040 — начало ветки Дайван: новые качественные переводы с японского, батч 040 (divan00_start–divan02_05gamba02, 33 секции, 1479 блоков; естественная вёрстка). Сборка 039 — ревизия качества эпилогов Джулио, Лукино, Ивана и Бернардо по манифесту rev039_manifest.txt. Имя «Бакши» проверено по исходным JSON (исправлено в 038), «Бакси» в переводе не осталось. Фамилия")
rep("во всех сборках 024–039 по утверждённому глоссарию", "во всех сборках 024–040 по утверждённому глоссарию")
# Divan memo display strings (batch 040).
rep("assert len(DISPLAY)==53",
    "_d('Memo_Daivan_Flag_P_DivanEnd_01_divan02_02town01_a_member',chr(0x2010)+'\u8ffd\u8de1\u8005',chr(0x2010)+'Преследователь')\n"
    "_d('Memo_Daivan_Flag_P_RagGian_divan02_02town01_b_rag',chr(0x2010)+'\u6383\u9664\u5c4b\u306e\u540d\u523a',chr(0x2010)+'Визитка уборщика')\n"
    "assert len(DISPLAY)==55")
rep("assert len(memo_display)==53\nassert sum(e['occurrences'] for e in memo_display)==61",
    "assert len(memo_display)==55\nassert sum(e['occurrences'] for e in memo_display)==63")
# Localize the divan02_02town01 choice labels (UI CTRL).
rep("'__rockwell04_03town_CTRL']", "'__rockwell04_03town_CTRL','__divan02_02town01_CTRL']")
rep("CHOICE_MAP.update({'デラウェア川……':'Река Делавэр……','そんなことより':'Лучше другое'})",
    "CHOICE_MAP.update({'デラウェア川……':'Река Делавэр……','そんなことより':'Лучше другое'})\nCHOICE_MAP.update({'ぴょこぴょこネズミ':'Топ-топ мышь','キモい足音':'Мерзкий топот'})")
rep("26:['Река Делавэр……','Лучше другое']}", "26:['Река Делавэр……','Лучше другое'],27:['Топ-топ мышь','Мерзкий топот']}")
# Reading order: append the Divan batch walks (MemParts are called from parents).
_anchor = "order.extend(walk_section('__rockwell08_02bowick'))"
assert src.count(_anchor) == 1
src = src.replace(_anchor, _anchor + "\norder.append(('chapter','Ветка Дайван — начало (батч 040)'))\norder.append(('note','Секции divan01_01cantare01–divan02_05gamba02 в порядке следования контроллеров; MemPart-сцены вызываются из родительских секций, поэтому здесь не дублируются. Дальше ветка продолжается следующими сборками.'))\nfor _s in NEW040:\n if not _s.endswith('_MemPart'):order.extend(walk_section('__'+_s))")
# Divan speaker labels.
_anchor253 = "label_map.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})"
assert src.count(_anchor253) == 1
src = src.replace(_anchor253, _anchor253 + "\nlabel_map.update({'アルベルト':'Альберт','ガンバ店主':'Хозяин «Гамбы»','シカゴマフィア27':'Чикагский мафиози 27','シスター':'Сестра','テシカガ':'Тешикага','テレサ':'Тереза','バラクーダ組１':'Банда «Барракуда» 1','バローネ':'Бароне','ホーナス':'Хонас','ボナビータ':'Бонавита','ボンドーネ':'Бондоне','マックス':'Макс','ラグトリフ':'Рагтриф','ランドルフォ':'Ландольфо','リッカルド':'Риккардо','ヴァルター':'Вальтер','失業者':'Безработный','密売業者':'Контрабандист','小僧':'Мальчишка','屋台のおっさん':'Хозяин забегаловки','屋台のおばちゃん':'Хозяйка забегаловки','群衆':'Толпа','若い男':'Молодой мужчина'})\nlabel_map.update({'チンピラ'+chr(0xFF10+i):'Шпана '+str(i) for i in range(1,5)})\nlabel_map.update({'ホーナスの部下'+chr(0xFF10+i):'Подчинённый Хонаса '+str(i) for i in range(1,3)})\nlabel_map.update({'失業者'+chr(0xFF10+i):'Безработный '+str(i) for i in range(1,4)})\nlabel_map.update({'屋台の人々'+chr(0xFF10+i):'Люди у забегаловок '+str(i) for i in range(1,4)})")
pathlib.Path('translation_work/build_patch_040.py').write_text(src, encoding='utf-8')
print('written build_patch_040.py', len(src.splitlines()), 'NEW040 stems:', len(stems), 'blocks:', B, 'voiced:', V, 'screens:', S)
