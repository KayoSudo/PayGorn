from pathlib import Path
src=Path('translation_work/verify_patch_035.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)
def repall(old,new):
    global src
    c=src.count(old)
    assert c>=1,old[:90]
    src=src.replace(old,new)
    return c

rep('"""Independent final regression checks + release ZIP. Run after build_patch_035.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_036.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_035');mat=root/'materials'","root=Path('LuckyDog_RU_patch_036');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(19627,787,28360,7979,314)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(20883,1256,30007,8535,556)")
rep("assert r['modified_sections']==538 and r['untouched_sections_verified']==1329",
    "assert r['modified_sections']==565 and r['untouched_sections_verified']==1302")
rep("assert len(r['scene_statistics'])==509","assert len(r['scene_statistics'])==536")
rep("assert not r['runtime_tested_035']","assert not r['runtime_tested_036']")
rep("assert r['all_previous_sections_match_034_except_localized_memo_display']",
    "assert r['all_previous_sections_match_035_except_localized_memo_display']")
rep("assert len(expectedvoices)==314 and len(set(expectedvoices.values()))==314",
    "assert len(expectedvoices)==556 and len(set(expectedvoices.values()))==555")
rep("assert sum(vc.values())==314 and len(vc)==314","assert sum(vc.values())==556 and len(vc)==555")
rep("prior=list(Path('LuckyDog_RU_patch_034/materials').glob('*_ru_script.txt'))\nassert len(prior)==514",
    "prior=list(Path('LuckyDog_RU_patch_035/materials').glob('*_ru_script.txt'))\nassert len(prior)==538")
rep("'patch035'","'patch036'")
rep("assert len(rows)==19627 and sum(bool(x['voice']) for x in rows)==7979",
    "assert len(rows)==20883 and sum(bool(x['voice']) for x in rows)==8535")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==19627",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==20883")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_034/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==18840",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_035/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==19627")
rep("reading=Path('LuckyDog_RU_035_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_034/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_036_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_035/materials/translation_reading.md').read_text()")
rep("assert len(screen_ids)==28360 and len(set(screen_ids))==28360",
    "assert len(screen_ids)==30007 and len(set(screen_ids))==30007")
n1=repall("(787,314)","(1256,556)"); print('(787,314) replaced',n1)
n2=repall("endswith('Далее — rockwell05_01casablanca01.')","endswith('Далее — rockwell06_01casablanca01 (при Count_Baxy>=6) или нормальный финал.')"); print('endswith replaced',n2)
n3=repall("reading.count('## Роквелл — ')==17","reading.count('## Роквелл — ')==20"); print('chapters replaced',n3)
n4=repall("assert r['rockwell_next_untranslated']=='__rockwell05_01casablanca01'","assert r['rockwell_next_untranslated']=='__rockwell06_01casablanca01'"); print('next replaced',n4)
repall("len(set(continuations))==349","len(set(continuations))==355")
repall("==429","==435")
# speaker names for rockwell05
rep("names.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})\n",
    "names.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})\n"
    "names.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(5,10)})\n"
    "names.update({'シカゴマフィア'+str(i):'Чикагская мафия '+str(i) for i in range(10,27)})\n"
    "names.update({'デイヴの部下'+chr(0xFF10+i):'Подчинённый Дейва '+str(i) for i in range(3,6)})\n"
    "names.update({'ゴロツキ'+chr(0xFF10+i):'Громила '+str(i) for i in range(1,3)})\n"
    "names['デモ隊リーダー']='Лидер демонстрантов'\n")

RELEASE = r'''
# Release036: Rockwell05 — Casablanca siege, Baksi chase, GD HQ assault, canal fight.
P36V='__rockwell05_'
R36V=[P36V+x for x in ('01casablanca01','01casablanca02','01casablanca03','01casablanca04','02baksi01','02baksi02','02baksi02_MemPart','02baksi03','02baksi04','02baksi05','03gdhq01','03gdhq02','03gdhq03','03gdhq04','03gdhq05','03gdhq06','03gdhq07','03gdhq08','03gdhq08_MemPart','03gdhq09','04canal01','04canal01_A_MemPart','04canal01_B_MemPart','04canal02','04canal03','04canal04','04canal04_normalend_MemPart')]
new36=set(R36V)
assert len(new36)==27,len(new36)
keys36v={x['scene'] for x in rows if x['scene'].startswith(P36V)}
assert new36<=keys36v
jsons36=list(Path('translation_work').glob('*_ru_036.json'))
assert len(jsons36)==27
assert {'__'+p.name.removesuffix('_ru_036.json') for p in jsons36}==new36
assert all(k in changed for k in new36)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1256,556)
assert r['rockwell_036_sections']==27 and r['rockwell_036_source_blocks']==1256
assert r['rockwell_036_voiced_blocks']==556 and r['rockwell_036_screens']==1647
assert not r['rockwell_036_complete']
assert r['rockwell_next_untranslated']=='__rockwell06_01casablanca01'
C36V=[P36V+x for x in ('01casablanca01_CTRL','01casablanca02_CTRL','01casablanca03_CTRL','01casablanca04_CTRL','02baksi01_CTRL','02baksi02_CTRL','02baksi03_CTRL','02baksi04_CTRL','02baksi05_CTRL','03gdhq01_CTRL','03gdhq02_CTRL','03gdhq03_CTRL','03gdhq04_CTRL','03gdhq05_CTRL','03gdhq06_CTRL','03gdhq07_CTRL','03gdhq08_CTRL','03gdhq09_CTRL','04canal01_CTRL','04canal02_CTRL','04canal03_CTRL','04canal04_CTRL','04canal04_normalend_CTRL')]
assert len(C36V)==23 and len(set(C36V))==23,C36V
for k in C36V:
 assert k in op,k
 assert k not in changed,k
def cmds36(k):return commands(section(source,op,k))
def cmdsp36(k):return commands(section(patched,pp,k))
def nxt36(k):return [d['id'] for c,d in cmds36(k) if c=='call' and d.get('clearAfter')]
assert nxt36('__rockwell04_04casablanca_CTRL')==[P36V+'01casablanca01_CTRL']
assert nxt36(P36V+'01casablanca01_CTRL')==[P36V+'01casablanca02_CTRL']
assert nxt36(P36V+'01casablanca02_CTRL')==[P36V+'01casablanca03_CTRL']
assert nxt36(P36V+'01casablanca03_CTRL')==[P36V+'01casablanca04_CTRL']
assert nxt36(P36V+'01casablanca04_CTRL')==[P36V+'02baksi01_CTRL']
assert nxt36(P36V+'02baksi01_CTRL')==[P36V+'02baksi02_CTRL']
assert nxt36(P36V+'02baksi02_CTRL')==[P36V+'02baksi03_CTRL']
assert nxt36(P36V+'02baksi03_CTRL')==[P36V+'02baksi04_CTRL']
assert nxt36(P36V+'02baksi04_CTRL')==[P36V+'02baksi05_CTRL']
assert nxt36(P36V+'02baksi05_CTRL')==[P36V+'03gdhq01_CTRL']
assert nxt36(P36V+'03gdhq01_CTRL')==[P36V+'03gdhq02_CTRL']
assert nxt36(P36V+'03gdhq02_CTRL')==[P36V+'03gdhq03_CTRL']
assert nxt36(P36V+'03gdhq03_CTRL')==[P36V+'03gdhq04_CTRL']
assert nxt36(P36V+'03gdhq04_CTRL')==[P36V+'03gdhq05_CTRL']
assert nxt36(P36V+'03gdhq05_CTRL')==[P36V+'03gdhq06_CTRL']
assert nxt36(P36V+'03gdhq06_CTRL')==[P36V+'03gdhq07_CTRL']
assert nxt36(P36V+'03gdhq07_CTRL')==[P36V+'03gdhq08_CTRL']
assert nxt36(P36V+'03gdhq08_CTRL')==[P36V+'03gdhq09_CTRL']
assert nxt36(P36V+'03gdhq09_CTRL')==[P36V+'04canal01_CTRL']
assert nxt36(P36V+'04canal01_CTRL')==[P36V+'04canal02_CTRL']
assert nxt36(P36V+'04canal02_CTRL')==[P36V+'04canal03_CTRL']
assert nxt36(P36V+'04canal03_CTRL')==[P36V+'04canal04_CTRL']
assert nxt36(P36V+'04canal04_CTRL')==['__rockwell06_01casablanca01_CTRL',P36V+'04canal04_normalend_CTRL']
assert nxt36(P36V+'04canal04_normalend_CTRL')==['__EndingNormal']
gc36=[d for c,d in cmds36(P36V+'04canal04_CTRL') if c=='if']
assert gc36==[{'query':[{'value':'6','exp':'>=','name':'Count_Baxy'}],'type':'and'}],gc36
for k in C36V:
 assert cmds36(k)==cmdsp36(k),k
stdif36={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev36(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
p36={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev36(P36V+'02baksi02_MemPart')==[(0,'if',stdif36),(0,'else',{}),(0,'endif',{}),(62,'if',stdif36),(62,'else',{}),(62,'endif',{})]
assert ev36(P36V+'03gdhq08_MemPart')==[(0,'if',stdif36),(0,'else',{}),(0,'endif',{}),(9,'if',stdif36),(9,'else',{}),(9,'endif',{})]
assert ev36(P36V+'04canal01_A_MemPart')==[(0,'if',stdif36),(0,'else',{}),(0,'endif',{}),(4,'if',stdif36),(4,'else',{}),(4,'endif',{})]
assert ev36(P36V+'04canal01_B_MemPart')==[(0,'if',stdif36),(0,'else',{}),(0,'endif',{}),(13,'if',stdif36),(13,'else',{}),(13,'endif',{})]
assert ev36(P36V+'02baksi02')==[(23,'params',p36),(23,'call',{'clearAfter':False,'id':P36V+'02baksi02_MemPart'})]
assert ev36(P36V+'03gdhq08')==[(47,'params',p36),(47,'call',{'clearAfter':False,'id':P36V+'03gdhq08_MemPart'})]
assert ev36(P36V+'04canal01')==[(11,'params',p36),(11,'call',{'clearAfter':False,'id':P36V+'04canal01_A_MemPart'}),(39,'params',p36),(39,'call',{'clearAfter':False,'id':P36V+'04canal01_B_MemPart'})]
special36v={P36V+x for x in ('02baksi02','02baksi02_MemPart','03gdhq08','03gdhq08_MemPart','04canal01','04canal01_A_MemPart','04canal01_B_MemPart')}
assert all(ev36(k)==[] for k in new36-special36v)
new35={x['scene'] for x in rows if x['scene'].startswith('__rockwell04_')}
new34={x['scene'] for x in rows if x['scene'].startswith('__rockwell03_03dianapalace')}
rcov36=json.loads((mat/'rockwell_coverage_036.json').read_text())
assert set(rcov36['sections'])==new32|new33|new34|new35|new36 and len(rcov36['sections'])==154
assert rcov36['source_blocks']==5399 and rcov36['voiced_blocks']==2220 and rcov36['screens']==6536
assert not rcov36['complete'] and rcov36['next_untranslated']=='__rockwell06_01casablanca01'
assert rcov36['route_name']=='ロックウェル編' and not rcov36['route_name_localized']
ltr36=json.loads((mat/'rockwell_transitions_036.json').read_text())
assert len(ltr36)==23 and all(x['source_chain_verified'] for x in ltr36)
assert ltr36[0]['control']==P36V+'01casablanca01_CTRL'
assert sum(1 for x in ltr36 if not x['control_unchanged'])==0
assert any(x['control']==P36V+'04canal04_CTRL' and x['next_controls']==['__rockwell06_01casablanca01_CTRL',P36V+'04canal04_normalend_CTRL'] for x in ltr36)
assert any(x['control']==P36V+'04canal04_normalend_CTRL' and x['next_controls']==['__EndingNormal'] for x in ltr36)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new36)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new36)
assert reading.count('## Роквелл — ')==20
assert reading.rstrip().endswith('Далее — rockwell06_01casablanca01 (при Count_Baxy>=6) или нормальный финал.')
seq36v=[P36V+x for x in ('01casablanca01','01casablanca02','01casablanca03','01casablanca04','02baksi01','02baksi02','02baksi02_MemPart','02baksi03','02baksi04','02baksi05','03gdhq01','03gdhq02','03gdhq03','03gdhq04','03gdhq05','03gdhq06','03gdhq07','03gdhq08','03gdhq08_MemPart','03gdhq09','04canal01','04canal02','04canal03','04canal04','04canal04_normalend_MemPart')]
for x,y in zip(seq36v,seq36v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27(P36V+'04canal01_A_MemPart'))==screen_ids.index((P36V+'04canal01',11,pages_of27(P36V+'04canal01',11)))+1
assert screen_ids.index((P36V+'04canal01',12,1))==screen_ids.index(scr_last27(P36V+'04canal01_A_MemPart'))+1
assert screen_ids.index(scr_first27(P36V+'04canal01_B_MemPart'))==screen_ids.index((P36V+'04canal01',39,pages_of27(P36V+'04canal01',39)))+1
assert screen_ids.index((P36V+'04canal01',40,1))==screen_ids.index(scr_last27(P36V+'04canal01_B_MemPart'))+1
assert (mat/'rockwell_coverage_036.json').is_file() and (mat/'rockwell_transitions_036.json').is_file()
'''
# Remove the old Release035 block, insert Release036 before the README assert.
i=src.index("# Release035:")
j=src.index("assert (root/'README_RU.md').is_file()",i)
src=src[:i]+RELEASE.strip()+"\n"+src[j:]
rep("archive=Path('LuckyDog_RU_patch_035.zip')","archive=Path('LuckyDog_RU_patch_036.zip')")
Path('translation_work/verify_patch_036.py').write_text(src)
print('verify_patch_036.py written',len(src))
