from pathlib import Path
src=Path('translation_work/build_patch_031.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

# branch_translated keys advance to 032 everywhere
assert src.count('branch_translated_031')>=8,src.count('branch_translated_031')
src=src.replace('branch_translated_031','branch_translated_032')

# --- scene registration ------------------------------------------------------
# All 53 rockwell text sections carry message blocks; the numbered hosts
# baksi04/05/06 are event-only (params+call to their MemParts), so they are not
# registered, while their MemParts are.
NEW032=(['rockwell01_01ambush01','rockwell01_01ambush02','rockwell01_01ambush03','rockwell01_01ambush04','rockwell01_01ambush05','rockwell01_01ambush05_a','rockwell01_01ambush05_a_MemPart','rockwell01_01ambush05_b','rockwell01_01ambush06','rockwell01_01ambush07','rockwell01_01ambush07_a','rockwell01_01ambush07_b']
+['rockwell01_02baksi01','rockwell01_02baksi01_a','rockwell01_02baksi01_b','rockwell01_02baksi02','rockwell01_02baksi02_a','rockwell01_02baksi02_b','rockwell01_02baksi03','rockwell01_02baksi04_MemPart','rockwell01_02baksi05_MemPart','rockwell01_02baksi06_A_MemPart','rockwell01_02baksi06_B_MemPart']
+['rockwell02_01boi01','rockwell02_01boi02','rockwell02_01boi03']
+['rockwell03_01intro01','rockwell03_01intro02','rockwell03_01intro02_MemPart']
+['rockwell03_02safehouse01','rockwell03_02safehouse02','rockwell03_02safehouse03','rockwell03_02safehouse04','rockwell03_02safehouse04_a01','rockwell03_02safehouse04_a02','rockwell03_02safehouse04_a03','rockwell03_02safehouse04_a04','rockwell03_02safehouse04_b01','rockwell03_02safehouse04_b01_a01','rockwell03_02safehouse04_b01_b01','rockwell03_02safehouse04_b01_b01_a01','rockwell03_02safehouse04_b01_b01_a02','rockwell03_02safehouse04_b01_b01_a03','rockwell03_02safehouse04_b01_b01_a04','rockwell03_02safehouse04_b01_b01_b01','rockwell03_02safehouse04_b01_b01_b02','rockwell03_02safehouse05','rockwell03_02safehouse05_a','rockwell03_02safehouse05_b','rockwell03_02safehouse06','rockwell03_02safehouse06_a','rockwell03_02safehouse06_b','rockwell03_02safehouse07'])
assert len(NEW032)==53,len(NEW032)
assert len(set(NEW032))==53
for k in NEW032:
    assert (Path('translation_work')/(k+'_ru_032.json')).is_file(),k
NEW032_REPR=('['+', '.join(repr(k) for k in NEW032)+']')

rep("for stem in NEW031:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_031.json')",
    "for stem in NEW031:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_031.json')\n"
    "NEW032="+NEW032_REPR+"\n"
    "for stem in NEW032:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_032.json')")
rep("OUT=Path('LuckyDog_RU_patch_031')","OUT=Path('LuckyDog_RU_patch_032')")

# --- speaker labels that first appear in the Rockwell opening ----------------
rep("label_map.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})",
    "label_map.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})\n"
    "label_map.update({'デイヴ':'Дейв','ホーナス':'Хонас','男の声':'Мужской голос','スーツの男':'Мужчина в костюме'})\n"
    "label_map.update({'シカゴギャング'+chr(0xFF10+i):'Гангстер из Чикаго '+str(i) for i in range(1,5)})\n"
    "label_map.update({chr(0xFF27)+chr(0xFF24)+'ギャング'+chr(0xFF10+i):'Гангстер GD '+str(i) for i in (1,2)})\n"
    "label_map.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})")

# --- memo display strings that first appear in the Rockwell opening ----------
rep(" _d(_key,_P+_suffix,_P+_ru)\nassert len(DISPLAY)==27",
    " _d(_key,_P+_suffix,_P+_ru)\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell01_01ambush05_a','‐動く死体','‐Живой труп')\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell01_01ambush07_a','‐手錠','‐Наручники')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell01_01ambush07_b','‐虫ケラ','‐Насекомое')\n"
    "_d('Memo_Rockwell_Count_Baxy_rockwell01_02baksi01_a','‐駄目。絶対。','‐Нельзя. Ни за что.')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell01_02baksi01_b','‐郷愁','‐Ностальгия')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell01_02baksi02_b','‐内部抗争','‐Внутренняя борьба')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01','‐例のブツ','‐Тот товар')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01_b01','‐オメルタ','‐Омерта')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse05_b','‐ダーリン','‐Дарлинг')\n"
    "_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse06_b','‐プランＢ','‐План B')\n"
    "_d('Memo_Rockwell_Flag_P_Hotel_01_rockwell03_02safehouse04_a01','‐猫溜まり','‐Кошачье сборище')\n"
    "_d('Memo_Rockwell_Flag_P_Hotel_02_rockwell03_02safehouse04_b01_a01','‐デイバン事情','‐Обстоятельства Дайвана')\n"
    "_d('Memo_Rockwell_Flag_P_Hotel_03_rockwell03_02safehouse04_b01_b01_a01','‐帳簿','‐Бухгалтерия')\n"
    "assert len(DISPLAY)==40")
rep("assert len(memo_display)==27","assert len(memo_display)==40")
rep("assert sum(e['occurrences'] for e in memo_display)==35","assert sum(e['occurrences'] for e in memo_display)==48")

# --- choice menus ------------------------------------------------------------
rep("UI_KEYS=['__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL','__prison02_01AM01_intro_CTRL','__prison02_02PM01_intro_CTRL','__prison03_02PM01_intro12_CTRL','__prison04_01AM01_intro02_CTRL','__prison04_02PM04_intro02_CTRL','__prison05_01AM01_intro_CTRL','__prison05_02PM01_intro_CTRL','__prison06_01AM03_checkpoint_CTRL_SUB']",
    "UI_KEYS=['__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL','__prison02_01AM01_intro_CTRL','__prison02_02PM01_intro_CTRL','__prison03_02PM01_intro12_CTRL','__prison04_01AM01_intro02_CTRL','__prison04_02PM04_intro02_CTRL','__prison05_01AM01_intro_CTRL','__prison05_02PM01_intro_CTRL','__prison06_01AM03_checkpoint_CTRL_SUB','__rockwell01_01ambush05_CTRL','__rockwell01_01ambush07_CTRL','__rockwell01_02baksi01_CTRL','__rockwell01_02baksi02_CTRL','__rockwell03_02safehouse04_CTRL','__rockwell03_02safehouse04_b01_CTRL','__rockwell03_02safehouse04_b01_b01_CTRL','__rockwell03_02safehouse05_CTRL','__rockwell03_02safehouse06_CTRL']")
rep("CHOICE_MAP.update({'独房棟':'Камерный корпус','木工作業場':'Столярная мастерская','スクラップ置場':'Свалка металлолома'})",
    "CHOICE_MAP.update({'独房棟':'Камерный корпус','木工作業場':'Столярная мастерская','スクラップ置場':'Свалка металлолома'})\n"
    "CHOICE_MAP.update({'バクシーの野郎のせいで':'Из-за Бакши','帳簿って何のことだよ':'Что за бухгалтерия?'})\n"
    "CHOICE_MAP.update({'手錠をどうにかしないと':'Надо что-то сделать с наручниками','この先、どうやって逃げる':'А дальше — как бежать?'})\n"
    "CHOICE_MAP.update({'やっぱりヤク中かよ':'Всё же наркоман?','麻薬――か':'Наркотики――?'})\n"
    "CHOICE_MAP.update({'俺は知らねぇ':'Я не знаю','身内の裏切りだろ':'Предательство своих же, верно?'})\n"
    "CHOICE_MAP.update({'話聞いてる場合じゃねえ':'Не время слушать','デイバンで、何を――？':'В Дайване, что――?'})\n"
    "CHOICE_MAP.update({'これ以上聞いても無駄だ':'Дальше слушать бесполезно','もっと情報が要る':'Нужна ещё информация'})\n"
    "CHOICE_MAP.update({'あのバケモノを、どうやったら殺せる？':'Как убить того монстра?','誇りもなにもあったもんじゃねぇ':'Никакой гордости нет'})\n"
    "CHOICE_MAP.update({'知ったことじゃねぇ':'Не моё дело','眼鏡野郎？':'Очкарик?'})\n"
    "CHOICE_MAP.update({'……ヴァ・カガーレ……':'……Va a cagare……','お前に何がわかる':'Что ты понимаешь'})")
rep("9:['Столярная мастерская','Свалка металлолома']}",
    "9:['Столярная мастерская','Свалка металлолома'],10:['Из-за Бакши','Что за бухгалтерия?'],11:['Надо что-то сделать с наручниками','А дальше — как бежать?'],12:['Всё же наркоман?','Наркотики――?'],13:['Я не знаю','Предательство своих же, верно?'],14:['Не время слушать','В Дайване, что――?'],15:['Дальше слушать бесполезно','Нужна ещё информация'],16:['Как убить того монстра?','Никакой гордости нет'],17:['Не моё дело','Очкарик?'],18:['……Va a cagare……','Что ты понимаешь']}")

# --- previously shipped material is reproduced byte for byte ---------------
rep("previous_files=list(Path('LuckyDog_RU_patch_030/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==352",
    "previous_files=list(Path('LuckyDog_RU_patch_031/materials').glob('*_ru_script.txt'))\nassert len(previous_files)==394")

# --- report identity --------------------------------------------------------
rep("'patch':'031'","'patch':'032'")
rep("'new_source_blocks':2107","'new_source_blocks':1513")
rep("'new_voiced_blocks':966","'new_voiced_blocks':541")
rep("'revision_of':'030'","'revision_of':'031'")
rep("'all_previous_sections_match_030_except_localized_memo_display':True",
    "'all_previous_sections_match_031_except_localized_memo_display':True")
rep("'runtime_tested_031':False","'runtime_tested_032':False")
rep("'patch031':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()",
    "'patch032':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()")

# --- headline totals --------------------------------------------------------
rep("assert len(flat)==len(table)==16170","assert len(flat)==len(table)==17683")
rep("assert sum(s['voiced_blocks'] for s in scene_stats)==6564",
    "assert sum(s['voiced_blocks'] for s in scene_stats)==7105")

# --- release 032: Rockwell opening (rockwell01, rockwell02, rockwell03 start)
RELEASE32 = r'''
# Release032: Rockwell opening — ambush, Baksi, BOI and the safehouse start.
keys32={'__'+k for k in NEW032}
assert len(keys32)==53
def blocks32(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks32(k) for k in keys32)==1513
assert sum(len(translations[k]) for k in keys32)==1513
assert sum(sum(map(len,translations[k])) for k in keys32)==1810
assert sum(1 for s in scene_stats if s['scene'] in keys32)==53
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys32)==541
def source_commands32(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _p32(**kw):return ('params',{'randomFlg':False,'parameter':kw,'global':False})
def _lp32():return ('call',{'clearAfter':False,'id':'__LuckyProcess'})
def _sel32(scene,labels,disabled=False):
 ev=[debug25(scene),('call',{'clearAfter':False,'id':scene}),('select',{})]
 for l,c in labels:
  d={'disabled':False,'label':l,'call':c} if disabled else {'label':l,'call':c}
  ev.append(('selectlabel',d))
 ev.append(('endselect',{}));return ev
def _lpc32(scene,nxt,pre=()):
 return [debug25(scene)]+list(pre)+[_lp32(),('call',{'clearAfter':False,'id':scene}),('call',{'clearAfter':True,'id':nxt})]
def _lp25_32(scene,nxt):
 return [debug25(scene),('call',{'clearAfter':False,'id':scene}),_p32(LuckyPoint='-25'),_lp32(),('call',{'clearAfter':True,'id':nxt})]
expect32={}
expect32['__rockwell00_start_CTRL']=[('params',{'parameter':{'PlayPart':'Rockwell'},'global':False}),('params',{'randomFlg':False,'parameter':{'RouteName':'ロックウェル編'},'global':False})]+chain25('__rockwell00_start','__rockwell01_01ambush01_CTRL')
for _a,_b in (('__rockwell01_01ambush01','__rockwell01_01ambush02_CTRL'),('__rockwell01_01ambush02','__rockwell01_01ambush03_CTRL'),('__rockwell01_01ambush03','__rockwell01_01ambush04_CTRL'),('__rockwell01_01ambush04','__rockwell01_01ambush05_CTRL')):
 expect32[_a+'_CTRL']=chain25(_a,_b)
expect32['__rockwell01_01ambush05_CTRL']=_sel32('__rockwell01_01ambush05',(('バクシーの野郎のせいで','__rockwell01_01ambush05_a_CTRL'),('帳簿って何のことだよ','__rockwell01_01ambush05_b_CTRL')))
expect32['__rockwell01_01ambush05_a_CTRL']=_lpc32('__rockwell01_01ambush05_a','__rockwell01_01ambush06_CTRL',[_p32(Count_Baxy='+1'),_p32(LuckyPoint='+3')])
expect32['__rockwell01_01ambush05_b_CTRL']=chain25('__rockwell01_01ambush05_b','__rockwell01_01ambush06_CTRL')
expect32['__rockwell01_01ambush06_CTRL']=chain25('__rockwell01_01ambush06','__rockwell01_01ambush07_CTRL')
expect32['__rockwell01_01ambush07_CTRL']=_sel32('__rockwell01_01ambush07',(('手錠をどうにかしないと','__rockwell01_01ambush07_a_CTRL'),('この先、どうやって逃げる','__rockwell01_01ambush07_b_CTRL')))
expect32['__rockwell01_01ambush07_a_CTRL']=_lpc32('__rockwell01_01ambush07_a','__rockwell01_02baksi01_CTRL',[_p32(Count_Baxy='+1'),_p32(LuckyPoint='+3')])
expect32['__rockwell01_01ambush07_b_CTRL']=_lpc32('__rockwell01_01ambush07_b','__rockwell01_02baksi01_CTRL',[_p32(Count_CR5='+1'),_p32(LuckyPoint='+1')])
expect32['__rockwell01_02baksi01_CTRL']=_sel32('__rockwell01_02baksi01',(('やっぱりヤク中かよ','__rockwell01_02baksi01_a_CTRL'),('麻薬――か','__rockwell01_02baksi01_b_CTRL')))
expect32['__rockwell01_02baksi01_a_CTRL']=_lpc32('__rockwell01_02baksi01_a','__rockwell01_02baksi02_CTRL',[_p32(Count_Baxy='+1'),_p32(LuckyPoint='+3')])
expect32['__rockwell01_02baksi01_b_CTRL']=_lpc32('__rockwell01_02baksi01_b','__rockwell01_02baksi02_CTRL',[_p32(Count_CR5='+1'),_p32(LuckyPoint='+1')])
expect32['__rockwell01_02baksi02_CTRL']=_sel32('__rockwell01_02baksi02',(('俺は知らねぇ','__rockwell01_02baksi02_a_CTRL'),('身内の裏切りだろ','__rockwell01_02baksi02_b_CTRL')))
expect32['__rockwell01_02baksi02_a_CTRL']=chain25('__rockwell01_02baksi02_a','__rockwell01_02baksi03_CTRL')
expect32['__rockwell01_02baksi02_b_CTRL']=_lpc32('__rockwell01_02baksi02_b','__rockwell01_02baksi03_CTRL',[_p32(Count_CR5='+1'),_p32(LuckyPoint='+1')])
expect32['__rockwell01_02baksi03_CTRL']=_lp25_32('__rockwell01_02baksi03','__rockwell01_02baksi04_CTRL')
expect32['__rockwell01_02baksi04_CTRL']=_lp25_32('__rockwell01_02baksi04','__rockwell01_02baksi05_CTRL')
expect32['__rockwell01_02baksi05_CTRL']=_lp25_32('__rockwell01_02baksi05','__rockwell01_02baksi06_CTRL')
expect32['__rockwell01_02baksi06_CTRL']=_lp25_32('__rockwell01_02baksi06','__rockwell02_01boi01_CTRL')
for _a,_b in (('__rockwell02_01boi01','__rockwell02_01boi02_CTRL'),('__rockwell02_01boi02','__rockwell02_01boi03_CTRL'),('__rockwell02_01boi03','__rockwell03_01intro01_CTRL')):
 expect32[_a+'_CTRL']=chain25(_a,_b)
expect32['__rockwell03_01intro01_CTRL']=[debug25('__rockwell03_01intro01'),_p32(LuckyExceed='=1'),('call',{'clearAfter':False,'id':'__rockwell03_01intro01'}),('call',{'clearAfter':True,'id':'__rockwell03_01intro02_CTRL'})]
expect32['__rockwell03_01intro02_CTRL']=chain25('__rockwell03_01intro02','__rockwell03_02safehouse01_CTRL')
for _a,_b in (('__rockwell03_02safehouse01','__rockwell03_02safehouse02_CTRL'),('__rockwell03_02safehouse02','__rockwell03_02safehouse03_CTRL'),('__rockwell03_02safehouse03','__rockwell03_02safehouse04_CTRL')):
 expect32[_a+'_CTRL']=chain25(_a,_b)
expect32['__rockwell03_02safehouse04_CTRL']=_sel32('__rockwell03_02safehouse04',(('話聞いてる場合じゃねえ','__rockwell03_02safehouse04_a01_CTRL'),('デイバンで、何を――？','__rockwell03_02safehouse04_b01_CTRL')),disabled=True)
expect32['__rockwell03_02safehouse04_a01_CTRL']=_lpc32('__rockwell03_02safehouse04_a01','__rockwell03_02safehouse04_a02_CTRL',[_p32(Flag_P_Hotel_01='=1'),_p32(LuckyPoint='+10')])
for _a,_b in (('__rockwell03_02safehouse04_a02','__rockwell03_02safehouse04_a03_CTRL'),('__rockwell03_02safehouse04_a03','__rockwell03_02safehouse04_a04_CTRL'),('__rockwell03_02safehouse04_a04','__rockwell03_02safehouse05_CTRL')):
 expect32[_a+'_CTRL']=chain25(_a,_b)
expect32['__rockwell03_02safehouse04_b01_CTRL']=_sel32('__rockwell03_02safehouse04_b01',(('これ以上聞いても無駄だ','__rockwell03_02safehouse04_b01_a01_CTRL'),('もっと情報が要る','__rockwell03_02safehouse04_b01_b01_CTRL')),disabled=True)
expect32['__rockwell03_02safehouse04_b01_a01_CTRL']=[debug25('__rockwell03_02safehouse04_b01_a01'),_p32(Flag_P_Hotel_02='=1'),('call',{'clearAfter':False,'id':'__rockwell03_02safehouse04_b01_a01'}),('call',{'clearAfter':True,'id':'__rockwell03_02safehouse04_a02_CTRL'})]
expect32['__rockwell03_02safehouse04_b01_b01_CTRL']=[debug25('__rockwell03_02safehouse04_b01_b01'),_p32(Count_CR5='+2'),_p32(LuckyPoint='+3'),_lp32()]+_sel32('__rockwell03_02safehouse04_b01_b01',(('あのバケモノを、どうやったら殺せる？','__rockwell03_02safehouse04_b01_b01_a01_CTRL'),('誇りもなにもあったもんじゃねぇ','__rockwell03_02safehouse04_b01_b01_b01_CTRL')))[1:]
expect32['__rockwell03_02safehouse04_b01_b01_a01_CTRL']=_lpc32('__rockwell03_02safehouse04_b01_b01_a01','__rockwell03_02safehouse04_b01_b01_a02_CTRL',[_p32(Count_Baxy='+2'),_p32(Flag_P_Hotel_03='=1'),_p32(LuckyPoint='+15')])
for _a,_b in (('__rockwell03_02safehouse04_b01_b01_a02','__rockwell03_02safehouse04_b01_b01_a03_CTRL'),('__rockwell03_02safehouse04_b01_b01_a03','__rockwell03_02safehouse04_b01_b01_a04_CTRL'),('__rockwell03_02safehouse04_b01_b01_a04','__rockwell03_02safehouse05_CTRL')):
 expect32[_a+'_CTRL']=chain25(_a,_b)
expect32['__rockwell03_02safehouse04_b01_b01_b01_CTRL']=_lpc32('__rockwell03_02safehouse04_b01_b01_b01','__rockwell03_02safehouse04_b01_b01_b02_CTRL',[_p32(Count_CR5='+2'),_p32(LuckyPoint='+3')])
expect32['__rockwell03_02safehouse04_b01_b01_b02_CTRL']=chain25('__rockwell03_02safehouse04_b01_b01_b02','__rockwell03_02safehouse05_CTRL')
expect32['__rockwell03_02safehouse05_CTRL']=_sel32('__rockwell03_02safehouse05',(('知ったことじゃねぇ','__rockwell03_02safehouse05_a_CTRL'),('眼鏡野郎？','__rockwell03_02safehouse05_b_CTRL')))
expect32['__rockwell03_02safehouse05_a_CTRL']=_lpc32('__rockwell03_02safehouse05_a','__rockwell03_02safehouse06_CTRL',[_p32(LuckyPoint='+10')])
expect32['__rockwell03_02safehouse05_b_CTRL']=_lpc32('__rockwell03_02safehouse05_b','__rockwell03_02safehouse06_CTRL',[_p32(Count_CR5='+1'),_p32(LuckyPoint='+5')])
expect32['__rockwell03_02safehouse06_CTRL']=_sel32('__rockwell03_02safehouse06',(('……ヴァ・カガーレ……','__rockwell03_02safehouse06_a_CTRL'),('お前に何がわかる','__rockwell03_02safehouse06_b_CTRL')))
expect32['__rockwell03_02safehouse06_a_CTRL']=_lpc32('__rockwell03_02safehouse06_a','__rockwell03_02safehouse07_CTRL',[_p32(LuckyPoint='+10')])
expect32['__rockwell03_02safehouse06_b_CTRL']=_lpc32('__rockwell03_02safehouse06_b','__rockwell03_02safehouse07_CTRL',[_p32(Count_CR5='+3'),_p32(LuckyPoint='+5')])
expect32['__rockwell03_02safehouse07_CTRL']=chain25('__rockwell03_02safehouse07','__rockwell03_03dianapalace01_CTRL')
assert len(expect32)==51,len(expect32)
for key,expected in expect32.items():
 assert key in points,key
 assert source_commands32(key)==expected,(key,source_commands32(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif32={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mp32={'__rockwell01_01ambush05_a_MemPart':11,'__rockwell01_02baksi04_MemPart':60,'__rockwell01_02baksi05_MemPart':85,'__rockwell01_02baksi06_A_MemPart':33,'__rockwell01_02baksi06_B_MemPart':20,'__rockwell03_01intro02_MemPart':37}
for k,nb in mp32.items():
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif32 for x in ev if x['command']=='if'),k
for hn,mp in (('__rockwell01_02baksi04','__rockwell01_02baksi04_MemPart'),('__rockwell01_02baksi05','__rockwell01_02baksi05_MemPart')):
 ev=body_events31(hn)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'params'),(0,'call')],hn
 assert ev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert ev[1]['data']=={'clearAfter':False,'id':mp},hn
ev6=body_events31('__rockwell01_02baksi06')
assert [(x['after_source_block'],x['command']) for x in ev6]==[(0,'params'),(0,'call'),(0,'call')]
assert ev6[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev6[1]['data']=={'clearAfter':False,'id':'__rockwell01_02baksi06_A_MemPart'}
assert ev6[2]['data']=={'clearAfter':False,'id':'__rockwell01_02baksi06_B_MemPart'}
ev5a=body_events31('__rockwell01_01ambush05_a')
assert [(x['after_source_block'],x['command']) for x in ev5a]==[(11,'params'),(50,'params'),(50,'call')]
assert ev5a[1]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev5a[2]['data']=={'clearAfter':False,'id':'__rockwell01_01ambush05_a_MemPart'}
evi2=body_events31('__rockwell03_01intro02')
assert [(x['after_source_block'],x['command']) for x in evi2]==[(0,'params'),(0,'call')]
assert evi2[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert evi2[1]['data']=={'clearAfter':False,'id':'__rockwell03_01intro02_MemPart'}
memo32={'__rockwell01_01ambush07_a':6,'__rockwell01_01ambush07_b':2,'__rockwell01_02baksi01_a':6,'__rockwell01_02baksi01_b':7,'__rockwell01_02baksi02_b':1,'__rockwell03_02safehouse04_a02':22,'__rockwell03_02safehouse04_b01_a01':2,'__rockwell03_02safehouse04_b01_b01_a01':5,'__rockwell03_02safehouse04_b01_b01':1,'__rockwell03_02safehouse04_b01_b01_b01':5,'__rockwell03_02safehouse05_b':1,'__rockwell03_02safehouse06_b':17}
for k,pos in memo32.items():
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(pos,'params')],k
 assert list(ev[0]['data']['parameter'].keys())[0].startswith('Memo_Rockwell_'),k
special32=set(mp32)|{'__rockwell01_01ambush05_a','__rockwell03_01intro02','__rockwell01_02baksi04','__rockwell01_02baksi05','__rockwell01_02baksi06'}|set(memo32)
assert all(body_events31(k)==[] for k in keys32-special32)
order.append(('chapter','Роквелл — засада в лесу'))
order.append(('note','Ветка Роквелла открывается после prison99_clear: чикагские гангстеры устраивают засаду в лесу на рассвете.'))
order.extend(walk_section('__rockwell01_01ambush01'))
order.extend(walk_section('__rockwell01_01ambush02'))
order.extend(walk_section('__rockwell01_01ambush03'))
order.extend(walk_section('__rockwell01_01ambush04'))
order.append(('chapter','Роквелл — засада: выбор'))
order.append(('note','Выбор «Из-за Бакши» ведёт в ветку ambush05_a с вложенным воспоминанием MemPart после блока 50; выбор «Что за бухгалтерия?» — в короткую ветку ambush05_b. Обе ветки переведены.'))
order.extend(walk_section('__rockwell01_01ambush05'))
order.extend(walk_section('__rockwell01_01ambush05_a'))
order.extend(walk_section('__rockwell01_01ambush05_b'))
order.extend(walk_section('__rockwell01_01ambush06'))
order.append(('chapter','Роквелл — наручники: выбор'))
order.append(('note','Выбор про наручники (Count_Baxy, журнальная строка «‐Наручники») и выбор про побег (Count_CR5, «‐Насекомое») — альтернативные ветки ambush07_a и ambush07_b.'))
order.extend(walk_section('__rockwell01_01ambush07'))
order.extend(walk_section('__rockwell01_01ambush07_a'))
order.extend(walk_section('__rockwell01_01ambush07_b'))
order.append(('chapter','Роквелл — Бакши Кристенсен'))
order.append(('note','Бакши объясняет Джану про бухгалтерию и раскол CR:5; два выбора ведут в альтернативные ветки 01_a/01_b и 02_a/02_b. Хозяева baksi04/05/06 — событийные оболочки без собственных блоков: их текст целиком в MemPart.'))
order.extend(walk_section('__rockwell01_02baksi01'))
order.extend(walk_section('__rockwell01_02baksi01_a'))
order.extend(walk_section('__rockwell01_02baksi01_b'))
order.extend(walk_section('__rockwell01_02baksi02'))
order.extend(walk_section('__rockwell01_02baksi02_a'))
order.extend(walk_section('__rockwell01_02baksi02_b'))
order.extend(walk_section('__rockwell01_02baksi03'))
order.extend(walk_section('__rockwell01_02baksi04'))
order.extend(walk_section('__rockwell01_02baksi05'))
order.extend(walk_section('__rockwell01_02baksi06'))
order.append(('chapter','Роквелл — агенты BOI'))
order.append(('note','Ллойд, Джошуа и инспектор Хомер: дело о бухгалтерии глазами федералов.'))
order.extend(walk_section('__rockwell02_01boi01'))
order.extend(walk_section('__rockwell02_01boi02'))
order.extend(walk_section('__rockwell02_01boi03'))
order.append(('chapter','Роквелл — Дайван и сейфхаус'))
order.append(('note','intro02 вызывает MemPart до собственных блоков: воспоминание идёт первым, затем восемь блоков сцены.'))
order.extend(walk_section('__rockwell03_01intro01'))
order.extend(walk_section('__rockwell03_01intro02'))
order.extend(walk_section('__rockwell03_02safehouse01'))
order.extend(walk_section('__rockwell03_02safehouse02'))
order.extend(walk_section('__rockwell03_02safehouse03'))
order.append(('chapter','Роквелл — сейфхаус: скрытый разговор'))
order.append(('note','Джан подслушивает Дейва и Хонаса из соседней комнаты. Первый выбор ведёт в ветку a01–a04; второй — в поддерево b01, где ещё два выбора (b01_a01 и b01_b01 с его ветками a01–a04 и b01–b02) сходятся обратно к a02 и далее к safehouse05.'))
order.extend(walk_section('__rockwell03_02safehouse04'))
order.extend(walk_section('__rockwell03_02safehouse04_a01'))
order.extend(walk_section('__rockwell03_02safehouse04_a02'))
order.extend(walk_section('__rockwell03_02safehouse04_a03'))
order.extend(walk_section('__rockwell03_02safehouse04_a04'))
order.extend(walk_section('__rockwell03_02safehouse04_b01'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_a01'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01_a01'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01_a02'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01_a03'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01_a04'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01_b01'))
order.extend(walk_section('__rockwell03_02safehouse04_b01_b01_b02'))
order.append(('chapter','Роквелл — сейфхаус: Дейв и Тосканини'))
order.append(('note','Дейв раскрывает Джану карты: печать Тосканини, план Б и «задняя сторона» Бернардо. Два выбора — safehouse05_a/05_b и safehouse06_a/06_b.'))
order.extend(walk_section('__rockwell03_02safehouse05'))
order.extend(walk_section('__rockwell03_02safehouse05_a'))
order.extend(walk_section('__rockwell03_02safehouse05_b'))
order.extend(walk_section('__rockwell03_02safehouse06'))
order.extend(walk_section('__rockwell03_02safehouse06_a'))
order.extend(walk_section('__rockwell03_02safehouse06_b'))
order.extend(walk_section('__rockwell03_02safehouse07'))
'''
rep("order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028. Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.'))",
    "order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028. Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.'))\n"
    +RELEASE32+
    "\norder.append(('note','Роквелл переведён частично: rockwell01 (засада и Бакши), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace01.'))")

# --- release 032 tail: reading-order adjacency, materials, report ----------
RELEASE32_TAIL = r'''
# Linear reading chain for the Rockwell opening and coverage materials.
seq32=['__rockwell01_01ambush01','__rockwell01_01ambush02','__rockwell01_01ambush03','__rockwell01_01ambush04','__rockwell01_01ambush05','__rockwell01_01ambush05_a','__rockwell01_01ambush05_b','__rockwell01_01ambush06','__rockwell01_01ambush07','__rockwell01_01ambush07_a','__rockwell01_01ambush07_b','__rockwell01_02baksi01','__rockwell01_02baksi01_a','__rockwell01_02baksi01_b','__rockwell01_02baksi02','__rockwell01_02baksi02_a','__rockwell01_02baksi02_b','__rockwell01_02baksi03','__rockwell01_02baksi04_MemPart','__rockwell01_02baksi05_MemPart','__rockwell01_02baksi06_A_MemPart','__rockwell01_02baksi06_B_MemPart','__rockwell02_01boi01','__rockwell02_01boi02','__rockwell02_01boi03','__rockwell03_01intro01','__rockwell03_01intro02_MemPart','__rockwell03_01intro02','__rockwell03_02safehouse01','__rockwell03_02safehouse02','__rockwell03_02safehouse03','__rockwell03_02safehouse04','__rockwell03_02safehouse04_a01','__rockwell03_02safehouse04_a02','__rockwell03_02safehouse04_a03','__rockwell03_02safehouse04_a04','__rockwell03_02safehouse04_b01','__rockwell03_02safehouse04_b01_a01','__rockwell03_02safehouse04_b01_b01','__rockwell03_02safehouse04_b01_b01_a01','__rockwell03_02safehouse04_b01_b01_a02','__rockwell03_02safehouse04_b01_b01_a03','__rockwell03_02safehouse04_b01_b01_a04','__rockwell03_02safehouse04_b01_b01_b01','__rockwell03_02safehouse04_b01_b01_b02','__rockwell03_02safehouse05','__rockwell03_02safehouse05_a','__rockwell03_02safehouse05_b','__rockwell03_02safehouse06','__rockwell03_02safehouse06_a','__rockwell03_02safehouse06_b','__rockwell03_02safehouse07']
for x,y in zip(seq32,seq32[1:]):adj25(x,y)
assert pos25[('__rockwell01_01ambush05_a_MemPart',1)]==pos25[('__rockwell01_01ambush05_a',50)]+1
assert pos25[('__rockwell01_01ambush05_a',51)]==pos25[('__rockwell01_01ambush05_a_MemPart',11)]+1
transitions32=[]
for _k,_exp in expect32.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions32.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions32)==51
rockwellcov32={'prefix':'__rockwell','sections':['__'+k for k in NEW032],'source_blocks':1513,
 'voiced_blocks':541,'screens':1810,'complete':False,'next_untranslated':'__rockwell03_03dianapalace01',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_032.json').write_text(json.dumps(rockwellcov32,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_032.json').write_text(json.dumps(transitions32,ensure_ascii=False,indent=2))
report.update({'rockwell_032_sections':53,'rockwell_032_source_blocks':1513,'rockwell_032_voiced_blocks':541,
 'rockwell_032_screens':1810,'rockwell_032_complete':False,
 'rockwell_next_untranslated':'__rockwell03_03dianapalace01',
 'rockwell_afterstory_sections':53})
'''
rep(" 'as04_next_untranslated':None})",
    " 'as04_next_untranslated':None})\n"+RELEASE32_TAIL)

# --- release header and reading file ---------------------------------------
old_header_start="header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью\\n\\n"
assert src.count(old_header_start)==1
i=src.index(old_header_start)
j=src.index("Path('LuckyDog_RU_031_reading.md')",i)
new_header=("header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\\n\\n"
 "Русский перевод, сборка 032. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047), Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) и Ивана (001–041, включая вложенные воспоминания 009, 017 и 041) переведены полностью в прежних сборках. Сборка 032 открывает ветку Роквелла: rockwell01 (засада чикагских гангстеров и Бакши Кристенсен), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Фамилия Ортолани унифицирована во всех сборках 024–032 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\\n\\n'\n")
src=src[:i]+new_header+src[j:]
src=src.replace("Path('LuckyDog_RU_031_reading.md')","Path('LuckyDog_RU_032_reading.md')")
assert src.count("LuckyDog_RU_031_reading")==0

# --- italian notes ----------------------------------------------------------
assert src.count("## Дополнение 031")==1
_i=src.index("## Дополнение 031")
_j=src.index("with (MAT/'choice_labels.tsv').open",_i)
_it= ("with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:\n"
 " f.write('\\\\n\\\\n## Дополнение 032\\\\n\\\\nСборка 032 открывает ветку Роквелла (rockwell01, rockwell02 и начало rockwell03). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как восклицание: «Cazzo» (safehouse04_a02), «Cavolo» (safehouse05), «Fanculo» (safehouse04_b01_b01_b01, safehouse05, safehouse05_b), «Stronzo» (safehouse04_a04, safehouse04_b01_b01_b01), «Va a cagare» (выбор safehouse06 и блок safehouse06_b) и «Cosa Nostra» (safehouse04_b01_b01_b01); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Журнальная строка «‐Омерта» (safehouse04_b01_b01_b01) передана кириллицей. Служебные аббревиатуры CR:5, GD и BOI оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\\\n')\n")
src=src[:_j]+_it+src[_j:]

Path('translation_work/build_patch_032.py').write_text(src)
print('build_patch_032.py written',len(src))
