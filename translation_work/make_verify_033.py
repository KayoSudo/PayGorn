from pathlib import Path
import re
src=Path('translation_work/verify_patch_032.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_032.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_033.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_032');mat=root/'materials'","root=Path('LuckyDog_RU_patch_033');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(17683,1513,26077,7105,541)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(18369,686,26873,7354,249)")
rep("assert r['modified_sections']==456 and r['untouched_sections_verified']==1411",
    "assert r['modified_sections']==488 and r['untouched_sections_verified']==1379")
rep("assert len(r['scene_statistics'])==435","assert len(r['scene_statistics'])==464")
rep("assert not r['runtime_tested_032']","assert not r['runtime_tested_033']")

rep("names.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})",
    "names.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})\n"
    "names.update({'イーサン':'Итан','コロンビ':'Коломби','ディーラー':'Дилер','マーグロ':'Магро'})\n"
    "names.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(1,5)})")

rep("assert r['all_previous_sections_match_031_except_localized_memo_display']",
    "assert r['all_previous_sections_match_032_except_localized_memo_display']")
rep("assert len(expectedvoices)==541 and len(set(expectedvoices.values()))==539",
    "assert len(expectedvoices)==249 and len(set(expectedvoices.values()))==247")
rep("assert sum(vc.values())==541 and len(vc)==539","assert sum(vc.values())==249 and len(vc)==247")

rep("prior=list(Path('LuckyDog_RU_patch_031/materials').glob('*_ru_script.txt'))\nassert len(prior)==394",
    "prior=list(Path('LuckyDog_RU_patch_032/materials').glob('*_ru_script.txt'))\nassert len(prior)==456")
rep("'patch032'","'patch033'")

rep("assert len(rows)==17683 and sum(bool(x['voice']) for x in rows)==7105",
    "assert len(rows)==18369 and sum(bool(x['voice']) for x in rows)==7354")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==17683",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==18369")
rep("assert (newblocks,newvoices)==(1513,541)","assert (newblocks,newvoices)==(686,249)")
rep("and len(set(continuations))==344 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==424",
    "and len(set(continuations))==349 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==429")
rep("assert len(set(continuations))==344","assert len(set(continuations))==349")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_031/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==16170",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_032/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==17683")

rep("reading=Path('LuckyDog_RU_032_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_031/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_033_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_032/materials/translation_reading.md').read_text()")
rep("endswith('Далее — rockwell03_03dianapalace01.')","endswith('Далее — rockwell03_03dianapalace13.')",count=8)
rep("assert len(screen_ids)==26077 and len(set(screen_ids))==26077",
    "assert len(screen_ids)==26873 and len(set(screen_ids))==26873")

rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1513,541)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(686,249)",count=9)
rep("assert r['rockwell_next_untranslated']=='__rockwell03_03dianapalace01'",
    "assert r['rockwell_next_untranslated']=='__rockwell03_03dianapalace13'")

rep("'お前に何がわかる']\n   choices.append",
    "'お前に何がわかる','めんどくせぇ','しょうがねぇ','飽きたな','投げる','やめる']\n   choices.append")
rep("if ui=='__rockwell03_02safehouse06_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])",
    "if ui=='__rockwell03_02safehouse06_CTRL' else ['Надоело','Нельзя иначе'] if ui=='__rockwell03_03dianapalace09_CTRL' else ['Надоело ведь','Бросать'] if ui=='__rockwell03_03dianapalace09_b01_CTRL' else ['Прекратить','Бросать'] if ui=='__rockwell03_03dianapalace09_b01_b01_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])")

rep("assert len(r['localized_choices'])==56 and len(r['localized_ui_sections'])==19",
    "assert len(r['localized_choices'])==62 and len(r['localized_ui_sections'])==22")
rep("r['memo_display_entries']==40 and r['memo_display_replacements']==48",
    "r['memo_display_entries']==45 and r['memo_display_replacements']==53",count=2)

_H=chr(0x2010); _Q=chr(0x201C); _Q2=chr(0x201D)
def _ja(s): return _H+_Q+s+_Q2
_MEMO33=[]
for _k,_v in [('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A','9'),
              ('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B','3'),
              ('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01','12'),
              ('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02','11')]:
    _MEMO33.append('(%s,%s):%s'%(repr(_k),repr(_ja(_v)),repr(_ja(_v))))
_MEMO33.append('(%s,%s):%s'%(repr('Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02'),repr(_H+'LUCKYDOG_1'),repr(_H+'LUCKYDOG_1')))
_upd='MEMO_RU.update({'+','.join(_MEMO33)+'})\n'
rep("\nassert len(MEMO_RU)==40","\n"+_upd+"assert len(MEMO_RU)==45")
rep("assert isinstance(memo_mat,list) and len(memo_mat)==40","assert isinstance(memo_mat,list) and len(memo_mat)==45")
rep("assert sum(e['occurrences'] for e in memo_mat)==48","assert sum(e['occurrences'] for e in memo_mat)==53")

RELEASE = r'''
# Release033: Diana Palace hotel — card game with Magro and the bad-end branch.
P33V='__rockwell03_03dianapalace'
R33V=[P33V+x for x in ('01','02','03','04_MemPart','04_sub_cr5','05','06','06_sub01_ethan','07_a','07_b','08','08_sub','09','09_a01','09_b01','09_b01_a01','09_b01_b01','09_b01_b02','10','10_sub_ethan','11','11_MemPart','11_sub_ethan','12','12_badend01','12_badend01_sub','12_badend02','12_badend03','12_badend03_MemPart')]
new33=set(R33V)
assert len(new33)==29,len(new33)
keys33v={x['scene'] for x in rows if x['scene'].startswith(P33V)}
assert keys33v==new33
jsons33=list(Path('translation_work').glob('*_ru_033.json'))
assert len(jsons33)==29
assert {'__'+p.name.removesuffix('_ru_033.json') for p in jsons33}==new33
assert all(k in changed for k in new33)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(686,249)
assert r['rockwell_033_sections']==29 and r['rockwell_033_source_blocks']==686
assert r['rockwell_033_voiced_blocks']==249 and r['rockwell_033_screens']==796
assert not r['rockwell_033_complete']
assert r['rockwell_next_untranslated']=='__rockwell03_03dianapalace13'
# Controllers: 32 in the chain (dianapalace01_CTRL … 12_badend03_CTRL plus the
# 12_CTRL_SUB dice chain). All stay byte-identical except the three select
# menus of the dice/revolver sequence whose labels localized.
C33V=[P33V+x for x in ('01_CTRL','02_CTRL','03_CTRL','04_CTRL','04_sub_cr5_CTRL','05_CTRL','06_CTRL','06_sub01_ethan_CTRL','07_CTRL','07_a_CTRL','07_b_CTRL','08_CTRL','08_sub_CTRL','09_CTRL','09_a01_CTRL','09_b01_CTRL','09_b01_a01_CTRL','09_b01_b01_CTRL','09_b01_b02_CTRL','10_CTRL','10_sub_ethan_CTRL','11_CTRL','11_sub_ethan_CTRL','12_CTRL','12_CTRL_SUB','12_CTRL_SUB02','12_CTRL_SUB02_dice','12_CTRL_SUB02_dice_sub','12_badend01_CTRL','12_badend01_sub_CTRL','12_badend02_CTRL','12_badend03_CTRL')]
assert len(C33V)==32 and len(set(C33V))==32,C33V
UI33={P33V+'09_CTRL',P33V+'09_b01_CTRL',P33V+'09_b01_b01_CTRL'}
assert UI33<=set(C33V)
for k in C33V:
 assert k in op,k
 if k not in UI33:assert k not in changed,k
def cmds33(k):return commands(section(source,op,k))
def cmdsp33(k):return commands(section(patched,pp,k))
def nxt33(k):return [d['id'] for c,d in cmds33(k) if c=='call' and d.get('clearAfter')]
# safehouse07 hands over to dianapalace01 (verified in Release032); the bad-end
# tail ends at __EndingNormal, and the 12_CTRL_SUB chain routes either to
# dianapalace13_CTRL or into the bad-end by flags and the Xaicologic dice.
assert nxt33(P33V+'12_badend03_CTRL')==['__EndingNormal']
assert nxt33(P33V+'12_CTRL')==[P33V+'12_badend01_CTRL',P33V+'12_CTRL_SUB']
assert nxt33(P33V+'12_CTRL_SUB')==[P33V+'13_CTRL',P33V+'12_CTRL_SUB02']
assert nxt33(P33V+'12_CTRL_SUB02')==[P33V+'12_CTRL_SUB02_dice',P33V+'12_badend01_CTRL']
assert nxt33(P33V+'12_CTRL_SUB02_dice')==[P33V+'12_CTRL_SUB02_dice_sub',P33V+'13_CTRL']
assert nxt33(P33V+'12_CTRL_SUB02_dice_sub')==[P33V+'13_CTRL',P33V+'12_badend01_CTRL']
# Localized menus: identical command structure, only label strings differ.
EXP33={P33V+'09_CTRL':[('めんどくせぇ','Надоело'),('しょうがねぇ','Нельзя иначе')],
 P33V+'09_b01_CTRL':[('飽きたな','Надоело ведь'),('投げる','Бросать')],
 P33V+'09_b01_b01_CTRL':[('やめる','Прекратить'),('投げる','Бросать')]}
for k,pairs in EXP33.items():
 sc=cmds33(k);pc=cmdsp33(k)
 assert len(sc)==len(pc),k
 got=[]
 for (c,d),(c2,d2) in zip(sc,pc):
  assert c==c2,k
  if c=='selectlabel':
   assert {kk:vv for kk,vv in d.items() if kk!='label'}=={kk:vv for kk,vv in d2.items() if kk!='label'},k
   got.append((d['label'],d2['label']))
  else:assert d==d2,(k,c)
 assert got==pairs,k
# Bodies: event-only hosts dianapalace04 (at 0) and dianapalace07 (no call —
# its controller gates straight to 07_a/07_b) carry no text of their own;
# dianapalace11 calls its MemPart after block 14 and 12_badend03 after its last
# block 55. The three MemParts wrap with StandardPlay if/else guards at 0 and
# at their end. dianapalace08 carries an internal LuckyPoint+20 at block 44.
# The dice subtree carries memo params interleaved with LuckyPoint calls.
stdif33={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev33(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
p33={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
lp33={'clearAfter':False,'id':'__LuckyProcess'}
for k,nb in {P33V+'04_MemPart':30,P33V+'11_MemPart':11,P33V+'12_badend03_MemPart':14}.items():
 assert ev33(k)==[(0,'if',stdif33),(0,'else',{}),(0,'endif',{}),(nb,'if',stdif33),(nb,'else',{}),(nb,'endif',{})],k
assert ev33(P33V+'04')==[(0,'params',p33),(0,'call',{'clearAfter':False,'id':P33V+'04_MemPart'})]
assert ev33(P33V+'11')==[(14,'params',p33),(14,'call',{'clearAfter':False,'id':P33V+'11_MemPart'})]
assert ev33(P33V+'12_badend03')==[(55,'params',p33),(55,'call',{'clearAfter':False,'id':P33V+'12_badend03_MemPart'})]
assert ev33(P33V+'08')==[(44,'params',{'randomFlg':False,'parameter':{'LuckyPoint':'+20'},'global':False}),(44,'call',lp33)]
_H33=chr(0x2010);_Q33=chr(0x201C);_Q233=chr(0x201D)
def _mj33(s):return _H33+_Q33+s+_Q233
def _mp33(mk,mv):return {'randomFlg':False,'parameter':{mk:mv},'global':False}
def _lpp33(v):return {'randomFlg':False,'parameter':{'LuckyPoint':v},'global':False}
assert ev33(P33V+'09_b01')==[(20,'params',_mp33('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A',_mj33('9'))),(20,'params',_lpp33('+10')),(20,'call',lp33),(24,'params',_mp33('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B',_mj33('3'))),(25,'params',_lpp33('+20')),(25,'call',lp33)]
assert ev33(P33V+'09_b01_b01')==[(2,'params',_mp33('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01',_mj33('12'))),(2,'params',_lpp33('+35')),(2,'call',lp33)]
assert ev33(P33V+'09_b01_b02')==[(5,'params',_mp33('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02',_mj33('11'))),(5,'params',_lpp33('+55')),(5,'call',lp33),(16,'params',_mp33('Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02',_H33+'LUCKYDOG_1'))]
special33v={P33V+'04_MemPart',P33V+'11_MemPart',P33V+'12_badend03_MemPart',P33V+'08',P33V+'11',P33V+'12_badend03',P33V+'09_b01',P33V+'09_b01_b01',P33V+'09_b01_b02'}
assert all(ev33(k)==[] for k in new33-special33v)
# Recorded material is reproduced independently.
rcov33=json.loads((mat/'rockwell_coverage_033.json').read_text())
assert set(rcov33['sections'])==new32|new33 and len(rcov33['sections'])==82
assert rcov33['source_blocks']==2199 and rcov33['voiced_blocks']==790 and rcov33['screens']==2606
assert not rcov33['complete'] and rcov33['next_untranslated']=='__rockwell03_03dianapalace13'
assert rcov33['route_name']=='ロックウェル編' and not rcov33['route_name_localized']
ltr33=json.loads((mat/'rockwell_transitions_033.json').read_text())
assert len(ltr33)==32 and all(x['source_chain_verified'] for x in ltr33)
assert ltr33[0]['control']==P33V+'01_CTRL'
assert sum(1 for x in ltr33 if not x['control_unchanged'])==3
assert any(x['control']==P33V+'12_badend03_CTRL' and x['next_controls']==['__EndingNormal'] for x in ltr33)
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new33)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new33)
# Reading document: 12 Rockwell chapters; 11_MemPart sits inside dianapalace11
# after its block 14, 12_badend03_MemPart follows the badend03 tail.
assert reading.count('## Роквелл — ')==12
assert reading.rstrip().endswith('Далее — rockwell03_03dianapalace13.')
seq33v=[P33V+x for x in ('01','02','03','04_MemPart','04_sub_cr5','05','06','06_sub01_ethan','07_a','07_b','08','08_sub','09','09_a01','09_b01','09_b01_a01','09_b01_b01','09_b01_b02','10','10_sub_ethan','11','11_sub_ethan','12','12_badend01','12_badend01_sub','12_badend02','12_badend03')]
for x,y in zip(seq33v,seq33v[1:]):
 if (x,y)==(P33V+'11',P33V+'11_sub_ethan'):continue
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27(P33V+'11_MemPart'))==screen_ids.index((P33V+'11',14,pages_of27(P33V+'11',14)))+1
assert screen_ids.index((P33V+'11',15,1))==screen_ids.index(scr_last27(P33V+'11_MemPart'))+1
assert screen_ids.index(scr_first27(P33V+'12_badend03_MemPart'))==screen_ids.index((P33V+'12_badend03',55,pages_of27(P33V+'12_badend03',55)))+1
assert (mat/'rockwell_coverage_033.json').is_file() and (mat/'rockwell_transitions_033.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("assert keys32v==new32","assert new32<=keys32v")
rep("assert reading.count('## Роквелл — ')==8","assert reading.count('## Роквелл — ')==12")
rep("archive=Path('LuckyDog_RU_patch_032.zip')","archive=Path('LuckyDog_RU_patch_033.zip')")
assert src.count('branch_translated_032')>0
src=src.replace('branch_translated_032','branch_translated_033')
Path('translation_work/verify_patch_033.py').write_text(src)
print('verify_patch_033.py written',len(src))
