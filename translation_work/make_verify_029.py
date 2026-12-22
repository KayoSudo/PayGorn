from pathlib import Path
src=Path('translation_work/verify_patch_028.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_028.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_029.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_028');mat=root/'materials'","root=Path('LuckyDog_RU_patch_029');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(10930,1046,15662,3961,456)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(12369,1439,17818,4640,679)")
rep("assert r['modified_sections']==289 and r['untouched_sections_verified']==1578",
    "assert r['modified_sections']==319 and r['untouched_sections_verified']==1548")
rep("assert len(r['scene_statistics'])==277","assert len(r['scene_statistics'])==307")
rep("assert not r['runtime_tested_028']","assert not r['runtime_tested_029']")

# --- speaker names used in Luchino epilogue scenes 019-047 ------------------
rep("names['ヤクザ'+chr(0xFF15)]='Бандит 5'",
    "names['ヤクザ'+chr(0xFF15)]='Бандит 5'\n"
    "names.update({'ギャング'+chr(0xFF21):'Бандит A','ギャング'+chr(0xFF22):'Бандит B','ギャング'+chr(0xFF23):'Бандит C'})\n"
    "names.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})")

rep("assert r['all_previous_sections_match_027_except_localized_memo_display']",
    "assert r['all_previous_sections_match_028_except_localized_memo_display']")
rep("assert sum(vc.values())==456 and len(vc)==456","assert sum(vc.values())==679 and len(vc)==679")

# --- prior material: through patch 028, already localized -------------------
rep("prior=list(Path('LuckyDog_RU_patch_027/materials').glob('*_ru_script.txt'))\nassert len(prior)==271",
    "prior=list(Path('LuckyDog_RU_patch_028/materials').glob('*_ru_script.txt'))\nassert len(prior)==289")
rep("'patch028'","'patch029'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==10930 and sum(bool(x['voice']) for x in rows)==3961",
    "assert len(rows)==12369 and sum(bool(x['voice']) for x in rows)==4640")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==10930",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==12369")
rep("assert (newblocks,newvoices)==(1046,456)","assert (newblocks,newvoices)==(1439,679)")
rep("and len(set(continuations))==271 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==306",
    "and len(set(continuations))==285 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==328")
rep("assert len(set(continuations))==271","assert len(set(continuations))==285")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_027/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==9884",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_028/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==10930")
rep("assert len(expectedvoices)==456 and len(set(expectedvoices.values()))==456",
    "assert len(expectedvoices)==679 and len(set(expectedvoices.values()))==679")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_028_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_027/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_029_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_028/materials/translation_reading.md').read_text()")
rep("Эпилог Лукино переведён до сцены 018 включительно; as02_luchino_019 и дальше остаются японскими и в этой сборке не приведены.",
    "Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047.",count=4)
rep("assert len(screen_ids)==15662 and len(set(screen_ids))==15662",
    "assert len(screen_ids)==17818 and len(set(screen_ids))==17818")

# --- report counters inside the release blocks ------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1046,456)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1439,679)",count=5)

# --- carried release-028 asserts that the 029 report supersedes -------------
rep("assert r['as02_afterstory_sections']==18 and not r['as02_afterstory_complete']",
    "assert r['as02_afterstory_sections']==48 and r['as02_afterstory_complete']")
rep("assert r['as02_next_untranslated']=='__as02_luchino_019'",
    "assert r['as02_next_untranslated'] is None")
rep("assert len(keys28v)==18 and new28<=keys28v",
    "assert len(keys28v)==48 and new28<=keys28v")
rep("assert reading.count('## Эпилог Лукино — ')==18",
    "assert reading.count('## Эпилог Лукино — ')==47")

# --- release 029: Luchino epilogue scenes 019-047 (epilogue complete) -------
RELEASE = r'''
# Release029: Luchino epilogue scenes 019-047; the epilogue is now complete.
R29V=['__as02_luchino_%03d'%i for i in range(19,38)]+['__as02_luchino_038','__as02_luchino_038_MemPart']+['__as02_luchino_%03d'%i for i in range(39,47)]+['__as02_luchino_047_MemPart']
C29V=['__as02_luchino_%03d'%i for i in range(19,48)]
new29=set(R29V)
keys29v={x['scene'] for x in rows if x['scene'].startswith('__as02_luchino_')}
assert len(keys29v)==48 and new29<=keys29v
jsons29=list(Path('translation_work').glob('*_ru_029.json'))
assert len(jsons29)==31
assert {'__'+p.name.removesuffix('_ru_029.json') for p in jsons29}==new29|{'__as02_luchino_047'}
assert all(k in changed for k in new29)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1439,679)
assert r['as02_029_sections']==30 and r['as02_029_source_blocks']==1439
assert r['as02_029_voiced_blocks']==679 and r['as02_029_screens']==2156
assert r['as02_afterstory_sections']==48 and r['as02_afterstory_complete']
assert r['as02_next_untranslated'] is None
# Controllers stay byte-identical; the chain 019..047 ends at END_CTRL -> GameEnd.
for k in C29V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as02_luchino_END_CTRL' in op and '__as02_luchino_END_CTRL' not in changed
def cmds29(k):return commands(section(source,op,k))
def chain29(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
for n in range(19,47):
 assert cmds29('__as02_luchino_%03d_CTRL'%n)==chain29('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)),n
assert cmds29('__as02_luchino_047_CTRL')==chain29('__as02_luchino_047','__as02_luchino_END_CTRL')
assert cmds29('__as02_luchino_END_CTRL')==[('params',{'parameter':{'DebugIDView':'as02_luchino_END_CTRL'},'global':False}),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
# Bodies: plain scenes carry no events; 038 hosts its MemPart after block 77;
# 047 (event-only host) calls its MemPart at point 0 and is not itself changed.
stdif29={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev29(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C29V:
 if k in ('__as02_luchino_038','__as02_luchino_047'):continue
 assert ev29(k)==[],k
assert ev29('__as02_luchino_038')==[(77,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(77,'call',{'clearAfter':False,'id':'__as02_luchino_038_MemPart'})]
assert ev29('__as02_luchino_038_MemPart')==[(0,'if',stdif29),(0,'else',{}),(0,'endif',{})]
assert ev29('__as02_luchino_047')==[(0,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(0,'call',{'clearAfter':False,'id':'__as02_luchino_047_MemPart'})]
assert ev29('__as02_luchino_047_MemPart')==[]
assert '__as02_luchino_047' not in changed
# Recorded material is reproduced independently.
as02c29=json.loads((mat/'as02_coverage_029.json').read_text())
assert as02c29['sections']==['__'+k for k in (['as02_luchino_%03d'%i for i in range(1,9)]+['as02_luchino_009_MemPart']+['as02_luchino_%03d'%i for i in range(10,19)])+['as02_luchino_%03d'%i for i in range(19,38)]+['as02_luchino_038','as02_luchino_038_MemPart']+['as02_luchino_%03d'%i for i in range(39,47)]+['as02_luchino_047_MemPart']]
assert as02c29['source_blocks']==2485 and as02c29['voiced_blocks']==1135 and as02c29['screens']==3393
assert as02c29['complete'] and as02c29['next_untranslated'] is None
assert as02c29['route_name']=='ルキーノ：アフター' and not as02c29['route_name_localized']
lin29=json.loads((mat/'as02_linear_transitions_029.json').read_text())
assert len(lin29)==30 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin29)
assert lin29[0]['scene']=='__as02_luchino_018' and lin29[0]['next_control']=='__as02_luchino_019_CTRL'
assert lin29[-1]['scene']=='__as02_luchino_047' and lin29[-1]['next_control']=='__as02_luchino_END_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new29)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new29)
assert any('Ортолани' in x['russian'] for x in rows if x['scene']=='__as02_luchino_045')
# The Luchino chain is linear 019-047 into the END controller.
a29all={k+'_CTRL' for k in C29V}
bodies29=[];key='__as02_luchino_019_CTRL'
while key in a29all:
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies29.append(bd[0]);key=nx[0]
assert bodies29==C29V and key=='__as02_luchino_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies29)==1310
# Reading document: 47 chapters (MemParts folded into their host scenes).
assert reading.count('## Эпилог Лукино — ')==47
assert 'сцена 019: самоуправство' in reading and 'сцена 047 (воспоминание): Киара' in reading
assert 'гибель Штрайфа' in reading and 'церковь Святой Лючии' in reading
assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047.')
# Reading chain: neighbours meet screen to screen, MemParts anchored at calls.
seq29v=['__as02_luchino_%03d'%i for i in range(19,39)]
for x,y in zip(seq29v,seq29v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27('__as02_luchino_038_MemPart'))==screen_ids.index(scr_last27('__as02_luchino_038'))+1
assert screen_ids.index(scr_first27('__as02_luchino_039'))==screen_ids.index(scr_last27('__as02_luchino_038_MemPart'))+1
seq29w=['__as02_luchino_%03d'%i for i in range(39,47)]+['__as02_luchino_047_MemPart']
for x,y in zip(seq29w,seq29w[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as02_coverage_029.json').is_file() and (mat/'as02_linear_transitions_029.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_028.zip')","archive=Path('LuckyDog_RU_patch_029.zip')")
assert src.count('branch_translated_028')>0
src=src.replace('branch_translated_028','branch_translated_029')
Path('translation_work/verify_patch_029.py').write_text(src)
print('verify_patch_029.py written',len(src))
