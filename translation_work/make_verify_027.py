from pathlib import Path
src=Path('translation_work/verify_patch_026.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_026.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_027.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_026');mat=root/'materials'","root=Path('LuckyDog_RU_patch_027');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(8927,1013,13451,3046,497)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(9884,957,14425,3505,459)")
rep("assert r['modified_sections']==245 and r['untouched_sections_verified']==1622",
    "assert r['modified_sections']==271 and r['untouched_sections_verified']==1596")
rep("assert len(r['scene_statistics'])==233","assert len(r['scene_statistics'])==259")
rep("assert not r['runtime_tested_026']","assert not r['runtime_tested_027']")

# --- speaker names used in afterstory scenes 026-049 -----------------------
rep("names['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'",
    "names['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'\n"
    "names.update({'ジャンマルコ':'Джанмарко','バンビ店主':'Хозяин Бамби','ベニヤミン':'Бенджамин','ベルボーイ':'Швейцар','ホーマー':'Хомер','ボンドーネの私兵':'Частник Бондоне','マダム':'Мадам','レヴィ':'Леви','支配人':'Управляющий','財務局員':'Агент Казначейства'})\n"
    "names.update({'浮浪児'+chr(0xFF10+i):'Беспризорник '+str(i) for i in range(1,3)})\n"
    "names['ヤクザ'+chr(0xFF15)]='Бандит 5'")

rep("assert r['all_previous_sections_match_025_except_localized_memo_display']",
    "assert r['all_previous_sections_match_026_except_localized_memo_display']")
rep("assert sum(vc.values())==497 and len(vc)==497","assert sum(vc.values())==459 and len(vc)==458")

# --- prior material: through patch 026, already localized -------------------
rep("prior=list(Path('LuckyDog_RU_patch_025/materials').glob('*_ru_script.txt'))\nassert len(prior)==224",
    "prior=list(Path('LuckyDog_RU_patch_026/materials').glob('*_ru_script.txt'))\nassert len(prior)==245")
rep("'patch026'","'patch027'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==8927 and sum(bool(x['voice']) for x in rows)==3046",
    "assert len(rows)==9884 and sum(bool(x['voice']) for x in rows)==3505")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==8927",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==9884")
rep("assert (newblocks,newvoices)==(1013,497)","assert (newblocks,newvoices)==(957,459)")
rep("and len(set(continuations))==257 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==292",
    "and len(set(continuations))==259 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==294")
rep("assert len(set(continuations))==257","assert len(set(continuations))==259")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_025/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==7914",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_026/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==8927")
rep("assert len(expectedvoices)==497 and len(set(expectedvoices.values()))==497",
    "assert len(expectedvoices)==459 and len(set(expectedvoices.values()))==458")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_026_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_025/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_027_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_026/materials/translation_reading.md').read_text()")
rep("assert reading.rstrip().endswith('Эпилог Бернардо переведён до сцены 025 включительно; as01_bernardo_026 и дальше остаются японскими и в этой сборке не приведены.')",
    "assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart.')",count=2)
rep("assert 'Эпилог Бернардо переведён до сцены 025' in reading","assert 'Эпилог Бернардо переведён полностью' in reading")
rep("assert len(screen_ids)==13451 and len(set(screen_ids))==13451",
    "assert len(screen_ids)==14425 and len(set(screen_ids))==14425")

# --- report counters inside the release blocks ------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1013,497)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(957,459)",count=3)

# --- release 025/026 blocks that name the live as01 state -------------------
rep("assert r['as01_afterstory_sections']==25 and not r['as01_afterstory_complete'] and r['as01_next_untranslated']=='__as01_bernardo_026'",
    "assert r['as01_afterstory_sections']==51 and r['as01_afterstory_complete'] and r['as01_next_untranslated']==''")
rep("assert reading.count('## Эпилог Бернардо — ')==25","assert reading.count('## Эпилог Бернардо — ')==49",count=2)
rep("assert 'as01_bernardo_026 и дальше остаются японскими' in reading",
    "assert 'Эпилог Бернардо переведён полностью' in reading")
rep("assert r['as01_afterstory_sections']==25 and not r['as01_afterstory_complete']",
    "assert r['as01_afterstory_sections']==51 and r['as01_afterstory_complete']")
rep("assert r['as01_next_untranslated']=='__as01_bernardo_026'",
    "assert r['as01_next_untranslated']==''")
rep("keys26={x['scene'] for x in rows if x['scene'].startswith('__as01_bernardo_')}",
    "keys26={x['scene'] for x in rows if x['scene'] in {a26(n) for n in range(1,26)}}")

# --- release 027: afterstory scenes 026-049 --------------------------------
RELEASE = r'''
# Release027: afterstory scenes 026-049.
R27V=['__as01_bernardo_%03d'%i for i in range(26,42)]+['__as01_bernardo_042','__as01_bernardo_042_A_MemPart','__as01_bernardo_042_B_MemPart']+['__as01_bernardo_%03d'%i for i in range(43,49)]+['__as01_bernardo_049_MemPart']
C27V=['__as01_bernardo_%03d'%i for i in range(26,49)]
new27=set(R27V)
keys27={x['scene'] for x in rows if x['scene'].startswith('__as01_bernardo_')}
assert len(keys27)==51 and new27<=keys27
jsons27=list(Path('translation_work').glob('*_ru_027.json'))
assert len(jsons27)==26
assert {'__'+p.name.removesuffix('_ru_027.json') for p in jsons27}==new27
assert all(k in changed for k in new27)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(957,459)
assert r['as01_027_sections']==26 and r['as01_027_source_blocks']==957
assert r['as01_027_voiced_blocks']==459 and r['as01_027_screens']==974
assert r['as01_afterstory_sections']==51 and r['as01_afterstory_complete']
assert r['as01_next_untranslated']==''
# Controllers stay byte-identical; the chain runs plain scenes, then 049, then END.
for k in C27V+['__as01_bernardo_049']:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as01_bernardo_END_CTRL' in op
def cmds27(k):return commands(section(source,op,k))
def chain27(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
for x,y in zip(C27V,C27V[1:]):
 assert cmds27(x+'_CTRL')==chain27(x,y+'_CTRL'),x
assert cmds27('__as01_bernardo_048_CTRL')==chain27('__as01_bernardo_048','__as01_bernardo_049_CTRL')
assert cmds27('__as01_bernardo_049_CTRL')==chain27('__as01_bernardo_049','__as01_bernardo_END_CTRL')
# Bodies: plain scenes carry no events; 042 hosts both MemParts after block 61.
stdif27={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev27(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C27V:
 if k=='__as01_bernardo_042':continue
 assert ev27(k)==[],k
assert ev27('__as01_bernardo_042')==[(61,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(61,'call',{'clearAfter':False,'id':'__as01_bernardo_042_A_MemPart'}),(61,'call',{'clearAfter':False,'id':'__as01_bernardo_042_B_MemPart'})]
assert ev27('__as01_bernardo_042_A_MemPart')==[(0,'if',stdif27),(0,'else',{}),(0,'endif',{}),(25,'if',stdif27),(25,'else',{}),(25,'endif',{})]
assert ev27('__as01_bernardo_042_B_MemPart')==[(0,'if',stdif27),(0,'else',{}),(0,'endif',{}),(26,'if',stdif27),(26,'else',{}),(26,'endif',{})]
assert ev27('__as01_bernardo_049_MemPart')==[(0,'if',stdif27),(0,'else',{}),(0,'endif',{})]
# Recorded material is reproduced independently.
as01c27=json.loads((mat/'as01_coverage_027.json').read_text())
assert as01c27['sections']==R27V
assert as01c27['source_blocks']==957 and as01c27['voiced_blocks']==459 and as01c27['screens']==974
assert as01c27['complete'] and as01c27['next_untranslated']==''
assert as01c27['route_name']=='ベルナルド：アフター' and not as01c27['route_name_localized']
lin27=json.loads((mat/'as01_linear_transitions_027.json').read_text())
assert len(lin27)==23 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin27)
assert [x['scene'] for x in lin27]==C27V
assert lin27[-1]['next_control']=='__as01_bernardo_049_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new27)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new27)
# The afterstory chain is linear through scene 048 into the empty 049 body and END.
a27all={k+'_CTRL' for k in C27V+['__as01_bernardo_049','__as01_bernardo_END']}
bodies27=[];key='__as01_bernardo_026_CTRL'
while key in a27all and key!='__as01_bernardo_END_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies27.append(bd[0]);key=nx[0]
assert bodies27==C27V+['__as01_bernardo_049'] and key=='__as01_bernardo_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies27)==865
# Reading document: 49 chapters (MemParts A/B folded into scene 042).
assert reading.count('## Эпилог Бернардо — ')==49
assert 'сцена 026: утро' in reading and 'сцена 049 (финал): запуск' in reading
assert 'телефонный король' in reading and 'совместный пуск ракеты' in reading
assert reading.rstrip().endswith('Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart.')
# Reading chain: 025 meets 026 screen to screen; plain scenes and the finale are linear.
def pages_of27(k,i):return len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
def scr_first27(k):return (k,1,1)
def scr_last27(k):
 last=max(i for scene,i in lookup if scene==k)
 return (k,last,pages_of27(k,last))
seq27v=['__as01_bernardo_025']+C27V+['__as01_bernardo_049_MemPart']
for x,y in zip(seq27v,seq27v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as01_coverage_027.json').is_file() and (mat/'as01_linear_transitions_027.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_026.zip')","archive=Path('LuckyDog_RU_patch_027.zip')")
assert src.count('branch_translated_026')>0
src=src.replace('branch_translated_026','branch_translated_027')
Path('translation_work/verify_patch_027.py').write_text(src)
print('verify_patch_027.py written',len(src))
