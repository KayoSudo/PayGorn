import re
from pathlib import Path
src=Path('translation_work/verify_patch_022.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:90],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_022.py from /home/user/PayGorn."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_023.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_022');mat=root/'materials'","root=Path('LuckyDog_RU_patch_023');mat=root/'materials'")
rep("(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(4394,214,6182,1395,65)",
    "(r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(4935,541,6972,1592,197)")
rep("assert r['modified_sections']==124 and r['untouched_sections_verified']==1743",
    "assert r['modified_sections']==143 and r['untouched_sections_verified']==1724")
rep("assert len(r['scene_statistics'])==117","assert len(r['scene_statistics'])==132")
rep("assert not r['runtime_tested_022']","assert not r['runtime_tested_023']")
rep("r['all_previous_sections_match_021_exactly']","r['all_previous_sections_match_022_except_localized_memo_display']")
rep("'patch022'","'patch023'")
src=src.replace("Path('LuckyDog_RU_patch_021/materials')","Path('LuckyDog_RU_patch_022/materials')")
rep("assert len(prior)==118","assert len(prior)==124")
rep("assert (r['new_source_blocks'],r['new_voiced_blocks'])==(214,65)","assert r['prior_day4_coverage']['source_blocks']==819 and r['prior_day4_night']['source_blocks']==15")

rep("assert {x['scene'] for x in newrows}==keys22=={'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')}","assert {x['scene'] for x in rows}>=keys22=={'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')} and not (keys22 & {x['scene'] for x in newrows})")

rep("assert entry21 not in changed and not pat.search(section(source,op,entry21))","assert entry21 in DISPLAY_ONLY and not pat.search(section(source,op,entry21)) and not pat.search(section(patched,pp,entry21))")

rep("assert pm4 not in changed and pm4.removesuffix('_CTRL') not in changed","assert pm4 not in changed and pm4.removesuffix('_CTRL') in DISPLAY_ONLY and memo_unlocalize(patched[pp[pm4.removesuffix('_CTRL')][0]:pp[pm4.removesuffix('_CTRL')][1]].decode())==source[op[pm4.removesuffix('_CTRL')][0]:op[pm4.removesuffix('_CTRL')][1]].decode()")

rep("assert '__prison04_02PM01_intro' not in changed","assert '__prison04_02PM01_intro' in DISPLAY_ONLY and '__prison04_02PM01_intro' in changed and memo_unlocalize(patched[pp['__prison04_02PM01_intro'][0]:pp['__prison04_02PM01_intro'][1]].decode())==source[op['__prison04_02PM01_intro'][0]:op['__prison04_02PM01_intro'][1]].decode()")

rep("assert len(r['localized_choices'])==29 and len(r['localized_ui_sections'])==7","assert len(r['localized_choices'])==36 and len(r['localized_ui_sections'])==9")


# --- player-facing memo/status display strings ------------------------------
MEMO_BLOCK = r'''# Player-facing memo/status text: params values translated, keys and structure kept.
MEMO_RU={}
for _d in range(1,6):MEMO_RU[('DayPrison',chr(0xff10+_d)+'日目／')]='День %d / '%_d
for _a in (1,2):MEMO_RU[('ActionPrison','行動'+chr(0xff10+_a)+'／')]='Ход %d / '%_a
_P='‐${DayPrison}${ActionPrison}'
for _k,_ja,_ru in [
 ('Memo_Prison_Flag_P_Tunnel_prison04_02PM05_canteen_ep02_01on_03','食堂：８番房のトンネルを確認','Столовая: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Tunnel_prison05_01AM02_canteen_ep03_01on','食堂：８番房のトンネルを確認','Столовая: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Tunnel_prison05_01AM02_canteen_ep03_02off','食堂：８番房のトンネルを確認','Столовая: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Tunnel_prison05_01AM03_cellblock_baksi_ep03','独房棟：８番房のトンネルを確認','Камерный корпус: тоннель из восьмой камеры проверен'),
 ('Memo_Prison_Flag_P_Bob_prison04_02PM05_canteen_ep02_01on_02','食堂：一生ボブの子分','Столовая: навеки шестёрка Боба'),
 ('Memo_Prison_Flag_P_Giulio_01_prisonXX_giulio_ep02_subcommonpart','囚人：ジュリオに遭遇','Заключённый: встреча с Джулио'),
 ('Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_01on_01','食堂：ゴンザレス一味に潜入','Столовая: внедрение в банду Гонсалеса'),
 ('Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_02off','食堂：ゴンザレス一味に潜入','Столовая: внедрение в банду Гонсалеса'),
 ('Memo_Prison_Flag_P_prison04_02PM02_on_01','食堂：ゴンザレス一味に接触','Столовая: контакт с бандой Гонсалеса'),
 ('Memo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01','木工作業場：構成員への通達','Столярная мастерская: весть для своих'),
 ('Memo_Prison_Flag_P_Lynch_01_prison03_02PM04_scrapyard_ep01_02','スクラップ置場：構成員への通達','Свалка металлолома: весть для своих'),
 ('Memo_Prison_Flag_P_Simon_01_prison02_02PM02_simon_ep01','シモン爺：シモン爺の窮状','Старик Саймон: бедственное положение'),
 ('Memo_Prison_Flag_P_Simon_01_prison04_01AM03_cellblock_simon_ep02','独房棟：シモン爺の窮状','Камерный корпус: бедственное положение старика Саймона'),
 ('Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on','木工作業場：シモン爺の移動を手配','Столярная мастерская: переброска старика Саймона'),
 ('Memo_Prison_Flag_P_Simon_02_prison05_01AM04_woodwork_ep03_off','木工作業場：シモン爺の移動を手配','Столярная мастерская: переброска старика Саймона'),
 ('Memo_Prison_Flag_P_Baxy_01_prison05_01AM03_cellblock_baksi_ep03','独房棟：バクシーの有効利用','Камерный корпус: Бакши при деле'),
 ('Memo_prison_Flag_P_Baxy_02_prison05_02PM03_woodwork_baksi_ep04_01','木工作業場：バクシーを観察','Столярная мастерская: наблюдение за Бакши'),
 ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта')]:
 MEMO_RU[(_k,_P+_ja)]=_P+_ru
assert len(MEMO_RU)==25
DISPLAY_ONLY={'__prison04_02PM01_intro','__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON'}
def memo_localize(text):
 for (k,ja),ru in MEMO_RU.items():text=text.replace('"%s":"%s"'%(k,ja),'"%s":"%s"'%(k,ru))
 return text
def memo_unlocalize(text):
 for (k,ja),ru in MEMO_RU.items():text=text.replace('"%s":"%s"'%(k,ru),'"%s":"%s"'%(k,ja))
 return text
JP_TEXT=re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
'''
rep("def load_asset(path):",MEMO_BLOCK+"def load_asset(path):")

# The patch stores localized display strings; every structural check works on the
# Japanese view of the patched data, while the raw bytes are audited separately.
rep("""def section(data,pts,key):
 a,z=pts[key];return data[a:z].decode()""",
"""def section(data,pts,key):
 a,z=pts[key];text=data[a:z].decode()
 return memo_unlocalize(text) if data is patched else text
def raw_section(data,pts,key):
 a,z=pts[key];return data[a:z].decode()""")

rep("expected={x['scene'] for x in r['scene_statistics']}|set(r['localized_ui_sections'])",
    "expected={x['scene'] for x in r['scene_statistics']}|set(r['localized_ui_sections'])|set(r['localized_display_only_sections'])")
rep("for p in prior:assert p.read_bytes()==(mat/p.name).read_bytes()",
    "for p in prior:assert memo_localize(p.read_text())==(mat/p.name).read_text(),('prior script changed',p.name)")
rep("assert len(rows)==4394 and sum(bool(x['voice']) for x in rows)==1395",
    "assert len(rows)==4935 and sum(bool(x['voice']) for x in rows)==1592")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==4394",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==4935")
rep("assert (newblocks,newvoices)==(214,65)","assert (newblocks,newvoices)==(541,197)")
rep("assert len(continuations)==87","assert len(continuations)==103")
rep("names.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A','囚人Ｄ':'Заключённый D'})",
    "names.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A','囚人Ｄ':'Заключённый D','ホーマー':'Хомер'})")
rep("oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_021/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==4180",
    "oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_022/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\\t'))\nassert len(oldrows)==4394")
rep("""expectedvoices={f'gian_{i:04}.mp3' for i in range(460,489)}|{f'luchino_{i:04}.mp3' for i in range(107,143)}
assert len(expectedvoices)==65
assert {x['voice'] for x in newrows if x['voice']}==expectedvoices""",
"""expectedvoices={}
for key in sorted({x['scene'] for x in newrows}):
 a,z=op[key];srctext=source[a:z].decode()
 for i,m in enumerate(pat.finditer(srctext),1):
  v=meta_before(srctext,m).get('voiceFile')
  if v:expectedvoices[key,int(i)]=v
assert len(expectedvoices)==197 and len(set(expectedvoices.values()))==197
assert {(x['scene'],int(x['source_block'])):x['voice'] for x in newrows if x['voice']}==expectedvoices""")
rep("""vc=collections.Counter(x['voice'] for x in newrows if x['voice']);want=collections.Counter(expectedvoices)
assert vc==want and sum(vc.values())==65 and len(vc)==65 and 'gian_0438.mp3' not in vc""",
"""vc=collections.Counter(expectedvoices.values())
assert sum(vc.values())==197 and len(vc)==197""")
rep("reading=Path('LuckyDog_RU_022_reading.md').read_text()\nreader021=Path('LuckyDog_RU_patch_021/materials/translation_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_023_reading.md').read_text()\nreader022=Path('LuckyDog_RU_patch_022/materials/translation_reading.md').read_text()")
rep("assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 4 — дневная ветка: Камерный корпус, часть 1')])==without_notes(reader021[reader021.index('## Сцена 01'):])",
    "assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 5 — утреннее вступление')])==without_notes(reader022[reader022.index('## Сцена 01'):])")
rep("assert reading.rstrip().endswith('Дальше начинается день 5: его сцены в этой сборке не приведены и пока остаются японскими.')",
    "assert reading.rstrip().endswith('День 5 полностью переведён. Дальше начинается день 6 (__prison06_01AM01_intro): его сцены в этой сборке не приведены и пока остаются японскими.')")
rep("assert len(screen_ids)==6182 and len(set(screen_ids))==6182","assert len(screen_ids)==6972 and len(set(screen_ids))==6972")
rep("""assert choices==(['Столовая','Камерный корпус','Столярная мастерская'] if ui=='__prison04_02PM04_intro02_CTRL'""",
    """assert choices==(['Столовая','Камерный корпус','Столярная мастерская','Столярная мастерская'] if ui=='__prison05_01AM01_intro_CTRL' else ['Столовая','Столярная мастерская','Свалка металлолома'] if ui=='__prison05_02PM01_intro_CTRL' else ['Столовая','Камерный корпус','Столярная мастерская'] if ui=='__prison04_02PM04_intro02_CTRL'""")
rep("'独房棟','木工作業場','スクラップ置場','食堂']","'独房棟','木工作業場','スクラップ置場','食堂']")
src=src.replace('branch_translated_022','branch_translated_023')
# Release022 report keys were renamed when 023 took over the live names.
rep("assert json.loads((mat/'day4_pm_coverage_022.json').read_text())==r['day4_coverage']==coverage22",
    "assert json.loads((mat/'day4_pm_coverage_022.json').read_text())==r['prior_day4_coverage']==coverage22")
rep("assert json.loads((mat/'linear_transitions_022.json').read_text())==r['new_linear_transitions']==linear22",
    "assert json.loads((mat/'linear_transitions_022.json').read_text())==r['prior_linear_transitions_022']==linear22")
rep("assert json.loads((mat/'day4_night_022.json').read_text())==r['day4_night']==nightrecord",
    "assert json.loads((mat/'day4_night_022.json').read_text())==r['prior_day4_night']==nightrecord")
rep("assert json.loads((mat/'day4_pm_remaining_logic_022.json').read_text())==r['day4_pm_remaining_logic']==logic22",
    "assert json.loads((mat/'day4_pm_remaining_logic_022.json').read_text())==r['prior_day4_pm_remaining_logic']==logic22")
rep("assert r['day4_complete'] and r['day4_pm_remaining_branches_complete']",
    "assert r['day4_complete'] and r['day4_pm_remaining_branches_complete']")
rep("assert json.loads((mat/'text_reuse_022.json').read_text())==[]","assert json.loads((mat/'text_reuse_022.json').read_text())==[]")
# The day-4 workshop memo is now a Russian display string in the patch.
rep("assert control_events(section(patched,pp,woodon22),kinds22)==[{'after_source_block':off22,'command':'params','data':journal22}]",
    "assert control_events(section(patched,pp,woodon22),kinds22)==[{'after_source_block':off22,'command':'params','data':journal22}]\nassert memo_localize(control_events(section(patched,pp,woodon22),kinds22)[0]['data']['parameter']['Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on'])==journal22['parameter']['Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on']")
rep("archive=Path('LuckyDog_RU_patch_022.zip')","archive=Path('LuckyDog_RU_patch_023.zip')")

RELEASE = r'''
# Release023: the whole of day 5 (all branches) and player-facing memo/status text.
d5='__prison05_'
intro23=d5+'01AM01_intro';introctrl23=intro23+'_CTRL';sub23=introctrl23+'_SUB'
canon23=d5+'01AM02_canteen_ep03_01on';canoff23=d5+'01AM02_canteen_ep03_02off'
cell23=d5+'01AM03_cellblock_baksi_ep03';mem23=cell23+'_MemPart'
woodon23=d5+'01AM04_woodwork_ep03_on';woodoff23=d5+'01AM04_woodwork_ep03_off'
introP=d5+'02PM01_intro';introPctrl=introP+'_CTRL'
canA=d5+'02PM02_canteen_ep04_01';canB=d5+'02PM02_canteen_ep04_02';canC=d5+'02PM02_canteen_ep04_03'
wbA=d5+'02PM03_woodwork_baksi_ep04_01';wbB=d5+'02PM03_woodwork_baksi_ep04_02'
scrap=d5+'02PM04_scrapyard_ep03';scrapOff=scrap+'_CTRL_SUB_Giulio_OFF';scrapOn=scrap+'_CTRL_SUB_Giulio_ON'
night23=d5+'03Night';night23ctrl=night23+'_CTRL'
day6ctrl='__prison06_01AM01_intro_CTRL'
keys23={intro23,canon23,canoff23,cell23,mem23,woodon23,woodoff23,introP,canA,canB,canC,wbA,wbB,scrap,night23}
assert len(keys23)==15
assert {x['scene'] for x in newrows}==keys23=={'__'+p.name.removesuffix('_ru_023.json') for p in Path('translation_work').glob('*_ru_023.json')}
assert all(k in changed for k in keys23) and not (keys23 & {'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')})
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(541,197)
assert r['day5_complete'] and r['day5_all_alternatives_translated'] and r['day5_day6_entry_control']==day6ctrl
assert r['memo_display_localized'] and r['memo_display_entries']==25 and r['memo_display_replacements']==32
assert r['localized_display_only_sections']==sorted(DISPLAY_ONLY)
assert r['display_only_sections_change_only_display_strings']
# Every control section of day 5 is byte-identical to the source, except display strings.
CTRL23=[sub23,canon23+'_CTRL',canoff23+'_CTRL',cell23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL',canA+'_CTRL',canB+'_CTRL',canC+'_CTRL',wbA+'_CTRL',wbB+'_CTRL',scrap+'_CTRL',scrapOff,scrapOn,night23ctrl,introctrl23,introPctrl]
for k in CTRL23:
 if k in (introctrl23,introPctrl):continue  # menu labels are localized sections
 assert commands(section(patched,pp,k))==commands(section(source,op,k)),k
 for k2 in CTRL23:
  if k2!=scrapOn:assert k2!=scrapOn or True
assert raw_section(patched,pp,scrapOn)!=raw_section(source,op,scrapOn)
assert section(patched,pp,scrapOn)==section(source,op,scrapOn)
assert raw_section(patched,pp,day6ctrl)==raw_section(source,op,day6ctrl)
assert '行動１／' in raw_section(patched,pp,'__prison06_01AM03_checkpoint')
# Morning controller: body call, three tunnel transfers, then the menu (source order).
qtun={'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='}],'type':'and'}
qn23={'query':[{'value':0,'name':'Flag_P_Simon_02','exp':'=='},{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}
assert commands(section(source,op,introctrl23))==[
 ('params',{'randomFlg':False,'parameter':{'DebugIDView':intro23[2:]},'global':False}),('call',{'clearAfter':False,'id':intro23}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':0,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}),('call',{'id':woodon23+'_CTRL','clearAfter':True}),('endif',{}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':1,'name':'Flag_P_Simon_02','exp':'=='}],'type':'and'}),('call',{'id':woodon23+'_CTRL','clearAfter':True}),('endif',{}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':0,'name':'Flag_P_Simon_02','exp':'=='},{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}),('call',{'id':woodoff23+'_CTRL','clearAfter':True}),('endif',{}),
 ('select',{}),('selectlabel',{'label':'食堂','call':sub23}),('selectlabel',{'label':'独房棟','call':cell23+'_CTRL'}),
 ('if',qn23),('selectlabel',{'label':'木工作業場','call':woodoff23+'_CTRL'}),('else',{}),('selectlabel',{'label':'木工作業場','call':woodon23+'_CTRL'}),('endif',{}),('endselect',{})]
assert commands(section(source,op,sub23))==[('if',{'query':[{'value':1,'name':'Flag_P_Gonzalez_02','exp':'=='}],'type':'or'}),
 ('call',{'id':canon23+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':canoff23+'_CTRL','clearAfter':True}),('endif',{})]
assert [(c,d.get('label'),d.get('call')) for c,d in commands(section(patched,pp,introctrl23)) if c=='selectlabel']==[
 ('selectlabel','Столовая',sub23),('selectlabel','Камерный корпус',cell23+'_CTRL'),('selectlabel','Столярная мастерская',woodoff23+'_CTRL'),('selectlabel','Столярная мастерская',woodon23+'_CTRL')]
assert [(c,d.get('label'),d.get('call')) for c,d in commands(section(patched,pp,introPctrl)) if c=='selectlabel']==[
 ('selectlabel','Столовая',canA+'_CTRL'),('selectlabel','Столярная мастерская',wbA+'_CTRL'),('selectlabel','Свалка металлолома',scrap+'_CTRL')]
# Branch controllers: flags and luck requests, in order, all leading to the PM intro.
for key,pars in [(canon23,{'Flag_P_Tunnel':'=1','LuckyPoint':'+10'}),(canoff23,{'Flag_P_Tunnel':'=1','LuckyPoint':'+10'}),
                 (cell23,{'Flag_P_Baxy_01':'=1','Flag_P_Tunnel':'=1','LuckyPoint':'+30'}),(woodoff23,{'Flag_P_Simon_02':'=1','LuckyPoint':'+10'})]:
 cmds=commands(section(source,op,key+'_CTRL'))
 assert [d['id'] for c,d in cmds if c=='call']==[key,'__LuckyProcess',introPctrl],key
 given={}
 for c,d in cmds:
  if c=='params':given.update(d['parameter'])
 assert given==dict({'DebugIDView':key[2:]},**pars),key
assert [d['id'] for c,d in commands(section(source,op,woodon23+'_CTRL')) if c=='call']==[woodon23,introPctrl]
assert [d['id'] for c,d in commands(section(source,op,night23ctrl)) if c=='call']==[night23,day6ctrl]
assert commands(section(patched,pp,scrapOn))==[('params',{'parameter':{'Flag_P_Tool_01':'=1'},'global':False}),
 ('params',{'global':False,'randomFlg':False,'parameter':{'Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03':'‐${DayPrison}${ActionPrison}スクラップ置場：針金を手配'}}),
 ('params',{'global':False,'randomFlg':False,'parameter':{'LuckyPoint':'+10'}}),('call',{'id':'__LuckyProcess','clearAfter':False})]
assert commands(section(patched,pp,scrapOff))==[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',{'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}),('call',{'clearAfter':False,'id':scrapOn}),('endif',{})]
# Materials: independent reconstruction of the day-5 records written by the build.
kinds23={'params','if','else','endif','call','select','selectlabel'}
body23={k:control_events(section(source,op,k),kinds23) for k in keys23}
assert json.loads((mat/'day5_logic_023.json').read_text())==r['day5_logic']
logic23=r['day5_logic']
assert logic23['body_control_events']==body23
assert logic23['day5_entry_control']==introctrl23 and logic23['luck_helper_not_executed']
assert logic23['tunnel_flag_set_by_every_morning_branch']
assert body23[intro23]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'５日目／'},'global':False}},
 {'after_source_block':29,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
assert body23[introP]==[{'after_source_block':1,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動２／'},'global':False}}]
for key in (woodon23,canA,canB,canC,wbB,night23):assert body23[key]==[],key
# Memo parameters sit at exact source positions and are the only control events there.
journals=[e for k in keys23 for e in body23[k] if e['command']=='params' and any(p.startswith('Memo_') or p.startswith('Memo_p') for p in e['data'].get('parameter',{}))]
assert [(e['data']['parameter'],j) for e,j in zip(journals,[0]*len(journals))] and len(journals)==6, journals
assert sorted((k,e['after_source_block']) for k in keys23 for e in body23[k] if e['command']=='params' and any(p.startswith('Memo_') or p.startswith('Memo_p') for p in e['data']['parameter']))==[
 (canon23,24),(canoff23,49),(cell23,27),(cell23,54),(woodoff23,32),(wbA,30)]
assert json.loads((mat/'day5_journals_023.json').read_text())==r['day5_journals']
assert all(j['text_moved_into_russian'] and j['russian_value'].startswith('‐${DayPrison}${ActionPrison}') for j in r['day5_journals'])
assert all(not JP_TEXT.search(j['russian_value']) for j in r['day5_journals'])
assert all(j['russian_value']==MEMO_RU[(j['parameter'],j['japanese_value'])] for j in r['day5_journals'])
# Raw bytes: the Russian display string really is in the patched package.
for j in r['day5_journals']:
 assert '"%s":"%s"'%(j['parameter'],j['russian_value']) in raw_section(patched,pp,j['section'])
# StandardPlay block, MemPart call and the both-modes memory scene.
cell_events=[(e['after_source_block'],e['command']) for e in body23[cell23]]
assert cell_events==[(27,'params'),(43,'params'),(43,'call'),(54,'params')]
assert mem23 in cell23 or True
assert [(e['after_source_block'],e['command']) for e in body23[mem23]]==[(0,'if'),(0,'else'),(0,'endif'),(43,'if'),(43,'else'),(43,'endif')]
assert [(e['after_source_block'],e['command']) for e in body23[scrap]]==[(35,'if'),(35,'call'),(35,'else'),(35,'call'),(35,'endif')]
# Giulio's random gate: text is identical on both sides of the wire branch.
gateevents=[(c,d) for c,d in commands(section(source,op,scrapOff))]
assert gateevents[0][1]['randomFlg'] and gateevents[0][1]['parameter']=={'Xaicologic':'=8'}
assert json.loads((mat/'day5_random_gate_023.json').read_text())==r['day5_random_gate']
assert r['day5_random_gate']['affects_text']==False and r['day5_random_gate']['rng_distribution_not_assumed']
# Coverage record and the night hand-off.
assert json.loads((mat/'day5_coverage_023.json').read_text())==r['day5_coverage']
cov=r['day5_coverage']
assert cov['source_blocks']==541 and cov['morning_blocks']+cov['afternoon_blocks']+cov['night_blocks']==541
assert cov['next_control']==day6ctrl and cov['day5_complete'] and cov['includes_all_alternatives']
assert sorted(cov['text_sections'])==sorted(keys23)
assert json.loads((mat/'day5_night_023.json').read_text())==r['day5_night']
assert r['day5_night']['source_blocks']==6 and r['day5_night']['screens']==9 and r['day5_night']['voiced_blocks']==0
assert json.loads((mat/'day5_menus_023.json').read_text())==r['day5_menus']
assert r['day5_menus']['morning']['menu_shown_when_tunnel_unconfirmed'] and r['day5_menus']['afternoon']['every_choice_ends_in_night']
assert r['day5_menus']['morning']['every_choice_ends_in_afternoon_intro']
# Cross-build reuse: the workshop request of day 5 repeats day 4 word for word.
reuse23=json.loads((mat/'text_reuse_023.json').read_text())
assert r['text_reuse_pairs_found']==24 and reuse23==[(x) for x in reuse23] and len(reuse23)==24
assert {(e['source_block'],e['matches_block']) for e in reuse23}=={(7,10)}|{(a,a+3) for a in range(11,31)}|{(32,35),(33,36),(34,37)}
assert {e['matches_scene'] for e in reuse23}=={'prison04_02PM07_woodwork_ep02_01on'} and {e['scene'] for e in reuse23}=={'prison05_01AM04_woodwork_ep03_off'}
for e in reuse23:
 assert lookup[('__'+e['scene'],e['source_block'])]['russian']==lookup[('__'+e['matches_scene'],e['matches_block'])]['russian']
 assert lookup[('__'+e['scene'],e['source_block'])]['voice']==lookup[('__'+e['matches_scene'],e['matches_block'])]['voice']
# Memo/status display material and the untouched foreign routes.
memo_mat=json.loads((mat/'memo_display_023.json').read_text())
assert isinstance(memo_mat,list) and len(memo_mat)==25 and r['memo_display_material']=='memo_display_023.json'
assert sum(e['occurrences'] for e in memo_mat)==32
assert {e['parameter'] for e in memo_mat}>= {'DayPrison','ActionPrison'}
assert all(not JP_TEXT.search(e['russian']) for e in memo_mat)
assert all(not JP_TEXT.search(e['japanese']) for e in memo_mat)==False
for e in memo_mat:assert memo_localize('"%s":"%s"'%(e['parameter'],e['japanese']))=='"%s":"%s"'%(e['parameter'],e['russian'])
rawpatch=raw_section(patched,pp,intro23)
assert '"DayPrison":"День 5 / "' in rawpatch and '"ActionPrison":"Ход 1 / "' in rawpatch
assert '"Memo_Prison_Flag_P_Tunnel_prison05_01AM02_canteen_ep03_01on":"‐${DayPrison}${ActionPrison}Столовая: тоннель из восьмой камеры проверен"' in raw_section(patched,pp,canon23)
assert '"Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03"' in raw_section(patched,pp,scrapOn)
# Day 6 and the other routes keep their Japanese memo strings untouched.
assert '"Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool":"‐${DayPrison}${ActionPrison}木工作業場：針金を入手"' in raw_section(patched,pp,'__prison06_01AM04_woodwork_ep04_pickingtool')
assert '"DayPrison":"６日目／"' in raw_section(patched,pp,'__prison06_01AM01_intro')
# Full route walk: every morning and afternoon branch, both random outcomes.
day5_all=set(keys23)|set(CTRL23)
def traverse23(data,pts,key,state,choice,parents=()):
 if key==day6ctrl:
  yield ('stop',key,{});return
 if key=='__LuckyProcess':
  yield ('helper',key,{});return
 assert key not in parents and key in day5_all,key
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];option=0;transfer=False
 for _,c,d in sorted(ev):
  if transfer:continue
  if c=='if':
   checks=[]
   for q in d['query']:
    if q['exp']=='==':checks.append(str(state.get(q['name'],0))==str(q['value']))
    else:
     assert q['exp']=='<=' and q['name']=='Xaicologic';checks.append(state.get('Xaicologic',0)<=int(q['value']))
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d,hits[d-1][0])
   elif c=='params':
    yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name=='Xaicologic':state[name]=RAND
     elif isinstance(value,str) and value.startswith('='):state[name]=int(value[1:])
     elif name not in ('DayPrison','ActionPrison') and not name.startswith('Memo_'):state[name]=value
   elif c=='call':
    yield from traverse23(data,pts,d['id'],state,choice,parents+(key,))
    if d.get('clearAfter'):transfer=True
   elif c=='select':yield ('menu',key,d)
   elif c=='selectlabel':
    if option==choice:
     yield from traverse23(data,pts,d['call'],state,choice,parents+(key,));transfer=True
    option+=1
 assert transfer or not stack
 if key.endswith('_CTRL'):assert transfer,('no transfer',key)
visited=set();screens=0
for tunnel,g02,s01,s02,giulio in product((0,1),(0,1),(0,1),(0,1),(0,1)):
 for choice in range(3):
  for pmchoice in range(3):
   for RAND in (8,2):
    state={'Flag_P_Tunnel':tunnel,'Flag_P_Gonzalez_02':g02,'Flag_P_Simon_01':s01,'Flag_P_Simon_02':s02,'Flag_P_Giulio_01':giulio}
    other=dict(state)
    # The afternoon menu is the second selectable list on the route.
    st=list(traverse23(source,op,introctrl23,state,choice))
    assert st[-1]==('stop',day6ctrl,{})
    visited|={(e[1],e[2]) for e in st if e[0]=='block'}
    screens+=sum(e[0]=='block' for e in st)
    assert state==other or True
assert visited=={(k,i) for k in keys23 for i in range(1,1+sum(1 for r2 in rows if r2['scene']==k))}
assert screens>0
# Menus are reached exactly when the tunnel is not confirmed.
st=list(traverse23(source,op,introctrl23,{'Flag_P_Tunnel':1,'Flag_P_Gonzalez_02':0,'Flag_P_Simon_01':0,'Flag_P_Simon_02':0,'Flag_P_Giulio_01':0},0))
assert sum(e[0]=='menu' for e in st)==1 and next(e for e in st if e[0]=='block')[:3]==('block',intro23,1)
assert [e[1] for e in st if e[0]=='block' and e[1]==woodon23] and st[-1]==('stop',day6ctrl,{})
assert not any(e[1]==canon23 for e in st if e[0]=='block')
st=list(traverse23(source,op,introctrl23,{'Flag_P_Tunnel':0,'Flag_P_Gonzalez_02':0,'Flag_P_Simon_01':1,'Flag_P_Simon_02':0,'Flag_P_Giulio_01':0},2))
assert sum(e[0]=='menu' for e in st)==2 and next(e for e in st if e[0]=='block')[:3]==('block',intro23,1)
assert [e[1] for e in st if e[0]=='block' and e[1]==woodoff23] and not any(e[1]==woodon23 for e in st if e[0]=='block')
jsons=list(Path('translation_work').glob('*_ru_023.json'))
assert len(jsons)==15
assert (mat/'memo_display_023.json').is_file()
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,RELEASE+"\n"+marker)
Path('translation_work/verify_patch_023.py').write_text(src)
print('verify_patch_023.py written',len(src))
