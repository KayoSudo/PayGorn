"""Cumulative patch 022; run from /home/user/PayGorn. Requires UnityPy and Pillow.
Only original repo packages are input. Voiced messages may not be split.
"""
from pathlib import Path
import re,json,csv,hashlib,collections,zipfile,shutil
import UnityPy
from PIL import ImageFont
SRC=Path('originals');OUT=Path('LuckyDog_RU_patch_022');MAT=OUT/'materials'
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
 '__prison00_prologue18':Path('translation_work/prologue18_ru_009.json'),
 '__prison00_prologue19_MemPart':Path('translation_work/prologue19_MemPart_ru_010.json'),
 '__prison00_prologue20':Path('translation_work/prologue20_ru_010.json'),
 '__prison00_prologue20_MemPart':Path('translation_work/prologue20_MemPart_ru_010.json'),
 '__prison01_01AM01_intro01':Path('translation_work/prison01_01AM01_intro01_ru_010.json'),
 '__prison01_01AM01_intro02':Path('translation_work/prison01_01AM01_intro02_ru_010.json'),
 '__prison01_01AM01_intro03':Path('translation_work/prison01_01AM01_intro03_ru_010.json'),
 '__prison01_01AM02_bernardo_ep01':Path('translation_work/prison01_01AM02_bernardo_ep01_ru_010.json'),
 '__prison01_01AM03_luchino_ep01':Path('translation_work/prison01_01AM03_luchino_ep01_ru_010.json'),
 '__prison01_01AM04_giulio_ep01':Path('translation_work/prison01_01AM04_giulio_ep01_ru_011.json'),
 '__prison01_01AM05_ivan_ep01':Path('translation_work/prison01_01AM05_ivan_ep01_ru_011.json'),
 '__prison01_01AM06_guard_ep01':Path('translation_work/prison01_01AM06_guard_ep01_ru_011.json'),
 '__prison01_02PM01_intro':Path('translation_work/prison01_02PM01_intro_ru_011.json'),
 '__prison01_02PM02_bernardo_ep02':Path('translation_work/prison01_02PM02_bernardo_ep02_ru_011.json'),
 '__prison01_02PM03_luchino_ep02':Path('translation_work/prison01_02PM03_luchino_ep02_ru_011.json'),
 '__prison01_02PM04_giulio_ep02':Path('translation_work/prison01_02PM04_giulio_ep02_ru_012.json'),
 '__prison01_02PM04_giulio_ep02_subcommonpart':Path('translation_work/prison01_02PM04_giulio_ep02_subcommonpart_ru_012.json'),
 '__prison01_02PM05_ivan_ep02':Path('translation_work/prison01_02PM05_ivan_ep02_ru_012.json'),
 '__prison01_02PM06_guard_ep02':Path('translation_work/prison01_02PM06_guard_ep02_ru_012.json'),
 '__prison01_03Night':Path('translation_work/prison01_03Night_ru_012.json'),
 '__prison02_01AM01_intro':Path('translation_work/prison02_01AM01_intro_ru_012.json'),
 '__prison02_01AM02_bernardo_ep03':Path('translation_work/prison02_01AM02_bernardo_ep03_ru_012.json'),
 '__prison02_01AM03_luchino_ep03':Path('translation_work/prison02_01AM03_luchino_ep03_ru_013.json'),
 '__prison02_01AM04_giulio_ep03':Path('translation_work/prison02_01AM04_giulio_ep03_ru_013.json'),
 '__prison02_01AM04_giulio_epxx':Path('translation_work/prison02_01AM04_giulio_epxx_ru_013.json'),
 '__prison02_01AM05_ivan_ep03':Path('translation_work/prison02_01AM05_ivan_ep03_ru_013.json'),
 '__prison02_01AM06_guard_ep03':Path('translation_work/prison02_01AM06_guard_ep03_ru_013.json'),
 '__prison02_01AM06_guard_ep03_MemPart':Path('translation_work/prison02_01AM06_guard_ep03_MemPart_ru_013.json'),
 '__prison02_02PM01_intro':Path('translation_work/prison02_02PM01_intro_ru_014.json'),
 '__prison02_02PM02_simon_ep01':Path('translation_work/prison02_02PM02_simon_ep01_ru_014.json'),
 '__prison02_02PM03_prisoner_ep01':Path('translation_work/prison02_02PM03_prisoner_ep01_ru_014.json'),
 '__prison02_02PM04_cr5_ep01':Path('translation_work/prison02_02PM04_cr5_ep01_ru_014.json'),
 '__prison02_02PM05_guard_ep04':Path('translation_work/prison02_02PM05_guard_ep04_ru_014.json'),
 '__prison02_02PM05_guard_ep04_Giulio_OFF':Path('translation_work/prison02_02PM05_guard_ep04_Giulio_OFF_ru_014.json'),
 '__prison02_02PM05_guard_ep04_Giulio_ON':Path('translation_work/prison02_02PM05_guard_ep04_Giulio_ON_ru_014.json'),
 '__prison02_03Night01':Path('translation_work/prison02_03Night01_ru_015.json'),
 '__prison02_03Night02':Path('translation_work/prison02_03Night02_ru_015.json'),
 '__prison02_03Night03':Path('translation_work/prison02_03Night03_ru_015.json'),
 '__prison03_01AM01':Path('translation_work/prison03_01AM01_ru_015.json'),
 '__prison03_01AM02':Path('translation_work/prison03_01AM02_ru_015.json'),
 '__prison03_01AM03':Path('translation_work/prison03_01AM03_ru_015.json'),
 '__prison03_01AM04':Path('translation_work/prison03_01AM04_ru_015.json'),
 '__prison03_01AM05':Path('translation_work/prison03_01AM05_ru_016.json'),
 '__prison03_01AM06':Path('translation_work/prison03_01AM06_ru_016.json'),
 '__prison03_01AM07':Path('translation_work/prison03_01AM07_ru_016.json'),
 '__prison03_01AM08':Path('translation_work/prison03_01AM08_ru_016.json'),
 '__prison03_02PM01_intro01':Path('translation_work/prison03_02PM01_intro01_ru_016.json'),
 '__prison03_02PM01_intro02_01_giulio':Path('translation_work/prison03_02PM01_intro02_01_giulio_ru_016.json'),
 '__prison03_02PM01_intro02_02_nogiulio':Path('translation_work/prison03_02PM01_intro02_02_nogiulio_ru_016.json'),
 '__prison03_02PM01_intro03':Path('translation_work/prison03_02PM01_intro03_ru_016.json'),
 '__prison03_02PM01_intro04':Path('translation_work/prison03_02PM01_intro04_ru_016.json'),
 '__prison03_02PM01_intro05':Path('translation_work/prison03_02PM01_intro05_ru_017.json'),
 '__prison03_02PM01_intro06':Path('translation_work/prison03_02PM01_intro06_ru_017.json'),
 '__prison03_02PM01_intro06_MemPart':Path('translation_work/prison03_02PM01_intro06_MemPart_ru_017.json'),
 '__prison03_02PM01_intro07':Path('translation_work/prison03_02PM01_intro07_ru_017.json'),
 '__prison03_02PM01_intro08':Path('translation_work/prison03_02PM01_intro08_ru_017.json'),
 '__prison03_02PM01_intro09':Path('translation_work/prison03_02PM01_intro09_ru_017.json'),
 '__prison03_02PM01_intro10':Path('translation_work/prison03_02PM01_intro10_ru_017.json'),
 '__prison03_02PM01_intro11':Path('translation_work/prison03_02PM01_intro11_ru_018.json'),
 '__prison03_02PM01_intro12':Path('translation_work/prison03_02PM01_intro12_ru_018.json'),
 '__prison03_02PM01_intro12_MemPart':Path('translation_work/prison03_02PM01_intro12_MemPart_ru_018.json'),
 '__prison03_02PM02_cellblock_hallman_ep01_01':Path('translation_work/prison03_02PM02_cellblock_hallman_ep01_01_ru_018.json'),
 '__prison03_02PM02_cellblock_hallman_ep01_02':Path('translation_work/prison03_02PM02_cellblock_hallman_ep01_02_ru_018.json'),
 '__prison03_02PM03_woodwork_ep01':Path('translation_work/prison03_02PM03_woodwork_ep01_ru_018.json')}

for stem in ['prison03_02PM04_scrapyard_ep01_01','prison03_02PM04_scrapyard_ep01_02','prison03_03Night01','prison03_03Night02','prison03_03Night03','prison03_03Night04']:
 SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_019.json')

NEW020=['prison04_01AM01_intro01', 'prison04_01AM01_intro02', 'prison04_01AM02_canteen_ep01_01', 'prison04_01AM02_canteen_ep01_02', 'prison04_01AM02_canteen_ep01_03', 'prison04_01AM03_cellblock_simon_ep02', 'prison04_01AM04_cellblock_baksi_ep01', 'prison04_01AM05_scrapyard_ep02']
for stem in NEW020:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_020.json')

NEW021=['prison04_02PM02_on_01', 'prison04_02PM02_on_02', 'prison04_02PM03_off', 'prison04_02PM04_intro02', 'prison04_02PM05_canteen_ep02', 'prison04_02PM05_canteen_ep02_01on_01', 'prison04_02PM05_canteen_ep02_01on_02', 'prison04_02PM05_canteen_ep02_01on_03', 'prison04_02PM05_canteen_ep02_01on_04', 'prison04_02PM05_canteen_ep02_02off']
for stem in NEW021:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_021.json')

NEW022=['prison04_02PM06_cellblock_baksi_ep02_01', 'prison04_02PM06_cellblock_baksi_ep02_02', 'prison04_02PM07_woodwork_ep02_01on', 'prison04_02PM07_woodwork_ep02_02off_01', 'prison04_02PM07_woodwork_ep02_02off_02', 'prison04_03Night']
for stem in NEW022:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_022.json')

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
label_map.update({'囚人'+chr(0xff10+i):f'Заключённый {i}' for i in range(3,10)})
label_map.update({'看守'+chr(0xff10+i):f'Надзиратель {i}' for i in range(1,10)})
label_map.update({'囚人10':'Заключённый 10','囚人11':'Заключённый 11','ジュリオ':'Джулио'})
label_map.update({'看守'+str(i):f'Надзиратель {i}' for i in range(10,13)})
label_map['顧問弁護士']='Адвокат'
label_map.update({'囚人12':'Заключённый 12','囚人13':'Заключённый 13','看守13':'Надзиратель 13'})
assert approval['N012']['ru']=='Норман Эйнсуорт'
assert approval['N041']['ru']=='Брукс'
assert approval['M034']['ru']=='Энди'
label_map.update({'ブルックス':'Брукс','ノーマン':'Норман','囚人14':'Заключённый 14','囚人15':'Заключённый 15'})
assert approval['N022']['ru']=='Саймон'
assert approval['N016']['ru']=='Алессандро Дель Сальто'
assert approval['N055']['ru']=='Эдгар Гувер; Гувер'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(16,23)})
label_map['看守14']='Надзиратель 14'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(23,27)})
label_map.update({'看守15':'Надзиратель 15','保安官助手':'Помощник шерифа','囚人Ｂ':'Заключённый B','囚人Ｃ':'Заключённый C','？？？':'???'})
for jp,ru in [('運転手','Водитель'),('州警察','Полицейский штата'),('連絡員','Связной')]:
 label_map.update({jp+chr(0xff10+i):f'{ru} {i}' for i in (1,2)})
label_map['州兵１']='Гвардеец 1'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(27,31)})
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(31,39)})
assert approval['N021']['ru']=='Анхель Гонсалес'
assert approval['C031']['ru']=='Попай'
assert approval['V014']['ru'].startswith('Счастливый пёс;')
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(39,52)})
label_map.update({'ゴンザレス':'Гонсалес','ボブ':'Боб','バクシー':'Бакши'})
assert approval['N031']['ru']=='Боб'
assert approval['N002']['ru']=='Бакши Кристенсен; Бакши'
assert approval['N028']['ru']=='Харви Форест'
label_map.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A'})
label_map['囚人52']='Заключённый 52'
label_map['囚人53']='Заключённый 53'
label_map['囚人Ｄ']='Заключённый D'
label_map['州兵２']='Гвардеец 2'
assert approval['M035']['ru']=='Де Мартино'
assert approval['N013']['ru']=='Итан Маккроа'
assert approval['C003']['ru']=='Элиот Несс'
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
 reading.extend([f'## Сцена {key.removeprefix("__")}',''])
 page_reading.extend([f'## Сцена {key.removeprefix("__")}',''])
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
 previous_keys={x['scene'] for x in json.loads(Path('LuckyDog_RU_patch_021/validation.json').read_text())['scene_statistics']}
 if key in previous_keys:
  previous=Path('LuckyDog_RU_patch_021/materials')/(key[2:]+'_ru_script.txt')
  assert previous.is_file(), 'Missing previous baseline script'
  assert new==previous.read_text(), 'All previous text sections must remain exactly020'
 assert 'Дейбан' not in new
 new_scenes[key]=new
 (MAT/(key[2:]+'_ru_script.txt')).write_text(new,encoding='utf8',newline='')
 (MAT/(key[2:]+'_ja_script.txt')).write_text(old,encoding='utf8',newline='')
 scene_stats.append({'scene':key,'source_blocks':len(blocks),'translated_screens':sum(map(len,trans)),'added_narration_pages':extra-named_extra,'added_unvoiced_dialogue_pages':named_extra,'added_unvoiced_pages':extra,'voiced_blocks':voiced_count,'voiced_block_indices':voice_blocks,'voiced_blocks_split':0})
# Only visible choice labels may change in these four independent control sections.
UI_KEYS=['__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL','__prison02_01AM01_intro_CTRL','__prison02_02PM01_intro_CTRL','__prison03_02PM01_intro12_CTRL','__prison04_01AM01_intro02_CTRL','__prison04_02PM04_intro02_CTRL']
CHOICE_MAP={'ベルナルド':'Бернардо','ルキーノ':'Лукино','イヴァン':'Иван','囚人':'Заключённый','看守':'Надзиратель','ジュリオ':'Джулио','シモン爺':'Старик Саймон','ＣＲ：５囚人':'Заключённые CR:5'}
CHOICE_MAP['食堂']='Столовая'
CHOICE_MAP.update({'独房棟':'Камерный корпус','木工作業場':'Столярная мастерская','スクラップ置場':'Свалка металлолома'})
def localize_choices(text,mapping):
 def sub(m):
  d=json.loads(m[1]);assert d['label'] in mapping
  d['label']=mapping[d['label']]
  return '@@selectlabel'+json.dumps(d,ensure_ascii=False,separators=(',',':'))
 return re.sub(r'(?m)^@@selectlabel(\{[^\n]*\})',sub,text)
def choice_ready(call):
 pm21='__prison04_02PM'
 complete={pm21+'05_canteen_ep02_CTRL':[pm21+'05_canteen_ep02']+[pm21+'05_canteen_ep02_01on_'+f'{i:02}' for i in range(1,5)]+[pm21+'05_canteen_ep02_02off'],pm21+'06_cellblock_baksi_ep02_01_CTRL':[pm21+'06_cellblock_baksi_ep02_01',pm21+'06_cellblock_baksi_ep02_02'],pm21+'04_intro02_CTRL_SUB':[pm21+'07_woodwork_ep02_01on',pm21+'07_woodwork_ep02_02off_01',pm21+'07_woodwork_ep02_02off_02']}
 if call in complete:return all(k in new_scenes for k in complete[call])
 if call=='__prison04_01AM01_intro02_CTRL_SUB':
  return all(k in new_scenes for k in ['__prison04_01AM03_cellblock_simon_ep02','__prison04_01AM04_cellblock_baksi_ep01'])
 return call.removesuffix('_CTRL') in new_scenes
ui_choices=[]
for UI_KEY in UI_KEYS:
 a,z=points[UI_KEY];old_ui=orig[a:z].decode('utf8')
 assert not pattern.search(old_ui),'Do not overwrite a text section with UI-only processing'
 new_ui=localize_choices(old_ui,CHOICE_MAP)
 assert localize_choices(new_ui,{v:k for k,v in CHOICE_MAP.items()})==old_ui
 oc=get_commands(old_ui);nc=get_commands(new_ui);assert len(oc)==len(nc)
 local_choices=[]
 for (ok,od),(nk,nd) in zip(oc,nc):
  assert ok==nk
  if ok=='selectlabel':
   assert nd['label']==CHOICE_MAP[od['label']]
   assert {k:v for k,v in od.items() if k!='label'}=={k:v for k,v in nd.items() if k!='label'}
   local_choices.append({'section':UI_KEY,'ja':od['label'],'ru':nd['label'],'call':nd['call'],'branch_translated_022':choice_ready(nd['call'])})
  else:assert od==nd
 assert [x['ru'] for x in local_choices]==(['Столовая','Камерный корпус','Столярная мастерская'] if UI_KEY==UI_KEYS[6] else ['Столовая','Камерный корпус','Свалка металлолома'] if UI_KEY==UI_KEYS[5] else ['Камерный корпус','Столярная мастерская','Свалка металлолома'] if UI_KEY==UI_KEYS[4] else ['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель'] if UI_KEY==UI_KEYS[3] else ['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'] if UI_KEY==UI_KEYS[2] else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])
 ui_choices.extend(local_choices);new_scenes[UI_KEY]=new_ui
 (MAT/(UI_KEY[2:]+'_ru_script.txt')).write_text(new_ui,encoding='utf8',newline='')
 (MAT/(UI_KEY[2:]+'_ja_script.txt')).write_text(old_ui,encoding='utf8',newline='')
# Compare original/translated second-menu eligibility for all eight flag combinations.
FLAGS=['TextControl_Bernardo_EP01','TextControl_Luchino_EP01','TextControl_Ivan_EP01']
def evaluate(condition,state):
 assert condition['type'] in ('or','and')
 values=[]
 for q in condition['query']:
  assert q['exp']=='==' and q['name'] in FLAGS+['Flag_P_Giulio_01','TextControl_Bernardo_EP03','StandardPlay','TextControl_CellBlockReview']
  values.append(str(state[q['name']])==str(q['value']))
 return (any if condition['type']=='or' else all)(values)
def visible_choices(text,state):
 stack=[];result=[]
 for cmd,d in get_commands(text):
  if cmd=='if':stack.append(evaluate(d,state))
  elif cmd=='else':stack[-1]=not stack[-1]
  elif cmd=='endif':stack.pop()
  elif cmd=='selectlabel' and all(stack):result.append((d['label'],d['call']))
 assert not stack
 return result
from itertools import product
pm_ui=UI_KEYS[1];a,z=points[pm_ui];pm_source=orig[a:z].decode('utf8')
for values in product((0,1),repeat=3):
 state=dict(zip(FLAGS,values))
 expected=[(CHOICE_MAP[label],call) for label,call in visible_choices(pm_source,state)]
 assert visible_choices(new_scenes[pm_ui],state)==expected
menu_availability=[]
for label in ['Бернардо','Лукино','Иван','Заключённый','Надзиратель']:
 state={k:int(label==v) for k,v in zip(FLAGS,['Бернардо','Лукино','Иван'])}
 menu_availability.append({'first_choice':label,'flags':state,'second_choices':[x[0] for x in visible_choices(new_scenes[pm_ui],state)]})
assert [x['second_choices'] for x in menu_availability]==[['Лукино','Заключённый','Надзиратель'],['Бернардо','Заключённый','Надзиратель'],['Бернардо','Лукино','Иван','Заключённый','Надзиратель'],['Бернардо','Лукино','Заключённый','Надзиратель'],['Бернардо','Лукино','Заключённый','Надзиратель']]
(MAT/'menu_availability.json').write_text(json.dumps(menu_availability,ensure_ascii=False,indent=2))
# Day2: different destinations, not cosmetic aliases, for known/unknown Giulio.
day2_key=UI_KEYS[2];a,z=points[day2_key];day2_source=orig[a:z].decode()
day2_availability=[]
for met in (0,1):
 state={'Flag_P_Giulio_01':met}
 actual=visible_choices(new_scenes[day2_key],state)
 assert actual==[(CHOICE_MAP[label],call) for label,call in visible_choices(day2_source,state)]
 assert [x[0] for x in actual]==(['Бернардо','Лукино','Иван','Заключённый','Надзиратель'] if not met else ['Бернардо','Лукино','Джулио','Иван','Надзиратель'])
 expected='__prison02_01AM04_giulio_ep03_CTRL' if met else '__prison02_01AM04_giulio_epxx_CTRL'
 assert next(call for label,call in actual if label in ('Джулио','Заключённый'))==expected
 day2_availability.append({'Flag_P_Giulio_01':met,'choices':[{'label':label,'call':call} for label,call in actual]})
(MAT/'day2_menu_availability.json').write_text(json.dumps(day2_availability,ensure_ascii=False,indent=2))
# Shared dialogue is followed by the original +10 LuckyPoint logic. No global walker.
giulio_ctrl='__prison01_02PM04_giulio_ep02_CTRL';a,z=points[giulio_ctrl]
giulio_commands=get_commands(orig[a:z].decode())
assert [d['id'] for k,d in giulio_commands if k=='call']==['__prison01_02PM04_giulio_ep02','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison01_03Night_CTRL']
assert any(k=='params' and d.get('parameter',{}).get('LuckyPoint')=='+10' for k,d in giulio_commands)
assert any(k=='params' and d.get('parameter',{}).get('Flag_P_Giulio_01')=='=1' for k,d in giulio_commands)
assert giulio_ctrl not in new_scenes

# Record exact source conditions for the new alternative prose, not a flattened path.
conditional_blocks={}
for key in ['__prison01_02PM01_intro','__prison01_02PM02_bernardo_ep02','__prison01_02PM03_luchino_ep02','__prison02_01AM06_guard_ep03','__prison03_01AM03','__prison03_02PM02_cellblock_hallman_ep01_01','__prison04_01AM03_cellblock_simon_ep02','__prison04_01AM04_cellblock_baksi_ep01']:
 a,z=points[key];text=orig[a:z].decode();events=[];stack=[];byblock={}
 for bi,m in enumerate(pattern.finditer(text),1):events.append((m.start(),'block',bi))
 for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',text):events.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 for _,cmd,d in sorted(events):
  if cmd=='if':stack.append((d,True))
  elif cmd=='else':cond,branch=stack.pop();assert branch;stack.append((cond,False))
  elif cmd=='endif':stack.pop()
  elif stack:byblock[d]=[{'condition':cond,'then_branch':branch} for cond,branch in stack]
 assert not stack
 conditional_blocks[key]=byblock
assert [list(x) for x in conditional_blocks.values()]==[[5,6,7,8],[4,5],[5,6],[26,27,28,29],[18,19,20,21],[15,16,17,18,19,22,23],[4,5,6],[8,9,10,11,12]]
(MAT/'conditional_blocks.json').write_text(json.dumps(conditional_blocks,ensure_ascii=False,indent=2))
# PM day2: one conditional call at source block96, not two sequential inserts.
pm_guard='__prison02_02PM05_guard_ep04';aa,zz=points[pm_guard];pgsrc=orig[aa:zz].decode()
pgevents=[]
for m in re.finditer(r'(?m)^@@(if|else|endif|call)(\{[^\n]*\})?$',pgsrc):
 pgevents.append({'after_source_block':len(list(pattern.finditer(pgsrc[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
expected_condition={'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'}
assert [x['command'] for x in pgevents]==['if','call','else','call','endif']
assert all(x['after_source_block']==96 for x in pgevents)
assert pgevents[0]['data']==expected_condition
assert pgevents[1]['data']=={'id':pm_guard+'_Giulio_ON','clearAfter':False}
assert pgevents[3]['data']=={'id':pm_guard+'_Giulio_OFF','clearAfter':False}
conditional_calls=[{'section':pm_guard,'after_source_block':96,'condition':expected_condition,'then_call':pm_guard+'_Giulio_ON','else_call':pm_guard+'_Giulio_OFF','resume_block':97}]
(MAT/'conditional_calls.json').write_text(json.dumps(conditional_calls,ensure_ascii=False,indent=2))
key=UI_KEYS[3];aa,zz=points[key];src=orig[aa:zz].decode()
assert visible_choices(new_scenes[key],{})==[(CHOICE_MAP[label],call) for label,call in visible_choices(src,{})]
assert all('disabled' not in d for cmd,d in get_commands(new_scenes[key]) if cmd=='selectlabel')
assert ('select',{'leading':8}) in get_commands(new_scenes[key])
(MAT/'day2_pm_menu_availability.json').write_text(json.dumps([{'label':label,'call':call} for label,call in visible_choices(new_scenes[key],{})],ensure_ascii=False,indent=2))
# All four branch controllers return to Night01; Simon additionally updates luck.
for k in ['simon','prisoner','cr5','guard']:
 key={'simon':'__prison02_02PM02_simon_ep01_CTRL','prisoner':'__prison02_02PM03_prisoner_ep01_CTRL','cr5':'__prison02_02PM04_cr5_ep01_CTRL','guard':'__prison02_02PM05_guard_ep04_CTRL'}[k]
 aa,zz=points[key];commands=get_commands(orig[aa:zz].decode());calls=[d['id'] for c,d in commands if c=='call']
 assert key not in new_scenes
 assert calls==[key.removesuffix('_CTRL')]+(['__LuckyProcess'] if k=='simon' else [])+['__prison02_03Night01_CTRL']
 if k=='simon':
  assert any(c=='params' and d.get('parameter',{}).get('LuckyPoint')=='+10' for c,d in commands)
  assert any(c=='params' and d.get('parameter',{}).get('Flag_P_Simon_01')=='=1' for c,d in commands)
# Preserve all previously modified sections, including any UI-only sections.
previous_files=list(Path('LuckyDog_RU_patch_021/materials').glob('*_ru_script.txt'))
assert len(previous_files)==118
for p in previous_files:
 key='__'+p.name.removesuffix('_ru_script.txt')
 assert new_scenes[key].encode('utf8')==p.read_bytes(),('Changed previous section',key)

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
report={'patch':'022','cumulative':True,'scene_statistics':scene_stats,'total_source_blocks':sum(s['source_blocks'] for s in scene_stats),'new_source_blocks':214,'new_voiced_blocks':65,'revision_of':'021','total_screens':sum(s['translated_screens'] for s in scene_stats),'all_scene_ranges_verified':len(points),'untouched_sections_verified':len(points)-len(new_scenes),'all_previous_sections_match_021_exactly':True,'reading_order_derived_from_source_calls':True,'original_voice_sequence_preserved':True,'original_non_message_commands_preserved_except_choice_labels':True,'control_flow_and_nontext_fields_preserved':True,'localized_ui_sections':UI_KEYS,'second_menu_all_8_flag_combinations_verified':True,'day2_menu_both_giulio_states_verified':True,'shared_scene_call_order_and_luck_commands_preserved':True,'day2_guard_both_text_states_preserved':True,'day2_giulio_shared_reuse_not_counted_twice':True,'day2_pm_conditional_calls':conditional_calls,'conditional_text_blocks':conditional_blocks,'localized_choices':ui_choices,'ui_source_exactly_reconstructed':True,'modified_sections':len(new_scenes),'source_structure_exactly_reconstructed':True,'unvoiced_dialogue_continuations_preserve_metadata':True,'named_dialogue_continuations':named_continuations,'luchino_italian_retained':['Maestro','Cazzo','cavolo','Fanculo'],'voiced_blocks_split':0,'max_lines_per_screen':3,'layout_surrogate_font':'DejaVu Serif 24px; game font not independently identified','max_line_width_surrogate_px':max(r[7] for r in audit),'max_line_characters':max(r[6] for r in audit),'runtime_tested_022':False,'narration_limit_surrogate_px':570,'voice_limits_surrogate_px':[900,900,700],'voice_line_character_cap':None,'max_voiced_width_surrogate_px':max(r[7] for r in audit if r[8]),'max_narration_width_surrogate_px':max(r[7] for r in audit if not r[8]),'roundtrip_bundles_verified':True,'city_spelling':'Дайван','total_voiced_blocks':sum(s['voiced_blocks'] for s in scene_stats),'sha256':{}}
for name in ['scriptdatas','scriptpoints']:
 report['sha256'][name]={'original':hashlib.sha256((SRC/name).read_bytes()).hexdigest(),'patch022':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()}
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
for number in range(1,21):
 order.append(('heading',f'{number:02}'))
 order.extend(walk_section(f'__prison00_prologue{number:02}'))
for number in range(1,4):
 order.append(('chapter',f'День 1 — вступление, часть {number}'))
 order.extend(walk_section(f'__prison01_01AM01_intro{number:02}'))
order.append(('chapter','Первый выбор'))
order.append(('note','Бернардо · Лукино · Иван · Заключённый · Надзиратель. Ниже — пять АЛЬТЕРНАТИВНЫХ веток одного выбора, а не последовательные встречи. Все пять переведены.'))
for key,title in [('__prison01_01AM02_bernardo_ep01','Бернардо'),('__prison01_01AM03_luchino_ep01','Лукино'),('__prison01_01AM05_ivan_ep01','Иван'),('__prison01_01AM04_giulio_ep01','Заключённый'),('__prison01_01AM06_guard_ep01','Надзиратель')]:
 order.append(('chapter','Ветка первого выбора: '+title))
 order.append(('note','Альтернатива в меню после общего вступления. После неё игра переходит к дневному вступлению, а не к следующей ветке этого файла.'))
 order.extend(walk_section(key))
def walk_conditional_section(key):
 previous=None
 for section,bi in walk_section(key):
  if section!=key:
   assert key=='__prison02_01AM06_guard_ep03' and section==key+'_MemPart'
   yield (section,bi);continue
  current=conditional_blocks[key].get(bi,[])
  if current!=previous and (current or previous):
   if not current:note='Далее — общий текст этой сцены.'
   else:
    assert len(current)==1
    cond=current[0];q=cond['condition']['query'];assert cond['condition']['type']=='or'
    titles=[]
    for clause in q:
     assert clause['exp']=='==' and str(clause['value'])=='1'
     titles.append((dict(zip(FLAGS,['Бернардо','Лукино','Иван']))|{'TextControl_Bernardo_EP03':'Бернардо (флаг разговора о коррупции)','Flag_P_Giulio_01':'Джулио (флаг знакомства)','TextControl_CellBlockReview':'осмотр камерного корпуса'})[clause['name']])
    names=' или '.join(titles)
    note=('Условный вариант: ранее выбран '+names+'.') if cond['then_branch'] else ('Альтернативный вариант: ранее НЕ выбран ни один из вариантов — '+names+'.')
   if key=='__prison02_01AM06_guard_ep03' and current:
    note=('Условный вариант: флаг разговора с Бернардо о коррупции TextControl_Bernardo_EP03 = 1.' if current[0]['then_branch'] else 'Альтернативный вариант: флаг разговора с Бернардо о коррупции TextControl_Bernardo_EP03 не равен 1.')
   if key=='__prison03_01AM03' and current:
    note=('Условный вариант: Джан уже знаком с Джулио (Flag_P_Giulio_01 = 1); исходные блоки 18–19.' if current[0]['then_branch'] else 'Альтернативный вариант: Джан ещё не знаком с Джулио (Flag_P_Giulio_01 не равен 1); исходные блоки 20–21. В игре показывается только один вариант.')
   if key=='__prison03_02PM02_cellblock_hallman_ep01_01' and current:
    note=('Повторный осмотр: TextControl_CellBlockReview = 1; исходный блок 15.' if current[0]['then_branch'] else ('Первый осмотр: TextControl_CellBlockReview не равен 1; исходные блоки 16–19. В игре это альтернатива блоку 15.' if bi==16 else 'Только при первом осмотре: исходные блоки 22–23. Затем исходная команда отмечает корпус как осмотренный.'))
   if key=='__prison04_01AM03_cellblock_simon_ep02' and current:
    note='Только при первом осмотре камерного корпуса: исходные блоки 4–6. После блока 6 устанавливается TextControl_CellBlockReview = 1. При повторном осмотре эта вставка пропускается.'
   if key=='__prison04_01AM04_cellblock_baksi_ep01' and current:
    note=('Повторный осмотр корпуса: TextControl_CellBlockReview = 1; исходный блок 8.' if current[0]['then_branch'] else 'Первый осмотр корпуса: исходные блоки 9–12 вместо блока 8. После блока 12 устанавливается TextControl_CellBlockReview = 1.')
   yield ('note',note)
  yield (section,bi);previous=current
order.append(('chapter','День 1 — перед вторым выбором'))
order.append(('note','Эта сцена содержит условные вставки. Они зависят от первого выбора; в одном прохождении показываются не все приведённые ниже абзацы.'))
order.extend(walk_conditional_section('__prison01_02PM01_intro'))
order.append(('chapter','Второй выбор'))
order.append(('note','Бернардо и Лукино доступны, только если их не выбирали в первый раз. Иван доступен, только если его уже выбирали. Заключённый и надзиратель доступны независимо от первого выбора. В этом меню теперь переведены все пять возможных веток.'))
for key,title in [('__prison01_02PM02_bernardo_ep02','Бернардо'),('__prison01_02PM03_luchino_ep02','Лукино'),('__prison01_02PM05_ivan_ep02','Иван'),('__prison01_02PM04_giulio_ep02','Заключённый'),('__prison01_02PM06_guard_ep02','Надзиратель')]:
 order.append(('chapter','Ветка второго выбора: '+title))
 order.append(('note','Альтернатива второго меню. После встречи игра переходит к общей ночной сцене, а не к следующей ветке в этом файле. Условные варианты текста, где они есть, отмечены отдельно.'))
 order.extend(walk_conditional_section(key) if key in conditional_blocks else walk_section(key))
 if key=='__prison01_02PM04_giulio_ep02':
  order.append(('note','Продолжение той же встречи — общая часть сценария.'))
  order.extend(walk_section('__prison01_02PM04_giulio_ep02_subcommonpart'))
order.append(('chapter','День 1 — ночь'))
order.append(('note','Общее продолжение после любой ветки второго выбора.'))
order.extend(walk_section('__prison01_03Night'))
order.append(('chapter','День 2 — утреннее вступление'))
order.extend(walk_section('__prison02_01AM01_intro'))
order.append(('chapter','День 2 — первый выбор'))
order.append(('note','Бернардо · Лукино · Иван · Надзиратель, а также Джулио ИЛИ Заключённый. Если Джан уже познакомился с Джулио, доступна именная ветка; иначе — отдельная ветка неизвестного заключённого. Порядок пунктов следует исходнику. Теперь переведены все варианты этого меню, включая обе разные встречи с Джулио. Ниже — альтернативы, а не последовательные встречи.'))
order.append(('chapter','День 2 — ветка Бернардо'))
order.append(('note','После встречи — переведённое дневное вступление второго дня, ниже в этом файле.'))
order.extend(walk_section('__prison02_01AM02_bernardo_ep03'))
# The epXX route REUSES day1's common part; do not double-count/retranslate it.
for key,title in [('__prison02_01AM03_luchino_ep03','Лукино'),('__prison02_01AM04_giulio_ep03','Джулио — уже знакомы'),('__prison02_01AM05_ivan_ep03','Иван'),('__prison02_01AM04_giulio_epxx','Заключённый — первое знакомство'),('__prison02_01AM06_guard_ep03','Надзиратель')]:
 order.append(('chapter','День 2 — ветка '+title))
 order.append(('note','Альтернатива утреннего меню второго дня. После завершения всей встречи — переведённое дневное вступление ниже в этом файле.'))
 if key=='__prison02_01AM06_guard_ep03':
  order.append(('note','Блоки 26 и 27–29 — варианты IF/ELSE, не последовательные мысли. После блока 31 игра показывает отдельную сцену Брукса и Нормана; это не подслушанный Джаном разговор.'))
 order.extend(walk_conditional_section(key) if key in conditional_blocks else walk_section(key))
 if key=='__prison02_01AM04_giulio_epxx':
  order.append(('note','Далее игра вызывает уже переведённую [общую часть знакомства с Джулио](#ветка-второго-выбора-заключённый): в разделе «Ветка второго выбора: Заключённый» читайте 63 блока после пометки «Продолжение той же встречи — общая часть сценария». Это продолжение ТОГО ЖЕ знакомства, а не повторная встреча. Здесь текст не дублируется; он побайтно сохранён из 012. После общей части идут исходный расчёт удачи и дневное вступление дня 2, а не ночь дня 1.'))
reading_references=[{'after_scene':'__prison02_01AM04_giulio_epxx','after_block':21,'reuse_scene':'__prison01_02PM04_giulio_ep02_subcommonpart','source_blocks':63,'rendering':'explicit_reference_to_existing_text','next_control':'__prison02_02PM01_intro_CTRL'}]
(MAT/'reading_references.json').write_text(json.dumps(reading_references,ensure_ascii=False,indent=2))
# Verify the bounded controller and its helper rather than walking into untranslated PM.
key='__prison02_01AM04_giulio_epxx_CTRL';aa,zz=points[key];cmds=get_commands(orig[aa:zz].decode())
assert key not in new_scenes
assert [d['id'] for c,d in cmds if c=='call']==['__prison02_01AM04_giulio_epxx','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison02_02PM01_intro_CTRL']
assert any(c=='params' and d.get('parameter',{}).get('LuckyPoint')=='+10' for c,d in cmds)
assert any(c=='params' and d.get('parameter',{}).get('Flag_P_Giulio_01')=='=1' for c,d in cmds)
key='__prison01_02PM04_giulio_ep02_subcommonpart_CTRL';aa,zz=points[key]
assert [d['id'] for c,d in get_commands(orig[aa:zz].decode()) if c=='call']==['__prison01_02PM04_giulio_ep02_subcommonpart']
order.append(('chapter','День 2 — перед вторым выбором'))
order.extend(walk_section('__prison02_02PM01_intro'))
order.append(('chapter','День 2 — второй выбор'))
order.append(('note','Старик Саймон · Заключённый · Заключённые CR:5 · Надзиратель. Четыре альтернативные ветки; все переведены. После любой из них игра переходит к общей ночной сцене второго дня, которая теперь переведена, а не к следующей встрече в этом файле.'))
def walk_pm_guard():
 key=pm_guard;aa,zz=points[key];src=orig[aa:zz].decode();events=[];stack=[]
 for bi,m in enumerate(pattern.finditer(src),1):events.append((m.start(),'block',bi))
 for m in re.finditer(r'(?m)^@@(if|else|endif|call)(\{[^\n]*\})?$',src):events.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 for _,cmd,d in sorted(events):
  if cmd=='block':
   assert not stack
   yield (key,d)
  elif cmd=='if':
   assert d==expected_condition and not stack;stack.append(True)
  elif cmd=='else':assert stack==[True];stack[-1]=False
  elif cmd=='endif':
   assert stack==[False];stack.pop()
   yield ('note','Далее — общий текст встречи, после одного из двух вариантов (основной блок 97).')
  elif cmd=='call':
   assert len(stack)==1
   expected=pm_guard+('_Giulio_ON' if stack[0] else '_Giulio_OFF')
   assert d['id']==expected
   yield ('note','Условная вставка после основного блока 96: Джан уже знаком с Джулио (Flag_P_Giulio_01 = 1).' if stack[0] else 'Альтернативная вставка в том же месте: Джан ещё не знаком с Джулио (Flag_P_Giulio_01 не равен 1). В игре показывается только одна вставка, не обе подряд.')
   yield from walk_section(expected)
 assert not stack
for key,title in [('__prison02_02PM02_simon_ep01','Старик Саймон'),('__prison02_02PM03_prisoner_ep01','Заключённый'),('__prison02_02PM04_cr5_ep01','Заключённые CR:5'),(pm_guard,'Надзиратель')]:
 order.append(('chapter','День 2 — дневная ветка: '+title))
 order.append(('note','Альтернатива второго меню дня 2. После неё — общая ночная сцена, приведённая ниже.'))
 order.extend(walk_pm_guard() if key==pm_guard else walk_section(key))
# Previous release linear sequence; append the bounded day3 continuation below.
new_linear=['__prison02_03Night01','__prison02_03Night02','__prison02_03Night03','__prison03_01AM01','__prison03_01AM02','__prison03_01AM03','__prison03_01AM04']
nexts=new_linear[1:]+['__prison03_01AM05']
linear_transitions=[]
for key,nextkey in zip(new_linear,nexts):
 ctrl=key+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 calls=[d for c,d in cmds if c=='call']
 assert calls==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nextkey+'_CTRL'}]
 linear_transitions.append({'scene':key,'next':nextkey,'control_unchanged':True})
 title=('День 2 — ночь, часть '+key[-2:].lstrip('0')) if key.startswith('__prison02_') else ('День 3 — утро, часть '+key[-2:].lstrip('0'))
 order.append(('chapter',title))
 if key=='__prison02_03Night01':order.append(('note','Общее продолжение после любой дневной ветки второго дня. Далее — последовательные сцены, не альтернативы.'))
 if key=='__prison02_03Night02':order.append(('note','Смена точки зрения: события вне камеры Джана. Они не являются его личными наблюдениями.'))
 if key=='__prison03_01AM03':order.append(('note','Текст о Джулио зависит от знакомства с ним Джана. Два варианта помечены отдельно; не читать их как последовательные мысли.'))
 order.extend(walk_conditional_section(key) if key in conditional_blocks else walk_section(key))
# Keep the exact previous transition audit as a separate historical artifact.
shutil.copy('LuckyDog_RU_patch_021/materials/linear_transitions_015.json',MAT/'linear_transitions_015.json')
assert json.loads((MAT/'linear_transitions_015.json').read_text())==linear_transitions
am_new=[f'__prison03_01AM{i:02}' for i in range(5,9)]
pm='__prison03_02PM01_'
known=pm+'intro02_01_giulio';unknown=pm+'intro02_02_nogiulio'
linear016=[]
def check_linear016(key,nxt):
 ctrl=key+'_CTRL';aa,zz=points[ctrl]
 assert ctrl not in new_scenes
 cmds=get_commands(orig[aa:zz].decode())
 assert not any(c in ('if','else','endif') for c,d in cmds)
 assert [d for c,d in cmds if c=='call']==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 linear016.append({'scene':key,'next':nxt,'control_unchanged':True})
for key,nxt in zip(am_new,am_new[1:]+[pm+'intro01']):
 check_linear016(key,nxt)
 order.append(('chapter','День 3 — утро, часть '+key[-2:].lstrip('0')))
 order.extend(walk_section(key))
order.append(('chapter','День 3 — день: вступление, часть 1'))
order.extend(walk_section(pm+'intro01'))
branch_ctrl=pm+'intro01_CTRL';aa,zz=points[branch_ctrl]
cmds=get_commands(orig[aa:zz].decode());branchcmd=[(c,d) for c,d in cmds if c!='params']
assert branch_ctrl not in new_scenes
assert branchcmd==[('call',{'clearAfter':False,'id':pm+'intro01'}),('if',expected_condition),('call',{'id':known+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':unknown+'_CTRL','clearAfter':True}),('endif',{})]
assert type(branchcmd[1][1]['query'][0]['value']) is int
check_linear016(known,pm+'intro03')
ctrl=unknown+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
assert ctrl not in new_scenes
assert cmds==[('params',{'randomFlg':False,'parameter':{'DebugIDView':'prison03_02PM01_intro02_02_nogiulio'},'global':False}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'-10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':False,'id':unknown}),('call',{'clearAfter':True,'id':pm+'intro03_CTRL'})]
assert '__LuckyProcess' not in new_scenes
for key in am_new+[pm+'intro01',known,unknown,pm+'intro03',pm+'intro04']:
 aa,zz=points[key]
 assert not any(c in ('call','if','else','endif','params','select','selectlabel') for c,d in get_commands(orig[aa:zz].decode()))
for key,title,note in [(known,'Джан уже знаком с Джулио','Flag_P_Giulio_01 = 1. Первый вариант сцены появления Джулио.'),(unknown,'Джан ещё не знаком с Джулио','Flag_P_Giulio_01 не равен 1. Альтернатива предыдущей сцене, не её продолжение. Перед ней исходный контроллер задаёт LuckyPoint = "-10" и вызывает __LuckyProcess. Логика не менялась.')]:
 order.append(('chapter','День 3 — появление Джулио: '+title))
 order.append(('note',note+' В игре показывается только один из этих двух вариантов. После него — общее вступление, часть 3.'))
 order.extend(walk_section(key))
for num in (3,4):
 key=pm+f'intro{num:02}';check_linear016(key,pm+f'intro{num+1:02}')
 order.append(('chapter',f'День 3 — день: вступление, часть {num}'))
 if num==3:order.append(('note','Общее продолжение после любого из двух вариантов появления Джулио. Приведено один раз.'))
 order.extend(walk_section(key))

(MAT/'linear_transitions_016.json').write_text(json.dumps(linear016,ensure_ascii=False,indent=2))
branch_record={'section':branch_ctrl,'after_scene':pm+'intro01','condition':expected_condition,'then_control':known+'_CTRL','else_control':unknown+'_CTRL','else_luck_parameter':'-10','else_luck_helper':'__LuckyProcess','luck_before_scene':unknown,'common_next_control':pm+'intro03_CTRL','stop_before_control':pm+'intro05_CTRL','controls_and_helper_unchanged':True}
(MAT/'day3_pm_branch_016.json').write_text(json.dumps(branch_record,ensure_ascii=False,indent=2))
report.update({'day3_pm_branch':branch_record,'day3_pm_both_giulio_states_verified':True,'day3_am_complete':True,'new_linear_transitions':linear016})
# Release017: six sequential parts, with MemPart at the end of intro06.
linear017=[]
mem=pm+'intro06_MemPart'
for num in range(5,11):
 key=pm+f'intro{num:02}';nxt=pm+f'intro{num+1:02}';ctrl=key+'_CTRL'
 aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 assert [d for c,d in cmds if c=='call']==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 assert not any(c in ('if','else','endif','select','selectlabel') for c,d in cmds)
 linear017.append({'scene':key,'next':nxt,'control_unchanged':True})
 aa,zz=points[key];src=orig[aa:zz].decode()
 control=[(c,d) for c,d in get_commands(src) if c in ('params','call','if','else','endif','select','selectlabel')]
 if num==6:
  assert control==[('params',{'randomFlg':False,'global':False,'parameter':{'StandardPlay':'=1'}}),('call',{'clearAfter':False,'id':mem})]
  for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',src):
   assert len(list(pattern.finditer(src[:m.start()])))==45
 else:assert not control
 order.append(('chapter',f'День 3 — день: вступление, часть {num}'))
 for item in walk_section(key):
  if item==(mem,1):order.append(('note','Вложенный MemPart: непосредственное продолжение разговора, не флешбэк. В игре этот фрагмент также доступен для повторного просмотра.'))
  if item==(pm+'intro08',20):order.append(('note','Смена точки зрения: Джулио после ухода остальных. Этот короткий фрагмент не является наблюдением или знанием Джана.'))
  order.append(item)
aa,zz=points[mem];src=orig[aa:zz].decode();mode_events=[]
for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',src):
 mode_events.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
mode_condition={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
assert mode_events==[{'after_source_block':bi,'command':cmd,'data':mode_condition if cmd=='if' else {}} for bi in (0,41) for cmd in ('if','else','endif')]
assert all(type(x['data']['query'][0]['value']) is int for x in mode_events if x['command']=='if')
assert not any(c in ('call','params','select','selectlabel') for c,d in get_commands(src))
mem_record={'caller':pm+'intro06','after_source_block':45,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem},'source_blocks':41,'mode_events':mode_events,'text_identical_in_both_modes':True,'next_scene':pm+'intro07','replay_is_not_narrative_flashback':True}
(MAT/'linear_transitions_017.json').write_text(json.dumps(linear017,ensure_ascii=False,indent=2))
(MAT/'mempart_017.json').write_text(json.dumps(mem_record,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_016':linear016,'new_linear_transitions':linear017,'new_mempart':mem_record,'mempart_normal_and_replay_commands_preserved':True})

# Release018: finish the introduction; two of the three new menu branches.
intro11=pm+'intro11';intro12=pm+'intro12';mem18=intro12+'_MemPart'
cell='__prison03_02PM02_cellblock_hallman_ep01_01';cell2=cell[:-2]+'02'
wood='__prison03_02PM03_woodwork_ep01';scrap='__prison03_02PM04_scrapyard_ep01_01';night='__prison03_03Night01'
linear018=[]
for key,nxt in [(intro11,intro12),(cell,cell2),(cell2,night),(wood,night)]:
 ctrl=key+'_CTRL';aa,zz=points[ctrl]
 assert ctrl not in new_scenes
 assert [d for c,d in get_commands(orig[aa:zz].decode()) if c=='call']==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 linear018.append({'scene':key,'next':nxt,'control_unchanged':True})
menu18=UI_KEYS[4];aa,zz=points[menu18];cmds=get_commands(orig[aa:zz].decode())
assert [d for c,d in cmds if c=='call']==[{'clearAfter':False,'id':intro12}]
assert [d for c,d in cmds if c=='select']==[{}]
assert all(set(d)=={'label','call'} for c,d in cmds if c=='selectlabel')
assert visible_choices(new_scenes[menu18],{})==[(CHOICE_MAP[d['label']],d['call']) for c,d in cmds if c=='selectlabel']
choices18=[x for x in ui_choices if x['section']==menu18]
assert [x['call'] for x in choices18]==[cell+'_CTRL',wood+'_CTRL',scrap+'_CTRL']
assert [x['branch_translated_022'] for x in choices18]==[True,True,True]
(MAT/'day3_menu_availability.json').write_text(json.dumps(choices18,ensure_ascii=False,indent=2))
aa,zz=points[intro12];src=orig[aa:zz].decode();control=[]
for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',src):
 control.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2])})
assert control==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}},{'after_source_block':0,'command':'call','data':{'clearAfter':False,'id':mem18}},{'after_source_block':16,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
aa,zz=points[mem18];src=orig[aa:zz].decode();mode18=[]
for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',src):
 mode18.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
assert mode18==[{'after_source_block':bi,'command':c,'data':mode_condition if c=='if' else {}} for bi in (0,18) for c in ('if','else','endif')]
mem_record18={'caller':intro12,'after_source_block':0,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem18},'source_blocks':18,'mode_events':mode18,'text_identical_in_both_modes':True,'resume_caller_block':1,'caller_control_events':control}
(MAT/'mempart_018.json').write_text(json.dumps(mem_record18,ensure_ascii=False,indent=2))
aa,zz=points[wood];src=orig[aa:zz].decode();gate=[]
for m in re.finditer(r'(?m)^@@(params|if|else|endif|call)(\{[^\n]*\})?$',src):
 gate.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
assert all(e['after_source_block']==41 for e in gate)
assert [e['command'] for e in gate]==['params','if','params','params','params','call','endif']
assert gate[0]['data']=={'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}
assert gate[1]['data']=={'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}
assert type(gate[1]['data']['query'][0]['value']) is str
assert gate[2]['data']=={'parameter':{'Flag_P_Lynch_01':'=1'},'global':False}
assert gate[3]['data']=={'randomFlg':False,'global':False,'parameter':{'Memo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01':'‐${DayPrison}${ActionPrison}木工作業場：構成員への通達'}}
assert gate[4]['data']=={'global':False,'randomFlg':False,'parameter':{'LuckyPoint':'+10'}}
assert gate[5]['data']=={'id':'__LuckyProcess','clearAfter':False}
assert '__LuckyProcess' not in new_scenes
(MAT/'random_gate_018.json').write_text(json.dumps({'section':wood,'events':gate,'affects_text':False,'rng_distribution_not_assumed':True,'helper_unchanged':True},ensure_ascii=False,indent=2))
order.append(('chapter','День 3 — день: вступление, часть 11'));order.extend(walk_section(intro11))
order.append(('chapter','День 3 — день: вступление, часть 12'))
order.append(('note','Вложенный MemPart идёт перед первым блоком основного тела части 12. Это продолжение текущей сцены, не флешбэк.'))
order.extend(walk_section(intro12))
order.append(('chapter','День 3 — выбор места работы'))
order.append(('note','Камерный корпус · Столярная мастерская · Свалка металлолома. Три АЛЬТЕРНАТИВНЫЕ ветки одного выбора, не последовательные посещения. Все три переведены. После любой ветки — общая ночь третьего дня; ниже она приведена один раз.'))
order.append(('chapter','День 3 — ветка: Камерный корпус'))
order.append(('note','Текст начала зависит от предыдущего осмотра корпуса. Условные варианты помечены; это не повтор одного действия.'))
order.extend(walk_conditional_section(cell));order.extend(walk_section(cell2))
order.append(('chapter','День 3 — ветка: Столярная мастерская'))
order.append(('note','Альтернатива камерному корпусу, не продолжение той встречи. Внутреннее случайное условие влияет на флаг и удачу, но весь диалог общий.'))
# Do not recursively walk the luck helper as though it were narrative.
order.extend((wood,i) for i in range(1,len(translations[wood])+1))
order.append(('chapter','День 3 — ветка: Свалка металлолома'))
order.append(('note','Третья альтернатива того же выбора, не продолжение мастерской. После обеих частей — общая ночь. Команды флага и удачи сохранены отдельно от диалога.'))
order.extend(walk_section(scrap));order.extend(walk_section(scrap[:-2]+'02'))
for num in range(1,5):
 order.append(('chapter',f'День 3 — ночь, часть {num}'))
 if num==1:order.append(('note','Общий фрагмент после любой рабочей ветки, а не только после свалки.'))
 if num==2:order.append(('note','Смена точки зрения: кабинет начальника тюрьмы. Джан не присутствует при этом разговоре.'))
 order.extend(walk_section('__prison03_03Night'+f'{num:02}'))
# The historical019 reading boundary is extended below with day4 morning.
(MAT/'linear_transitions_018.json').write_text(json.dumps(linear018,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_017':linear017,'new_linear_transitions':linear018,'prior_mempart_017':mem_record,'new_mempart':mem_record18,'day3_new_menu':choices18,'day3_cell_review_condition_preserved':True,'woodwork_random_gate':gate,'woodwork_probability_not_claimed':True,'day3_pm_intro_complete':True})

# Release019: complete scrapyard, then the common night and the day4 boundary.
scrap2=scrap[:-2]+'02';nights=['__prison03_03Night'+f'{i:02}' for i in range(1,5)]
day4='__prison04_01AM01_intro01'
linear019=[]
for key,nxt in [(scrap,scrap2),(scrap2,night)]+list(zip(nights,nights[1:]+[day4])):
 ctrl=key+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 expected=[{'clearAfter':False,'id':key}]+([{'clearAfter':False,'id':'__LuckyProcess'}] if key==scrap2 else [])+[{'clearAfter':True,'id':nxt+'_CTRL'}]
 assert [d for c,d in cmds if c=='call']==expected
 assert not any(c in ('if','else','endif','select','selectlabel') for c,d in cmds)
 linear019.append({'scene':key,'next':nxt,'control_unchanged':True})
 aa,zz=points[key];text=orig[aa:zz].decode();events=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  events.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 if key==scrap2:journal19=events;assert len(events)==1 and events[0]['command']=='params' and events[0]['after_source_block']==50
 else:assert not events
ctrl=scrap2+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
assert cmds==[
 ('params',{'randomFlg':False,'parameter':{'DebugIDView':scrap2[2:]},'global':False}),
 ('params',{'randomFlg':False,'parameter':{'Flag_P_Lynch_01':'=1'},'global':False}),
 ('call',{'clearAfter':False,'id':scrap2}),
 ('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),
 ('call',{'clearAfter':False,'id':'__LuckyProcess'}),
 ('call',{'clearAfter':True,'id':night+'_CTRL'})]
luck19={'controller':ctrl,'commands':[{'command':c,'data':d} for c,d in cmds],'body_journal_events':journal19,'flag_before_body':True,'luck_request_after_body':True,'helper_unchanged':True,'helper_execution_not_simulated':True}
all_day3={k for k,(a,z) in points.items() if k.startswith('__prison03_') and pattern.search(orig[a:z].decode())}
assert all_day3=={k for k in translations if k.startswith('__prison03_')}
assert sum(len(translations[k]) for k in all_day3)==1268
assert day4 in new_scenes and day4+'_CTRL' not in new_scenes
coverage19={'prefix':'__prison03_','sections':sorted(all_day3),'source_blocks':1268,'all_text_sections_translated':True,'next_untranslated_control':day4+'_CTRL','includes_all_alternatives':True}
for name,data in [('linear_transitions_019',linear019),('scrapyard_luck_019',luck19),('day3_coverage_019',coverage19)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_018':linear018,'new_linear_transitions':linear019,'prior_mempart_018':report.pop('new_mempart'),'scrapyard_luck':luck19,'day3_coverage':coverage19,'day3_complete':True,'day3_all_work_branches_translated':True})


# Release020: complete day4 morning, preserving a conditional destination controller.
am4='__prison04_01AM';i401=am4+'01_intro01';i402=am4+'01_intro02'
c401=am4+'02_canteen_ep01_01';c402=c401[:-2]+'02';c403=c401[:-2]+'03'
simon4=am4+'03_cellblock_simon_ep02';baksi4=am4+'04_cellblock_baksi_ep01';scrap4=am4+'05_scrapyard_ep02'
menu20=i402+'_CTRL';sub20=menu20+'_SUB';pm4='__prison04_02PM01_intro_CTRL'
all_am4={k for k,(a,z) in points.items() if k.startswith(am4) and pattern.search(orig[a:z].decode())}
assert all_am4=={'__'+k for k in NEW020}
assert sum(len(translations[k]) for k in all_am4)==276
assert pm4 not in new_scenes and pm4.removesuffix('_CTRL') not in new_scenes
edges20=[(i401,i402),(c401,c402),(c402,c403),(c403,pm4.removesuffix('_CTRL')),(simon4,pm4.removesuffix('_CTRL')),(baksi4,pm4.removesuffix('_CTRL')),(scrap4,pm4.removesuffix('_CTRL'))]
linear20=[];controllers20={}
for key,nxt in edges20:
 ctrl=key+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 flagluck={c403:('Flag_P_Gonzalez_01','-20'),simon4:('Flag_P_Simon_01','+10')}.get(key)
 expected=[('params',{'randomFlg':False,'parameter':{'DebugIDView':key[2:]},'global':False})]
 if flagluck:expected.append(('params',{'randomFlg':False,'parameter':{flagluck[0]:'=1'},'global':False}))
 expected.append(('call',{'clearAfter':False,'id':key}))
 if flagluck:expected.extend([('params',{'randomFlg':False,'parameter':{'LuckyPoint':flagluck[1]},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'})])
 expected.append(('call',{'clearAfter':True,'id':nxt+'_CTRL'}))
 assert cmds==expected,(ctrl,cmds)
 controllers20[ctrl]=[{'command':c,'data':d} for c,d in cmds]
 linear20.append({'scene':key,'next':nxt,'control_unchanged':True})
aa,zz=points[sub20];subcmd=get_commands(orig[aa:zz].decode())
simoncond={'query':[{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'or'}
assert subcmd==[('if',simoncond),('call',{'id':baksi4+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':simon4+'_CTRL','clearAfter':True}),('endif',{})]
assert sub20 not in new_scenes
menucmd=get_commands(new_scenes[menu20]);choices20=[x for x in ui_choices if x['section']==menu20]
assert [d for c,d in menucmd if c=='select']==[{}]
assert [d for c,d in menucmd if c=='call']==[{'clearAfter':False,'id':i402}]
assert [d for c,d in menucmd if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',c401+'_CTRL'),('Камерный корпус',sub20),('Свалка металлолома',scrap4+'_CTRL')]]
assert all(x['branch_translated_022'] for x in choices20)
menu20record={'section':menu20,'choices':choices20,'conditional_destination':{'section':sub20,'condition':simoncond,'then_call':baksi4+'_CTRL','else_call':simon4+'_CTRL','unchanged':True},'all_routes_translated':True}
body20={}
for key in sorted(all_am4):
 aa,zz=points[key];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body20[key]=ev
assert body20[i401]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'４日目／'},'global':False}}]
assert body20[i402]==[{'after_source_block':32,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
assert not body20[c401] and not body20[c402] and not body20[scrap4]
assert [(e['after_source_block'],e['command']) for e in body20[c403]]==[(10,'params')]
assert [(e['after_source_block'],e['command']) for e in body20[simon4]]==[(3,'if'),(3,'else'),(6,'params'),(6,'endif'),(22,'params')]
assert [(e['after_source_block'],e['command']) for e in body20[baksi4]]==[(7,'if'),(8,'else'),(12,'params'),(12,'endif')]
coverage20={'prefix':am4,'sections':sorted(all_am4),'source_blocks':276,'all_text_sections_translated':True,'stop_before_control':pm4,'includes_all_alternatives':True}
logic20={'controllers':controllers20,'body_control_events':body20,'luck_helper_unchanged':True,'luck_helper_not_executed':True}
for name,data in [('linear_transitions_020',linear20),('day4_am_menu_020',menu20record),('day4_am_logic_020',logic20),('day4_am_coverage_020',coverage20)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
# Identical source passages in the distinct day2/day4 Simon scenes use identical RU.
reuse20=[{'scene':simon4,'source_block':n,'matches_scene':'__prison02_02PM02_simon_ep01','matches_block':o} for n,o in [(1,7),(2,8),(3,9),(4,10),(5,11),(7,13),(10,16),(11,17),(15,20),(17,22)]]
for e in reuse20:
 a=(e['scene'],e['source_block']);b=(e['matches_scene'],e['matches_block'])
 assert re.sub(r'\s','',lookup[a][4])==re.sub(r'\s','',lookup[b][4])
 assert translations[a[0]][a[1]-1]==translations[b[0]][b[1]-1]
(MAT/'text_reuse_020.json').write_text(json.dumps(reuse20,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_019':linear019,'new_linear_transitions':linear20,'day4_am_complete':True,'day4_am_menu':menu20record,'day4_am_logic':logic20,'day4_am_coverage':coverage20})
for key,title in [(i401,'часть 1'),(i402,'часть 2')]:
 order.append(('chapter','День 4 — утреннее вступление, '+title));order.extend(walk_section(key))
order.append(('chapter','День 4 — утренний выбор'))
order.append(('note','Столовая · Камерный корпус · Свалка металлолома. Это три альтернативы, не последовательные посещения. В камерном корпусе встреча зависит от Flag_P_Simon_01. Все четыре возможные встречи переведены; после каждой — дневное вступление.'))
order.append(('chapter','День 4 — утренняя ветка: Столовая'))
for key in (c401,c402,c403):order.extend(walk_section(key))
order.append(('chapter','День 4 — утренняя ветка: Камерный корпус — Саймон'))
order.append(('note','Пункт «Камерный корпус» при Flag_P_Simon_01 не равном 1. При установленном флаге игра вместо этой встречи выбирает следующую альтернативу, с Бакши. Это условие служебного флага, не утверждение, что Джан вообще впервые знакомится с Саймоном.'))
order.extend(walk_conditional_section(simon4))
order.append(('chapter','День 4 — утренняя ветка: Камерный корпус — Бакши'))
order.append(('note','Альтернатива при Flag_P_Simon_01 = 1. Не продолжение разговора с Саймоном. Условие осмотра корпуса внутри встречи — отдельный флаг.'))
order.extend(walk_conditional_section(baksi4))
order.append(('chapter','День 4 — утренняя ветка: Свалка металлолома'));order.extend(walk_section(scrap4))
# Historical020 boundary; current PM sections follow below.


# Release021: two PM entry variants, common menu, complete canteen branch.
pm21='__prison04_02PM';entry21=pm21+'01_intro';entryctrl21=entry21+'_CTRL'
on21=pm21+'02_on_01';on212=pm21+'02_on_02';off21=pm21+'03_off';common21=pm21+'04_intro02';menu21=common21+'_CTRL';woodsub21=menu21+'_SUB'
can21=pm21+'05_canteen_ep02';canons21=[can21+'_01on_'+f'{i:02}' for i in range(1,5)];canoff21=can21+'_02off';night21='__prison04_03Night_CTRL'
cell21=pm21+'06_cellblock_baksi_ep02_01_CTRL';woodon21=pm21+'07_woodwork_ep02_01on_CTRL';woodoff21=pm21+'07_woodwork_ep02_02off_01_CTRL'
keys21={'__'+k for k in NEW021}
allpm21={k for k,(a,z) in points.items() if k.startswith(pm21) and pattern.search(orig[a:z].decode())}
assert len(allpm21)==15 and sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in allpm21)==528
assert keys21=={on21,on212,off21,common21,can21,*canons21,canoff21}
assert sum(len(translations[k]) for k in keys21)==329
untranslated21=sorted(allpm21-keys21-{'__'+k for k in NEW022});assert not untranslated21 and allpm21<=set(new_scenes)
assert night21 not in new_scenes
assert entry21 not in new_scenes and entryctrl21 not in new_scenes and woodsub21 not in new_scenes
qg21={'query':[{'value':1,'name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'or'}
qs21={'query':[{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'or'}
def source_commands21(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
assert source_commands21(entryctrl21)==[('params',{'randomFlg':False,'parameter':{'DebugIDView':entry21[2:]},'global':False}),('call',{'clearAfter':False,'id':entry21}),('if',qg21),('call',{'id':on21+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':off21+'_CTRL','clearAfter':True}),('endif',{})]
assert source_commands21(woodsub21)==[('if',qs21),('call',{'id':woodon21,'clearAfter':True}),('else',{}),('call',{'id':woodoff21,'clearAfter':True}),('endif',{})]
choices21=[x for x in ui_choices if x['section']==menu21]
assert [x['branch_translated_022'] for x in choices21]==[True,True,True]
assert [d for c,d in get_commands(new_scenes[menu21]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',can21+'_CTRL'),('Камерный корпус',cell21),('Столярная мастерская',woodsub21)]]
assert [d for c,d in get_commands(new_scenes[menu21]) if c=='select']==[{}]
linear21=[{'scene':a,'next_control':z,'control_unchanged':True} for a,z in [(on21,on212+'_CTRL'),(on212,menu21),(off21,menu21)]+list(zip(canons21,[x+'_CTRL' for x in canons21[1:]]+[night21]))+[(canoff21,night21)]]
controllers21={}
for key in [entryctrl21,woodsub21,can21+'_CTRL']+[e['scene']+'_CTRL' for e in linear21]:
 assert key not in new_scenes
 controllers21[key]=[{'command':c,'data':d} for c,d in source_commands21(key)]
for edge in linear21:
 key=edge['scene'];calls=[d for c,d in source_commands21(key+'_CTRL') if c=='call']
 expected=([{'clearAfter':False,'id':'__LuckyProcess'}]*2 if key==canons21[-1] else [])+[{'clearAfter':False,'id':key},{'clearAfter':True,'id':edge['next_control']}]
 assert calls==expected
body21={}
for key in sorted(keys21|{entry21}):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body21[key]=ev
assert body21[entry21]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動２／'},'global':False}}]
for key,bi in [(canons21[0],19),(canons21[1],8),(canons21[2],53),(canoff21,9)]:
 assert [(e['after_source_block'],e['command']) for e in body21[key]]==[(bi,'params')]
assert all(not ev for k,ev in body21.items() if k not in {entry21,canoff21,*canons21[:3]})
logic21={'controllers':controllers21,'body_control_events':body21,'entry_condition':qg21,'canteen_continuation_condition':qg21,'woodwork_condition':qs21,'luck_helper_not_executed':True,'luck_calls_not_combined':True}
coverage21={'translated_text_sections':sorted(keys21),'new_source_blocks':329,'pm_all_source_blocks':528,'pm_all_text_sections':15,'untranslated_text_sections':untranslated21,'canteen_complete':True,'pm_all_branches_complete':True,'night_text_translated':True,'night_control_unchanged':night21}
menu21record={'section':menu21,'choices':choices21,'woodwork_dispatcher':woodsub21,'woodwork_condition':qs21,'then_call':woodon21,'else_call':woodoff21,'all_menu_branches_translated':True}
# Explicit shared prose across mutually exclusive sections; never merge voice slots.
reuse21=[{'scene':off21,'source_block':a,'matches_scene':on21,'matches_block':b} for a,b in [(5,10),(11,13),(13,17),(14,21)]]+ [{'scene':canoff21,'source_block':a,'matches_scene':canons21[0],'matches_block':b} for a,b in [(1,6),(4,8),(7,17),(8,18),(9,19),(10,20)]]
for e in reuse21:
 a=(e['scene'],e['source_block']);b=(e['matches_scene'],e['matches_block'])
 assert re.sub(r'\s','',lookup[a][4])==re.sub(r'\s','',lookup[b][4])
 assert translations[a[0]][a[1]-1]==translations[b[0]][b[1]-1]
for name,data in [('linear_transitions_021',linear21),('day4_pm_logic_021',logic21),('day4_pm_menu_021',menu21record),('day4_pm_coverage_021',coverage21),('text_reuse_021',reuse21)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_020':linear20,'new_linear_transitions':linear21,'day4_pm_intro_complete':True,'day4_pm_canteen_complete':True,'day4_pm_menu':menu21record,'day4_pm_logic':logic21,'day4_pm_coverage':coverage21})
order.append(('chapter','День 4 — дневное вступление: вариант после утренней столовой'))
order.append(('note','Только при Flag_P_Gonzalez_01 = 1. После утреннего контакта с Бобом: размышления Джана, затем отдельная сцена агентов. При другом значении флага весь этот вариант заменяется коротким вступлением ниже.'))
order.extend(walk_section(on21))
order.append(('note','Смена точки зрения: комната свиданий. Джан здесь не присутствует и не получает автоматически сведения этого разговора.'))
order.extend(walk_section(on212))
order.append(('chapter','День 4 — дневное вступление: альтернативный вариант'))
order.append(('note','Flag_P_Gonzalez_01 не равен 1. Это альтернатива предыдущему вступлению, не его продолжение.'))
order.extend(walk_section(off21))
order.append(('chapter','День 4 — дневное вступление: общая часть'));order.extend(walk_section(common21))
order.append(('chapter','День 4 — дневной выбор'))
order.append(('note','Столовая · Камерный корпус · Столярная мастерская. Три альтернативные ветки. Все три переведены; каждая заканчивается общей ночью четвёртого дня.'))
order.append(('chapter','День 4 — дневная ветка: Столовая — общая часть'));order.extend(walk_section(can21))
order.append(('chapter','День 4 — столовая: продолжение после утреннего контакта'))
order.append(('note','Только при Flag_P_Gonzalez_01 = 1. Четыре последовательные части. Другой исход приведён отдельно ниже; он не идёт следом в игровом пути.'))
for k in canons21:order.extend(walk_section(k))
order.append(('chapter','День 4 — столовая: альтернативное продолжение'))
order.append(('note','Flag_P_Gonzalez_01 не равен 1. После общей части столовой игра показывает эти десять блоков вместо четырёх предыдущих частей.'))
order.extend(walk_section(canoff21))

# Release022: the remaining day4 PM branches (cellblock, woodwork) and the common night.
pm22='__prison04_02PM'
cell22a=pm22+'06_cellblock_baksi_ep02_01';cell22b=pm22+'06_cellblock_baksi_ep02_02'
woodon22=pm22+'07_woodwork_ep02_01on'
woodoff22a=pm22+'07_woodwork_ep02_02off_01';woodoff22b=pm22+'07_woodwork_ep02_02off_02'
night22='__prison04_03Night';nightctrl22=night22+'_CTRL'
keys22={'__'+k for k in NEW022}
assert keys22=={cell22a,cell22b,woodon22,woodoff22a,woodoff22b,night22}
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in keys22)==214
assert sum(len(translations[k]) for k in keys22)==214
assert sum(sum(map(len,translations[k])) for k in keys22)==313
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys22)==65
allpm22={k for k,(a,z) in points.items() if k.startswith(pm22) and pattern.search(orig[a:z].decode())}
assert len(allpm22)==15 and allpm22<=set(new_scenes)
assert [x['branch_translated_022'] for x in ui_choices if x['section']==menu21]==[True,True,True]
assert woodsub21 not in new_scenes
def source_commands22(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
def debugid22(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
assert source_commands22(cell22a+'_CTRL')==[debugid22(cell22a),('call',{'clearAfter':False,'id':cell22a}),('call',{'clearAfter':True,'id':cell22b+'_CTRL'})]
assert source_commands22(cell22b+'_CTRL')==[debugid22(cell22b),('call',{'clearAfter':False,'id':cell22b}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(woodon22+'_CTRL')==[debugid22(woodon22),('params',{'randomFlg':False,'parameter':{'Flag_P_Simon_02':'=1'},'global':False}),('call',{'clearAfter':False,'id':woodon22}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(woodoff22a+'_CTRL')==[debugid22(woodoff22a),('call',{'clearAfter':False,'id':woodoff22a}),('call',{'clearAfter':True,'id':woodoff22b+'_CTRL'})]
assert source_commands22(woodoff22b+'_CTRL')==[debugid22(woodoff22b),('call',{'clearAfter':False,'id':woodoff22b}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(nightctrl22)==[debugid22(night22),('call',{'clearAfter':False,'id':night22}),('call',{'clearAfter':True,'id':'__prison05_01AM01_intro_CTRL'})]
for key in [cell22a+'_CTRL',cell22b+'_CTRL',woodon22+'_CTRL',woodoff22a+'_CTRL',woodoff22b+'_CTRL',nightctrl22]:
 assert key not in new_scenes
body22={}
for key in sorted(keys22):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body22[key]=ev
journal22={'after_source_block':35,'command':'params','data':{'randomFlg':False,'parameter':{'Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on':'‐${DayPrison}${ActionPrison}木工作業場：シモン爺の移動を手配'},'global':False}}
assert body22[woodon22]==[journal22]
assert all(not ev for k,ev in body22.items() if k!=woodon22)
assert '__LuckyProcess' not in new_scenes
linear22=[{'scene':a,'next':b,'control_unchanged':True} for a,b in [(cell22a,cell22b),(cell22b,night22),(woodon22,night22),(woodoff22a,woodoff22b),(woodoff22b,night22)]]
for edge in linear22:
 key=edge['scene'];calls=[d for c,d in source_commands22(key+'_CTRL') if c=='call']
 expected=[{'clearAfter':False,'id':key}]+([{'clearAfter':False,'id':'__LuckyProcess'}] if key==woodon22 else [])+[{'clearAfter':True,'id':edge['next']+'_CTRL'}]
 assert calls==expected
controllers22={k:[{'command':c,'data':d} for c,d in source_commands22(k)] for k in [cell22a+'_CTRL',cell22b+'_CTRL',woodon22+'_CTRL',woodoff22a+'_CTRL',woodoff22b+'_CTRL',nightctrl22]}
logic22={'controllers':controllers22,'body_control_events':body22,'woodwork_journal':journal22,'simon02_flag_before_body':True,'luck_request_after_body':True,'luck_helper_not_executed':True,'woodwork_dispatcher_unchanged':True,'day5_entry_control':'__prison05_01AM01_intro_CTRL'}
all_day4={k for k,(a,z) in points.items() if k.startswith('__prison04_') and pattern.search(orig[a:z].decode())}
assert len(all_day4)==24
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in all_day4)==819
assert all_day4<=set(new_scenes)
coverage22={'prefix':'__prison04_','text_sections':sorted(all_day4),'source_blocks':819,'all_text_sections_translated':True,'day4_complete':True,'pm_remaining_branches_complete':True,'night_translated':True,'next_control':'__prison05_01AM01_intro_CTRL'}
night22record={'section':night22,'source_blocks':15,'screens':25,'voiced_blocks':0,'next_control':'__prison05_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
reuse22=[]
old_jp={re.sub(r'\s','',r[4]):(r[0],r[1]) for r in table if r[4] and r[0] not in keys22}
for key in sorted(keys22):
 for bi,pages in enumerate(translations[key],1):
  jp=re.sub(r'\s','',lookup[(key,bi)][4])
  if jp in old_jp:reuse22.append({'scene':key[2:],'source_block':bi,'matches_scene':old_jp[jp][0][2:],'matches_block':old_jp[jp][1]})
for name,data in [('linear_transitions_022',linear22),('day4_pm_remaining_logic_022',logic22),('day4_pm_coverage_022',coverage22),('day4_night_022',night22record),('text_reuse_022',reuse22)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_021':linear21,'new_linear_transitions':linear22,'day4_pm_remaining_branches_complete':True,'day4_complete':True,'day4_night':night22record,'day4_pm_remaining_logic':logic22,'day4_coverage':coverage22,'text_reuse_pairs_found':len(reuse22)})
order.append(('chapter','День 4 — дневная ветка: Камерный корпус, часть 1'))
order.append(('note','Третья альтернатива дневного меню четвёртого дня, а не продолжение столовой. В коридоре корпуса Джан натыкается на больного заключённого и на бандитов GD. Имя Старк произносит один из них; рассказчик не знает больше, чем видит.'))
order.extend(walk_section(cell22a))
order.append(('chapter','День 4 — дневная ветка: Камерный корпус, часть 2'))
order.append(('note','Непосредственное продолжение предыдущей части: тот же коридор, те же люди. После неё игра переходит к общей ночи четвёртого дня, а не к мастерской.'))
order.extend(walk_section(cell22b))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант с просьбой о Саймоне'))
order.append(('note','Этот вариант показывается, когда Flag_P_Simon_01 = 1, то есть когда утром Джан застал Саймона в корпусе. Ниже приведена альтернатива, а не следующая встреча. Контроллер ставит Flag_P_Simon_02 = 1 и добавляет +10 к удаче; служебный расчёт удачи при проверке не исполняется.'))
order.extend(walk_section(woodon22))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть 1'))
order.append(('note','Flag_P_Simon_01 не равен 1. Просьбы о переводе Саймона здесь нет: Джан пришёл за сведениями о расписании обходов. Обе части относятся к одной ветке.'))
order.extend(walk_section(woodoff22a))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть 2'))
order.append(('note','Продолжение той же встречи, не вторая встреча. Здесь Лукино говорит l’uomo по-итальянски; слово сохранено, как и прежние его итальянские вставки.'))
order.extend(walk_section(woodoff22b))
order.append(('chapter','День 4 — ночь'))
order.append(('note','Общий финал четвёртого дня после любой из трёх дневных веток. Не продолжение конкретной мастерской.'))
order.extend(walk_section(night22))
order.append(('note','День 4 полностью переведён. Дальше начинается день 5: его сцены в этой сборке не приведены и пока остаются японскими.'))


flat=[x for x in order if x[0] not in ('heading','chapter','note')]
assert len(flat)==len(table)==4394
assert len(set(flat))==len(table)
assert sum(s['voiced_blocks'] for s in scene_stats)==1395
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
 (('__prison00_prologue17_MemPart',23),('__prison00_prologue18',1)),
 (('__prison00_prologue18',49),('__prison00_prologue19_MemPart',1)),
 (('__prison00_prologue19_MemPart',18),('__prison00_prologue20',1)),
 (('__prison00_prologue20',14),('__prison00_prologue20_MemPart',1)),
 (('__prison00_prologue20_MemPart',11),('__prison01_01AM01_intro01',1)),
 (('__prison01_01AM01_intro01',22),('__prison01_01AM01_intro02',1)),
 (('__prison01_01AM01_intro02',62),('__prison01_01AM01_intro03',1)),
 (('__prison01_02PM04_giulio_ep02',31),('__prison01_02PM04_giulio_ep02_subcommonpart',1)),
 (('__prison01_03Night',25),('__prison02_01AM01_intro',1)),
 (('__prison02_01AM06_guard_ep03',31),('__prison02_01AM06_guard_ep03_MemPart',1)),
 ((pm_guard,96),(pm_guard+'_Giulio_ON',1)),
 ((pm_guard+'_Giulio_ON',4),(pm_guard+'_Giulio_OFF',1)),
 ((pm_guard+'_Giulio_OFF',4),(pm_guard,97))]:
 assert flat.index(after)==flat.index(before)+1
for before,after in zip(new_linear,new_linear[1:]):
 last=len(translations[before]);assert flat.index((after,1))==flat.index((before,last))+1
assert flat.index((new_linear[0],1))==flat.index((pm_guard,127))+1
for before,after in [(new_linear[-1],am_new[0])]+list(zip(am_new,am_new[1:]+[pm+'intro01']))+[(pm+'intro01',known),(known,unknown),(unknown,pm+'intro03'),(pm+'intro03',pm+'intro04')]:
 assert flat.index((after,1))==flat.index((before,len(translations[before])))+1
for before,after in [(pm+'intro04',pm+'intro05'),(pm+'intro05',pm+'intro06'),(pm+'intro06',mem),(mem,pm+'intro07'),(pm+'intro07',pm+'intro08'),(pm+'intro08',pm+'intro09'),(pm+'intro09',pm+'intro10')]:
 assert flat.index((after,1))==flat.index((before,len(translations[before])))+1
for before,after in [(pm+'intro10',intro11),(intro11,mem18),(mem18,intro12),(intro12,cell),(cell,cell2),(cell2,wood)]:
 assert flat.index((after,1))==flat.index((before,len(translations[before])))+1
assert 'Ciao' in translations[wood][42][0]
assert 'Vaffanculo' in translations[pm+'intro05'][22][0]
assert all(token in translations[pm+'intro06'][24][0] for token in ('Cavolo','Cazzo'))
assert 'Cavolo' in translations[pm+'intro07'][44][0]
assert 'Ciao' in translations['__prison03_01AM07'][13][0]
assert 'Cavolo' in translations['__prison03_01AM08'][24][0]
assert 'Cavolo' in translations[pm+'intro04'][55][0]
assert translations['__prison02_03Night03'][31][0].startswith('«Certo,')
assert all(r[2]=='???' for r in table if r[0]=='__prison02_03Night03' and r[3])
assert 'Maestro' in new_scenes['__prison00_prologue07_MemPart']
assert 'Cazzo' in new_scenes['__prison00_prologue07_MemPart']
assert 'cavolo' in new_scenes['__prison00_prologue07_MemPart']
assert 'Fanculo' in new_scenes['__prison00_prologue08']
assert 'Fanculo' in new_scenes['__prison01_01AM03_luchino_ep01']
assert 'Signore' in new_scenes['__prison01_01AM02_bernardo_ep01']
assert 'Cavolo' in new_scenes['__prison01_02PM03_luchino_ep02']
assert 'Comandante' in new_scenes['__prison01_02PM03_luchino_ep02']
assert 'Ciao' in new_scenes['__prison01_02PM02_bernardo_ep02']
for key,bi in order:
 if key in ('chapter','note'):
  text=('## ' if key=='chapter' else '> ')+bi
  reading.extend([text,'']);page_reading.extend([text,'']);continue
 if key=='heading':
  reading.extend([f'## Сцена {bi}','']);page_reading.extend([f'## Сцена {bi}','']);continue
 row=lookup[(key,bi)];label=row[2];pages=translations[key][bi-1]
 if label:reading.append('**'+label+'**')
 reading.extend([' '.join(p.replace('\n',' ') for p in pages),''])
 for pi,page in enumerate(pages,1):
  page_reading.extend([f'### {key} · блок {bi}, экран {pi}'+(f' — {label}' if label else ''),'',page.replace('\n','  \n'),''])
header='# Lucky Dog + bad egg — пролог и первые четыре дня полностью\n\nРусский перевод, сборка 022. Утверждённые имена; город Дайван. Полностью переведены пролог и первые четыре дня: все утренние и дневные ветки четвёртого дня, включая камерный корпус, столярную мастерскую и общую ночь. Альтернативы и смены точки зрения отмечены отдельно. Сцены пятого дня пока японские и в этой сборке не приведены. OP, журнал и служебные строки интерфейса не переводились.\n\n'
Path('LuckyDog_RU_022_reading.md').write_text(header+'\n'.join(reading))
(MAT/'translation_reading.md').write_text(header+'\n'.join(reading))
(MAT/'translation_screens.md').write_text(header+'\n'.join(page_reading))
shutil.copy('LuckyDog_RU_patch_021/materials/italian_notes.md',MAT/'italian_notes.md')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 022\n\nЛукино в столярной мастерской один раз произносит ル・オモ — l’uomo (luchino_0114.mp3, блок 27 ветки с просьбой о Саймоне). В 021 это же слово говорил Джан; здесь оно принадлежит Лукино и сохранено по-итальянски без пояснения в скобках, потому что рядом стоит его же намёк на «мужчину». Там же Лукино говорит Cazzo (luchino_0115.mp3), а Джан — Ciao (gian_0478.mp3). Новых итальянских вставок переводчик не добавлял; сцена без утреннего Саймона итальянских слов не содержит.\n')
with (MAT/'choice_labels.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['section','japanese','russian','call','branch_translated_022','width_surrogate_px','runtime_layout_tested'])
 for choice in ui_choices:w.writerow([choice['section'],choice['ja'],choice['ru'],choice['call'],choice['branch_translated_022'],round(font.getlength(choice['ru']),2),False])
shutil.copy('translation_work/names_approved.tsv',MAT/'names_approved.tsv')
shutil.copy('translation_work/translation_style.md',MAT/'translation_style.md')
(OUT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
