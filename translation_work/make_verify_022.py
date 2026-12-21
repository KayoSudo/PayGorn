import re
from pathlib import Path
src=Path('translation_work/verify_patch_021.py').read_text()
def rep(old,new,count=1):
    global src
    assert src.count(old)==count,(old[:80],src.count(old))
    src=src.replace(old,new)

rep('"""Independent final regression checks + release ZIP. Run after build_patch_021.py from /home/user."""',
    '"""Independent final regression checks + release ZIP. Run after build_patch_022.py from /home/user/PayGorn."""')
rep("root=Path('LuckyDog_RU_patch_021');mat=root/'materials'","root=Path('LuckyDog_RU_patch_022');mat=root/'materials'")
rep("assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(4180,329,5869,1330,124)",
    "assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(4394,214,6182,1395,65)")
rep("assert r['modified_sections']==118 and r['untouched_sections_verified']==1749",
    "assert r['modified_sections']==124 and r['untouched_sections_verified']==1743")
rep("assert len(r['scene_statistics'])==111","assert len(r['scene_statistics'])==117")
rep("assert not r['runtime_tested_021']","assert not r['runtime_tested_022']")
rep("Path('repo/scriptdatas')","Path('originals/scriptdatas')")
rep("(Path('repo')/name)","(Path('originals')/name)")
rep("assert len(prior)==107","assert len(prior)==118")
rep("r['sha256'][name]['patch021']","r['sha256'][name]['patch022']")
rep("assert len(rows)==4180 and sum(bool(x['voice']) for x in rows)==1330",
    "assert len(rows)==4394 and sum(bool(x['voice']) for x in rows)==1395")
rep("lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==4180",
    "lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==4394")
rep("assert (newblocks,newvoices)==(329,124)","assert (newblocks,newvoices)==(214,65)")
rep("assert len(continuations)==86","assert len(continuations)==87")
rep("assert len(oldrows)==3851","assert len(oldrows)==4180")
rep("""expectedvoices={f'{name}_{i:04}.mp3' for name,start,end in [('gian',437,459),('gonz',12,49),('norman',39,67),('harvey',11,22),('bob',37,58)] for i in range(start,end+1)}
expectedvoices.remove('gian_0438.mp3')
assert len(expectedvoices)==123""",
    """expectedvoices={f'gian_{i:04}.mp3' for i in range(460,489)}|{f'luchino_{i:04}.mp3' for i in range(107,143)}
assert len(expectedvoices)==65""")
rep("oldconds19=json.loads(Path('LuckyDog_RU_patch_019/materials/conditional_blocks.json').read_text())\nassert len(oldconds19)==6 and {k:conds[k] for k in oldconds19}==oldconds19",
    "assert len(conds)==8")
rep("names.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A'})",
    "names.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A','囚人Ｄ':'Заключённый D'})")
rep("r['all_previous_sections_match_020_exactly']","r['all_previous_sections_match_021_exactly']")
rep("assert json.loads((mat/'linear_transitions_021.json').read_text())==r['new_linear_transitions']==linear21",
    "assert json.loads((mat/'linear_transitions_021.json').read_text())==r['prior_linear_transitions_021']==linear21")
rep("vc=collections.Counter(x['voice'] for x in newrows if x['voice']);want=collections.Counter(expectedvoices);want['gian_0459.mp3']+=1\nassert vc==want and sum(vc.values())==124 and len(vc)==123 and 'gian_0438.mp3' not in vc",
    "vc=collections.Counter(x['voice'] for x in newrows if x['voice']);want=collections.Counter(expectedvoices)\nassert vc==want and sum(vc.values())==65 and len(vc)==65 and 'gian_0438.mp3' not in vc")
rep("reading=Path('LuckyDog_RU_021_reading.md').read_text()",
    "reading=Path('LuckyDog_RU_022_reading.md').read_text()\nreader021=Path('LuckyDog_RU_patch_021/materials/translation_reading.md').read_text()")
# Old readers are not part of this checkout; the 021 materials snapshot replaces them.
lines=src.splitlines(keepends=True);kept=[]
for line in lines:
    if line.strip()=='' or line.lstrip().startswith('#'):
        kept.append(line);continue
    if re.search(r"LuckyDog_RU_0\d\d_reading\.md",line) and 'LuckyDog_RU_022_reading' not in line:
        continue
    if re.search(r"LuckyDog_Prologue_01-18_RU_009\.md|LuckyDog_Prologue_and_Day1_RU_011\.md",line):
        continue
    if line.lstrip().startswith('assert without_notes(reading[') or 'oldreader' in line or 'previous[' in line:
        continue
    kept.append(line)
src=''.join(kept)
# One cumulative reader check replaces the per-release chains.
rep("def without_notes(s):return '\\n'.join(l for l in s.splitlines() if not l.startswith('>')).strip()",
    """def without_notes(s):return '\\n'.join(l for l in s.splitlines() if not l.startswith('>')).strip()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 4 — дневная ветка: Камерный корпус, часть 1')])==without_notes(reader021[reader021.index('## Сцена 01'):])""")
rep("assert reading.rstrip().endswith('Дневные ветки камерного корпуса и столярной мастерской, общая ночь четвёртого дня и дальнейшие сцены пока японские.')",
    "assert reading.rstrip().endswith('Дальше начинается день 5: его сцены в этой сборке не приведены и пока остаются японскими.')")
rep("assert 'В 021 полностью переведена только столовая.' in reading",
    "assert 'Все три переведены; каждая заканчивается общей ночью четвёртого дня.' in reading")
rep("assert len(screen_ids)==5869 and len(set(screen_ids))==5869","assert len(screen_ids)==6182 and len(set(screen_ids))==6182")
rep("assert keys21=={x['scene'] for x in newrows}=={'__'+p.name.removesuffix('_ru_021.json') for p in Path('translation_work').glob('*_ru_021.json')}",
    "assert keys21<={x['scene'] for x in rows}")
rep("remaining21=sorted(allpm21-keys21)","remaining21=sorted(allpm21-keys21-{'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')})")
rep("assert len(remaining21)==5 and all(k not in changed for k in remaining21)","assert not remaining21")
rep("assert night21 not in changed and night21.removesuffix('_CTRL') not in changed",
    "assert night21 not in changed and night21.removesuffix('_CTRL') in changed")
rep("coverage21={'translated_text_sections':sorted(keys21),'new_source_blocks':329,'pm_all_source_blocks':528,'pm_all_text_sections':15,'untranslated_text_sections':remaining21,'canteen_complete':True,'pm_all_branches_complete':False,'night_untranslated_control':night21}",
    "coverage21={'translated_text_sections':sorted(keys21),'new_source_blocks':329,'pm_all_source_blocks':528,'pm_all_text_sections':15,'untranslated_text_sections':remaining21,'canteen_complete':True,'pm_all_branches_complete':True,'night_text_translated':True,'night_control_unchanged':night21}")
src=src.replace('branch_translated_021','branch_translated_022')
rep("[x['branch_translated_022'] for x in choices21]==[True,False,False]",
    "[x['branch_translated_022'] for x in choices21]==[True,True,True]")
rep("'untranslated_branches_remain_accessible':True}","'all_menu_branches_translated':True}")
src=src.replace('LuckyDog_RU_patch_020','LuckyDog_RU_patch_021')
for old in ('LuckyDog_RU_patch_019','LuckyDog_RU_patch_018','LuckyDog_RU_patch_017'):
    src=src.replace(old,'LuckyDog_RU_patch_021')
rep("archive=Path('LuckyDog_RU_patch_021.zip')","archive=Path('LuckyDog_RU_patch_022.zip')")

release22=r'''
# Release022: remaining day4 branches (cellblock, woodwork) and the common night.
pm22='__prison04_02PM'
cell22a=pm22+'06_cellblock_baksi_ep02_01';cell22b=pm22+'06_cellblock_baksi_ep02_02'
woodon22=pm22+'07_woodwork_ep02_01on';woodoff22a=pm22+'07_woodwork_ep02_02off_01';woodoff22b=pm22+'07_woodwork_ep02_02off_02'
night22='__prison04_03Night';nightctrl22=night22+'_CTRL'
keys22={cell22a,cell22b,woodon22,woodoff22a,woodoff22b,night22}
assert {x['scene'] for x in newrows}==keys22=={'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')}
assert all(k in changed for k in keys22) and nightctrl22 not in changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(214,65)
expected22={}
expected22[cell22a+'_CTRL']=[dbg21(cell22a),call21(cell22a,False),call21(cell22b+'_CTRL',True)]
expected22[cell22b+'_CTRL']=[dbg21(cell22b),call21(cell22b,False),call21(nightctrl22,True)]
expected22[woodon22+'_CTRL']=[dbg21(woodon22),('params',par21('Flag_P_Simon_02','=1')),call21(woodon22,False),('params',par21('LuckyPoint','+10')),call21('__LuckyProcess',False),call21(nightctrl22,True)]
expected22[woodoff22a+'_CTRL']=[dbg21(woodoff22a),call21(woodoff22a,False),call21(woodoff22b+'_CTRL',True)]
expected22[woodoff22b+'_CTRL']=[dbg21(woodoff22b),call21(woodoff22b,False),call21(nightctrl22,True)]
expected22[nightctrl22]=[dbg21(night22),call21(night22,False),call21('__prison05_01AM01_intro_CTRL',True)]
for k,ex in expected22.items():
 assert k not in changed
 assert commands(section(source,op,k))==commands(section(patched,pp,k))==ex
for key in sorted(keys22):
 old=section(source,op,key);new=section(patched,pp,key)
 assert [l for l in old.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in new.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in old.splitlines() if l.startswith('//')]==[l for l in new.splitlines() if l.startswith('//')]
journal22=par21('Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on','‐${DayPrison}${ActionPrison}木工作業場：シモン爺の移動を手配')
kinds22={'params','if','else','endif','call','select','selectlabel'}
body22={k:control_events(section(source,op,k),kinds22) for k in sorted(keys22)}
assert body22[woodon22]==[{'after_source_block':35,'command':'params','data':journal22}]
assert all(not v for k,v in body22.items() if k!=woodon22)
off22=sum(len(lookup[woodon22,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for i in range(1,36))
assert control_events(section(patched,pp,woodon22),kinds22)==[{'after_source_block':off22,'command':'params','data':journal22}]
coverage22={'prefix':'__prison04_','text_sections':sorted(k for k,(a,z) in op.items() if k.startswith('__prison04_') and pat.search(source[a:z].decode())),'source_blocks':819,'all_text_sections_translated':True,'day4_complete':True,'pm_remaining_branches_complete':True,'night_translated':True,'next_control':'__prison05_01AM01_intro_CTRL'}
assert len(coverage22['text_sections'])==24
assert json.loads((mat/'day4_pm_coverage_022.json').read_text())==r['day4_coverage']==coverage22
assert r['day4_complete'] and r['day4_pm_remaining_branches_complete']
linear22=[{'scene':a,'next':b,'control_unchanged':True} for a,b in [(cell22a,cell22b),(cell22b,night22),(woodon22,night22),(woodoff22a,woodoff22b),(woodoff22b,night22)]]
assert json.loads((mat/'linear_transitions_022.json').read_text())==r['new_linear_transitions']==linear22
nightrecord={'section':night22,'source_blocks':15,'screens':25,'voiced_blocks':0,'next_control':'__prison05_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
assert json.loads((mat/'day4_night_022.json').read_text())==r['day4_night']==nightrecord
logic22={'controllers':{k:[{'command':c,'data':d} for c,d in ex] for k,ex in expected22.items()},'body_control_events':body22,'woodwork_journal':body22[woodon22][0],'simon02_flag_before_body':True,'luck_request_after_body':True,'luck_helper_not_executed':True,'woodwork_dispatcher_unchanged':True,'day5_entry_control':'__prison05_01AM01_intro_CTRL'}
assert json.loads((mat/'day4_pm_remaining_logic_022.json').read_text())==r['day4_pm_remaining_logic']==logic22
assert json.loads((mat/'text_reuse_022.json').read_text())==[]
assert lookup[woodon22,27]['voice']=='luchino_0114.mp3' and 'l’uomo' in lookup[woodon22,27]['russian']
assert lookup[woodon22,29]['voice']=='luchino_0115.mp3' and 'Cazzo' in lookup[woodon22,29]['russian']
assert lookup[woodoff22a,20]['voice']=='gian_0478.mp3' and 'Ciao' in lookup[woodoff22a,20]['russian']
assert not any('l’uomo' in lookup[k,i]['russian'] for k in (woodoff22a,woodoff22b,cell22a,cell22b,night22) for k,i in lookup if k in (woodoff22a,woodoff22b,cell22a,cell22b,night22))
assert lookup[cell22a,3]['speaker']=='Заключённый 53' and lookup[cell22b,1]['speaker']=='Заключённый B'
assert lookup[cell22b,2]['speaker']=='Заключённый C' and lookup[cell22b,11]['speaker']=='Заключённый D'
assert 'Старк' in lookup[cell22b,32]['russian'] and lookup[cell22b,32]['speaker']=='Заключённый D'
assert lookup['__prison04_02PM07_woodwork_ep02_02off_02',4]['speaker']=='Гвардеец 1' and lookup['__prison04_02PM07_woodwork_ep02_02off_02',5]['speaker']=='Гвардеец 2'
assert lookup[woodon22,4]['speaker']=='Надзиратель 10' and lookup[night22,5]['speaker']=='Надзиратель 11' and lookup[night22,6]['speaker']=='Надзиратель 14'
assert [x for x in continuations if x[0] in keys22]==[(woodon22,4,'Надзиратель 10')]
assert not any(re.search(r'[\u3040-\u30ff\u3400-\u9fff]',lookup[k,i]['russian']) for k in keys22 for k,i in lookup if k in keys22)
def traverse22(data,pts,key,state,choice,parents=()):
 if key=='__LuckyProcess':
  yield ('helper',key,{});return
 if key=='__prison05_01AM01_intro_CTRL':
  yield ('stop',key,{});return
 assert key not in parents and key in op
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];option=0
 for _,c,d in sorted(ev):
  if c=='if':
   q=d['query'][0];stack.append(str(state.get(q['name']))==str(q['value']))
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d,hits[d-1][0])
   elif c=='call':yield from traverse22(data,pts,d['id'],state,choice,parents+(key,))
   elif c=='select':yield ('menu',key,d)
   elif c=='selectlabel':
    if option==choice:yield from traverse22(data,pts,d['call'],state,choice,parents+(key,))
    option+=1
   else:
    assert c=='params';yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name in ('Flag_P_Gonzalez_02','Flag_P_Bob','Flag_P_Tunnel','Flag_P_Simon_02'):
      assert value=='=1';state[name]=1
     else:state[name]=value
 assert not stack
summaries22=[]
for gon,simon,choice in product((0,1),(0,1),range(3)):
 a={'Flag_P_Gonzalez_01':gon,'Flag_P_Simon_01':simon,'Flag_P_Gonzalez_02':0,'Flag_P_Bob':0,'Flag_P_Tunnel':0,'Flag_P_Simon_02':0,'DayPrison':'４日目／'};b=a.copy()
 st=list(traverse22(source,op,entryctrl21,a,choice));dt=list(traverse22(patched,pp,entryctrl21,b,choice));match_trace(st,dt)
 ids=[(e[1],e[2]) for e in st if e[0]=='block']
 if choice==0:want=((320,442) if gon else (125,184))
 elif choice==1:want=((185,265) if gon else (107,168))
 else:want=((150,206) if gon else (72,109)) if simon else ((197,267) if gon else (119,170))
 assert (len(ids),sum(e[0]=='block' for e in dt))==want,(gon,simon,choice,len(ids),sum(e[0]=='block' for e in dt),want)
 assert dt[-1]==('stop','__prison05_01AM01_intro_CTRL',{})
 assert a==b and a['ActionPrison']=='行動２／' and a['DayPrison']=='４日目／'
 assert a['Flag_P_Simon_02']==int(choice==2 and simon==1)
 requests=[e[2]['parameter']['LuckyPoint'] for e in st if e[0]=='params' and 'LuckyPoint' in e[2]['parameter']]
 expected_requests=(['-10','-30','+10'] if gon else ['-10']) if choice==0 else (['+10'] if (choice==2 and simon) else [])
 assert requests==expected_requests,(gon,simon,choice,requests,expected_requests)
 assert sum(e[0]=='helper' for e in st)==len(requests)
 if choice==2 and simon:
  ix=next(i for i,e in enumerate(st) if e[0]=='params' and 'Flag_P_Simon_02' in e[2]['parameter']);assert st[ix+1][:3]==('block',woodon22,1)
  ix=next(i for i,e in enumerate(st) if e[0]=='params' and e[2]['parameter'].get('LuckyPoint')=='+10' and e[1]==woodon22+'_CTRL')
  assert st[ix-1][:3]==('block',woodon22,39) and st[ix+1]==('helper','__LuckyProcess',{})
  assert st[ix+3][:3]==('block',night22,1)
  hits=[i for i,e in enumerate(st) if e[0]=='params' and e[2]==journal22]
  assert len(hits)==1 and st[hits[0]-1][:3]==('block',woodon22,35) and st[hits[0]+1][:3]==('block',woodon22,36)
 if choice==1:
  first=next(i for i,e in enumerate(st) if e[0]=='block' and e[1]==cell22a);assert st[first][2]==1
 if choice in (1,2):
  assert sum(e[0]=='menu' for e in st)==1
 summaries22.append({'Flag_P_Gonzalez_01_initial':gon,'Flag_P_Simon_01_initial':simon,'menu_index':choice,'source_blocks':len(ids),'translated_screens':sum(e[0]=='block' for e in dt),'luck_requests_in_order':requests,'flag_P_Simon_02':a['Flag_P_Simon_02'],'stop_before_control':'__prison05_01AM01_intro_CTRL','source_package_trace_match':True})
(mat/'day4_pm_path_checks_022.json').write_text(json.dumps(summaries22,ensure_ascii=False,indent=2))
for aa,bb in [(cell22a,cell22b),(woodoff22a,woodoff22b)]:
 last=max(i for k,i in lookup if k==aa);pages=len(lookup[aa,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((bb,1,1))==screen_ids.index((aa,last,pages))+1
assert reading.count('## День 4 — дневная ветка: Камерный корпус, часть ')==2
assert reading.count('## День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть ')==2
assert 'Общий финал четвёртого дня после любой из трёх дневных веток.' in reading
assert reading.count('## День 4 — ночь')==1
'''
marker="assert (root/'README_RU.md').is_file()"
assert src.count(marker)==1
src=src.replace(marker,release22+"\n"+marker)
Path('translation_work/verify_patch_022.py').write_text(src)
print('verify_patch_022.py written',len(src))
