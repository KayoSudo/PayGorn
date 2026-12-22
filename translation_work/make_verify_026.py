from pathlib import Path
src=Path('translation_work/verify_patch_025.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_025.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_026.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_025');mat=root/'materials'","root=Path('LuckyDog_RU_patch_026');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(7914,1429,12159,2549,598)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(8927,1013,13451,3046,497)")
rep("assert r['modified_sections']==224 and r['untouched_sections_verified']==1643",
    "assert r['modified_sections']==245 and r['untouched_sections_verified']==1622")
rep("assert len(r['scene_statistics'])==212","assert len(r['scene_statistics'])==233")
rep("assert not r['runtime_tested_025']","assert not r['runtime_tested_026']")

# --- speaker names used in afterstory scenes 005-025 -----------------------
old_names="names.update({'看守Ｃ':'Надзиратель C','看守Ｄ':'Надзиратель D','看守Ｅ':'Надзиратель E','看守Ｆ':'Надзиратель F','看守Ｇ':'Надзиратель G','看守Ｈ':'Надзиратель H','囚人たち':'Заключённые','トラック運転手':'Водитель','ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})"
assert src.count(old_names)==1
new_names=(old_names+"\n"+"names.update({'ウェイター':'Официант','ボーイ':'Мальчик','アル':'Алвин','エルネスト':'Эрнесто','ザネリ':'Дзанни','ナスターシャ':'Настасья','ボンドーネ':'Бондоне'})\n"+
"names.update({'エルネストの部下'+chr(0xFF10+i):'Подчинённый Эрнесто '+str(i) for i in range(1,4)})\n"+
"names.update({'ヤクザ'+chr(0xFF10+i):'Бандит '+str(i) for i in range(1,5)})\n"+
"names.update({'役員私兵'+chr(0xFF10+i):'Частник '+str(i) for i in range(1,3)})\n"+
"names.update({'重役'+chr(0xFF10+i):'Член правления '+str(i) for i in range(1,4)})\n"+
"names['ＣＲ：５役員'+chr(0xFF11)]='Член правления CR:5 1'\n"+
"names['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'")
src=src.replace(old_names,new_names)

rep("assert r['all_previous_sections_match_024_except_localized_memo_display']",
    "assert r['all_previous_sections_match_025_except_localized_memo_display']")
rep("assert sum(vc.values())==598 and len(vc)==598","assert sum(vc.values())==497 and len(vc)==497")

# --- prior material: day 7 + afterstory 001-004, already localized ---------
rep("prior=list(Path('LuckyDog_RU_patch_024/materials').glob('*_ru_script.txt'))\nassert len(prior)==184",
    "prior=list(Path('LuckyDog_RU_patch_025/materials').glob('*_ru_script.txt'))\nassert len(prior)==224")
rep("'patch025'","'patch026'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==7914 and sum(bool(x['voice']) for x in rows)==2549",
    "assert len(rows)==8927 and sum(bool(x['voice']) for x in rows)==3046")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==7914",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==8927")
rep("assert (newblocks,newvoices)==(1429,598)","assert (newblocks,newvoices)==(1013,497)")
rep("and len(set(continuations))==239 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==274",
    "and len(set(continuations))==257 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==292")
rep("assert len(set(continuations))==239","assert len(set(continuations))==257")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_024/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==6485",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_025/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==7914")
rep("assert len(expectedvoices)==598 and len(set(expectedvoices.values()))==598",
    "assert len(expectedvoices)==497 and len(set(expectedvoices.values()))==497")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_025_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_024/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_026_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_025/materials/translation_reading.md').read_text()")
rep("assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 7 — побег: вступление')])==without_notes(reader022[reader022.index('## Сцена 01'):])",
    "assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 7 — побег: вступление')])==without_notes(reader022[reader022.index('## Сцена 01'):reader022.index('## День 7 — побег: вступление')])")
rep("assert reading.rstrip().endswith('День 7 переведён полностью. Эпилог Бернардо переведён до сцены 004 включительно; as01_bernardo_005 и дальше остаются японскими и в этой сборке не приведены.')",
    "assert reading.rstrip().endswith('Эпилог Бернардо переведён до сцены 025 включительно; as01_bernardo_026 и дальше остаются японскими и в этой сборке не приведены.')")
rep("assert 'День 7 переведён полностью.' in reading","assert 'Эпилог Бернардо переведён до сцены 025' in reading")
rep("assert len(screen_ids)==12159 and len(set(screen_ids))==12159",
    "assert len(screen_ids)==13451 and len(set(screen_ids))==13451")

# --- report counters inside the release block -------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1429,598)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1013,497)",count=2)

# --- release 025 blocks that name the live as01 state ----------------------
rep("keys25={x['scene'] for x in rows if x['scene'].startswith('__prison07_') or x['scene'].startswith('__as01_bernardo_')}",
    "keys25={x['scene'] for x in rows if x['scene'].startswith('__prison07_') or x['scene'] in {'__as01_bernardo_00%d'%i for i in range(1,5)}}")

rep("assert r['as01_afterstory_sections']==4 and not r['as01_afterstory_complete'] and r['as01_next_untranslated']=='__as01_bernardo_005'",
    "assert r['as01_afterstory_sections']==25 and not r['as01_afterstory_complete'] and r['as01_next_untranslated']=='__as01_bernardo_026'")
rep("assert reading.count('## Эпилог Бернардо — ')==4","assert reading.count('## Эпилог Бернардо — ')==25")
rep("assert 'as01_bernardo_005 и дальше остаются японскими' in reading",
    "assert 'as01_bernardo_026 и дальше остаются японскими' in reading")

# --- release 026: afterstory scenes 005-025 --------------------------------
RELEASE = r'''
# Release026: afterstory scenes 005-025.
a26=lambda n:'__as01_bernardo_%03d'%n
new26={a26(n) for n in range(5,26)}
keys26={x['scene'] for x in rows if x['scene'].startswith('__as01_bernardo_')}
assert len(keys26)==25 and new26<=keys26
jsons26=list(Path('translation_work').glob('*_ru_026.json'))
assert len(jsons26)==21
assert {'__'+p.name.removesuffix('_ru_026.json') for p in jsons26}==new26
assert all(k in changed for k in new26)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1013,497)
assert r['as01_026_sections']==21 and r['as01_026_source_blocks']==1013
assert r['as01_026_voiced_blocks']==497 and r['as01_026_screens']==1292
assert r['as01_afterstory_sections']==25 and not r['as01_afterstory_complete']
assert r['as01_next_untranslated']=='__as01_bernardo_026'
# The 21 new controller sections stay byte-identical.
a26ctrl=[a26(n)+'_CTRL' for n in range(5,26)]
assert all(k in op and k not in changed for k in a26ctrl)
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in new26)==1013
def cmds26(k):return commands(section(source,op,k))
for n in range(5,26):
 assert cmds26(a26(n)+'_CTRL')==[('params',{'parameter':{'DebugIDView':'as01_bernardo_%03d'%n},'global':False}),
  ('call',{'clearAfter':False,'id':a26(n)}),('call',{'clearAfter':True,'id':a26(n+1)+'_CTRL'})],n
assert cmds26(a26(26)+'_CTRL')[0]==('params',{'parameter':{'DebugIDView':'as01_bernardo_026'},'global':False})
# Bodies carry no params/if/call/select events.
for n in range(5,26):
 text=section(source,op,a26(n))
 assert not re.search(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text),n
# Recorded material is reproduced independently.
as01c26=json.loads((mat/'as01_coverage_026.json').read_text())
assert as01c26['sections']==[a26(n) for n in range(5,26)]
assert as01c26['source_blocks']==1013 and as01c26['voiced_blocks']==497 and as01c26['screens']==1292
assert not as01c26['complete'] and as01c26['next_untranslated']=='__as01_bernardo_026'
assert as01c26['route_name']=='ベルナルド：アフター' and not as01c26['route_name_localized']
lin26=json.loads((mat/'as01_linear_transitions_026.json').read_text())
assert len(lin26)==20 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin26)
assert [x['scene'] for x in lin26]==[a26(n) for n in range(5,25)]
assert lin26[-1]['next_control']==a26(25)+'_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new26)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new26)
# The afterstory chain is linear through scene 025; 026 remains untranslated.
a26all={a26(i)+'_CTRL' for i in range(5,27)}
bodies26=[];key=a26(5)+'_CTRL'
while key in a26all and key!=a26(26)+'_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies26.append(bd[0]);key=nx[0]
assert bodies26==[a26(i) for i in range(5,26)] and key==a26(26)+'_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies26)==1013
# Reading document: 21 new chapters, exact tail, spot checks.
assert reading.count('## Эпилог Бернардо — ')==25
assert 'сцена 005: побег' in reading and 'сцена 025: расстрел' in reading
assert 'Охота на даче' in reading and 'Расстрел Эрнесто' in reading
assert reading.rstrip().endswith('Эпилог Бернардо переведён до сцены 025 включительно; as01_bernardo_026 и дальше остаются японскими и в этой сборке не приведены.')
# Reading chain: scene 004 meets scene 005 screen to screen; 005-025 are linear.
def pages_of26(k,i):return len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
def scr_first26(k):return (k,1,1)
def scr_last26(k):
 last=max(i for scene,i in lookup if scene==k)
 return (k,last,pages_of26(k,last))
seq26=[a26(n) for n in range(4,26)]
for x,y in zip(seq26,seq26[1:]):
 assert screen_ids.index(scr_first26(y))==screen_ids.index(scr_last26(x))+1,(x,y)
assert (mat/'as01_coverage_026.json').is_file() and (mat/'as01_linear_transitions_026.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_025.zip')","archive=Path('LuckyDog_RU_patch_026.zip')")
assert src.count('branch_translated_025')>0
src=src.replace('branch_translated_025','branch_translated_026')
Path('translation_work/verify_patch_026.py').write_text(src)
print('verify_patch_026.py written',len(src))
