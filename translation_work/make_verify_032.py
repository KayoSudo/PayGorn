from pathlib import Path
import re
src=Path('translation_work/verify_patch_031.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_031.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_032.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_031');mat=root/'materials'","root=Path('LuckyDog_RU_patch_032');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(16170,2107,24267,6564,966)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(17683,1513,26077,7105,541)")
rep("assert r['modified_sections']==394 and r['untouched_sections_verified']==1473",
    "assert r['modified_sections']==456 and r['untouched_sections_verified']==1411")
rep("assert len(r['scene_statistics'])==382","assert len(r['scene_statistics'])==435")
rep("assert not r['runtime_tested_031']","assert not r['runtime_tested_032']")

# --- speaker names used in the Rockwell opening -------------------------------
rep("names.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})",
    "names.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})\n"
    "names.update({'デイヴ':'Дейв','ホーナス':'Хонас','男の声':'Мужской голос','スーツの男':'Мужчина в костюме'})\n"
    "names.update({'シカゴギャング'+chr(0xFF10+i):'Гангстер из Чикаго '+str(i) for i in range(1,5)})\n"
    "names.update({chr(0xFF27)+chr(0xFF24)+'ギャング'+chr(0xFF10+i):'Гангстер GD '+str(i) for i in (1,2)})\n"
    "names.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})")

rep("assert r['all_previous_sections_match_030_except_localized_memo_display']",
    "assert r['all_previous_sections_match_031_except_localized_memo_display']")
rep("assert len(expectedvoices)==966 and len(set(expectedvoices.values()))==966",
    "assert len(expectedvoices)==541 and len(set(expectedvoices.values()))==539")
rep("assert sum(vc.values())==966 and len(vc)==966","assert sum(vc.values())==541 and len(vc)==539")

# --- prior material: through patch 031, already localized -------------------
rep("prior=list(Path('LuckyDog_RU_patch_030/materials').glob('*_ru_script.txt'))\nassert len(prior)==352",
    "prior=list(Path('LuckyDog_RU_patch_031/materials').glob('*_ru_script.txt'))\nassert len(prior)==394")
rep("'patch031'","'patch032'")

# --- totals ----------------------------------------------------------------
rep("assert len(rows)==16170 and sum(bool(x['voice']) for x in rows)==6564",
    "assert len(rows)==17683 and sum(bool(x['voice']) for x in rows)==7105")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==16170",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==17683")
rep("assert (newblocks,newvoices)==(2107,966)","assert (newblocks,newvoices)==(1513,541)")
rep("and len(set(continuations))==335 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==415",
    "and len(set(continuations))==344 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==424")
rep("assert len(set(continuations))==335","assert len(set(continuations))==344")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_030/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==14063",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_031/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==16170")

# --- reading document -------------------------------------------------------
rep("reading=Path('LuckyDog_RU_031_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_030/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_032_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_031/materials/translation_reading.md').read_text()")
rep("Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.",
    "Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041. Роквелл переведён частично: rockwell01 (засада и Бакши), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace01.",count=7)
src2,nsub=re.subn(r"endswith\('Эпилог .*?Далее — rockwell03_03dianapalace01\.'\)","endswith('Далее — rockwell03_03dianapalace01.')",src,flags=re.S)
assert nsub==7,nsub
src=src2
rep("assert len(screen_ids)==24267 and len(set(screen_ids))==24267",
    "assert len(screen_ids)==26077 and len(set(screen_ids))==26077")

# --- report counters inside the release blocks ------------------------------
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(2107,966)",
    "assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1513,541)",count=8)

rep("'食堂']\n   choices.append","'食堂','バクシーの野郎のせいで','帳簿って何のことだよ','手錠をどうにかしないと','この先、どうやって逃げる','やっぱりヤク中かよ','麻薬――か','俺は知らねぇ','身内の裏切りだろ','話聞いてる場合じゃねえ','デイバンで、何を――？','これ以上聞いても無駄だ','もっと情報が要る','あのバケモノを、どうやったら殺せる？','誇りもなにもあったもんじゃねぇ','知ったことじゃねぇ','眼鏡野郎？','……ヴァ・カガーレ……','お前に何がわかる']\n   choices.append")
rep("if ui=='__prison02_01AM01_intro_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])",
    "if ui=='__prison02_01AM01_intro_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'] if ui in ('__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL') else ['Из-за Бакши','Что за бухгалтерия?'] if ui=='__rockwell01_01ambush05_CTRL' else ['Надо что-то сделать с наручниками','А дальше — как бежать?'] if ui=='__rockwell01_01ambush07_CTRL' else ['Всё же наркоман?','Наркотики――?'] if ui=='__rockwell01_02baksi01_CTRL' else ['Я не знаю','Предательство своих же, верно?'] if ui=='__rockwell01_02baksi02_CTRL' else ['Не время слушать','В Дайване, что――?'] if ui=='__rockwell03_02safehouse04_CTRL' else ['Дальше слушать бесполезно','Нужна ещё информация'] if ui=='__rockwell03_02safehouse04_b01_CTRL' else ['Как убить того монстра?','Никакой гордости нет'] if ui=='__rockwell03_02safehouse04_b01_b01_CTRL' else ['Не моё дело','Очкарик?'] if ui=='__rockwell03_02safehouse05_CTRL' else ['……Va a cagare……','Что ты понимаешь'] if ui=='__rockwell03_02safehouse06_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])")

rep("assert len(r['localized_choices'])==38 and len(r['localized_ui_sections'])==10",
    "assert len(r['localized_choices'])==56 and len(r['localized_ui_sections'])==19")
rep("r['memo_display_entries']==27 and r['memo_display_replacements']==35",
    "r['memo_display_entries']==40 and r['memo_display_replacements']==48",count=2)

rep(" MEMO_RU[(_k,_P+_ja)]=_P+_ru\nassert len(MEMO_RU)==27",
    " MEMO_RU[(_k,_P+_ja)]=_P+_ru\n"
    "MEMO_RU.update({('Memo_Rockwell_Count_Baxy_rockwell01_01ambush05_a','‐動く死体'):'‐Живой труп',('Memo_Rockwell_Count_Baxy_rockwell01_01ambush07_a','‐手錠'):'‐Наручники',('Memo_Rockwell_Count_CR5_rockwell01_01ambush07_b','‐虫ケラ'):'‐Насекомое',('Memo_Rockwell_Count_Baxy_rockwell01_02baksi01_a','‐駄目。絶対。'):'‐Нельзя. Ни за что.',('Memo_Rockwell_Count_CR5_rockwell01_02baksi01_b','‐郷愁'):'‐Ностальгия',('Memo_Rockwell_Count_CR5_rockwell01_02baksi02_b','‐内部抗争'):'‐Внутренняя борьба',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01','‐例のブツ'):'‐Тот товар',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01_b01','‐オメルタ'):'‐Омерта',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse05_b','‐ダーリン'):'‐Дарлинг',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse06_b','‐プランＢ'):'‐План B',('Memo_Rockwell_Flag_P_Hotel_01_rockwell03_02safehouse04_a01','‐猫溜まり'):'‐Кошачье сборище',('Memo_Rockwell_Flag_P_Hotel_02_rockwell03_02safehouse04_b01_a01','‐デイバン事情'):'‐Обстоятельства Дайвана',('Memo_Rockwell_Flag_P_Hotel_03_rockwell03_02safehouse04_b01_b01_a01','‐帳簿'):'‐Бухгалтерия'})\n"
    "assert len(MEMO_RU)==40")
rep("assert isinstance(memo_mat,list) and len(memo_mat)==27","assert isinstance(memo_mat,list) and len(memo_mat)==40")
rep("assert sum(e['occurrences'] for e in memo_mat)==35","assert sum(e['occurrences'] for e in memo_mat)==48")

# --- release 032: Rockwell opening ------------------------------------------
RELEASE = r'''
# Release032: Rockwell opening — ambush, Baksi, BOI and the safehouse start.
R32V=(['__rockwell01_01ambush%02d'%i for i in range(1,8)]
 +['__rockwell01_01ambush05_a','__rockwell01_01ambush05_a_MemPart','__rockwell01_01ambush05_b','__rockwell01_01ambush07_a','__rockwell01_01ambush07_b']
 +['__rockwell01_02baksi01','__rockwell01_02baksi01_a','__rockwell01_02baksi01_b','__rockwell01_02baksi02','__rockwell01_02baksi02_a','__rockwell01_02baksi02_b','__rockwell01_02baksi03','__rockwell01_02baksi04_MemPart','__rockwell01_02baksi05_MemPart','__rockwell01_02baksi06_A_MemPart','__rockwell01_02baksi06_B_MemPart']
 +['__rockwell02_01boi%02d'%i for i in range(1,4)]
 +['__rockwell03_01intro01','__rockwell03_01intro02','__rockwell03_01intro02_MemPart']
 +['__rockwell03_02safehouse01','__rockwell03_02safehouse02','__rockwell03_02safehouse03','__rockwell03_02safehouse04','__rockwell03_02safehouse04_a01','__rockwell03_02safehouse04_a02','__rockwell03_02safehouse04_a03','__rockwell03_02safehouse04_a04','__rockwell03_02safehouse04_b01','__rockwell03_02safehouse04_b01_a01','__rockwell03_02safehouse04_b01_b01','__rockwell03_02safehouse04_b01_b01_a01','__rockwell03_02safehouse04_b01_b01_a02','__rockwell03_02safehouse04_b01_b01_a03','__rockwell03_02safehouse04_b01_b01_a04','__rockwell03_02safehouse04_b01_b01_b01','__rockwell03_02safehouse04_b01_b01_b02','__rockwell03_02safehouse05','__rockwell03_02safehouse05_a','__rockwell03_02safehouse05_b','__rockwell03_02safehouse06','__rockwell03_02safehouse06_a','__rockwell03_02safehouse06_b','__rockwell03_02safehouse07'])
new32=set(R32V)
assert len(new32)==53,len(new32)
keys32v={x['scene'] for x in rows if x['scene'].startswith('__rockwell')}
assert keys32v==new32
jsons32=list(Path('translation_work').glob('*_ru_032.json'))
assert len(jsons32)==53
assert {'__'+p.name.removesuffix('_ru_032.json') for p in jsons32}==new32
assert all(k in changed for k in new32)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(1513,541)
assert r['rockwell_032_sections']==53 and r['rockwell_032_source_blocks']==1513
assert r['rockwell_032_voiced_blocks']==541 and r['rockwell_032_screens']==1810
assert not r['rockwell_032_complete']
assert r['rockwell_next_untranslated']=='__rockwell03_03dianapalace01'
# Controllers: 51 in the chain from __rockwell00_start_CTRL to safehouse07_CTRL.
# All stay byte-identical except the nine select menus whose labels localized.
C32V=(['__rockwell00_start_CTRL']
 +['__rockwell01_01ambush%02d_CTRL'%i for i in range(1,8)]
 +['__rockwell01_01ambush05_a_CTRL','__rockwell01_01ambush05_b_CTRL','__rockwell01_01ambush07_a_CTRL','__rockwell01_01ambush07_b_CTRL']
 +['__rockwell01_02baksi%02d_CTRL'%i for i in range(1,7)]
 +['__rockwell01_02baksi01_a_CTRL','__rockwell01_02baksi01_b_CTRL','__rockwell01_02baksi02_a_CTRL','__rockwell01_02baksi02_b_CTRL']
 +['__rockwell02_01boi%02d_CTRL'%i for i in range(1,4)]
 +['__rockwell03_01intro%02d_CTRL'%i for i in range(1,3)]
 +['__rockwell03_02safehouse%02d_CTRL'%i for i in range(1,8)]
 +['__rockwell03_02safehouse04_a%02d_CTRL'%i for i in range(1,5)]
 +['__rockwell03_02safehouse04_b01_CTRL','__rockwell03_02safehouse04_b01_a01_CTRL','__rockwell03_02safehouse04_b01_b01_CTRL','__rockwell03_02safehouse04_b01_b01_a%02d_CTRL'%1,'__rockwell03_02safehouse04_b01_b01_a02_CTRL','__rockwell03_02safehouse04_b01_b01_a03_CTRL','__rockwell03_02safehouse04_b01_b01_a04_CTRL','__rockwell03_02safehouse04_b01_b01_b01_CTRL','__rockwell03_02safehouse04_b01_b01_b02_CTRL']
 +['__rockwell03_02safehouse05_a_CTRL','__rockwell03_02safehouse05_b_CTRL','__rockwell03_02safehouse06_a_CTRL','__rockwell03_02safehouse06_b_CTRL'])
assert len(C32V)==51 and len(set(C32V))==51,C32V
UI32={'__rockwell01_01ambush05_CTRL','__rockwell01_01ambush07_CTRL','__rockwell01_02baksi01_CTRL','__rockwell01_02baksi02_CTRL','__rockwell03_02safehouse04_CTRL','__rockwell03_02safehouse04_b01_CTRL','__rockwell03_02safehouse04_b01_b01_CTRL','__rockwell03_02safehouse05_CTRL','__rockwell03_02safehouse06_CTRL'}
assert UI32<=set(C32V)
for k in C32V:
 assert k in op,k
 if k not in UI32:assert k not in changed,k
def cmds32(k):return commands(section(source,op,k))
def cmdsp32(k):return commands(section(patched,pp,k))
# The entry controller carries PlayPart + RouteName (left Japanese) + DebugIDView.
assert cmds32('__rockwell00_start_CTRL')==[('params',{'parameter':{'PlayPart':'Rockwell'},'global':False}),
 ('params',{'randomFlg':False,'parameter':{'RouteName':'ロックウェル編'},'global':False}),
 ('params',{'randomFlg':False,'parameter':{'DebugIDView':'rockwell00_start'},'global':False}),
 ('call',{'clearAfter':False,'id':'__rockwell00_start'}),
 ('call',{'clearAfter':True,'id':'__rockwell01_01ambush01_CTRL'})]
assert [d['id'] for c,d in cmds32('__rockwell03_02safehouse07_CTRL') if c=='call' and d.get('clearAfter')]==['__rockwell03_03dianapalace01_CTRL']
# Localized menus: identical command structure, only label strings differ.
EXP32={'__rockwell01_01ambush05_CTRL':[('バクシーの野郎のせいで','Из-за Бакши'),('帳簿って何のことだよ','Что за бухгалтерия?')],
 '__rockwell01_01ambush07_CTRL':[('手錠をどうにかしないと','Надо что-то сделать с наручниками'),('この先、どうやって逃げる','А дальше — как бежать?')],
 '__rockwell01_02baksi01_CTRL':[('やっぱりヤク中かよ','Всё же наркоман?'),('麻薬――か','Наркотики――?')],
 '__rockwell01_02baksi02_CTRL':[('俺は知らねぇ','Я не знаю'),('身内の裏切りだろ','Предательство своих же, верно?')],
 '__rockwell03_02safehouse04_CTRL':[('話聞いてる場合じゃねえ','Не время слушать'),('デイバンで、何を――？','В Дайване, что――?')],
 '__rockwell03_02safehouse04_b01_CTRL':[('これ以上聞いても無駄だ','Дальше слушать бесполезно'),('もっと情報が要る','Нужна ещё информация')],
 '__rockwell03_02safehouse04_b01_b01_CTRL':[('あのバケモノを、どうやったら殺せる？','Как убить того монстра?'),('誇りもなにもあったもんじゃねぇ','Никакой гордости нет')],
 '__rockwell03_02safehouse05_CTRL':[('知ったことじゃねぇ','Не моё дело'),('眼鏡野郎？','Очкарик?')],
 '__rockwell03_02safehouse06_CTRL':[('……ヴァ・カガーレ……','……Va a cagare……'),('お前に何がわかる','Что ты понимаешь')]}
for k,pairs in EXP32.items():
 sc=cmds32(k);pc=cmdsp32(k)
 assert len(sc)==len(pc),k
 got=[]
 for (c,d),(c2,d2) in zip(sc,pc):
  assert c==c2,k
  if c=='selectlabel':
   assert {kk:vv for kk,vv in d.items() if kk!='label'}=={kk:vv for kk,vv in d2.items() if kk!='label'},k
   got.append((d['label'],d2['label']))
  else:assert d==d2,(k,c)
 assert got==pairs,k
# Bodies: event-only hosts baksi04/05/06 call their MemParts at 0 (baksi06 calls
# both A and B); ambush05_a calls its MemPart after block 50 (memo at 11);
# intro02 calls its MemPart at 0 before its own blocks. MemParts wrap with
# StandardPlay if/else guards at 0 and at their end. Twelve sections carry a
# single memo params each; all other new bodies carry no events.
stdif32={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev32(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
p32={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
for k,nb in {'__rockwell01_01ambush05_a_MemPart':11,'__rockwell01_02baksi04_MemPart':60,'__rockwell01_02baksi05_MemPart':85,'__rockwell01_02baksi06_A_MemPart':33,'__rockwell01_02baksi06_B_MemPart':20,'__rockwell03_01intro02_MemPart':37}.items():
 assert ev32(k)==[(0,'if',stdif32),(0,'else',{}),(0,'endif',{}),(nb,'if',stdif32),(nb,'else',{}),(nb,'endif',{})],k
assert ev32('__rockwell01_02baksi04')==[(0,'params',p32),(0,'call',{'clearAfter':False,'id':'__rockwell01_02baksi04_MemPart'})]
assert ev32('__rockwell01_02baksi05')==[(0,'params',p32),(0,'call',{'clearAfter':False,'id':'__rockwell01_02baksi05_MemPart'})]
assert ev32('__rockwell01_02baksi06')==[(0,'params',p32),(0,'call',{'clearAfter':False,'id':'__rockwell01_02baksi06_A_MemPart'}),(0,'call',{'clearAfter':False,'id':'__rockwell01_02baksi06_B_MemPart'})]
_e5a=ev32('__rockwell01_01ambush05_a')
assert [(x[0],x[1]) for x in _e5a]==[(11,'params'),(50,'params'),(50,'call')]
assert _e5a[1][2]==p32 and _e5a[2][2]=={'clearAfter':False,'id':'__rockwell01_01ambush05_a_MemPart'}
assert '_Rockwell_Count_Baxy_rockwell01_01ambush05_a' in str(_e5a[0][2])
assert ev32('__rockwell03_01intro02')==[(0,'params',p32),(0,'call',{'clearAfter':False,'id':'__rockwell03_01intro02_MemPart'})]
memo32v={'__rockwell01_01ambush07_a':6,'__rockwell01_01ambush07_b':2,'__rockwell01_02baksi01_a':6,'__rockwell01_02baksi01_b':7,'__rockwell01_02baksi02_b':1,'__rockwell03_02safehouse04_a02':22,'__rockwell03_02safehouse04_b01_a01':2,'__rockwell03_02safehouse04_b01_b01_a01':5,'__rockwell03_02safehouse04_b01_b01':1,'__rockwell03_02safehouse04_b01_b01_b01':5,'__rockwell03_02safehouse05_b':1,'__rockwell03_02safehouse06_b':17}
for k,pos in memo32v.items():
 ev=ev32(k)
 assert len(ev)==1 and ev[0][0]==pos and ev[0][1]=='params',k
 assert list(ev[0][2]['parameter'].keys())[0].startswith('Memo_Rockwell_'),k
special32v={'__rockwell01_01ambush05_a_MemPart','__rockwell01_02baksi04_MemPart','__rockwell01_02baksi05_MemPart','__rockwell01_02baksi06_A_MemPart','__rockwell01_02baksi06_B_MemPart','__rockwell03_01intro02_MemPart','__rockwell01_01ambush05_a','__rockwell03_01intro02'}|set(memo32v)
assert all(ev32(k)==[] for k in new32-special32v)
# Recorded material is reproduced independently.
rcov32=json.loads((mat/'rockwell_coverage_032.json').read_text())
assert set(rcov32['sections'])==new32 and len(rcov32['sections'])==53
assert rcov32['source_blocks']==1513 and rcov32['voiced_blocks']==541 and rcov32['screens']==1810
assert not rcov32['complete'] and rcov32['next_untranslated']=='__rockwell03_03dianapalace01'
assert rcov32['route_name']=='ロックウェル編' and not rcov32['route_name_localized']
ltr32=json.loads((mat/'rockwell_transitions_032.json').read_text())
assert len(ltr32)==51 and all(x['source_chain_verified'] for x in ltr32)
assert ltr32[0]['control']=='__rockwell00_start_CTRL'
assert sum(1 for x in ltr32 if not x['control_unchanged'])==9
assert any(x['control']=='__rockwell03_02safehouse07_CTRL' and x['next_controls']==['__rockwell03_03dianapalace01_CTRL'] for x in ltr32)
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new32)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new32)
# Reading document: 8 Rockwell chapters; ambush05_a_MemPart sits inside ambush05_a.
assert reading.count('## Роквелл — ')==8
assert reading.rstrip().endswith('Далее — rockwell03_03dianapalace01.')
seq32v=['__rockwell01_01ambush01','__rockwell01_01ambush02','__rockwell01_01ambush03','__rockwell01_01ambush04','__rockwell01_01ambush05','__rockwell01_01ambush05_a','__rockwell01_01ambush05_b','__rockwell01_01ambush06','__rockwell01_01ambush07','__rockwell01_01ambush07_a','__rockwell01_01ambush07_b','__rockwell01_02baksi01','__rockwell01_02baksi01_a','__rockwell01_02baksi01_b','__rockwell01_02baksi02','__rockwell01_02baksi02_a','__rockwell01_02baksi02_b','__rockwell01_02baksi03','__rockwell01_02baksi04_MemPart','__rockwell01_02baksi05_MemPart','__rockwell01_02baksi06_A_MemPart','__rockwell01_02baksi06_B_MemPart','__rockwell02_01boi01','__rockwell02_01boi02','__rockwell02_01boi03','__rockwell03_01intro01','__rockwell03_01intro02_MemPart','__rockwell03_01intro02','__rockwell03_02safehouse01','__rockwell03_02safehouse02','__rockwell03_02safehouse03','__rockwell03_02safehouse04','__rockwell03_02safehouse04_a01','__rockwell03_02safehouse04_a02','__rockwell03_02safehouse04_a03','__rockwell03_02safehouse04_a04','__rockwell03_02safehouse04_b01','__rockwell03_02safehouse04_b01_a01','__rockwell03_02safehouse04_b01_b01','__rockwell03_02safehouse04_b01_b01_a01','__rockwell03_02safehouse04_b01_b01_a02','__rockwell03_02safehouse04_b01_b01_a03','__rockwell03_02safehouse04_b01_b01_a04','__rockwell03_02safehouse04_b01_b01_b01','__rockwell03_02safehouse04_b01_b01_b02','__rockwell03_02safehouse05','__rockwell03_02safehouse05_a','__rockwell03_02safehouse05_b','__rockwell03_02safehouse06','__rockwell03_02safehouse06_a','__rockwell03_02safehouse06_b','__rockwell03_02safehouse07']
for x,y in zip(seq32v,seq32v[1:]):
 if (x,y)==('__rockwell01_01ambush05_a','__rockwell01_01ambush05_b'):continue
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27('__rockwell01_01ambush05_a_MemPart'))==screen_ids.index(('__rockwell01_01ambush05_a',50,pages_of27('__rockwell01_01ambush05_a',50)))+1
assert screen_ids.index(('__rockwell01_01ambush05_a',51,1))==screen_ids.index(scr_last27('__rockwell01_01ambush05_a_MemPart'))+1
assert (mat/'rockwell_coverage_032.json').is_file() and (mat/'rockwell_transitions_032.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)

rep("archive=Path('LuckyDog_RU_patch_031.zip')","archive=Path('LuckyDog_RU_patch_032.zip')")
assert src.count('branch_translated_031')>0
src=src.replace('branch_translated_031','branch_translated_032')
Path('translation_work/verify_patch_032.py').write_text(src)
print('verify_patch_032.py written',len(src))
