from pathlib import Path
src=Path('translation_work/verify_patch_029.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_029.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_030.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_029');mat=root/'materials'","root=Path('LuckyDog_RU_patch_030');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(12369,1439,17818,4640,679)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(14063,1694,21819,5598,958)")
rep("assert r['modified_sections']==319 and r['untouched_sections_verified']==1548",
    "assert r['modified_sections']==352 and r['untouched_sections_verified']==1515")
rep("assert len(r['scene_statistics'])==307","assert len(r['scene_statistics'])==340")
rep("assert not r['runtime_tested_029']","assert not r['runtime_tested_030']")

# --- speaker names used in Giuliano epilogue scenes 001-030 ------------------
rep("names.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})",
    "names.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})\n"
    "names.update({'アメディオ':'Амедио','チエコ':'Тиэко','ベレット':'Беретто','メイヤーズ':'Майерс','ラグトリフ':'Рагтриф','ヴェスプッチ':'Веспуччи','子供たち':'Дети','ベルナルドの部下':'Подчинённый Бернардо','ベルナルドの部下'+chr(0xFF22):'Подчинённый Бернардо B'})\n"
    "names.update({'襲撃者'+chr(0xFF10+i):'Нападавший '+str(i) for i in range(1,8)})\n"
    "names.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})")

rep("assert r['all_previous_sections_match_028_except_localized_memo_display']",
    "assert r['all_previous_sections_match_029_except_localized_memo_display']")
rep("assert sum(vc.values())==679 and len(vc)==679","assert sum(vc.values())==958 and len(vc)==958")

# --- prior material: through patch 029, already localized -------------------
rep("prior=list(Path('LuckyDog_RU_patch_028/materials').glob('*_ru_script.txt'))\nassert len(prior)==289",
    "prior=list(Path('LuckyDog_RU_patch_029/materials').glob('*_ru_script.txt'))\nassert len(prior)==319")
rep("'patch029'","'patch030'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==12369 and sum(bool(x['voice']) for x in rows)==4640",
    "assert len(rows)==14063 and sum(bool(x['voice']) for x in rows)==5598")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==12369",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==14063")
rep("assert (newblocks,newvoices)==(1439,679)","assert (newblocks,newvoices)==(1694,958)")
rep("and len(set(continuations))==285 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==328",
    "and len(set(continuations))==308 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==386")
rep("assert len(set(continuations))==285","assert len(set(continuations))==308")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_028/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==10930",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_029/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==12369")
rep("assert len(expectedvoices)==679 and len(set(expectedvoices.values()))==679",
    "assert len(expectedvoices)==958 and len(set(expectedvoices.values()))==958")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_029_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_028/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_030_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_029/materials/translation_reading.md').read_text()")
rep("Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047.",
    "Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028.",count=5)
rep("assert len(screen_ids)==17818 and len(set(screen_ids))==17818",
    "assert len(screen_ids)==21819 and len(set(screen_ids))==21819")

# --- report counters inside the release blocks ------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1439,679)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1694,958)",count=6)

# --- release 030: Giuliano epilogue scenes 001-030 (epilogue complete) -------
RELEASE = r'''
# Release030: Giuliano epilogue scenes 001-030; the epilogue is now complete.
R30V=['__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart']+['__as03_giulio_%03d'%i for i in range(3,29)]+['__as03_giulio_028_MemPart','__as03_giulio_029','__as03_giulio_030']
C30V=['__as03_giulio_%03d'%i for i in range(1,31)]
new30=set(R30V)
keys30v={x['scene'] for x in rows if x['scene'].startswith('__as03_giulio_')}
assert len(keys30v)==33 and new30<=keys30v
jsons30=list(Path('translation_work').glob('*_ru_030.json'))
assert len(jsons30)==33
assert {'__'+p.name.removesuffix('_ru_030.json') for p in jsons30}==new30
assert all(k in changed for k in new30)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1694,958)
assert r['as03_030_sections']==33 and r['as03_030_source_blocks']==1694
assert r['as03_030_voiced_blocks']==958 and r['as03_030_screens']==4001
assert r['as03_afterstory_sections']==64 and r['as03_afterstory_complete']
assert r['as03_next_untranslated'] is None
# Controllers stay byte-identical; the chain 001..030 ends at END_CTRL -> GameEnd.
# The first controller additionally carries the RouteName params command.
for k in C30V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as03_giulio_END_CTRL' in op and '__as03_giulio_END_CTRL' not in changed
def cmds30(k):return commands(section(source,op,k))
def chain30(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
assert cmds30('__as03_giulio_001_CTRL')==[('params',{'parameter':{'RouteName':'ジュリオ：アフター'},'global':False})]+chain30('__as03_giulio_001','__as03_giulio_002_CTRL')
for n in range(2,30):
 assert cmds30('__as03_giulio_%03d_CTRL'%n)==chain30('__as03_giulio_%03d'%n,'__as03_giulio_%03d_CTRL'%(n+1)),n
assert cmds30('__as03_giulio_030_CTRL')==chain30('__as03_giulio_030','__as03_giulio_END_CTRL')
assert cmds30('__as03_giulio_END_CTRL')==[('params',{'parameter':{'DebugIDView':'as03_giulio_END_CTRL'},'global':False}),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
# Bodies: plain scenes carry no events; hosts 001/002/028 call their MemPart
# after their final block; MemParts wrap with StandardPlay if/else guards.
stdif30={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev30(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C30V:
 if k in ('__as03_giulio_001','__as03_giulio_002','__as03_giulio_028'):continue
 assert ev30(k)==[],k
p30={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev30('__as03_giulio_001')==[(5,'params',p30),(5,'call',{'clearAfter':False,'id':'__as03_giulio_001_MemPart'})]
assert ev30('__as03_giulio_001_MemPart')==[(0,'if',stdif30),(0,'else',{}),(0,'endif',{}),(56,'if',stdif30),(56,'else',{}),(56,'endif',{})]
assert ev30('__as03_giulio_002')==[(20,'params',p30),(20,'call',{'clearAfter':False,'id':'__as03_giulio_002_MemPart'})]
assert ev30('__as03_giulio_002_MemPart')==[(0,'if',stdif30),(0,'else',{}),(0,'endif',{})]
assert ev30('__as03_giulio_028')==[(27,'params',p30),(27,'call',{'clearAfter':False,'id':'__as03_giulio_028_MemPart'})]
assert ev30('__as03_giulio_028_MemPart')==[(0,'if',stdif30),(0,'else',{}),(0,'endif',{}),(24,'if',stdif30),(24,'else',{}),(24,'endif',{})]
# Recorded material is reproduced independently.
as03c30=json.loads((mat/'as03_coverage_030.json').read_text())
assert as03c30['sections']==R30V
assert as03c30['source_blocks']==1694 and as03c30['voiced_blocks']==958 and as03c30['screens']==4001
assert as03c30['complete'] and as03c30['next_untranslated'] is None
assert as03c30['route_name']=='ジュリオ：アフター' and not as03c30['route_name_localized']
lin30=json.loads((mat/'as03_linear_transitions_030.json').read_text())
assert len(lin30)==30 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin30)
assert lin30[0]['scene']=='__as03_giulio_001' and lin30[0]['next_control']=='__as03_giulio_002_CTRL'
assert lin30[-1]['scene']=='__as03_giulio_030' and lin30[-1]['next_control']=='__as03_giulio_END_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new30)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new30)
assert any('Гуантанамо' in x['russian'] for x in rows if x['scene']=='__as03_giulio_017')
# The Giuliano chain is linear 001-030 into the END controller.
a30all={k+'_CTRL' for k in C30V}
bodies30=[];key='__as03_giulio_001_CTRL'
while key in a30all:
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies30.append(bd[0]);key=nx[0]
assert bodies30==C30V and key=='__as03_giulio_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies30)==1586
# Reading document: 30 chapters (MemParts folded into their host scenes).
assert reading.count('## Эпилог Джулио — ')==30
assert 'сцена 001: «Каракум»' in reading and 'сцена 030: дети' in reading
assert 'сожжённая ферма' in reading and 'Гуантанамо' in reading
assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028.')
# Reading chain: neighbours meet screen to screen, MemParts anchored at calls.
seq30v=['__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart']+['__as03_giulio_%03d'%i for i in range(3,29)]+['__as03_giulio_028_MemPart','__as03_giulio_029','__as03_giulio_030']
for x,y in zip(seq30v,seq30v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as03_coverage_030.json').is_file() and (mat/'as03_linear_transitions_030.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_029.zip')","archive=Path('LuckyDog_RU_patch_030.zip')")
assert src.count('branch_translated_029')>0
src=src.replace('branch_translated_029','branch_translated_030')
Path('translation_work/verify_patch_030.py').write_text(src)
print('verify_patch_030.py written',len(src))
