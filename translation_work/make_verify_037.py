from pathlib import Path
src=Path('translation_work/verify_patch_036.py').read_text()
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

rep('"""Independent final regression checks + release ZIP. Run after build_patch_036.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_037.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_036');mat=root/'materials'","root=Path('LuckyDog_RU_patch_037');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(20883,1256,30007,8535,556)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,838,31051,8998,463)")
rep("assert r['modified_sections']==565 and r['untouched_sections_verified']==1302",
    "assert r['modified_sections']==581 and r['untouched_sections_verified']==1286")
rep("assert len(r['scene_statistics'])==536","assert len(r['scene_statistics'])==552")
rep("assert not r['runtime_tested_036']","assert not r['runtime_tested_037']")
rep("assert r['all_previous_sections_match_035_except_localized_memo_display']",
    "assert r['all_previous_sections_match_036_except_localized_memo_display']")
rep("assert len(expectedvoices)==556 and len(set(expectedvoices.values()))==555",
    "assert len(expectedvoices)==463 and len(set(expectedvoices.values()))==453")
rep("assert sum(vc.values())==556 and len(vc)==555","assert sum(vc.values())==463 and len(vc)==453")
rep("prior=list(Path('LuckyDog_RU_patch_035/materials').glob('*_ru_script.txt'))\nassert len(prior)==538",
    "prior=list(Path('LuckyDog_RU_patch_036/materials').glob('*_ru_script.txt'))\nassert len(prior)==565")
rep("'patch036'","'patch037'")
rep("assert len(rows)==20883 and sum(bool(x['voice']) for x in rows)==8535",
    "assert len(rows)==21721 and sum(bool(x['voice']) for x in rows)==8998")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==20883",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==21721")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_035/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==19627",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_036/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==20883")
rep("reading=Path('LuckyDog_RU_036_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_035/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_037_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_036/materials/translation_reading.md').read_text()")
rep("assert len(screen_ids)==30007 and len(set(screen_ids))==30007",
    "assert len(screen_ids)==31051 and len(set(screen_ids))==31051")
n1=repall("(1256,556)","(838,463)"); print('(1256,556) replaced',n1)
n2=repall("endswith('Далее — rockwell06_01casablanca01 (при Count_Baxy>=6) или нормальный финал.')","endswith('Далее — ветка divan (__divan00_start).')"); print('endswith replaced',n2)
n3=repall("reading.count('## Роквелл — ')==20","reading.count('## Роквелл — ')==23"); print('chapters replaced',n3)
n4=repall("assert r['rockwell_next_untranslated']=='__rockwell06_01casablanca01'","assert r['rockwell_next_untranslated']=='__divan00_start'"); print('next replaced',n4)
repall("len(set(continuations))==355","len(set(continuations))==356")
repall("==435","==436")
# speaker names for rockwell06-08
rep("names['デモ隊リーダー']='Лидер демонстрантов'\n",
    "names['デモ隊リーダー']='Лидер демонстрантов'\n"
    "names['エルネスト']='Эрнесто'\n"
    "names['老婆']='Старуха'\n"
    "names['農夫']='Фермер'\n")

RELEASE = r'''
# Release037: Rockwell06-08 — GD tattoo, Ethan book, Dawan plan, Bowick trap. Rockwell complete.
P37V='__rockwell06_'
R37V=[P37V+x for x in ('01casablanca01','01casablanca02','01casablanca02_MemPart','01casablanca03','01casablanca04_MemPart','01casablanca05','01casablanca06_MemPart','01casablanca07','01casablanca08','01casablanca08_sub_MemPart','01casablanca09','02book')]+['__rockwell07_01casablanca01','__rockwell07_01casablanca02','__rockwell07_01casablanca03','__rockwell08_02bowick']
new37=set(R37V)
assert len(new37)==16,len(new37)
keys37v={x['scene'] for x in rows if x['scene'].startswith(('__rockwell06_','__rockwell07_','__rockwell08_'))}
assert new37<=keys37v
jsons37=list(Path('translation_work').glob('*_ru_037.json'))
assert len(jsons37)==16
assert {'__'+p.name.removesuffix('_ru_037.json') for p in jsons37}==new37
assert all(k in changed for k in new37)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(838,463)
assert r['rockwell_037_sections']==16 and r['rockwell_037_source_blocks']==838
assert r['rockwell_037_voiced_blocks']==463 and r['rockwell_037_screens']==1044
assert r['rockwell_037_complete']
assert r['rockwell_next_untranslated']=='__divan00_start'
C37V=[P37V+x for x in ('01casablanca01_CTRL','01casablanca02_CTRL','01casablanca03_CTRL','01casablanca04_CTRL','01casablanca05_CTRL','01casablanca06_CTRL','01casablanca07_CTRL','01casablanca08_CTRL','01casablanca08_sub_CTRL','01casablanca09_CTRL','02book_CTRL')]+['__rockwell07_01casablanca01_CTRL','__rockwell07_01casablanca02_CTRL','__rockwell07_01casablanca03_CTRL','__rockwell08_02bowick_CTRL','__rockwell99_clear_CTRL']
assert len(C37V)==16 and len(set(C37V))==16,C37V
for k in C37V:
 assert k in op,k
 assert k not in changed,k
def cmds37(k):return commands(section(source,op,k))
def cmdsp37(k):return commands(section(patched,pp,k))
def nxt37(k):return [d['id'] for c,d in cmds37(k) if c=='call' and d.get('clearAfter')]
assert nxt37('__rockwell05_04canal04_CTRL')==['__rockwell06_01casablanca01_CTRL','__rockwell05_04canal04_normalend_CTRL']
assert nxt37(P37V+'01casablanca01_CTRL')==[P37V+'01casablanca02_CTRL']
assert nxt37(P37V+'01casablanca02_CTRL')==[P37V+'01casablanca03_CTRL']
assert nxt37(P37V+'01casablanca03_CTRL')==[P37V+'01casablanca04_CTRL']
assert nxt37(P37V+'01casablanca04_CTRL')==[P37V+'01casablanca05_CTRL']
assert nxt37(P37V+'01casablanca05_CTRL')==[P37V+'01casablanca06_CTRL']
assert nxt37(P37V+'01casablanca06_CTRL')==[P37V+'01casablanca07_CTRL']
assert nxt37(P37V+'01casablanca07_CTRL')==[P37V+'01casablanca08_CTRL']
assert nxt37(P37V+'01casablanca08_CTRL')==[P37V+'01casablanca08_sub_CTRL',P37V+'01casablanca09_CTRL']
assert nxt37(P37V+'01casablanca08_sub_CTRL')==[P37V+'01casablanca09_CTRL']
assert nxt37(P37V+'01casablanca09_CTRL')==[P37V+'02book_CTRL']
assert nxt37(P37V+'02book_CTRL')==['__rockwell07_01casablanca01_CTRL']
assert nxt37('__rockwell07_01casablanca01_CTRL')==['__rockwell07_01casablanca02_CTRL']
assert nxt37('__rockwell07_01casablanca02_CTRL')==['__rockwell07_01casablanca03_CTRL']
assert nxt37('__rockwell07_01casablanca03_CTRL')==['__rockwell08_02bowick_CTRL']
assert nxt37('__rockwell08_02bowick_CTRL')==['__rockwell99_clear_CTRL']
assert nxt37('__rockwell99_clear_CTRL')==['__divan00_start_CTRL']
gc37=[d for c,d in cmds37(P37V+'01casablanca08_CTRL') if c=='if']
assert gc37==[{'query':[{'value':'8','exp':'>=','name':'Count_Baxy'}],'type':'and'}],gc37
for k in C37V:
 assert cmds37(k)==cmdsp37(k),k
stdif37={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev37(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
p37={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev37(P37V+'01casablanca02_MemPart')==[(0,'if',stdif37),(0,'else',{}),(0,'endif',{}),(14,'if',stdif37),(14,'else',{}),(14,'endif',{})]
assert ev37(P37V+'01casablanca04_MemPart')==[(0,'if',stdif37),(0,'else',{}),(0,'endif',{}),(69,'if',stdif37),(69,'else',{}),(69,'endif',{})]
assert ev37(P37V+'01casablanca06_MemPart')==[(0,'if',stdif37),(0,'else',{}),(0,'endif',{}),(103,'if',stdif37),(103,'else',{}),(103,'endif',{})]
assert ev37(P37V+'01casablanca08_sub_MemPart')==[(0,'if',stdif37),(0,'else',{}),(0,'endif',{}),(86,'if',stdif37),(86,'else',{}),(86,'endif',{})]
assert ev37(P37V+'01casablanca02')==[(41,'params',p37),(41,'call',{'clearAfter':False,'id':P37V+'01casablanca02_MemPart'})]
assert ev37(P37V+'01casablanca04')==[(0,'params',p37),(0,'call',{'clearAfter':False,'id':P37V+'01casablanca04_MemPart'})]
assert ev37(P37V+'01casablanca06')==[(0,'params',p37),(0,'call',{'clearAfter':False,'id':P37V+'01casablanca06_MemPart'})]
assert ev37(P37V+'01casablanca08_sub')==[(0,'params',p37),(0,'call',{'id':P37V+'01casablanca08_sub_MemPart','clearAfter':False})]
special37v={P37V+x for x in ('01casablanca02','01casablanca02_MemPart','01casablanca04_MemPart','01casablanca06_MemPart','01casablanca08_sub_MemPart','01casablanca09')}
assert all(ev37(k)==[] for k in new37-special37v)
new36={x['scene'] for x in rows if x['scene'].startswith('__rockwell05_')}
new35={x['scene'] for x in rows if x['scene'].startswith('__rockwell04_')}
new34={x['scene'] for x in rows if x['scene'].startswith('__rockwell03_03dianapalace')}
rcov37=json.loads((mat/'rockwell_coverage_037.json').read_text())
assert set(rcov37['sections'])==new32|new33|new34|new35|new36|new37 and len(rcov37['sections'])==170
assert rcov37['source_blocks']==6237 and rcov37['voiced_blocks']==2683 and rcov37['screens']==7580
assert rcov37['complete'] and rcov37['next_untranslated']=='__divan00_start'
assert rcov37['route_name']=='ロックウェル編' and not rcov37['route_name_localized']
ltr37=json.loads((mat/'rockwell_transitions_037.json').read_text())
assert len(ltr37)==16 and all(x['source_chain_verified'] for x in ltr37)
assert ltr37[0]['control']==P37V+'01casablanca01_CTRL'
assert sum(1 for x in ltr37 if not x['control_unchanged'])==0
assert any(x['control']==P37V+'01casablanca08_CTRL' and x['next_controls']==[P37V+'01casablanca08_sub_CTRL',P37V+'01casablanca09_CTRL'] for x in ltr37)
assert any(x['control']=='__rockwell99_clear_CTRL' and x['next_controls']==['__divan00_start_CTRL'] for x in ltr37)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new37)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new37)
assert reading.count('## Роквелл — ')==23
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
seq37v=[P37V+x for x in ('01casablanca01','01casablanca02','01casablanca03','01casablanca04_MemPart','01casablanca05','01casablanca06_MemPart','01casablanca07','01casablanca08','01casablanca08_sub_MemPart','01casablanca09','02book')]+['__rockwell07_01casablanca01','__rockwell07_01casablanca02','__rockwell07_01casablanca03','__rockwell08_02bowick']
for x,y in zip(seq37v,seq37v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27(P37V+'01casablanca02_MemPart'))==screen_ids.index((P37V+'01casablanca02',41,pages_of27(P37V+'01casablanca02',41)))+1
assert screen_ids.index((P37V+'01casablanca02',42,1))==screen_ids.index(scr_last27(P37V+'01casablanca02_MemPart'))+1
assert screen_ids.index(scr_first27('__rockwell08_02bowick'))==screen_ids.index(scr_last27('__rockwell07_01casablanca03'))+1
assert (mat/'rockwell_coverage_037.json').is_file() and (mat/'rockwell_transitions_037.json').is_file()
'''
# Remove the old Release036 block, insert Release037 before the README assert.
i=src.index("# Release036:")
j=src.index("assert (root/'README_RU.md').is_file()",i)
src=src[:i]+RELEASE.strip()+"\n"+src[j:]
rep("archive=Path('LuckyDog_RU_patch_036.zip')","archive=Path('LuckyDog_RU_patch_037.zip')")
Path('translation_work/verify_patch_037.py').write_text(src)
print('verify_patch_037.py written',len(src))
