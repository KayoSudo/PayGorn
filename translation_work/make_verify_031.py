from pathlib import Path
src=Path('translation_work/verify_patch_030.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_030.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_031.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_030');mat=root/'materials'","root=Path('LuckyDog_RU_patch_031');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(14063,1694,21819,5598,958)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(16170,2107,24267,6564,966)")
rep("assert r['modified_sections']==352 and r['untouched_sections_verified']==1515",
    "assert r['modified_sections']==394 and r['untouched_sections_verified']==1473")
rep("assert len(r['scene_statistics'])==340","assert len(r['scene_statistics'])==382")
rep("assert not r['runtime_tested_030']","assert not r['runtime_tested_031']")

# --- speaker names used in Ivan epilogue scenes 001-041 ----------------------
rep("names.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})",
    "names.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})\n"
    "names.update({'ロッシ':'Росси','ロザーリア':'Розалия','ピロータ':'Пилота','カミッラ':'Камилла','トーポ':'Топо','マリーア':'Мария','ボスコーノ':'Босконо'})\n"
    "names.update({'つやつやじじい':'Глянцевый дед','棺桶じじい':'Гробовой дед','ゴーレムじじい':'Голем-дед','ルキーノの部下':'Подчинённый Лукино','工場主':'Владелец фабрики','相談所窓口':'Окно консультации','警護隊長':'Начальник охраны','村長':'Староста деревни','村長夫人':'Жена старосты','ぼうず':'Малыш','紳士':'Джентльмен'})\n"
    "names.update({'チンピラ'+chr(0xFF21+i):'Пискля '+chr(65+i) for i in range(4)})\n"
    "names.update({'護衛'+chr(0xFF21):'Охранник A','護衛'+chr(0xFF22):'Охранник B','レディ'+chr(0xFF21):'Леди A','レディ'+chr(0xFF22):'Леди B'})\n"
    "names.update({'ボスコーノの部下'+chr(0xFF10+i):'Подчинённый Босконо '+str(i) for i in (1,2)})\n"
    "names.update({'村人'+chr(0xFF10+i):'Житель деревни '+str(i) for i in (1,2)})\n"
    "names.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員'+chr(0xFF13):'Член правления CR:5 3'})\n"
    "names.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})")

rep("assert r['all_previous_sections_match_029_except_localized_memo_display']",
    "assert r['all_previous_sections_match_030_except_localized_memo_display']")
rep("assert sum(vc.values())==958 and len(vc)==958","assert sum(vc.values())==966 and len(vc)==966")

# --- prior material: through patch 030, already localized -------------------
rep("prior=list(Path('LuckyDog_RU_patch_029/materials').glob('*_ru_script.txt'))\nassert len(prior)==319",
    "prior=list(Path('LuckyDog_RU_patch_030/materials').glob('*_ru_script.txt'))\nassert len(prior)==352")
rep("'patch030'","'patch031'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==14063 and sum(bool(x['voice']) for x in rows)==5598",
    "assert len(rows)==16170 and sum(bool(x['voice']) for x in rows)==6564")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==14063",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==16170")
rep("assert (newblocks,newvoices)==(1694,958)","assert (newblocks,newvoices)==(2107,966)")
rep("and len(set(continuations))==308 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==386",
    "and len(set(continuations))==335 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==415")
rep("assert len(set(continuations))==308","assert len(set(continuations))==335")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_029/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==12369",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_030/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==14063")
rep("assert len(expectedvoices)==958 and len(set(expectedvoices.values()))==958",
    "assert len(expectedvoices)==966 and len(set(expectedvoices.values()))==966")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_030_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_029/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_031_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_030/materials/translation_reading.md').read_text()")
rep("Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047.",
    "Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028. Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.",count=6)
# The 030 release block already appended the Giuliano sentence after the
# Luchino one; the blanket extension above doubled it there. Deduplicate.
_dbl="Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028."
assert src.count(_dbl)==6,src.count(_dbl)
src=src.replace(_dbl,"Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.")
rep("assert len(screen_ids)==21819 and len(set(screen_ids))==21819",
    "assert len(screen_ids)==24267 and len(set(screen_ids))==24267")

# --- report counters inside the release blocks ------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1694,958)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(2107,966)",count=7)

# --- release 031: Ivan epilogue scenes 001-041 (epilogue complete) ----------
RELEASE = r'''
# Release031: Ivan epilogue scenes 001-041; the epilogue is now complete.
R31V=(['__as04_ivan_%03d'%i for i in range(1,9)]+['__as04_ivan_009_MemPart']
 +['__as04_ivan_%03d'%i for i in range(10,18)]+['__as04_ivan_017_MemPart']
 +['__as04_ivan_%03d'%i for i in range(18,41)]+['__as04_ivan_041_MemPart'])
C31V=['__as04_ivan_%03d'%i for i in range(1,42)]
new31=set(R31V)
keys31v={x['scene'] for x in rows if x['scene'].startswith('__as04_ivan_')}
assert len(keys31v)==42 and new31<=keys31v
jsons31=list(Path('translation_work').glob('*_ru_031.json'))
assert len(jsons31)==42
assert {'__'+p.name.removesuffix('_ru_031.json') for p in jsons31}==new31
assert all(k in changed for k in new31)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(2107,966)
assert r['as04_031_sections']==42 and r['as04_031_source_blocks']==2107
assert r['as04_031_voiced_blocks']==966 and r['as04_031_screens']==2448
assert r['as04_afterstory_sections']==86 and r['as04_afterstory_complete']
assert r['as04_next_untranslated'] is None
# Controllers stay byte-identical; the chain 001..041 ends at END_CTRL -> GameEnd.
# The first controller additionally carries the RouteName params command.
for k in C31V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as04_ivan_END_CTRL' in op and '__as04_ivan_END_CTRL' not in changed
def cmds31(k):return commands(section(source,op,k))
def chain31(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
assert cmds31('__as04_ivan_001_CTRL')==[('params',{'parameter':{'RouteName':'イヴァン：アフター'},'global':False})]+chain31('__as04_ivan_001','__as04_ivan_002_CTRL')
for n in range(2,41):
 assert cmds31('__as04_ivan_%03d_CTRL'%n)==chain31('__as04_ivan_%03d'%n,'__as04_ivan_%03d_CTRL'%(n+1)),n
assert cmds31('__as04_ivan_041_CTRL')==chain31('__as04_ivan_041','__as04_ivan_END_CTRL')
assert cmds31('__as04_ivan_END_CTRL')==[('params',{'parameter':{'DebugIDView':'as04_ivan_END_CTRL'},'global':False}),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
# Bodies: plain scenes carry no events; hosts 009/041 are event-only and call
# their MemPart at position 0; host 017 calls after block 99; MemParts wrap
# with StandardPlay if/else guards (009_MemPart at 0, 017_MemPart at 0 and 8,
# 041_MemPart carries no events at all).
stdif31={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev31(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C31V:
 if k in ('__as04_ivan_009','__as04_ivan_017','__as04_ivan_041'):continue
 assert ev31(k)==[],k
p31={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev31('__as04_ivan_009')==[(0,'params',p31),(0,'call',{'clearAfter':False,'id':'__as04_ivan_009_MemPart'})]
assert ev31('__as04_ivan_009_MemPart')==[(0,'if',stdif31),(0,'else',{}),(0,'endif',{})]
assert ev31('__as04_ivan_017')==[(99,'params',p31),(99,'call',{'clearAfter':False,'id':'__as04_ivan_017_MemPart'})]
assert ev31('__as04_ivan_017_MemPart')==[(0,'if',stdif31),(0,'else',{}),(0,'endif',{}),(8,'if',stdif31),(8,'else',{}),(8,'endif',{})]
assert ev31('__as04_ivan_041')==[(0,'params',p31),(0,'call',{'clearAfter':False,'id':'__as04_ivan_041_MemPart'})]
assert ev31('__as04_ivan_041_MemPart')==[]
# Recorded material is reproduced independently.
as04c31=json.loads((mat/'as04_coverage_031.json').read_text())
assert as04c31['sections']==R31V
assert as04c31['source_blocks']==2107 and as04c31['voiced_blocks']==966 and as04c31['screens']==2448
assert as04c31['complete'] and as04c31['next_untranslated'] is None
assert as04c31['route_name']=='イヴァン：アフター' and not as04c31['route_name_localized']
lin31=json.loads((mat/'as04_linear_transitions_031.json').read_text())
assert len(lin31)==41 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin31)
assert lin31[0]['scene']=='__as04_ivan_001' and lin31[0]['next_control']=='__as04_ivan_002_CTRL'
assert lin31[-1]['scene']=='__as04_ivan_041' and lin31[-1]['next_control']=='__as04_ivan_END_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new31)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new31)
assert any('Плату за пыль' in x['russian'] for x in rows if x['scene']=='__as04_ivan_022')
assert any('Бьянканеве' in x['russian'] for x in rows if x['scene']=='__as04_ivan_005')
# The Ivan chain is linear 001-041 into the END controller.
a31all={k+'_CTRL' for k in C31V}
bodies31=[];key='__as04_ivan_001_CTRL'
while key in a31all:
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies31.append(bd[0]);key=nx[0]
assert bodies31==C31V and key=='__as04_ivan_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies31)==1952
# Reading document: 41 chapters (MemParts folded into their host scenes).
assert reading.count('## Эпилог Ивана — ')==41
assert 'сцена 001: DOI и BOI' in reading and 'сцена 041: деревня Боуик (воспоминание)' in reading
assert 'сцена 037: дуэль' in reading and 'Плату за пыль' in reading
assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028. Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.')
# Reading chain: neighbours meet screen to screen, MemParts anchored at calls.
seq31v=(['__as04_ivan_%03d'%i for i in range(1,9)]+['__as04_ivan_009_MemPart']
 +['__as04_ivan_%03d'%i for i in range(10,18)]+['__as04_ivan_017_MemPart']
 +['__as04_ivan_%03d'%i for i in range(18,41)]+['__as04_ivan_041_MemPart'])
for x,y in zip(seq31v,seq31v[1:]):
 if (x,y) in (('__as04_ivan_017','__as04_ivan_017_MemPart'),('__as04_ivan_017_MemPart','__as04_ivan_018')):continue
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
# 017_MemPart is called after block 99 of 017, so block-level adjacency applies.
assert screen_ids.index(scr_first27('__as04_ivan_017_MemPart'))==screen_ids.index(('__as04_ivan_017',99,pages_of27('__as04_ivan_017',99)))+1
assert screen_ids.index(('__as04_ivan_017',100,1))==screen_ids.index(scr_last27('__as04_ivan_017_MemPart'))+1
assert (mat/'as04_coverage_031.json').is_file() and (mat/'as04_linear_transitions_031.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_030.zip')","archive=Path('LuckyDog_RU_patch_031.zip')")
assert src.count('branch_translated_030')>0
src=src.replace('branch_translated_030','branch_translated_031')
Path('translation_work/verify_patch_031.py').write_text(src)
print('verify_patch_031.py written',len(src))
