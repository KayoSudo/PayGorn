from pathlib import Path
src=Path('translation_work/verify_patch_034.py').read_text()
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

rep('"""Independent final regression checks + release ZIP. Run after build_patch_034.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_035.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_034');mat=root/'materials'","root=Path('LuckyDog_RU_patch_035');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(18840,471,27388,7665,311)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(19627,787,28360,7979,314)")
rep("assert r['modified_sections']==514 and r['untouched_sections_verified']==1353",
    "assert r['modified_sections']==538 and r['untouched_sections_verified']==1329")
rep("assert len(r['scene_statistics'])==486","assert len(r['scene_statistics'])==509")
rep("assert not r['runtime_tested_034']","assert not r['runtime_tested_035']")
rep("assert r['all_previous_sections_match_033_except_localized_memo_display']",
    "assert r['all_previous_sections_match_034_except_localized_memo_display']")
rep("assert len(expectedvoices)==311 and len(set(expectedvoices.values()))==311",
    "assert len(expectedvoices)==314 and len(set(expectedvoices.values()))==314")
rep("assert sum(vc.values())==311 and len(vc)==311","assert sum(vc.values())==314 and len(vc)==314")
rep("prior=list(Path('LuckyDog_RU_patch_033/materials').glob('*_ru_script.txt'))\nassert len(prior)==488",
    "prior=list(Path('LuckyDog_RU_patch_034/materials').glob('*_ru_script.txt'))\nassert len(prior)==514")
rep("'patch034'","'patch035'")
rep("assert len(rows)==18840 and sum(bool(x['voice']) for x in rows)==7665",
    "assert len(rows)==19627 and sum(bool(x['voice']) for x in rows)==7979")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==18840",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==19627")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_033/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==18369",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_034/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==18840")
rep("reading=Path('LuckyDog_RU_034_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_033/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_035_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_034/materials/translation_reading.md').read_text()")
rep("assert len(screen_ids)==27388 and len(set(screen_ids))==27388",
    "assert len(screen_ids)==28360 and len(set(screen_ids))==28360")
n1=repall("(471,311)","(787,314)"); print('(471,311) replaced',n1)
n2=repall("endswith('Далее — rockwell04_01town.')","endswith('Далее — rockwell05_01casablanca01.')"); print('endswith replaced',n2)
n3=repall("reading.count('## Роквелл — ')==14","reading.count('## Роквелл — ')==17"); print('chapters replaced',n3)
n4=repall("assert r['rockwell_next_untranslated']=='__rockwell04_01town'","assert r['rockwell_next_untranslated']=='__rockwell05_01casablanca01'"); print('next replaced',n4)
rep("'デイバンには戻らねえ','殺す価値もねぇ、ってのか？']\n   choices.append",
    "'デイバンには戻らねえ','殺す価値もねぇ、ってのか？','デラウェア川……','そんなことより']\n   choices.append")
rep("if ui=='__rockwell03_03dianapalace20_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])",
    "if ui=='__rockwell03_03dianapalace20_CTRL' else ['Река Делавэр……','Лучше другое'] if ui=='__rockwell04_03town_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])")
rep("assert len(r['localized_choices'])==71 and len(r['localized_ui_sections'])==26",
    "assert len(r['localized_choices'])==73 and len(r['localized_ui_sections'])==27")
rep("r['memo_display_entries']==52 and r['memo_display_replacements']==60",
    "r['memo_display_entries']==53 and r['memo_display_replacements']==61",count=2)

_H=chr(0x2010)
_upd="MEMO_RU.update({(%s,%s):%s})\n"%(repr('Memo_Rockwell_Count_CR5_rockwell04_03town_a'),repr(_H+'脳内市長'),repr(_H+'Мэр в собственной голове'))
rep("\nassert len(MEMO_RU)==52","\n"+_upd+"assert len(MEMO_RU)==53")
rep("assert isinstance(memo_mat,list) and len(memo_mat)==52","assert isinstance(memo_mat,list) and len(memo_mat)==53")
rep("assert sum(e['occurrences'] for e in memo_mat)==60","assert sum(e['occurrences'] for e in memo_mat)==61")

RELEASE = r'''
# Release035: Rockwell04 — Casablanca, Max and the necklace, Norman's phone deal.
P35V='__rockwell04_'
R35V=[P35V+x for x in ('01town','02casablanca01','02casablanca02','02casablanca02_sub_necklace','02casablanca03','02casablanca03_MemPart','02casablanca04','02casablanca04_a01','02casablanca04_a02','02casablanca04_a03','02casablanca04_a03_MemPart','02casablanca04_b','02casablanca05','02casablanca05_sub_ethan','02casablanca06_01','02casablanca06_02','02casablanca06_sub_nightmare','02casablanca06_sub_nightmare_MemPart','02casablanca07','03town','03town_a','03town_b','04casablanca')]
new35=set(R35V)
assert len(new35)==23,len(new35)
keys35v={x['scene'] for x in rows if x['scene'].startswith(P35V)}
assert new35<=keys35v
jsons35=list(Path('translation_work').glob('*_ru_035.json'))
assert len(jsons35)==23
assert {'__'+p.name.removesuffix('_ru_035.json') for p in jsons35}==new35
assert all(k in changed for k in new35)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(787,314)
assert r['rockwell_035_sections']==23 and r['rockwell_035_source_blocks']==787
assert r['rockwell_035_voiced_blocks']==314 and r['rockwell_035_screens']==972
assert not r['rockwell_035_complete']
assert r['rockwell_next_untranslated']=='__rockwell05_01casablanca01'
C35V=[P35V+x for x in ('01town_CTRL','02casablanca01_CTRL','02casablanca02_CTRL','02casablanca02_sub_necklace_CTRL','02casablanca03_CTRL','02casablanca04_CTRL','02casablanca04_a01_CTRL','02casablanca04_a02_CTRL','02casablanca04_a03_CTRL','02casablanca04_b_CTRL','02casablanca05_CTRL','02casablanca05_sub_ethan_CTRL','02casablanca06_01_CTRL','02casablanca06_02_CTRL','02casablanca06_sub_nightmare_CTRL','02casablanca07_CTRL','03town_CTRL','03town_a_CTRL','03town_b_CTRL','04casablanca_CTRL')]
assert len(C35V)==20 and len(set(C35V))==20,C35V
UI35={P35V+'03town_CTRL'}
assert UI35<=set(C35V)
for k in C35V:
 assert k in op,k
 if k not in UI35:assert k not in changed,k
def cmds35(k):return commands(section(source,op,k))
def cmdsp35(k):return commands(section(patched,pp,k))
def nxt35(k):return [d['id'] for c,d in cmds35(k) if c=='call' and d.get('clearAfter')]
def sel35(k):return [d['call'] for c,d in cmds35(k) if c=='selectlabel']
assert nxt35('__rockwell03_03dianapalace22_CTRL')==[P35V+'01town_CTRL']
assert nxt35(P35V+'01town_CTRL')==[P35V+'02casablanca01_CTRL']
assert nxt35(P35V+'02casablanca01_CTRL')==[P35V+'02casablanca02_CTRL']
assert nxt35(P35V+'02casablanca02_CTRL')==[P35V+'02casablanca02_sub_necklace_CTRL',P35V+'02casablanca03_CTRL']
assert nxt35(P35V+'02casablanca02_sub_necklace_CTRL')==[P35V+'02casablanca03_CTRL']
assert nxt35(P35V+'02casablanca03_CTRL')==[P35V+'02casablanca04_CTRL']
assert nxt35(P35V+'02casablanca04_CTRL')==[P35V+'02casablanca04_a01_CTRL',P35V+'02casablanca04_b_CTRL']
assert nxt35(P35V+'02casablanca04_a01_CTRL')==[P35V+'02casablanca04_a02_CTRL']
assert nxt35(P35V+'02casablanca04_a02_CTRL')==[P35V+'02casablanca04_a03_CTRL']
assert nxt35(P35V+'02casablanca04_a03_CTRL')==[P35V+'02casablanca05_CTRL']
assert nxt35(P35V+'02casablanca04_b_CTRL')==[P35V+'02casablanca05_CTRL']
assert nxt35(P35V+'02casablanca05_CTRL')==[P35V+'02casablanca05_sub_ethan_CTRL',P35V+'02casablanca06_01_CTRL']
assert nxt35(P35V+'02casablanca05_sub_ethan_CTRL')==[P35V+'02casablanca06_01_CTRL']
assert nxt35(P35V+'02casablanca06_01_CTRL')==[P35V+'02casablanca06_02_CTRL']
assert nxt35(P35V+'02casablanca06_02_CTRL')==[P35V+'02casablanca06_sub_nightmare_CTRL',P35V+'02casablanca07_CTRL']
assert nxt35(P35V+'02casablanca06_sub_nightmare_CTRL')==[P35V+'02casablanca07_CTRL']
assert nxt35(P35V+'02casablanca07_CTRL')==[P35V+'03town_CTRL']
assert sel35(P35V+'03town_CTRL')==[P35V+'03town_a_CTRL',P35V+'03town_b_CTRL']
assert nxt35(P35V+'03town_a_CTRL')==[P35V+'04casablanca_CTRL']
assert nxt35(P35V+'03town_b_CTRL')==[P35V+'04casablanca_CTRL']
assert nxt35(P35V+'04casablanca_CTRL')==['__rockwell05_01casablanca01_CTRL']
EXP35={P35V+'03town_CTRL':[('デラウェア川……','Река Делавэр……'),('そんなことより','Лучше другое')]}
for k,pairs in EXP35.items():
 sc=cmds35(k);pc=cmdsp35(k)
 assert len(sc)==len(pc),k
 got=[]
 for (c,d),(c2,d2) in zip(sc,pc):
  assert c==c2,k
  if c=='selectlabel':
   assert {kk:vv for kk,vv in d.items() if kk!='label'}=={kk:vv for kk,vv in d2.items() if kk!='label'},k
   got.append((d['label'],d2['label']))
  else:assert d==d2,(k,c)
 assert got==pairs,k
stdif35={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev35(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
p35={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev35(P35V+'02casablanca03_MemPart')==[(0,'if',stdif35),(0,'else',{}),(0,'endif',{}),(25,'if',stdif35),(25,'else',{}),(25,'endif',{})]
assert ev35(P35V+'02casablanca04_a03_MemPart')==[(0,'if',stdif35),(0,'else',{}),(0,'endif',{}),(6,'if',stdif35),(6,'else',{}),(6,'endif',{})]
assert ev35(P35V+'02casablanca06_sub_nightmare_MemPart')==[(0,'if',stdif35),(0,'else',{}),(0,'endif',{}),(8,'if',stdif35),(8,'else',{}),(8,'endif',{})]
assert ev35(P35V+'02casablanca03')==[(29,'params',p35),(29,'call',{'clearAfter':False,'id':P35V+'02casablanca03_MemPart'}),(44,'if',{'query':[{'value':1,'name':'TextControl_MaxNecklace','exp':'=='}],'type':'or'}),(45,'endif',{})]
assert ev35(P35V+'02casablanca04_a03')==[(43,'params',p35),(43,'call',{'clearAfter':False,'id':P35V+'02casablanca04_a03_MemPart'})]
assert ev35(P35V+'02casablanca06_sub_nightmare')==[(15,'params',p35),(15,'call',{'clearAfter':False,'id':P35V+'02casablanca06_sub_nightmare_MemPart'})]
assert ev35(P35V+'02casablanca02_sub_necklace')==[(18,'params',{'randomFlg':False,'parameter':{'TextControl_MaxNecklace':'+1'},'global':False})]
_H35=chr(0x2010)
assert ev35(P35V+'03town_a')==[(18,'params',{'randomFlg':False,'parameter':{'Memo_Rockwell_Count_CR5_rockwell04_03town_a':_H35+'脳内市長'},'global':False})]
special35v={P35V+x for x in ('02casablanca02_sub_necklace','02casablanca03','02casablanca03_MemPart','02casablanca04_a03','02casablanca04_a03_MemPart','02casablanca06_sub_nightmare','02casablanca06_sub_nightmare_MemPart','03town_a')}
assert all(ev35(k)==[] for k in new35-special35v)
new34={x['scene'] for x in rows if x['scene'].startswith('__rockwell03_03dianapalace')}
rcov35=json.loads((mat/'rockwell_coverage_035.json').read_text())
assert set(rcov35['sections'])==new32|new33|new34|new35 and len(rcov35['sections'])==127
assert rcov35['source_blocks']==4143 and rcov35['voiced_blocks']==1664 and rcov35['screens']==4889
assert not rcov35['complete'] and rcov35['next_untranslated']=='__rockwell05_01casablanca01'
assert rcov35['route_name']=='ロックウェル編' and not rcov35['route_name_localized']
ltr35=json.loads((mat/'rockwell_transitions_035.json').read_text())
assert len(ltr35)==20 and all(x['source_chain_verified'] for x in ltr35)
assert ltr35[0]['control']==P35V+'01town_CTRL'
assert sum(1 for x in ltr35 if not x['control_unchanged'])==1
assert any(x['control']==P35V+'04casablanca_CTRL' and x['next_controls']==['__rockwell05_01casablanca01_CTRL'] for x in ltr35)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new35)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new35)
assert reading.count('## Роквелл — ')==17
assert reading.rstrip().endswith('Далее — rockwell05_01casablanca01.')
seq35v=[P35V+x for x in ('01town','02casablanca01','02casablanca02','02casablanca02_sub_necklace','02casablanca03','02casablanca04','02casablanca04_a01','02casablanca04_a02','02casablanca04_a03','02casablanca04_b','02casablanca05','02casablanca05_sub_ethan','02casablanca06_01','02casablanca06_02','02casablanca06_sub_nightmare','02casablanca06_sub_nightmare_MemPart','02casablanca07','03town','03town_a','03town_b','04casablanca')]
for x,y in zip(seq35v,seq35v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27(P35V+'02casablanca03_MemPart'))==screen_ids.index((P35V+'02casablanca03',29,pages_of27(P35V+'02casablanca03',29)))+1
assert screen_ids.index((P35V+'02casablanca03',30,1))==screen_ids.index(scr_last27(P35V+'02casablanca03_MemPart'))+1
assert screen_ids.index(scr_first27(P35V+'02casablanca04_a03_MemPart'))==screen_ids.index((P35V+'02casablanca04_a03',43,pages_of27(P35V+'02casablanca04_a03',43)))+1
assert screen_ids.index((P35V+'02casablanca04_a03',44,1))==screen_ids.index(scr_last27(P35V+'02casablanca04_a03_MemPart'))+1
assert (mat/'rockwell_coverage_035.json').is_file() and (mat/'rockwell_transitions_035.json').is_file()
'''
# Remove the old Release034 block, insert Release035 before the README assert.
i=src.index("# Release034:")
j=src.index("assert (root/'README_RU.md').is_file()",i)
src=src[:i]+RELEASE.strip()+"\n"+src[j:]
rep("archive=Path('LuckyDog_RU_patch_034.zip')","archive=Path('LuckyDog_RU_patch_035.zip')")
assert src.count('branch_translated_034')>0
src=src.replace('branch_translated_034','branch_translated_035')
rep("'？？？':'???'}", "'？？？':'???','リリー':'Лили','マックス':'Макс','デイヴ':'Дейв','デイヴの部下'+chr(0xFF11)+'\':\'Подчинённый Дейва 1\','デイヴの部下'+chr(0xFF12)+'\':\'Подчинённый Дейва 2\'}")
Path('translation_work/verify_patch_035.py').write_text(src)
print('verify_patch_035.py written',len(src))
