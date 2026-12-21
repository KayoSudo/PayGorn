from pathlib import Path
import json
for scene,index,a,b in [('05_MemPart',21,'Но в этой тюрьме пока что зелёный новичок.','Но здесь он ещё зелёный новичок.'),('06_MemPart',19,'лишняя порция хлеба','добавка хлеба')]:
 p=Path(f'translation_work/prologue{scene}_ru_005.json');t=json.loads(p.read_text());t[index]=[s.replace(a,b) for s in t[index]];p.write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n')
p=Path('translation_work/build_patch_004.py');s=p.read_text().replace('004','005')
a=s.index('SCENES={');z=s.index('\nfont=',a)
s=s[:a]+'SCENES={\n'+',\n'.join(f" '__prison00_prologue{x}':Path('translation_work/prologue{x}_ru_005.json')" for x in ['01','02','03','04','05_MemPart','06','06_MemPart'])+'}\n'+s[z:]
s=s.replace("label_map={'ジャン':'Джан','ロイド':'Ллойд'}", "label_map={'ジャン':'Джан','ロイド':'Ллойд','シモン':'Саймон','イヴァン':'Иван','ベルナルド':'Бернардо','囚人１':'Заключённый 1'}")
a=s.index(" if key.endswith('01'):");z=s.index(' new_scenes[key]=new',a)
s=s[:a]+''' if key in ['__prison00_prologue01','__prison00_prologue02','__prison00_prologue03']:
  previous=Path('LuckyDog_RU_patch_004/materials')/(key[2:]+'_ru_script.txt')
  assert new==previous.read_text().replace('Дейбан','Дайван'), 'Only the approved city spelling may change in 01–03'
 assert 'Дейбан' not in new
'''+s[z:]
s=s.replace("'new_source_blocks':0,'voiced_blocks_reviewed':21,'revision_of':'003'", "'new_source_blocks':91,'new_voiced_blocks':37,'revision_of':'004'")
s=s.replace("'first_scene_matches_user_tested_002':True", "'previous_01_03_match_004_except_city_spelling':True")
s=s.replace("'all_nonvoiced_text_matches_003':True,'all_commands_match_003':True", "'city_spelling':'Дайван','total_voiced_blocks':sum(s['voiced_blocks'] for s in scene_stats)")
a=s.index("header='# Lucky");z=s.index("shutil.copy('translation_work/names_approved.tsv'",a)
s=s[:a]+'''# Narrative order follows calls, not physical bundle order. Scene 06 calls
# its MemPart after block 1, then resumes with blocks 2–4.
reading=[];page_reading=[]
lookup={(r[0],r[1]):r for r in table}
order=[]
for suffix in ['01','02','03','04','05_MemPart']:
 key='__prison00_prologue'+suffix
 order.append(('heading',suffix.replace('_MemPart','')))
 order.extend((key,i) for i in range(1,len(translations[key])+1))
order.append(('heading','06'))
order.append(('__prison00_prologue06',1))
order.extend(('__prison00_prologue06_MemPart',i) for i in range(1,25))
order.extend(('__prison00_prologue06',i) for i in range(2,5))
assert len([x for x in order if x[0]!='heading'])==len(table)==192
for key,bi in order:
 if key=='heading':
  reading.extend([f'## Сцена {bi}','']);page_reading.extend([f'## Сцена {bi}','']);continue
 row=lookup[(key,bi)];label=row[2];pages=translations[key][bi-1]
 if label:reading.append('**'+label+'**')
 reading.extend([' '.join(p.replace('\\n',' ') for p in pages),''])
 for pi,page in enumerate(pages,1):
  page_reading.extend([f'### {key} · блок {bi}, экран {pi}'+(f' — {label}' if label else ''),'',page.replace('\\n','  \\n'),''])
header='# Lucky Dog + bad egg — пролог, сцены 1–6\\n\\nРусский перевод, сборка 005. Утверждённые имена; город Дайван. Это начало пролога, не весь пролог. Порядок чтения учитывает вызовы MemPart.\\n\\n'
Path('LuckyDog_Prologue_01-06_RU_005.md').write_text(header+'\\n'.join(reading))
(MAT/'translation_reading.md').write_text(header+'\\n'.join(reading))
(MAT/'translation_screens.md').write_text(header+'\\n'.join(page_reading))
'''+s[z:]
Path('translation_work/build_patch_005.py').write_text(s)
