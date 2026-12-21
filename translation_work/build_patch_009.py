"""Cumulative patch 009; run from /home/user. Requires UnityPy and Pillow.
Only original repo packages are input. Voiced messages may not be split.
"""
from pathlib import Path
import re,json,csv,hashlib,collections,zipfile,shutil
import UnityPy
from PIL import ImageFont
SRC=Path('repo');OUT=Path('LuckyDog_RU_patch_009');MAT=OUT/'materials'
MAT.mkdir(parents=True,exist_ok=True);(OUT/'package').mkdir(exist_ok=True)
SCENES={
 '__prison00_prologue01':Path('translation_work/prologue01_ru_005.json'),
 '__prison00_prologue02':Path('translation_work/prologue02_ru_005.json'),
 '__prison00_prologue03':Path('translation_work/prologue03_ru_005.json'),
 '__prison00_prologue04':Path('translation_work/prologue04_ru_007.json'),
 '__prison00_prologue05_MemPart':Path('translation_work/prologue05_MemPart_ru_005.json'),
 '__prison00_prologue06':Path('translation_work/prologue06_ru_005.json'),
 '__prison00_prologue06_MemPart':Path('translation_work/prologue06_MemPart_ru_005.json'),
 '__prison00_prologue07':Path('translation_work/prologue07_ru_006.json'),
 '__prison00_prologue07_MemPart':Path('translation_work/prologue07_MemPart_ru_006.json'),
 '__prison00_prologue08':Path('translation_work/prologue08_ru_006.json'),
 '__prison00_prologue09':Path('translation_work/prologue09_ru_006.json'),
 '__prison00_prologue10':Path('translation_work/prologue10_ru_007.json'),
 '__prison00_prologue11':Path('translation_work/prologue11_ru_007.json'),
 '__prison00_prologue12':Path('translation_work/prologue12_ru_007.json'),
 '__prison00_prologue13':Path('translation_work/prologue13_ru_008.json'),
 '__prison00_prologue14':Path('translation_work/prologue14_ru_008.json'),
 '__prison00_prologue14_MemPart':Path('translation_work/prologue14_MemPart_ru_008.json'),
 '__prison00_prologue15':Path('translation_work/prologue15_ru_008.json'),
 '__prison00_prologue15_MemPart':Path('translation_work/prologue15_MemPart_ru_008.json'),
 '__prison00_prologue16':Path('translation_work/prologue16_ru_009.json'),
 '__prison00_prologue16_MemPart':Path('translation_work/prologue16_MemPart_ru_009.json'),
 '__prison00_prologue17':Path('translation_work/prologue17_ru_009.json'),
 '__prison00_prologue17_MemPart':Path('translation_work/prologue17_MemPart_ru_009.json'),
 '__prison00_prologue18':Path('translation_work/prologue18_ru_009.json')}

font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
pattern=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def load_text(path):
 env=UnityPy.load(str(path));obj=next(o for o in env.objects if o.type.name=='TextAsset');return obj.read().m_Script
orig=load_text(SRC/'scriptdatas').encode('utf8');points=json.loads(load_text(SRC/'scriptpoints'))
approved=json.loads(Path('translation_work/names_approved.json').read_text())
approval={r['id']:r for r in approved['entries']}
assert approval['N001']['ru'].split('; ')[-1]=='Джан'
assert approval['N015']['ru'].startswith('Ллойд ')
assert approval['N004']['ru']=='Лукино Грегоретти'
assert approval['N019']['ru']=='Кавалли'
assert approval['N005']['ru'].endswith('; Джулио')
assert approval['N020']['ru']=='Джошуа Хэмилтон'
assert approval['V016']['ru'].startswith('Бешеный пёс;')
label_map={'ジャン':'Джан','ロイド':'Ллойд','シモン':'Саймон','イヴァン':'Иван','ベルナルド':'Бернардо','囚人１':'Заключённый 1','ルキーノ':'Лукино','ジョシュア':'Джошуа','囚人２':'Заключённый 2'}
label_map.update({'囚人'+chr(0xff10+i):f'Заключённый {i}' for i in range(3,8)})
label_map.update({'看守'+chr(0xff10+i):f'Надзиратель {i}' for i in range(1,5)})
assert len(set(label_map.values()))==len(label_map)
named_continuations=[]
def block_meta(text,block):
 prev=text[:block.start()].splitlines()[-1] if block.start() else ''
 return json.loads(prev[prev.index('{'):]) if prev.startswith('@@message{') else {}
def continuation_meta(meta,translate_label=False):
 # Repeat the same nameplate/portrait state on unvoiced dialogue continuations.
 # NEVER split a voiced block. Narration retains the historical blank-message command.
 d=meta.copy() if meta.get('label') and not meta.get('voiceFile') else {'target':'message'}
 assert not d.get('voiceFile')
 if translate_label and d.get('label') in label_map:d['label']=label_map[d['label']]
 return d
def page_separator(meta,translate_label=False):
 return '\n\n@@message'+json.dumps(continuation_meta(meta,translate_label),ensure_ascii=False,separators=(',',':'))+'\n'
translations={};audit=[];table=[];scene_stats=[];new_scenes={};reading=[];page_reading=[]
def get_commands(text):
 result=[]
 for line in text.splitlines():
  if not line.startswith('@@'):continue
  if '{' not in line:
   result.append((line[2:],{}));continue
  idx=line.index('{');result.append((line[2:idx],json.loads(line[idx:])))
 return result
def get_voices(text):
 return [(d.get('voiceFile'),d.get('faceFile'),d.get('target')) for k,d in get_commands(text) if k=='message' and d.get('voiceFile')]
for key,path in SCENES.items():
 a,z=points[key];old=orig[a:z].decode('utf8');blocks=list(pattern.finditer(old));trans=json.loads(path.read_text());assert len(blocks)==len(trans)
 translations[key]=trans;voiced_count=0;extra=0;named_extra=0;voice_blocks=[];extra_label_commands=[]
 reading.extend([f'## Сцена {key.rsplit("prologue",1)[1]}',''])
 page_reading.extend([f'## Сцена {key.rsplit("prologue",1)[1]}',''])
 for bi,(m,pages) in enumerate(zip(blocks,trans),1):
  # The engine only attaches a message command to immediately following tabbed lines.
  prev=old[:m.start()].splitlines()[-1] if m.start() else ''
  meta=json.loads(prev[prev.index('{'):]) if prev.startswith('@@message{') else {}
  voice=meta.get('voiceFile','');label=label_map.get(meta.get('label',''),meta.get('label',''))
  if voice:
   assert len(pages)==1,(key,bi,'Splitting voiced messages is disabled')
   voiced_count+=1;voice_blocks.append(bi)
  extra+=len(pages)-1
  if label and not voice and len(pages)>1:
   named_extra+=len(pages)-1
   d=continuation_meta(meta,True)
   extra_label_commands.extend([('message',d)]*(len(pages)-1))
   named_continuations.append({'scene':key,'source_block':bi,'speaker':label,'screens':len(pages),'continuation_command':d})
  if label:reading.append('**'+label+'**')
  reading.extend([' '.join(p.replace('\n',' ') for p in pages),''])
  for pi,page in enumerate(pages,1):
   lines=page.splitlines();assert 1<=len(lines)<=3
   for li,line in enumerate(lines,1):
    assert line and not line.startswith(('@@','__','\t'))
    width=font.getlength(line)
    limit=(700 if li==3 else 900) if voice else 570
    assert width<=limit,(key,bi,pi,line,width,limit)
    if not voice:assert len(line)<=41,(key,bi,pi,line,len(line))
    audit.append([key,bi,pi,li,label,line,len(line),round(width,2),voice,'wide_voice' if voice else ('narrow_unvoiced_dialogue' if label else 'narrow_narration'),limit])
   page_reading.extend([f'### Блок {bi}, экран {pi}'+(f' — {label}' if label else ''),'',page.replace('\n','  \n'),''])
  table.append([key,bi,label,voice,'\n'.join(l[1:] for l in m[0].splitlines()),'\n\n[НОВЫЙ ЭКРАН]\n\n'.join(pages)])
 # Replace text spans, leaving all surrounding source bytes/commands untouched.
 it=iter(trans)
 new=pattern.sub(lambda m:page_separator(block_meta(old,m)).join('\n'.join('\t'+l for l in page.splitlines()) for page in next(it)),old)
 # Nameplates use approved short forms. Only these fields may change in original commands.
 def rename(m):
  d=json.loads(m[1]);name=d.get('label')
  if name not in label_map:return m[0]
  d['label']=label_map[name]
  return '@@message'+json.dumps(d,ensure_ascii=False,separators=(',',':'))
 new=re.sub(r'(?m)^@@message(\{[^\n]*\})',rename,new)
 oldcmd=get_commands(old);newcmd=get_commands(new)
 expected=[]
 for k,d in oldcmd:
  d=d.copy()
  if k=='message' and d.get('label') in label_map:d['label']=label_map[d['label']]
  expected.append((k,d))
 assert [x for x in newcmd if x[0]!='message']==[x for x in expected if x[0]!='message']
 special=lambda seq:collections.Counter(json.dumps(x,ensure_ascii=False,sort_keys=True) for x in seq if x[0]=='message' and x[1]!={'target':'message'})
 assert special(newcmd)==special(expected+extra_label_commands)
 assert len(newcmd)==len(expected)+extra
 assert get_voices(new)==get_voices(old)
 # Independently reverse every text replacement/page insertion and nameplate.
 # Exact source reconstruction also verifies placement of ALL commands, not only order.
 output_blocks=list(pattern.finditer(new));cursor=0;restore_spans=[]
 assert len(output_blocks)==sum(map(len,trans))
 for original_block,pages in zip(blocks,trans):
  group=output_blocks[cursor:cursor+len(pages)];cursor+=len(pages)
  expected_span=page_separator(block_meta(old,original_block),True).join('\n'.join('\t'+l for l in page.splitlines()) for page in pages)
  assert new[group[0].start():group[-1].end()]==expected_span
  restore_spans.append((group[0].start(),group[-1].end(),original_block[0]))
 restored=new
 for aa,zz,text in reversed(restore_spans):restored=restored[:aa]+text+restored[zz:]
 reverse_labels={v:k for k,v in label_map.items()}
 def restore_label(m):
  d=json.loads(m[1]);name=d.get('label')
  if name not in reverse_labels:return m[0]
  d['label']=reverse_labels[name]
  return '@@message'+json.dumps(d,ensure_ascii=False,separators=(',',':'))
 restored=re.sub(r'(?m)^@@message(\{[^\n]*\})',restore_label,restored)
 assert restored==old, 'Source structure not exactly reconstructed'
 assert [l for l in new.splitlines() if l.startswith('//')]==[l for l in old.splitlines() if l.startswith('//')]
 previous_keys={x['scene'] for x in json.loads(Path('LuckyDog_RU_patch_008/validation.json').read_text())['scene_statistics']}
 if key in previous_keys:
  previous=Path('LuckyDog_RU_patch_008/materials')/(key[2:]+'_ru_script.txt')
  assert previous.is_file(), 'Missing previous baseline script'
  assert new==previous.read_text(), 'Previous01–15 must remain exactly008'
 assert 'Дейбан' not in new
 new_scenes[key]=new
 (MAT/(key[2:]+'_ru_script.txt')).write_text(new,encoding='utf8',newline='')
 (MAT/(key[2:]+'_ja_script.txt')).write_text(old,encoding='utf8',newline='')
 scene_stats.append({'scene':key,'source_blocks':len(blocks),'translated_screens':sum(map(len,trans)),'added_narration_pages':extra-named_extra,'added_unvoiced_dialogue_pages':named_extra,'added_unvoiced_pages':extra,'voiced_blocks':voiced_count,'voiced_block_indices':voice_blocks,'voiced_blocks_split':0})
# Replace in descending byte order so original offsets remain valid during edits.
blob=orig
for key in sorted(new_scenes,key=lambda k:points[k][0],reverse=True):
 a,z=points[key];blob=blob[:a]+new_scenes[key].encode('utf8')+blob[z:]
newpoints={}
for m in re.finditer(rb'^(__[^\r\n]+)\n',blob,re.M):
 key=m[1].decode();assert key not in newpoints
 end=blob.find(b'\n__\n',m.end());assert end>=0
 newpoints[key]=[m.end(),end]
assert set(newpoints)==set(points)
for key,(a,z) in newpoints.items():
 payload=blob[a:z];payload.decode('utf8')
 if key in new_scenes:assert payload==new_scenes[key].encode('utf8')
 else:
  oa,oz=points[key];assert payload==orig[oa:oz],key
newpoints={k:newpoints[k] for k in points}
for name,text in [('scriptdatas',blob.decode('utf8')),('scriptpoints',json.dumps(newpoints,ensure_ascii=False,separators=(',',':')))]:
 env=UnityPy.load(str(SRC/name));paths=list(env.container)
 before={o.path_id:(o.type.name,o.get_raw_data()) for o in env.objects}
 obj=next(o for o in env.objects if o.type.name=='TextAsset');data=obj.read();data.m_Script=text;data.save()
 out=OUT/'package'/name;out.write_bytes(env.file.save(packer='lz4'))
 check=UnityPy.load(str(out));assert list(check.container)==paths
 assert {o.path_id:o.type.name for o in check.objects}=={k:v[0] for k,v in before.items()}
 assert load_text(out)==text
 for o in check.objects:
  if o.type.name!='TextAsset':assert o.get_raw_data()==before[o.path_id][1]
for filename,head,data in [
 ('layout_audit.tsv',['scene','source_block','page','line','speaker','text','characters','width_surrogate_px','voice','layout_profile','width_limit_surrogate_px'],audit),
 ('translation_ja_ru.tsv',['scene','source_block','speaker','voice','japanese','russian'],table)]:
 with (MAT/filename).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(data)
report={'patch':'009','cumulative':True,'scene_statistics':scene_stats,'total_source_blocks':sum(s['source_blocks'] for s in scene_stats),'new_source_blocks':121,'new_voiced_blocks':5,'revision_of':'008','total_screens':sum(s['translated_screens'] for s in scene_stats),'all_scene_ranges_verified':len(points),'untouched_sections_verified':len(points)-len(SCENES),'previous_01_15_match_008_exactly':True,'reading_order_derived_from_source_calls':True,'original_voice_sequence_preserved':True,'original_non_message_commands_preserved':True,'source_structure_exactly_reconstructed':True,'unvoiced_dialogue_continuations_preserve_metadata':True,'named_dialogue_continuations':named_continuations,'luchino_italian_retained':['Maestro','Cazzo','cavolo','Fanculo'],'voiced_blocks_split':0,'max_lines_per_screen':3,'layout_surrogate_font':'DejaVu Serif 24px; game font not independently identified','max_line_width_surrogate_px':max(r[7] for r in audit),'max_line_characters':max(r[6] for r in audit),'runtime_tested_009':False,'narration_limit_surrogate_px':570,'voice_limits_surrogate_px':[900,900,700],'voice_line_character_cap':None,'max_voiced_width_surrogate_px':max(r[7] for r in audit if r[8]),'max_narration_width_surrogate_px':max(r[7] for r in audit if not r[8]),'roundtrip_bundles_verified':True,'city_spelling':'Дайван','total_voiced_blocks':sum(s['voiced_blocks'] for s in scene_stats),'sha256':{}}
for name in ['scriptdatas','scriptpoints']:
 report['sha256'][name]={'original':hashlib.sha256((SRC/name).read_bytes()).hexdigest(),'patch009':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()}
(OUT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
# Narrative order follows calls, not physical bundle order. Scene 06 calls
# its MemPart after block 1, then resumes with blocks 2–4.
reading=[];page_reading=[]
lookup={(r[0],r[1]):r for r in table}
order=[]
def walk_section(key,stack=()):
 assert key not in stack, ('Recursive narrative call',key)
 aa,zz=points[key];source=orig[aa:zz].decode('utf8');events=[]
 for bi,m in enumerate(pattern.finditer(source),1):events.append((m.start(),'block',bi))
 for m in re.finditer(r'(?m)^@@call(\{[^\n]*\})',source):events.append((m.start(),'call',json.loads(m[1])['id']))
 for _,kind,value in sorted(events):
  if kind=='block':
   assert key in translations, ('Missing narrative section',key)
   yield (key,value)
  else:
   yield from walk_section(value,stack+(key,))
for number in range(1,19):
 order.append(('heading',f'{number:02}'))
 order.extend(walk_section(f'__prison00_prologue{number:02}'))
flat=[x for x in order if x[0]!='heading']
assert len(flat)==len(table)==650
assert len(set(flat))==len(table)
assert sum(s['voiced_blocks'] for s in scene_stats)==196
# Check source-derived boundaries explicitly, including prior06/07.
for before,after in [
 (('__prison00_prologue06',1),('__prison00_prologue06_MemPart',1)),
 (('__prison00_prologue06_MemPart',24),('__prison00_prologue06',2)),
 (('__prison00_prologue07_MemPart',45),('__prison00_prologue07',1)),
 (('__prison00_prologue14',1),('__prison00_prologue14_MemPart',1)),
 (('__prison00_prologue14_MemPart',22),('__prison00_prologue14',2)),
 (('__prison00_prologue15_MemPart',19),('__prison00_prologue15',1)),
 (('__prison00_prologue16',16),('__prison00_prologue16_MemPart',1)),
 (('__prison00_prologue16_MemPart',12),('__prison00_prologue17',1)),
 (('__prison00_prologue17',21),('__prison00_prologue17_MemPart',1)),
 (('__prison00_prologue17_MemPart',23),('__prison00_prologue18',1))]:
 assert flat.index(after)==flat.index(before)+1
assert 'Maestro' in new_scenes['__prison00_prologue07_MemPart']
assert 'Cazzo' in new_scenes['__prison00_prologue07_MemPart']
assert 'cavolo' in new_scenes['__prison00_prologue07_MemPart']
assert 'Fanculo' in new_scenes['__prison00_prologue08']
for key,bi in order:
 if key=='heading':
  reading.extend([f'## Сцена {bi}','']);page_reading.extend([f'## Сцена {bi}','']);continue
 row=lookup[(key,bi)];label=row[2];pages=translations[key][bi-1]
 if label:reading.append('**'+label+'**')
 reading.extend([' '.join(p.replace('\n',' ') for p in pages),''])
 for pi,page in enumerate(pages,1):
  page_reading.extend([f'### {key} · блок {bi}, экран {pi}'+(f' — {label}' if label else ''),'',page.replace('\n','  \n'),''])
header='# Lucky Dog + bad egg — пролог, сцены 1–18\n\nРусский перевод, сборка 009. Утверждённые имена; город Дайван. Это начало пролога, не весь пролог. Порядок чтения учитывает вызовы MemPart.\n\n'
Path('LuckyDog_Prologue_01-18_RU_009.md').write_text(header+'\n'.join(reading))
(MAT/'translation_reading.md').write_text(header+'\n'.join(reading))
(MAT/'translation_screens.md').write_text(header+'\n'.join(page_reading))
shutil.copy('LuckyDog_RU_patch_006/materials/italian_notes.md',MAT/'italian_notes.md')
shutil.copy('translation_work/names_approved.tsv',MAT/'names_approved.tsv')
shutil.copy('translation_work/translation_style.md',MAT/'translation_style.md')
print(json.dumps(report,ensure_ascii=False,indent=2))
