from pathlib import Path
src=Path('translation_work/verify_patch_033.py').read_text()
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

rep('"""Independent final regression checks + release ZIP. Run after build_patch_033.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_034.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_033');mat=root/'materials'","root=Path('LuckyDog_RU_patch_034');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(18369,686,26873,7354,249)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(18840,471,27388,7665,311)")
rep("assert r['modified_sections']==488 and r['untouched_sections_verified']==1379",
    "assert r['modified_sections']==514 and r['untouched_sections_verified']==1353")
rep("assert len(r['scene_statistics'])==464","assert len(r['scene_statistics'])==486")
rep("assert not r['runtime_tested_033']","assert not r['runtime_tested_034']")
rep("assert r['all_previous_sections_match_032_except_localized_memo_display']",
    "assert r['all_previous_sections_match_033_except_localized_memo_display']")
rep("assert len(expectedvoices)==249 and len(set(expectedvoices.values()))==247",
    "assert len(expectedvoices)==311 and len(set(expectedvoices.values()))==311")
rep("assert sum(vc.values())==249 and len(vc)==247","assert sum(vc.values())==311 and len(vc)==311")
rep("prior=list(Path('LuckyDog_RU_patch_032/materials').glob('*_ru_script.txt'))\nassert len(prior)==456",
    "prior=list(Path('LuckyDog_RU_patch_033/materials').glob('*_ru_script.txt'))\nassert len(prior)==488")
rep("'patch033'","'patch034'")
rep("assert len(rows)==18369 and sum(bool(x['voice']) for x in rows)==7354",
    "assert len(rows)==18840 and sum(bool(x['voice']) for x in rows)==7665")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==18369",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==18840")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_032/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==17683",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_033/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==18369")
rep("reading=Path('LuckyDog_RU_033_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_032/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_034_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_033/materials/translation_reading.md').read_text()")
rep("assert len(screen_ids)==26873 and len(set(screen_ids))==26873",
    "assert len(screen_ids)==27388 and len(set(screen_ids))==27388")
n1=repall("(686,249)","(471,311)"); print('(686,249) replaced',n1)
n2=repall("endswith('Далее — rockwell03_03dianapalace13.')","endswith('Далее — rockwell04_01town.')"); print('endswith replaced',n2)
n3=repall("reading.count('## Роквелл — ')==12","reading.count('## Роквелл — ')==14"); print('chapters replaced',n3)
n4=repall("assert r['rockwell_next_untranslated']=='__rockwell03_03dianapalace13'","assert r['rockwell_next_untranslated']=='__rockwell04_01town'"); print('next replaced',n4)
rep("assert keys33v==new33","assert new33<=keys33v")
rep("'お前に何がわかる','めんどくせぇ','しょうがねぇ','飽きたな','投げる','やめる']\n   choices.append",
    "'お前に何がわかる','めんどくせぇ','しょうがねぇ','飽きたな','投げる','やめる','イーサンに伝える','バクシーに伝える','黙っておく','俺はもうＣＲ：５じゃねえ','用件言ってくれ','言わねぇ','知らねぇ','デイバンには戻らねえ','殺す価値もねぇ、ってのか？']\n   choices.append")
rep("if ui=='__rockwell03_03dianapalace09_b01_b01_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])",
    "if ui=='__rockwell03_03dianapalace09_b01_b01_CTRL' else ['Итану','Бакши','Промолчать'] if ui=='__rockwell03_03dianapalace17_CTRL' else ['Не CR:5 уже','Говори дело'] if ui=='__rockwell03_03dianapalace18_CTRL' else ['Не скажу','Не знаю'] if ui=='__rockwell03_03dianapalace19_CTRL' else ['Не вернусь','Убить не стоит?'] if ui=='__rockwell03_03dianapalace20_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])")
rep("assert len(r['localized_choices'])==62 and len(r['localized_ui_sections'])==22",
    "assert len(r['localized_choices'])==71 and len(r['localized_ui_sections'])==26")
rep("r['memo_display_entries']==45 and r['memo_display_replacements']==53",
    "r['memo_display_entries']==52 and r['memo_display_replacements']==60",count=2)

_H=chr(0x2010)
_MEMO34=[]
for _k,_v,_r in [('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a','タレコミ','Наводка'),
                 ('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b','タレコミ','Наводка'),
                 ('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a','ゴミクズ','Отброс'),
                 ('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b','有名人','Знаменитость'),
                 ('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a','秘密厳守','Хранить тайну'),
                 ('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a','野良犬','Бродячий пёс'),
                 ('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b','負け犬','Проигравший пёс')]:
    _MEMO34.append('(%s,%s):%s'%(repr(_k),repr(_H+_v),repr(_H+_r)))
_upd='MEMO_RU.update({'+','.join(_MEMO34)+'})\n'
rep("\nassert len(MEMO_RU)==45","\n"+_upd+"assert len(MEMO_RU)==52")
rep("assert isinstance(memo_mat,list) and len(memo_mat)==45","assert isinstance(memo_mat,list) and len(memo_mat)==52")
rep("assert sum(e['occurrences'] for e in memo_mat)==53","assert sum(e['occurrences'] for e in memo_mat)==60")

RELEASE = r'''
# Release034: Diana Palace — Chicago talks, Ethan reveals Gian as Lucky Dog, four choices.
P34V='__rockwell03_03dianapalace'
R34V=[P34V+x for x in ('13','14','14_MemPart','15','16','17','17_a','17_b','17_c','18','18_a','18_b','19','19_a','19_b','20','20_a','20_b','21','21_a','21_b','22')]
new34=set(R34V)
assert len(new34)==22,len(new34)
keys34v={x['scene'] for x in rows if x['scene'].startswith(P34V)}
assert new34<=keys34v
jsons34=list(Path('translation_work').glob('*_ru_034.json'))
assert len(jsons34)==22
assert {'__'+p.name.removesuffix('_ru_034.json') for p in jsons34}==new34
assert all(k in changed for k in new34)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(471,311)
assert r['rockwell_034_sections']==22 and r['rockwell_034_source_blocks']==471
assert r['rockwell_034_voiced_blocks']==311 and r['rockwell_034_screens']==515
assert not r['rockwell_034_complete']
assert r['rockwell_next_untranslated']=='__rockwell04_01town'
# Controllers: 21 in the chain (13_CTRL … 22_CTRL plus the 17/18/19/20 choice
# subtrees and the 21 gate). All stay byte-identical except the four select
# menus whose labels localized.
C34V=[P34V+x for x in ('13_CTRL','14_CTRL','15_CTRL','16_CTRL','17_CTRL','17_a_CTRL','17_b_CTRL','17_c_CTRL','18_CTRL','18_a_CTRL','18_b_CTRL','19_CTRL','19_a_CTRL','19_b_CTRL','20_CTRL','20_a_CTRL','20_b_CTRL','21_CTRL','21_a_CTRL','21_b_CTRL','22_CTRL')]
assert len(C34V)==21 and len(set(C34V))==21,C34V
UI34={P34V+'17_CTRL',P34V+'18_CTRL',P34V+'19_CTRL',P34V+'20_CTRL'}
assert UI34<=set(C34V)
for k in C34V:
 assert k in op,k
 if k not in UI34:assert k not in changed,k
def cmds34(k):return commands(section(source,op,k))
def cmdsp34(k):return commands(section(patched,pp,k))
def nxt34(k):return [d['id'] for c,d in cmds34(k) if c=='call' and d.get('clearAfter')]
def sel34(k):return [d['call'] for c,d in cmds34(k) if c=='selectlabel']
# The 12_CTRL_SUB chain (verified in Release033) routes to dianapalace13_CTRL;
# the chain then runs 13→…→17 select, eighteen/nineteen/twenty selects, the
# 21 gate on Count_CR5<=5, and lands at __rockwell04_01town_CTRL.
assert nxt34(P34V+'12_CTRL_SUB')==[P34V+'13_CTRL',P34V+'12_CTRL_SUB02']
assert nxt34(P34V+'13_CTRL')==[P34V+'14_CTRL']
assert nxt34(P34V+'16_CTRL')==[P34V+'17_CTRL']
assert sel34(P34V+'17_CTRL')==[P34V+'17_a_CTRL',P34V+'17_b_CTRL',P34V+'17_c_CTRL']
assert sel34(P34V+'18_CTRL')==[P34V+'18_a_CTRL',P34V+'18_b_CTRL']
assert sel34(P34V+'19_CTRL')==[P34V+'19_a_CTRL',P34V+'19_b_CTRL']
assert sel34(P34V+'20_CTRL')==[P34V+'20_a_CTRL',P34V+'20_b_CTRL']
assert nxt34(P34V+'21_CTRL')==[P34V+'21_a_CTRL',P34V+'21_b_CTRL']
assert nxt34(P34V+'22_CTRL')==['__rockwell04_01town_CTRL']
# Localized menus: identical command structure, only label strings differ.
EXP34={P34V+'17_CTRL':[('イーサンに伝える','Итану'),('バクシーに伝える','Бакши'),('黙っておく','Промолчать')],
 P34V+'18_CTRL':[('俺はもうＣＲ：５じゃねえ','Не CR:5 уже'),('用件言ってくれ','Говори дело')],
 P34V+'19_CTRL':[('言わねぇ','Не скажу'),('知らねぇ','Не знаю')],
 P34V+'20_CTRL':[('デイバンには戻らねえ','Не вернусь'),('殺す価値もねぇ、ってのか？','Убить не стоит?')]}
for k,pairs in EXP34.items():
 sc=cmds34(k);pc=cmdsp34(k)
 assert len(sc)==len(pc),k
 got=[]
 for (c,d),(c2,d2) in zip(sc,pc):
  assert c==c2,k
  if c=='selectlabel':
   assert {kk:vv for kk,vv in d.items() if kk!='label'}=={kk:vv for kk,vv in d2.items() if kk!='label'},k
   got.append((d['label'],d2['label']))
  else:assert d==d2,(k,c)
 assert got==pairs,k
# Bodies: dianapalace14 after block 11 caps LuckyPoint at 70 (LuckyExceed=0,
# conditional =70, LuckyProcess), sets StandardPlay=1 and calls 14_MemPart;
# the MemPart wraps with StandardPlay guards at 0 and at its end (21). The
# seven branch sections carry single memo params at the recorded positions.
stdif34={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev34(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
p34={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
lp34={'clearAfter':False,'id':'__LuckyProcess'}
assert ev34(P34V+'14_MemPart')==[(0,'if',stdif34),(0,'else',{}),(0,'endif',{}),(21,'if',stdif34),(21,'else',{}),(21,'endif',{})]
assert ev34(P34V+'14')==[(11,'params',{'randomFlg':False,'parameter':{'LuckyExceed':'=0'},'global':False}),(11,'if',{'query':[{'value':70,'name':'LuckyPoint','exp':'>'}],'type':'or'}),(11,'params',{'randomFlg':False,'parameter':{'LuckyPoint':'=70'},'global':False}),(11,'endif',{}),(11,'call',lp34),(11,'params',p34),(11,'call',{'clearAfter':False,'id':P34V+'14_MemPart'})]
_H34=chr(0x2010)
def _mp34(mk,mv):return {'randomFlg':False,'parameter':{mk:mv},'global':False}
memo34v={P34V+'17_a':(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a','タレコミ'),
 P34V+'17_b':(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b','タレコミ'),
 P34V+'18_a':(5,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a','ゴミクズ'),
 P34V+'18_b':(1,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b','有名人'),
 P34V+'19_a':(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a','秘密厳守'),
 P34V+'20_a':(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a','野良犬'),
 P34V+'20_b':(7,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b','負け犬')}
for k,(pos,mk,mv) in memo34v.items():
 assert ev34(k)==[(pos,'params',_mp34(mk,_H34+mv))],k
special34v={P34V+'14',P34V+'14_MemPart'}|set(memo34v)
assert all(ev34(k)==[] for k in new34-special34v)
# Recorded material is reproduced independently.
rcov34=json.loads((mat/'rockwell_coverage_034.json').read_text())
assert set(rcov34['sections'])==new32|new33|new34 and len(rcov34['sections'])==104
assert rcov34['source_blocks']==3356 and rcov34['voiced_blocks']==1350 and rcov34['screens']==3917
assert not rcov34['complete'] and rcov34['next_untranslated']=='__rockwell04_01town'
assert rcov34['route_name']=='ロックウェル編' and not rcov34['route_name_localized']
ltr34=json.loads((mat/'rockwell_transitions_034.json').read_text())
assert len(ltr34)==21 and all(x['source_chain_verified'] for x in ltr34)
assert ltr34[0]['control']==P34V+'13_CTRL'
assert sum(1 for x in ltr34 if not x['control_unchanged'])==4
assert any(x['control']==P34V+'22_CTRL' and x['next_controls']==['__rockwell04_01town_CTRL'] for x in ltr34)
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new34)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new34)
# Reading document: 14 Rockwell chapters; 14_MemPart sits inside dianapalace14
# after its block 11.
assert reading.count('## Роквелл — ')==14
assert reading.rstrip().endswith('Далее — rockwell04_01town.')
seq34v=[P34V+x for x in ('13','14','15','16','17','17_a','17_b','17_c','18','18_a','18_b','19','19_a','19_b','20','20_a','20_b','21','21_a','21_b','22')]
for x,y in zip(seq34v,seq34v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27(P34V+'14_MemPart'))==screen_ids.index((P34V+'14',11,pages_of27(P34V+'14',11)))+1
assert screen_ids.index((P34V+'14',12,1))==screen_ids.index(scr_last27(P34V+'14_MemPart'))+1
assert (mat/'rockwell_coverage_034.json').is_file() and (mat/'rockwell_transitions_034.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)
rep("archive=Path('LuckyDog_RU_patch_033.zip')","archive=Path('LuckyDog_RU_patch_034.zip')")
assert src.count('branch_translated_033')>0
src=src.replace('branch_translated_033','branch_translated_034')
Path('translation_work/verify_patch_034.py').write_text(src)
print('verify_patch_034.py written',len(src))
