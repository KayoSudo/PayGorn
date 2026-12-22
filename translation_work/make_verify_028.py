from pathlib import Path
src=Path('translation_work/verify_patch_027.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_027.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_028.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_027');mat=root/'materials'","root=Path('LuckyDog_RU_patch_028');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(9884,957,14425,3505,459)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(10930,1046,15662,3961,456)")
rep("assert r['modified_sections']==271 and r['untouched_sections_verified']==1596",
    "assert r['modified_sections']==289 and r['untouched_sections_verified']==1578")
rep("assert len(r['scene_statistics'])==259","assert len(r['scene_statistics'])==277")
rep("assert not r['runtime_tested_027']","assert not r['runtime_tested_028']")

# --- speaker names used in Luchino epilogue scenes 001-018 ------------------
rep("names['ヤクザ'+chr(0xFF15)]='Бандит 5'",
    "names['ヤクザ'+chr(0xFF15)]='Бандит 5'\n"
    "names.update({'ストレイフ':'Штрайф','バンディーニ':'Бандини','バンディーニ夫人':'госпожа Бандини','フーヴァー':'Гувер','ベアトリーチェ':'Беатриче','運転手':'Шофёр','助役':'Вице-мэр','医者':'Врач','市議':'Член горсовета','部下':'Подчинённый'})\n"
    "names.update({'捜査員'+chr(0xFF10+i):'Следователь '+str(i) for i in range(1,3)})\n"
    "names.update({'看護婦'+chr(0xFF10+i):'Медсестра '+str(i) for i in range(1,3)})\n"
    "names.update({'紳士'+chr(0xFF10+i):'Джентльмен '+str(i) for i in range(1,5)})\n"
    "names.update({'レディ'+chr(0xFF10+i):'Леди '+str(i) for i in range(1,3)})\n"
    "names.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})")

rep("assert r['all_previous_sections_match_026_except_localized_memo_display']",
    "assert r['all_previous_sections_match_027_except_localized_memo_display']")
rep("assert sum(vc.values())==459 and len(vc)==458","assert sum(vc.values())==456 and len(vc)==456")

# --- prior material: through patch 027, already localized -------------------
rep("prior=list(Path('LuckyDog_RU_patch_026/materials').glob('*_ru_script.txt'))\nassert len(prior)==245",
    "prior=list(Path('LuckyDog_RU_patch_027/materials').glob('*_ru_script.txt'))\nassert len(prior)==271")
rep("'patch027'","'patch028'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==9884 and sum(bool(x['voice']) for x in rows)==3505",
    "assert len(rows)==10930 and sum(bool(x['voice']) for x in rows)==3961")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==9884",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==10930")
rep("assert (newblocks,newvoices)==(957,459)","assert (newblocks,newvoices)==(1046,456)")
rep("and len(set(continuations))==259 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==294",
    "and len(set(continuations))==271 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==306")
rep("assert len(set(continuations))==259","assert len(set(continuations))==271")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_026/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==8927",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_027/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==9884")
rep("assert len(expectedvoices)==459 and len(set(expectedvoices.values()))==458",
    "assert len(expectedvoices)==456 and len(set(expectedvoices.values()))==456")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_027_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_026/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_028_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_027/materials/translation_reading.md').read_text()")
rep("assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart.')",
    "assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён до сцены 018 включительно; as02_luchino_019 и дальше остаются японскими и в этой сборке не приведены.')",count=3)
rep("assert len(screen_ids)==14425 and len(set(screen_ids))==14425",
    "assert len(screen_ids)==15662 and len(set(screen_ids))==15662")

# --- report counters inside the release blocks ------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(957,459)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1046,456)",count=4)

# --- release 028: Luchino epilogue scenes 001-018 ---------------------------
RELEASE = r'''
# Release028: Luchino epilogue scenes 001-018 (surname unified to Ortolani).
R28V=['__as02_luchino_%03d'%i for i in range(1,9)]+['__as02_luchino_009_MemPart']+['__as02_luchino_%03d'%i for i in range(10,19)]
C28V=['__as02_luchino_%03d'%i for i in range(1,19)]
new28=set(R28V)
keys28v={x['scene'] for x in rows if x['scene'].startswith('__as02_luchino_')}
assert len(keys28v)==18 and new28<=keys28v
jsons28=list(Path('translation_work').glob('*_ru_028.json'))
assert len(jsons28)==18
assert {'__'+p.name.removesuffix('_ru_028.json') for p in jsons28}==new28
assert all(k in changed for k in new28)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1046,456)
assert r['as02_028_sections']==18 and r['as02_028_source_blocks']==1046
assert r['as02_028_voiced_blocks']==456 and r['as02_028_screens']==1237
assert r['as02_afterstory_sections']==18 and not r['as02_afterstory_complete']
assert r['as02_next_untranslated']=='__as02_luchino_019'
# Controllers stay byte-identical; 001 carries RouteName, the chain ends at 019_CTRL.
for k in C28V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as02_luchino_019_CTRL' in op
def cmds28(k):return commands(section(source,op,k))
def chain28(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
assert cmds28('__as02_luchino_001_CTRL')==[('params',{'parameter':{'RouteName':'ルキーノ：アフター'},'global':False})]+chain28('__as02_luchino_001','__as02_luchino_002_CTRL')
for n in range(2,18):
 assert cmds28('__as02_luchino_%03d_CTRL'%n)==chain28('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)),n
assert cmds28('__as02_luchino_018_CTRL')==chain28('__as02_luchino_018','__as02_luchino_019_CTRL')
# Bodies: plain scenes carry no events; 009 hosts its MemPart at point 0.
stdif28={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev28(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C28V:
 if k=='__as02_luchino_009':continue
 assert ev28(k)==[],k
assert ev28('__as02_luchino_009')==[(0,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(0,'call',{'clearAfter':False,'id':'__as02_luchino_009_MemPart'})]
assert ev28('__as02_luchino_009_MemPart')==[(0,'if',stdif28),(0,'else',{}),(0,'endif',{}),(150,'if',stdif28),(150,'else',{}),(150,'endif',{})]
# Recorded material is reproduced independently.
as02c28=json.loads((mat/'as02_coverage_028.json').read_text())
assert as02c28['sections']==R28V
assert as02c28['source_blocks']==1046 and as02c28['voiced_blocks']==456 and as02c28['screens']==1237
assert not as02c28['complete'] and as02c28['next_untranslated']=='__as02_luchino_019'
assert as02c28['route_name']=='ルキーノ：アフター' and not as02c28['route_name_localized']
lin28=json.loads((mat/'as02_linear_transitions_028.json').read_text())
assert len(lin28)==18 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin28)
assert [x['scene'] for x in lin28]==C28V
assert lin28[-1]['next_control']=='__as02_luchino_019_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes;
# the unified surname leaves no legacy variant anywhere in the corpus.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new28)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new28)
assert not any('Ольтрани' in x['russian'] or 'Ортрани' in x['russian'] for x in rows)
assert any('Ортолани' in x['russian'] for x in rows if x['scene']=='__as02_luchino_018')
# The Luchino chain is linear 001-018 into the untranslated 019 controller.
a28all={k+'_CTRL' for k in C28V}
bodies28=[];key='__as02_luchino_001_CTRL'
while key in a28all and key!='__as02_luchino_019_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies28.append(bd[0]);key=nx[0]
assert bodies28==C28V and key=='__as02_luchino_019_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies28)==896
# Reading document: 18 chapters (009 MemPart folded into scene 009).
assert reading.count('## Эпилог Лукино — ')==18
assert 'сцена 001: прибытие' in reading and 'сцена 018: вторжение DOI' in reading
assert 'инспектор Штрайф' in reading and 'вторжение DOI' in reading
assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён до сцены 018 включительно; as02_luchino_019 и дальше остаются японскими и в этой сборке не приведены.')
# Reading chain: neighbours meet screen to screen, MemPart anchored at 009.
seq28v=['__as02_luchino_%03d'%i for i in range(1,9)]+['__as02_luchino_009_MemPart']+['__as02_luchino_%03d'%i for i in range(10,19)]
for x,y in zip(seq28v,seq28v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as02_coverage_028.json').is_file() and (mat/'as02_linear_transitions_028.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_027.zip')","archive=Path('LuckyDog_RU_patch_028.zip')")
assert src.count('branch_translated_027')>0
src=src.replace('branch_translated_027','branch_translated_028')
Path('translation_work/verify_patch_028.py').write_text(src)
print('verify_patch_028.py written',len(src))
