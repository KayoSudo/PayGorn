import pathlib, re
src = pathlib.Path('translation_work/build_patch_038.py').read_text(encoding='utf-8')
s = src

def rep(old, new, cnt=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, cnt)

# REV039: all epilogue material stems in patch_038 except Bernardo 001-011 (rewritten in 038)
_mats = sorted(p.name.removesuffix('_ru_script.txt') for p in pathlib.Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))
_rev = [m for m in _mats if m.startswith(('as01_bernardo', 'as02_luchino', 'as03_giulio', 'as04_ivan'))
        and not (m.startswith('as01_bernardo_') and m.split('_')[-1].isdigit() and int(m.split('_')[-1]) <= 11)]
assert len(_rev) == 163, len(_rev)
REV039_LINE = "REV039={" + ",".join("'__%s'" % x for x in _rev) + "}\n"

rep("OUT=Path('LuckyDog_RU_patch_038')", "OUT=Path('LuckyDog_RU_patch_039')")
rep("'patch':'038'", "'patch':'039'")
rep("'revision_of':'037'", "'revision_of':'038'")
rep("'all_previous_sections_match_037_except_localized_memo_display_and_revision038_sections'",
    "'all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections'")
rep("'runtime_tested_038':False", "'runtime_tested_039':False")
rep("'patch038':hashlib", "'patch039':hashlib")
rep("LuckyDog_RU_038_reading.md", "LuckyDog_RU_039_reading.md")
# preservation check vs patch_038 materials, skipping REV039 (163 epilogue sections)
rep("previous_files=list(Path('LuckyDog_RU_patch_037/materials').glob('*_ru_script.txt'))",
    "previous_files=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))")
s2, n = re.subn(r"^REV038=\{.*\}\n", REV039_LINE, s, count=1, flags=re.M)
assert n == 1
s = s2
rep("_skipped038=0", "_skipped039=0")
rep("if key in REV038:\n  _skipped038+=1;continue", "if key in REV039:\n  _skipped039+=1;continue")
rep("assert _skipped038==17,_skipped038", "assert _skipped039==163,_skipped039")
# report revision fields
old_block = ("report.update({'revision_038':True,'revised_sections':17,'bernardo_rewritten_sections':11,'baksy_name_fix_sections':6,\n"
             " 'revision_note':'Quality rewrite of Bernardo epilogue scenes 001-011 from JP blocks and Baksi->Bakshi name fix in 024/025 sections; all other sections byte-identical to 037. Page counts per block preserved, totals unchanged.'})")
new_block = ("report.update({'revision_039':True,'revised_sections':163,'bernardo_rewritten_sections':40,'luchino_rewritten_sections':48,'giulio_rewritten_sections':33,'ivan_rewritten_sections':42,\n"
             " 'revision_note':'Quality rewrite from JP blocks of all remaining epilogue sections: Bernardo 012-049 (40), Luchino (48), Giulio (33) and Ivan (42). Together with 038, all four epilogues are now rewritten from JP. Page counts per block preserved, totals unchanged 21721 blocks / 31051 screens / 8998 voiced; modified sections still 581.'})")
rep(old_block, new_block)
# header
rep("Русский перевод, сборка 038.", "Русский перевод, сборка 039.")
rep("(остальные эпилоги — следующими сборками). Фамилия",
    "(остальные эпилоги — следующими сборками). Сборка 039 — ревизия качества: начисто переписаны все остальные секции четырёх эпилогов — Бернардо 012–049, Лукино целиком, Джулио целиком и Иван целиком; вместе со сборкой 038 все эпилоги теперь переписаны начисто с японского. Фамилия")
rep("во всех сборках 024–038 по утверждённому глоссарию", "во всех сборках 024–039 по утверждённому глоссарию")
# italian notes 039 after 038 supplement line
lines = s.split('\n')
out = []
done = False
for ln in lines:
    out.append(ln)
    if (not done) and ('## Дополнение 038' in ln):
        out.append("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n f.write('\\\\n\\\\n## Дополнение 039\\\\n\\\\nСборка 039 — ревизия качества без новых секций: переписаны оставшиеся секции эпилогов Бернардо (012–049), Лукино, Джулио и Ивана. Латинские итальянские вставки оригинала сохранены латиницей (Cazzo, Cavolo, Cosa Nostra и т. п.); новых итальянских слов переводчик не добавлял; прочие вставки без изменений относительно 038.\\\\n')")
        done = True
assert done
s = '\n'.join(out)

pathlib.Path('translation_work/build_patch_039.py').write_text(s, encoding='utf-8')
print('written build_patch_039.py', len(s.splitlines()))
