"""Cumulative patch 022; run from /home/user/PayGorn. Requires UnityPy and Pillow.
Only original repo packages are input. Voiced messages may not be split.
"""
from pathlib import Path
import re,json,csv,hashlib,collections,zipfile,shutil
import UnityPy
from PIL import ImageFont
SRC=Path('originals');OUT=Path('LuckyDog_RU_patch_041');MAT=OUT/'materials'
MAT.mkdir(parents=True,exist_ok=True);(OUT/'package').mkdir(exist_ok=True)
SCENES={
 '__prison00_prologue01':Path('translation_work/prologue01_ru_005.json'),
 '__prison00_prologue02':Path('translation_work/prologue02_ru_005.json'),
 '__prison00_prologue03':Path('translation_work/prologue03_ru_005.json'),
 '__prison00_prologue04':Path('translation_work/prologue04_ru_007.json'),
 '__prison00_prologue05_MemPart':Path('translation_work/prologue05_MemPart_ru_005.json'),
 '__prison00_prologue06':Path('translation_work/prologue06_ru_005.json'),
 '__prison00_prologue06_MemPart':Path('translation_work/prologue06_MemPart_ru_005.json'),
 '__prison00_prologue07':Path('translation_work/prologue07_ru_006.json'),
 '__prison00_prologue07_MemPart':Path('translation_work/prologue07_MemPart_ru_006.json'),
 '__prison00_prologue08':Path('translation_work/prologue08_ru_006.json'),
 '__prison00_prologue09':Path('translation_work/prologue09_ru_006.json'),
 '__prison00_prologue10':Path('translation_work/prologue10_ru_007.json'),
 '__prison00_prologue11':Path('translation_work/prologue11_ru_007.json'),
 '__prison00_prologue12':Path('translation_work/prologue12_ru_007.json'),
 '__prison00_prologue13':Path('translation_work/prologue13_ru_008.json'),
 '__prison00_prologue14':Path('translation_work/prologue14_ru_008.json'),
 '__prison00_prologue14_MemPart':Path('translation_work/prologue14_MemPart_ru_008.json'),
 '__prison00_prologue15':Path('translation_work/prologue15_ru_008.json'),
 '__prison00_prologue15_MemPart':Path('translation_work/prologue15_MemPart_ru_008.json'),
 '__prison00_prologue16':Path('translation_work/prologue16_ru_009.json'),
 '__prison00_prologue16_MemPart':Path('translation_work/prologue16_MemPart_ru_009.json'),
 '__prison00_prologue17':Path('translation_work/prologue17_ru_009.json'),
 '__prison00_prologue17_MemPart':Path('translation_work/prologue17_MemPart_ru_009.json'),
 '__prison00_prologue18':Path('translation_work/prologue18_ru_009.json'),
 '__prison00_prologue19_MemPart':Path('translation_work/prologue19_MemPart_ru_010.json'),
 '__prison00_prologue20':Path('translation_work/prologue20_ru_010.json'),
 '__prison00_prologue20_MemPart':Path('translation_work/prologue20_MemPart_ru_010.json'),
 '__prison01_01AM01_intro01':Path('translation_work/prison01_01AM01_intro01_ru_010.json'),
 '__prison01_01AM01_intro02':Path('translation_work/prison01_01AM01_intro02_ru_010.json'),
 '__prison01_01AM01_intro03':Path('translation_work/prison01_01AM01_intro03_ru_010.json'),
 '__prison01_01AM02_bernardo_ep01':Path('translation_work/prison01_01AM02_bernardo_ep01_ru_010.json'),
 '__prison01_01AM03_luchino_ep01':Path('translation_work/prison01_01AM03_luchino_ep01_ru_010.json'),
 '__prison01_01AM04_giulio_ep01':Path('translation_work/prison01_01AM04_giulio_ep01_ru_011.json'),
 '__prison01_01AM05_ivan_ep01':Path('translation_work/prison01_01AM05_ivan_ep01_ru_011.json'),
 '__prison01_01AM06_guard_ep01':Path('translation_work/prison01_01AM06_guard_ep01_ru_011.json'),
 '__prison01_02PM01_intro':Path('translation_work/prison01_02PM01_intro_ru_011.json'),
 '__prison01_02PM02_bernardo_ep02':Path('translation_work/prison01_02PM02_bernardo_ep02_ru_011.json'),
 '__prison01_02PM03_luchino_ep02':Path('translation_work/prison01_02PM03_luchino_ep02_ru_011.json'),
 '__prison01_02PM04_giulio_ep02':Path('translation_work/prison01_02PM04_giulio_ep02_ru_012.json'),
 '__prison01_02PM04_giulio_ep02_subcommonpart':Path('translation_work/prison01_02PM04_giulio_ep02_subcommonpart_ru_012.json'),
 '__prison01_02PM05_ivan_ep02':Path('translation_work/prison01_02PM05_ivan_ep02_ru_012.json'),
 '__prison01_02PM06_guard_ep02':Path('translation_work/prison01_02PM06_guard_ep02_ru_012.json'),
 '__prison01_03Night':Path('translation_work/prison01_03Night_ru_012.json'),
 '__prison02_01AM01_intro':Path('translation_work/prison02_01AM01_intro_ru_012.json'),
 '__prison02_01AM02_bernardo_ep03':Path('translation_work/prison02_01AM02_bernardo_ep03_ru_012.json'),
 '__prison02_01AM03_luchino_ep03':Path('translation_work/prison02_01AM03_luchino_ep03_ru_013.json'),
 '__prison02_01AM04_giulio_ep03':Path('translation_work/prison02_01AM04_giulio_ep03_ru_013.json'),
 '__prison02_01AM04_giulio_epxx':Path('translation_work/prison02_01AM04_giulio_epxx_ru_013.json'),
 '__prison02_01AM05_ivan_ep03':Path('translation_work/prison02_01AM05_ivan_ep03_ru_013.json'),
 '__prison02_01AM06_guard_ep03':Path('translation_work/prison02_01AM06_guard_ep03_ru_013.json'),
 '__prison02_01AM06_guard_ep03_MemPart':Path('translation_work/prison02_01AM06_guard_ep03_MemPart_ru_013.json'),
 '__prison02_02PM01_intro':Path('translation_work/prison02_02PM01_intro_ru_014.json'),
 '__prison02_02PM02_simon_ep01':Path('translation_work/prison02_02PM02_simon_ep01_ru_014.json'),
 '__prison02_02PM03_prisoner_ep01':Path('translation_work/prison02_02PM03_prisoner_ep01_ru_014.json'),
 '__prison02_02PM04_cr5_ep01':Path('translation_work/prison02_02PM04_cr5_ep01_ru_014.json'),
 '__prison02_02PM05_guard_ep04':Path('translation_work/prison02_02PM05_guard_ep04_ru_014.json'),
 '__prison02_02PM05_guard_ep04_Giulio_OFF':Path('translation_work/prison02_02PM05_guard_ep04_Giulio_OFF_ru_014.json'),
 '__prison02_02PM05_guard_ep04_Giulio_ON':Path('translation_work/prison02_02PM05_guard_ep04_Giulio_ON_ru_014.json'),
 '__prison02_03Night01':Path('translation_work/prison02_03Night01_ru_015.json'),
 '__prison02_03Night02':Path('translation_work/prison02_03Night02_ru_015.json'),
 '__prison02_03Night03':Path('translation_work/prison02_03Night03_ru_015.json'),
 '__prison03_01AM01':Path('translation_work/prison03_01AM01_ru_015.json'),
 '__prison03_01AM02':Path('translation_work/prison03_01AM02_ru_015.json'),
 '__prison03_01AM03':Path('translation_work/prison03_01AM03_ru_015.json'),
 '__prison03_01AM04':Path('translation_work/prison03_01AM04_ru_015.json'),
 '__prison03_01AM05':Path('translation_work/prison03_01AM05_ru_016.json'),
 '__prison03_01AM06':Path('translation_work/prison03_01AM06_ru_016.json'),
 '__prison03_01AM07':Path('translation_work/prison03_01AM07_ru_016.json'),
 '__prison03_01AM08':Path('translation_work/prison03_01AM08_ru_016.json'),
 '__prison03_02PM01_intro01':Path('translation_work/prison03_02PM01_intro01_ru_016.json'),
 '__prison03_02PM01_intro02_01_giulio':Path('translation_work/prison03_02PM01_intro02_01_giulio_ru_016.json'),
 '__prison03_02PM01_intro02_02_nogiulio':Path('translation_work/prison03_02PM01_intro02_02_nogiulio_ru_016.json'),
 '__prison03_02PM01_intro03':Path('translation_work/prison03_02PM01_intro03_ru_016.json'),
 '__prison03_02PM01_intro04':Path('translation_work/prison03_02PM01_intro04_ru_016.json'),
 '__prison03_02PM01_intro05':Path('translation_work/prison03_02PM01_intro05_ru_017.json'),
 '__prison03_02PM01_intro06':Path('translation_work/prison03_02PM01_intro06_ru_017.json'),
 '__prison03_02PM01_intro06_MemPart':Path('translation_work/prison03_02PM01_intro06_MemPart_ru_017.json'),
 '__prison03_02PM01_intro07':Path('translation_work/prison03_02PM01_intro07_ru_017.json'),
 '__prison03_02PM01_intro08':Path('translation_work/prison03_02PM01_intro08_ru_017.json'),
 '__prison03_02PM01_intro09':Path('translation_work/prison03_02PM01_intro09_ru_017.json'),
 '__prison03_02PM01_intro10':Path('translation_work/prison03_02PM01_intro10_ru_017.json'),
 '__prison03_02PM01_intro11':Path('translation_work/prison03_02PM01_intro11_ru_018.json'),
 '__prison03_02PM01_intro12':Path('translation_work/prison03_02PM01_intro12_ru_018.json'),
 '__prison03_02PM01_intro12_MemPart':Path('translation_work/prison03_02PM01_intro12_MemPart_ru_018.json'),
 '__prison03_02PM02_cellblock_hallman_ep01_01':Path('translation_work/prison03_02PM02_cellblock_hallman_ep01_01_ru_018.json'),
 '__prison03_02PM02_cellblock_hallman_ep01_02':Path('translation_work/prison03_02PM02_cellblock_hallman_ep01_02_ru_018.json'),
 '__prison03_02PM03_woodwork_ep01':Path('translation_work/prison03_02PM03_woodwork_ep01_ru_018.json')}

for stem in ['prison03_02PM04_scrapyard_ep01_01','prison03_02PM04_scrapyard_ep01_02','prison03_03Night01','prison03_03Night02','prison03_03Night03','prison03_03Night04']:
 SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_019.json')

NEW020=['prison04_01AM01_intro01', 'prison04_01AM01_intro02', 'prison04_01AM02_canteen_ep01_01', 'prison04_01AM02_canteen_ep01_02', 'prison04_01AM02_canteen_ep01_03', 'prison04_01AM03_cellblock_simon_ep02', 'prison04_01AM04_cellblock_baksi_ep01', 'prison04_01AM05_scrapyard_ep02']
for stem in NEW020:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_020.json')

NEW021=['prison04_02PM02_on_01', 'prison04_02PM02_on_02', 'prison04_02PM03_off', 'prison04_02PM04_intro02', 'prison04_02PM05_canteen_ep02', 'prison04_02PM05_canteen_ep02_01on_01', 'prison04_02PM05_canteen_ep02_01on_02', 'prison04_02PM05_canteen_ep02_01on_03', 'prison04_02PM05_canteen_ep02_01on_04', 'prison04_02PM05_canteen_ep02_02off']
for stem in NEW021:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_021.json')

NEW022=['prison04_02PM06_cellblock_baksi_ep02_01', 'prison04_02PM06_cellblock_baksi_ep02_02', 'prison04_02PM07_woodwork_ep02_01on', 'prison04_02PM07_woodwork_ep02_02off_01', 'prison04_02PM07_woodwork_ep02_02off_02', 'prison04_03Night']
NEW023=['prison05_01AM01_intro', 'prison05_01AM02_canteen_ep03_01on', 'prison05_01AM02_canteen_ep03_02off', 'prison05_01AM03_cellblock_baksi_ep03', 'prison05_01AM03_cellblock_baksi_ep03_MemPart', 'prison05_01AM04_woodwork_ep03_off', 'prison05_01AM04_woodwork_ep03_on', 'prison05_02PM01_intro', 'prison05_02PM02_canteen_ep04_01', 'prison05_02PM02_canteen_ep04_02', 'prison05_02PM02_canteen_ep04_03', 'prison05_02PM03_woodwork_baksi_ep04_01', 'prison05_02PM03_woodwork_baksi_ep04_02', 'prison05_02PM04_scrapyard_ep03', 'prison05_03Night']
for stem in NEW022:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_022.json')
for stem in NEW023:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_023.json')
NEW024=['prison06_01AM01_intro', 'prison06_01AM02_simon_ep03_01', 'prison06_01AM02_simon_ep03_02', 'prison06_01AM02_simon_ep03_03', 'prison06_01AM03_checkpoint', 'prison06_01AM04_woodwork_ep04_pickingtool', 'prison06_01AM04_woodwork_ep05', 'prison06_01AM05_scrapyard_ep04', 'prison06_01AM05_scrapyard_ep04_MemPart', 'prison06_01AM05_scrapyard_ep05', 'prison06_01AM06_guard_timeover', 'prison06_01AM99_badend_timeover', 'prison06_03Night01_canteen_01', 'prison06_03Night01_canteen_02', 'prison06_03Night01_canteen_03', 'prison06_03Night01_canteen_04', 'prison06_03Night01_canteen_05_MemPart', 'prison06_03Night01_canteen_06_bob_ep', 'prison06_03Night01_canteen_badend_bob', 'prison06_03Night01_canteen_07_simon_01', 'prison06_03Night01_canteen_07_simon_02', 'prison06_03Night01_canteen_07_simon_03', 'prison06_03Night01_canteen_07_simon_04', 'prison06_03Night01_canteen_07_simon_05', 'prison06_03Night01_canteen_07_simon_06', 'prison06_03Night01_canteen_07_simon_07', 'prison06_03Night01_canteen_07_simon_08', 'prison06_03Night01_canteen_07_simon_07_MemPart', 'prison06_03Night02_morgue01', 'prison06_03Night02_morgue02', 'prison06_03Night02_morgue03', 'prison06_03Night02_morgue04', 'prison06_03Night02_morgue05', 'prison06_03Night02_morgue06', 'prison06_03Night02_morgue07', 'prison06_03Night02_morgue08', 'prison06_03Night02_morgue02_MemPart', 'prison06_03Night02_morgue06_MemPart', 'prison06_03Night03_baksi', 'prison06_03Night99_badend_cr5rinchi']
for stem in NEW024:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_024.json')
NEW025=['prison07_01escape01', 'prison07_01escape02', 'prison07_01escape03', 'prison07_01escape04', 'prison07_01escape04_MemPart', 'prison07_01escape05', 'prison07_01escape06', 'prison07_01escape07', 'prison07_01escape08', 'prison07_01escape09', 'prison07_01escape10', 'prison07_01escape10_MemPart', 'prison07_01escape11', 'prison07_01escape12', 'prison07_01escape13', 'prison07_01escape14', 'prison07_01escape14_MemPart', 'prison07_01escape15', 'prison07_01escape16', 'prison07_01escape17', 'prison07_01escape18', 'prison07_01escape19', 'prison07_01escape20', 'prison07_01escape21', 'prison07_01escape21_MemPart', 'prison07_01escape22', 'prison07_01escape23', 'prison07_01escape23_MemPart', 'prison07_01escape24', 'prison07_01escape25', 'prison07_01escape26', 'prison07_01escape27', 'prison07_01escape28', 'prison07_01escape29', 'prison07_01escape30', 'prison07_01escape99_badend_hit', 'as01_bernardo_001', 'as01_bernardo_002', 'as01_bernardo_003', 'as01_bernardo_004']
for stem in NEW025:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_025.json')
NEW026=['as01_bernardo_005', 'as01_bernardo_006', 'as01_bernardo_007', 'as01_bernardo_008', 'as01_bernardo_009', 'as01_bernardo_010', 'as01_bernardo_011', 'as01_bernardo_012', 'as01_bernardo_013', 'as01_bernardo_014', 'as01_bernardo_015', 'as01_bernardo_016', 'as01_bernardo_017', 'as01_bernardo_018', 'as01_bernardo_019', 'as01_bernardo_020', 'as01_bernardo_021', 'as01_bernardo_022', 'as01_bernardo_023', 'as01_bernardo_024', 'as01_bernardo_025']
for stem in NEW026:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_026.json')
NEW027=['as01_bernardo_026', 'as01_bernardo_027', 'as01_bernardo_028', 'as01_bernardo_029', 'as01_bernardo_030', 'as01_bernardo_031', 'as01_bernardo_032', 'as01_bernardo_033', 'as01_bernardo_034', 'as01_bernardo_035', 'as01_bernardo_036', 'as01_bernardo_037', 'as01_bernardo_038', 'as01_bernardo_039', 'as01_bernardo_040', 'as01_bernardo_041', 'as01_bernardo_042', 'as01_bernardo_042_A_MemPart', 'as01_bernardo_042_B_MemPart', 'as01_bernardo_043', 'as01_bernardo_044', 'as01_bernardo_045', 'as01_bernardo_046', 'as01_bernardo_047', 'as01_bernardo_048', 'as01_bernardo_049_MemPart']
for stem in NEW027:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_027.json')
NEW028=['as02_luchino_001', 'as02_luchino_002', 'as02_luchino_003', 'as02_luchino_004', 'as02_luchino_005', 'as02_luchino_006', 'as02_luchino_007', 'as02_luchino_008', 'as02_luchino_009_MemPart', 'as02_luchino_010', 'as02_luchino_011', 'as02_luchino_012', 'as02_luchino_013', 'as02_luchino_014', 'as02_luchino_015', 'as02_luchino_016', 'as02_luchino_017', 'as02_luchino_018']
for stem in NEW028:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_028.json')
NEW029=['as02_luchino_019', 'as02_luchino_020', 'as02_luchino_021', 'as02_luchino_022', 'as02_luchino_023', 'as02_luchino_024', 'as02_luchino_025', 'as02_luchino_026', 'as02_luchino_027', 'as02_luchino_028', 'as02_luchino_029', 'as02_luchino_030', 'as02_luchino_031', 'as02_luchino_032', 'as02_luchino_033', 'as02_luchino_034', 'as02_luchino_035', 'as02_luchino_036', 'as02_luchino_037', 'as02_luchino_038', 'as02_luchino_038_MemPart', 'as02_luchino_039', 'as02_luchino_040', 'as02_luchino_041', 'as02_luchino_042', 'as02_luchino_043', 'as02_luchino_044', 'as02_luchino_045', 'as02_luchino_046', 'as02_luchino_047_MemPart']
for stem in NEW029:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_029.json')
NEW030=['as03_giulio_001', 'as03_giulio_001_MemPart', 'as03_giulio_002', 'as03_giulio_002_MemPart', 'as03_giulio_003', 'as03_giulio_004', 'as03_giulio_005', 'as03_giulio_006', 'as03_giulio_007', 'as03_giulio_008', 'as03_giulio_009', 'as03_giulio_010', 'as03_giulio_011', 'as03_giulio_012', 'as03_giulio_013', 'as03_giulio_014', 'as03_giulio_015', 'as03_giulio_016', 'as03_giulio_017', 'as03_giulio_018', 'as03_giulio_019', 'as03_giulio_020', 'as03_giulio_021', 'as03_giulio_022', 'as03_giulio_023', 'as03_giulio_024', 'as03_giulio_025', 'as03_giulio_026', 'as03_giulio_027', 'as03_giulio_028', 'as03_giulio_028_MemPart', 'as03_giulio_029', 'as03_giulio_030']
for stem in NEW030:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_030.json')
NEW031=['as04_ivan_001', 'as04_ivan_002', 'as04_ivan_003', 'as04_ivan_004', 'as04_ivan_005', 'as04_ivan_006', 'as04_ivan_007', 'as04_ivan_008', 'as04_ivan_009_MemPart', 'as04_ivan_010', 'as04_ivan_011', 'as04_ivan_012', 'as04_ivan_013', 'as04_ivan_014', 'as04_ivan_015', 'as04_ivan_016', 'as04_ivan_017', 'as04_ivan_017_MemPart', 'as04_ivan_018', 'as04_ivan_019', 'as04_ivan_020', 'as04_ivan_021', 'as04_ivan_022', 'as04_ivan_023', 'as04_ivan_024', 'as04_ivan_025', 'as04_ivan_026', 'as04_ivan_027', 'as04_ivan_028', 'as04_ivan_029', 'as04_ivan_030', 'as04_ivan_031', 'as04_ivan_032', 'as04_ivan_033', 'as04_ivan_034', 'as04_ivan_035', 'as04_ivan_036', 'as04_ivan_037', 'as04_ivan_038', 'as04_ivan_039', 'as04_ivan_040', 'as04_ivan_041_MemPart']
for stem in NEW031:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_031.json')
NEW032=['rockwell01_01ambush01', 'rockwell01_01ambush02', 'rockwell01_01ambush03', 'rockwell01_01ambush04', 'rockwell01_01ambush05', 'rockwell01_01ambush05_a', 'rockwell01_01ambush05_a_MemPart', 'rockwell01_01ambush05_b', 'rockwell01_01ambush06', 'rockwell01_01ambush07', 'rockwell01_01ambush07_a', 'rockwell01_01ambush07_b', 'rockwell01_02baksi01', 'rockwell01_02baksi01_a', 'rockwell01_02baksi01_b', 'rockwell01_02baksi02', 'rockwell01_02baksi02_a', 'rockwell01_02baksi02_b', 'rockwell01_02baksi03', 'rockwell01_02baksi04_MemPart', 'rockwell01_02baksi05_MemPart', 'rockwell01_02baksi06_A_MemPart', 'rockwell01_02baksi06_B_MemPart', 'rockwell02_01boi01', 'rockwell02_01boi02', 'rockwell02_01boi03', 'rockwell03_01intro01', 'rockwell03_01intro02', 'rockwell03_01intro02_MemPart', 'rockwell03_02safehouse01', 'rockwell03_02safehouse02', 'rockwell03_02safehouse03', 'rockwell03_02safehouse04', 'rockwell03_02safehouse04_a01', 'rockwell03_02safehouse04_a02', 'rockwell03_02safehouse04_a03', 'rockwell03_02safehouse04_a04', 'rockwell03_02safehouse04_b01', 'rockwell03_02safehouse04_b01_a01', 'rockwell03_02safehouse04_b01_b01', 'rockwell03_02safehouse04_b01_b01_a01', 'rockwell03_02safehouse04_b01_b01_a02', 'rockwell03_02safehouse04_b01_b01_a03', 'rockwell03_02safehouse04_b01_b01_a04', 'rockwell03_02safehouse04_b01_b01_b01', 'rockwell03_02safehouse04_b01_b01_b02', 'rockwell03_02safehouse05', 'rockwell03_02safehouse05_a', 'rockwell03_02safehouse05_b', 'rockwell03_02safehouse06', 'rockwell03_02safehouse06_a', 'rockwell03_02safehouse06_b', 'rockwell03_02safehouse07']
for stem in NEW032:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_032.json')
NEW033=['rockwell03_03dianapalace01', 'rockwell03_03dianapalace02', 'rockwell03_03dianapalace03', 'rockwell03_03dianapalace04_MemPart', 'rockwell03_03dianapalace04_sub_cr5', 'rockwell03_03dianapalace05', 'rockwell03_03dianapalace06', 'rockwell03_03dianapalace06_sub01_ethan', 'rockwell03_03dianapalace07_a', 'rockwell03_03dianapalace07_b', 'rockwell03_03dianapalace08', 'rockwell03_03dianapalace08_sub', 'rockwell03_03dianapalace09', 'rockwell03_03dianapalace09_a01', 'rockwell03_03dianapalace09_b01', 'rockwell03_03dianapalace09_b01_a01', 'rockwell03_03dianapalace09_b01_b01', 'rockwell03_03dianapalace09_b01_b02', 'rockwell03_03dianapalace10', 'rockwell03_03dianapalace10_sub_ethan', 'rockwell03_03dianapalace11', 'rockwell03_03dianapalace11_MemPart', 'rockwell03_03dianapalace11_sub_ethan', 'rockwell03_03dianapalace12', 'rockwell03_03dianapalace12_badend01', 'rockwell03_03dianapalace12_badend01_sub', 'rockwell03_03dianapalace12_badend02', 'rockwell03_03dianapalace12_badend03', 'rockwell03_03dianapalace12_badend03_MemPart']
for stem in NEW033:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_033.json')
NEW034=['rockwell03_03dianapalace13', 'rockwell03_03dianapalace14', 'rockwell03_03dianapalace14_MemPart', 'rockwell03_03dianapalace15', 'rockwell03_03dianapalace16', 'rockwell03_03dianapalace17', 'rockwell03_03dianapalace17_a', 'rockwell03_03dianapalace17_b', 'rockwell03_03dianapalace17_c', 'rockwell03_03dianapalace18', 'rockwell03_03dianapalace18_a', 'rockwell03_03dianapalace18_b', 'rockwell03_03dianapalace19', 'rockwell03_03dianapalace19_a', 'rockwell03_03dianapalace19_b', 'rockwell03_03dianapalace20', 'rockwell03_03dianapalace20_a', 'rockwell03_03dianapalace20_b', 'rockwell03_03dianapalace21', 'rockwell03_03dianapalace21_a', 'rockwell03_03dianapalace21_b', 'rockwell03_03dianapalace22']
for stem in NEW034:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_034.json')
NEW035=['rockwell04_01town', 'rockwell04_02casablanca01', 'rockwell04_02casablanca02', 'rockwell04_02casablanca02_sub_necklace', 'rockwell04_02casablanca03', 'rockwell04_02casablanca03_MemPart', 'rockwell04_02casablanca04', 'rockwell04_02casablanca04_a01', 'rockwell04_02casablanca04_a02', 'rockwell04_02casablanca04_a03', 'rockwell04_02casablanca04_a03_MemPart', 'rockwell04_02casablanca04_b', 'rockwell04_02casablanca05', 'rockwell04_02casablanca05_sub_ethan', 'rockwell04_02casablanca06_01', 'rockwell04_02casablanca06_02', 'rockwell04_02casablanca06_sub_nightmare', 'rockwell04_02casablanca06_sub_nightmare_MemPart', 'rockwell04_02casablanca07', 'rockwell04_03town', 'rockwell04_03town_a', 'rockwell04_03town_b', 'rockwell04_04casablanca']
for stem in NEW035:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_035.json')
NEW036=['rockwell05_01casablanca01','rockwell05_01casablanca02','rockwell05_01casablanca03','rockwell05_01casablanca04','rockwell05_02baksi01','rockwell05_02baksi02','rockwell05_02baksi02_MemPart','rockwell05_02baksi03','rockwell05_02baksi04','rockwell05_02baksi05','rockwell05_03gdhq01','rockwell05_03gdhq02','rockwell05_03gdhq03','rockwell05_03gdhq04','rockwell05_03gdhq05','rockwell05_03gdhq06','rockwell05_03gdhq07','rockwell05_03gdhq08','rockwell05_03gdhq08_MemPart','rockwell05_03gdhq09','rockwell05_04canal01','rockwell05_04canal01_A_MemPart','rockwell05_04canal01_B_MemPart','rockwell05_04canal02','rockwell05_04canal03','rockwell05_04canal04','rockwell05_04canal04_normalend_MemPart']
for stem in NEW036:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_036.json')
NEW037=['rockwell06_01casablanca01','rockwell06_01casablanca02','rockwell06_01casablanca02_MemPart','rockwell06_01casablanca03','rockwell06_01casablanca04_MemPart','rockwell06_01casablanca05','rockwell06_01casablanca06_MemPart','rockwell06_01casablanca07','rockwell06_01casablanca08','rockwell06_01casablanca08_sub_MemPart','rockwell06_01casablanca09','rockwell06_02book','rockwell07_01casablanca01','rockwell07_01casablanca02','rockwell07_01casablanca03','rockwell08_02bowick']
for stem in NEW037:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_037.json')
NEW040=['divan01_01cantare01', 'divan01_01cantare02', 'divan01_02rockfort01', 'divan01_02rockfort02', 'divan01_03freightdpt01', 'divan01_03freightdpt02', 'divan01_04church', 'divan02_01rockfort01', 'divan02_01rockfort02', 'divan02_01rockfort03', 'divan02_01rockfort04', 'divan02_01rockfort05', 'divan02_01rockfort06', 'divan02_01rockfort07', 'divan02_01rockfort08', 'divan02_01rockfort08_MemPart', 'divan02_01rockfort09', 'divan02_01rockfort10', 'divan02_02town01', 'divan02_02town01_a_member', 'divan02_02town01_b_rag', 'divan02_02town02', 'divan02_03church01', 'divan02_03church02', 'divan02_03church03', 'divan02_03church04', 'divan02_04town01', 'divan02_04town02', 'divan02_04town02_MemPart', 'divan02_04town03', 'divan02_04town04', 'divan02_05gamba01', 'divan02_05gamba02']
for stem in NEW040:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_040.json')
NEW041=['divan02_05gamba03', 'divan02_05gamba04', 'divan02_06cantare01', 'divan02_06cantare02', 'divan02_06cantare03', 'divan02_06cantare04', 'divan02_06cantare04_MemPart', 'divan02_06cantare05', 'divan02_06cantare06', 'divan02_06cantare07', 'divan02_06cantare08', 'divan02_06cantare09', 'divan02_06cantare10', 'divan02_06cantare11', 'divan02_06cantare12', 'divan02_07town01', 'divan02_07town02', 'divan02_08utopia01', 'divan02_08utopia02', 'divan02_08utopia03', 'divan02_08utopia04', 'divan02_08utopia05', 'divan02_08utopia06', 'divan02_08utopia06_b', 'divan02_08utopia06_a_flashback_MemPart', 'divan03_01cantare01', 'divan02_08utopia06_b_a_baksi', 'divan02_08utopia06_b_b_giulio', 'divan03_01cantare02', 'divan02_08utopia06_b_a_baksi_MemPart', 'divan03_02force']
for stem in NEW041:SCENES['__'+stem]=Path('translation_work/'+stem+'_ru_041.json')

font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
pattern=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def load_text(path):
 env=UnityPy.load(str(path));obj=next(o for o in env.objects if o.type.name=='TextAsset');return obj.read().m_Script
orig=load_text(SRC/'scriptdatas').encode('utf8');points=json.loads(load_text(SRC/'scriptpoints'))
approved=json.loads(Path('translation_work/names_approved.json').read_text())
approval={r['id']:r for r in approved['entries']}
assert approval['N001']['ru'].split('; ')[-1]=='Джан'
assert approval['N015']['ru'].startswith('Ллойд ')
assert approval['N004']['ru']=='Лукино Грегоретти'
assert approval['N019']['ru']=='Кавалли'
assert approval['N005']['ru'].endswith('; Джулио')
assert approval['N020']['ru']=='Джошуа Хэмилтон'
assert approval['V016']['ru'].startswith('Бешеный пёс;')
label_map={'ジャン':'Джан','ロイド':'Ллойд','シモン':'Саймон','イヴァン':'Иван','ベルナルド':'Бернардо','囚人１':'Заключённый 1','ルキーノ':'Лукино','ジョシュア':'Джошуа','囚人２':'Заключённый 2'}
label_map.update({'囚人'+chr(0xff10+i):f'Заключённый {i}' for i in range(3,10)})
label_map.update({'看守'+chr(0xff10+i):f'Надзиратель {i}' for i in range(1,10)})
label_map.update({'囚人10':'Заключённый 10','囚人11':'Заключённый 11','ジュリオ':'Джулио'})
label_map.update({'看守'+str(i):f'Надзиратель {i}' for i in range(10,13)})
label_map['顧問弁護士']='Адвокат'
label_map.update({'囚人12':'Заключённый 12','囚人13':'Заключённый 13','看守13':'Надзиратель 13'})
assert approval['N012']['ru']=='Норман Эйнсуорт'
assert approval['N041']['ru']=='Брукс'
assert approval['M034']['ru']=='Энди'
label_map.update({'ブルックス':'Брукс','ノーマン':'Норман','囚人14':'Заключённый 14','囚人15':'Заключённый 15'})
assert approval['N022']['ru']=='Саймон'
assert approval['N016']['ru']=='Алессандро Дель Сальто'
assert approval['N055']['ru']=='Эдгар Гувер; Гувер'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(16,23)})
label_map['看守14']='Надзиратель 14'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(23,27)})
label_map.update({'看守15':'Надзиратель 15','保安官助手':'Помощник шерифа','囚人Ｂ':'Заключённый B','囚人Ｃ':'Заключённый C','？？？':'???'})
for jp,ru in [('運転手','Водитель'),('州警察','Полицейский штата'),('連絡員','Связной')]:
 label_map.update({jp+chr(0xff10+i):f'{ru} {i}' for i in (1,2)})
label_map['州兵１']='Гвардеец 1'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(27,31)})
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(31,39)})
assert approval['N021']['ru']=='Анхель Гонсалес'
assert approval['C031']['ru']=='Попай'
assert approval['V014']['ru'].startswith('Счастливый пёс;')
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(39,52)})
label_map.update({'ゴンザレス':'Гонсалес','ボブ':'Боб','バクシー':'Бакши'})
assert approval['N031']['ru']=='Боб'
assert approval['N002']['ru']=='Бакши Кристенсен; Бакши'
assert approval['N028']['ru']=='Харви Форест'
label_map.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A'})
label_map['囚人52']='Заключённый 52'
label_map['囚人53']='Заключённый 53'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(54,58)})
assert approval['N032']['ru']=='Хомер'
label_map['ホーマー']='Хомер'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(58,69)})
label_map['囚人Ｅ']='Заключённый E'
label_map['囚人Ｄ']='Заключённый D'
label_map['看守Ｂ']='Надзиратель B'
label_map['州兵２']='Гвардеец 2'
label_map.update({'囚人'+str(i):f'Заключённый {i}' for i in range(69,83)})
label_map['囚人たち']='Заключённые'
label_map.update({'看守'+chr(0xFF23+i):'Надзиратель '+L for i,L in enumerate('CDEFGH')})
label_map['トラック運転手']='Водитель'
label_map.update({'ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})
label_map.update({'ウェイター':'Официант','ボーイ':'Мальчик','アル':'Алвин','エルネスト':'Эрнесто',
 'ザネリ':'Дзанни','ナスターシャ':'Настасья','ボンドーネ':'Бондоне'})
label_map.update({'エルネストの部下'+chr(0xFF10+i):'Подчинённый Эрнесто '+str(i) for i in range(1,4)})
label_map.update({'ヤクザ'+chr(0xFF10+i):'Бандит '+str(i) for i in range(1,5)})
label_map.update({'役員私兵'+chr(0xFF10+i):'Частник '+str(i) for i in range(1,3)})
label_map.update({'重役'+chr(0xFF10+i):'Член правления '+str(i) for i in range(1,4)})
label_map['ＣＲ：５役員'+chr(0xFF11)]='Член правления CR:5 1'
label_map['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'
label_map.update({'ジャンマルコ':'Джанмарко','バンビ店主':'Хозяин Бамби','ベニヤミン':'Бенджамин',
 'ベルボーイ':'Швейцар','ホーマー':'Хомер','ボンドーネの私兵':'Частник Бондоне','マダム':'Мадам',
 'レヴィ':'Леви','支配人':'Управляющий','財務局員':'Агент Казначейства'})
label_map.update({'浮浪児'+chr(0xFF10+i):'Беспризорник '+str(i) for i in range(1,3)})
label_map['ヤクザ'+chr(0xFF15)]='Бандит 5'
label_map.update({'ギャング'+chr(0xFF21):'Бандит A','ギャング'+chr(0xFF22):'Бандит B','ギャング'+chr(0xFF23):'Бандит C'})
label_map.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})
label_map.update({'アメディオ':'Амедио','チエコ':'Тиэко','ベレット':'Беретто','メイヤーズ':'Майерс','ラグトリフ':'Рагтриф','ヴェスプッチ':'Веспуччи','子供たち':'Дети','ベルナルドの部下':'Подчинённый Бернардо','ベルナルドの部下'+chr(0xFF22):'Подчинённый Бернардо B'})
label_map.update({'襲撃者'+chr(0xFF10+i):'Нападавший '+str(i) for i in range(1,8)})
label_map.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})
label_map.update({'ロッシ':'Росси','ロザーリア':'Розалия','ピロータ':'Пилота','カミッラ':'Камилла','トーポ':'Топо','マリーア':'Мария','ボスコーノ':'Босконо'})
label_map.update({'つやつやじじい':'Глянцевый дед','棺桶じじい':'Гробовой дед','ゴーレムじじい':'Голем-дед','ルキーノの部下':'Подчинённый Лукино','工場主':'Владелец фабрики','相談所窓口':'Окно консультации','警護隊長':'Начальник охраны','村長':'Староста деревни','村長夫人':'Жена старосты','ぼうず':'Малыш','紳士':'Джентльмен'})
label_map.update({'チンピラ'+chr(0xFF21+i):'Пискля '+chr(65+i) for i in range(4)})
label_map.update({'護衛'+chr(0xFF21):'Охранник A','護衛'+chr(0xFF22):'Охранник B','レディ'+chr(0xFF21):'Леди A','レディ'+chr(0xFF22):'Леди B'})
label_map.update({'ボスコーノの部下'+chr(0xFF10+i):'Подчинённый Босконо '+str(i) for i in (1,2)})
label_map.update({'村人'+chr(0xFF10+i):'Житель деревни '+str(i) for i in (1,2)})
label_map.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員'+chr(0xFF13):'Член правления CR:5 3'})
label_map.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})
label_map.update({'デイヴ':'Дейв','ホーナス':'Хонас','男の声':'Мужской голос','スーツの男':'Мужчина в костюме'})
label_map.update({'シカゴギャング'+chr(0xFF10+i):'Гангстер из Чикаго '+str(i) for i in range(1,5)})
label_map.update({chr(0xFF27)+chr(0xFF24)+'ギャング'+chr(0xFF10+i):'Гангстер GD '+str(i) for i in (1,2)})
label_map.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})
label_map.update({'イーサン':'Итан','コロンビ':'Коломби','ディーラー':'Дилер','マーグロ':'Магро'})
label_map.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(1,5)})
label_map.update({'マックス':'Макс','リリー':'Лили','デイヴの部下'+chr(0xFF12):'Подчинённый Дейва 2'})
label_map.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(5,10)})
label_map.update({'シカゴマフィア'+str(i):'Чикагская мафия '+str(i) for i in range(10,27)})
label_map.update({'デイヴの部下'+chr(0xFF10+i):'Подчинённый Дейва '+str(i) for i in range(3,6)})
label_map.update({'ゴロツキ'+chr(0xFF10+i):'Громила '+str(i) for i in range(1,3)})
label_map['デモ隊リーダー']='Лидер демонстрантов'
label_map['エルネスト']='Эрнесто'
label_map['ハーヴェイ']='Харви'
label_map['老婆']='Старуха'
label_map['農夫']='Фермер'
label_map.update({'ストレイフ':'Штрайф','バンディーニ':'Бандини',
 'バンディーニ夫人':'госпожа Бандини','フーヴァー':'Гувер','ベアトリーチェ':'Беатриче'})
label_map.update({'運転手':'Шофёр','助役':'Вице-мэр','医者':'Врач','市議':'Член горсовета','部下':'Подчинённый'})
label_map.update({'捜査員'+chr(0xFF10+i):'Следователь '+str(i) for i in range(1,3)})
label_map.update({'看護婦'+chr(0xFF10+i):'Медсестра '+str(i) for i in range(1,3)})
label_map.update({'紳士'+chr(0xFF10+i):'Джентльмен '+str(i) for i in range(1,5)})
label_map.update({'レディ'+chr(0xFF10+i):'Леди '+str(i) for i in range(1,3)})
label_map.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})
label_map.update({'アルベルト':'Альберт','ガンバ店主':'Хозяин «Гамбы»','シカゴマフィア27':'Чикагский мафиози 27','シスター':'Сестра','テシカガ':'Тешикага','テレサ':'Тереза','バラクーダ組１':'Банда «Барракуда» 1','バローネ':'Бароне','ホーナス':'Хонас','ボナビータ':'Бонавита','ボンドーネ':'Бондоне','マックス':'Макс','ラグトリフ':'Рагтриф','ランドルフォ':'Ландольфо','リッカルド':'Риккардо','ヴァルター':'Вальтер','失業者':'Безработный','密売業者':'Контрабандист','小僧':'Мальчишка','屋台のおっさん':'Хозяин забегаловки','屋台のおばちゃん':'Хозяйка забегаловки','群衆':'Толпа','若い男':'Молодой мужчина'})
label_map.update({'チンピラ'+chr(0xFF10+i):'Шпана '+str(i) for i in range(1,5)})
label_map.update({'ホーナスの部下'+chr(0xFF10+i):'Подчинённый Хонаса '+str(i) for i in range(1,3)})
label_map.update({'失業者'+chr(0xFF10+i):'Безработный '+str(i) for i in range(1,4)})
label_map.update({'屋台の人々'+chr(0xFF10+i):'Люди у забегаловок '+str(i) for i in range(1,4)})
label_map.update({'カンターレ支配人':'Управляющий «Кантере»','クラーク':'Кларк','ジェルソミーナ':'Джелсомина','パトカー':'Патрульная машина','レディ':'Леди','ロニー':'Ронни','司会者':'Конферансье','太ギャング':'Толстый гангстер','用心棒':'Телохранитель','細ギャング':'Худой гангстер'})
label_map.update({'バラクーダ組'+chr(0xFF10+i):'Банда «Барракуда» '+str(i) for i in (2,3,4)})
label_map.update({'マフィア'+chr(0xFF10+i):'Мафиози '+str(i) for i in range(1,5)})
label_map.update({'客'+chr(0xFF10+i):'Посетитель '+str(i) for i in range(1,5)})
label_map.update({'見張り'+chr(0xFF10+i):'Охранник '+str(i) for i in range(1,3)})
label_map.update({'警官'+chr(0xFF10+i):'Полицейский '+str(i) for i in range(1,2)})
assert approval['M035']['ru']=='Де Мартино'
assert approval['N013']['ru']=='Итан Маккроа'
assert approval['C003']['ru']=='Элиот Несс'
assert len(set(label_map.values()))==len(label_map)
named_continuations=[]
def block_meta(text,block):
 prev=text[:block.start()].splitlines()[-1] if block.start() else ''
 return json.loads(prev[prev.index('{'):]) if prev.startswith('@@message{') else {}
def continuation_meta(meta,translate_label=False):
 # Repeat the same nameplate/portrait state on unvoiced dialogue continuations.
 # NEVER split a voiced block. Narration retains the historical blank-message command.
 d=meta.copy() if meta.get('label') and not meta.get('voiceFile') else {'target':'message'}
 assert not d.get('voiceFile')
 if translate_label and d.get('label') in label_map:d['label']=label_map[d['label']]
 return d
def page_separator(meta,translate_label=False):
 return '\n\n@@message'+json.dumps(continuation_meta(meta,translate_label),ensure_ascii=False,separators=(',',':'))+'\n'
translations={};audit=[];table=[];scene_stats=[];new_scenes={};reading=[];page_reading=[]
def get_commands(text):
 result=[]
 for line in text.splitlines():
  if not line.startswith('@@'):continue
  if '{' not in line:
   result.append((line[2:],{}));continue
  idx=line.index('{');result.append((line[2:idx],json.loads(line[idx:])))
 return result
def get_voices(text):
 return [(d.get('voiceFile'),d.get('faceFile'),d.get('target')) for k,d in get_commands(text) if k=='message' and d.get('voiceFile')]
# Player-facing memo/status text sits inside params values. Keys, flags and the
# command structure stay untouched; only the display string becomes Russian.
DISPLAY={};display_counts={};display_sections={}
def _d(key,ja,ru):
 assert (key,ja) not in DISPLAY,(key,ja)
 DISPLAY[(key,ja)]=ru
for _day in range(1,7):
 _d('DayPrison',chr(0xff10+_day)+'日目／','День %d / '%_day)
for _act in (1,2):
 _d('ActionPrison','行動'+chr(0xff10+_act)+'／','Ход %d / '%_act)
_P='‐${DayPrison}${ActionPrison}'
for _key,_suffix,_ru in [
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
 ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта'),
 ('Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool','木工作業場：針金を入手','Столярная мастерская: проволока добыта')]:
 _d(_key,_P+_suffix,_P+_ru)
_d('Memo_Rockwell_Count_Baxy_rockwell01_01ambush05_a','‐動く死体','‐Живой труп')
_d('Memo_Rockwell_Count_Baxy_rockwell01_01ambush07_a','‐手錠','‐Наручники')
_d('Memo_Rockwell_Count_CR5_rockwell01_01ambush07_b','‐虫ケラ','‐Насекомое')
_d('Memo_Rockwell_Count_Baxy_rockwell01_02baksi01_a','‐駄目。絶対。','‐Нельзя. Ни за что.')
_d('Memo_Rockwell_Count_CR5_rockwell01_02baksi01_b','‐郷愁','‐Ностальгия')
_d('Memo_Rockwell_Count_CR5_rockwell01_02baksi02_b','‐内部抗争','‐Внутренняя борьба')
_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01','‐例のブツ','‐Тот товар')
_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01_b01','‐オメルタ','‐Омерта')
_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse05_b','‐ダーリン','‐Дарлинг')
_d('Memo_Rockwell_Count_CR5_rockwell03_02safehouse06_b','‐プランＢ','‐План B')
_d('Memo_Rockwell_Flag_P_Hotel_01_rockwell03_02safehouse04_a01','‐猫溜まり','‐Кошачье сборище')
_d('Memo_Rockwell_Flag_P_Hotel_02_rockwell03_02safehouse04_b01_a01','‐デイバン事情','‐Обстоятельства Дайвана')
_d('Memo_Rockwell_Flag_P_Hotel_03_rockwell03_02safehouse04_b01_b01_a01','‐帳簿','‐Бухгалтерия')
_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A',chr(0x2010)+'“9”',chr(0x2010)+'“9”')
_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B',chr(0x2010)+'“3”',chr(0x2010)+'“3”')
_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01',chr(0x2010)+'“12”',chr(0x2010)+'“12”')
_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02',chr(0x2010)+'“11”',chr(0x2010)+'“11”')
_d('Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02',chr(0x2010)+'LUCKYDOG_1',chr(0x2010)+'LUCKYDOG_1')
_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a',chr(0x2010)+'タレコミ',chr(0x2010)+'Наводка')
_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b',chr(0x2010)+'タレコミ',chr(0x2010)+'Наводка')
_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a',chr(0x2010)+'ゴミクズ',chr(0x2010)+'Отброс')
_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b',chr(0x2010)+'有名人',chr(0x2010)+'Знаменитость')
_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a',chr(0x2010)+'秘密厳守',chr(0x2010)+'Хранить тайну')
_d('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a',chr(0x2010)+'野良犬',chr(0x2010)+'Бродячий пёс')
_d('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b',chr(0x2010)+'負け犬',chr(0x2010)+'Проигравший пёс')
_d('Memo_Rockwell_Count_CR5_rockwell04_03town_a',chr(0x2010)+'脳内市長',chr(0x2010)+'Мэр в собственной голове')
_d('Memo_Daivan_Flag_P_DivanEnd_01_divan02_02town01_a_member',chr(0x2010)+'追跡者',chr(0x2010)+'Преследователь')
_d('Memo_Daivan_Flag_P_RagGian_divan02_02town01_b_rag',chr(0x2010)+'掃除屋の名刺',chr(0x2010)+'Визитка уборщика')
_d('Memo_Daivan_Flag_P_VegasEnd_01_divan02_08utopia06_b_b_giulio',chr(0x2010)+'\u5922\uff1a\u8996\u7dda',chr(0x2010)+'Сон: взгляд')
assert len(DISPLAY)==56
VALUE_RE=re.compile(r'"([A-Za-z_][A-Za-z0-9_]*)":"([^"]*)"')
JP_DISPLAY=re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
def display_localize(text,key):
 def repl(m):
  k,v=m.group(1),m.group(2)
  if (k,v) in DISPLAY:
   display_counts[(k,v)]=display_counts.get((k,v),0)+1
   display_sections.setdefault((k,v),set()).add(key)
   return '"%s":"%s"'%(k,DISPLAY[(k,v)])
  return m.group(0)
 return VALUE_RE.sub(repl,text)
def display_unlocalize(text):
 for (k,ja),ru in DISPLAY.items():
  text=text.replace('"%s":"%s"'%(k,ru),'"%s":"%s"'%(k,ja))
 return text
def display_audit(text,key):
 for m in VALUE_RE.finditer(text):
  if m.group(1) in ('DayPrison','ActionPrison') or m.group(1).startswith('Memo_'):
   assert not JP_DISPLAY.search(m.group(2)),(key,m.group(1),m.group(2))
for key,path in SCENES.items():
 a,z=points[key];old=orig[a:z].decode('utf8');blocks=list(pattern.finditer(old));trans=json.loads(path.read_text());assert len(blocks)==len(trans)
 translations[key]=trans;voiced_count=0;extra=0;named_extra=0;voice_blocks=[];extra_label_commands=[]
 reading.extend([f'## Сцена {key.removeprefix("__")}',''])
 page_reading.extend([f'## Сцена {key.removeprefix("__")}',''])
 for bi,(m,pages) in enumerate(zip(blocks,trans),1):
  # The engine only attaches a message command to immediately following tabbed lines.
  prev=old[:m.start()].splitlines()[-1] if m.start() else ''
  meta=json.loads(prev[prev.index('{'):]) if prev.startswith('@@message{') else {}
  voice=meta.get('voiceFile','');label=label_map.get(meta.get('label',''),meta.get('label',''))
  if voice:
   assert len(pages)==1,(key,bi,'Splitting voiced messages is disabled')
   voiced_count+=1;voice_blocks.append(bi)
  extra+=len(pages)-1
  if label and not voice and len(pages)>1:
   named_extra+=len(pages)-1
   d=continuation_meta(meta,True)
   extra_label_commands.extend([('message',d)]*(len(pages)-1))
   named_continuations.append({'scene':key,'source_block':bi,'speaker':label,'screens':len(pages),'continuation_command':d})
  if label:reading.append('**'+label+'**')
  reading.extend([' '.join(p.replace('\n',' ') for p in pages),''])
  for pi,page in enumerate(pages,1):
   lines=page.splitlines();assert 1<=len(lines)<=3
   for li,line in enumerate(lines,1):
    assert line and not line.startswith(('@@','__','\t'))
    width=font.getlength(line)
    limit=(700 if li==3 else 900) if voice else 570
    assert width<=limit,(key,bi,pi,line,width,limit)
    if not voice:assert len(line)<=41,(key,bi,pi,line,len(line))
    audit.append([key,bi,pi,li,label,line,len(line),round(width,2),voice,'wide_voice' if voice else ('narrow_unvoiced_dialogue' if label else 'narrow_narration'),limit])
   page_reading.extend([f'### Блок {bi}, экран {pi}'+(f' — {label}' if label else ''),'',page.replace('\n','  \n'),''])
  table.append([key,bi,label,voice,'\n'.join(l[1:] for l in m[0].splitlines()),'\n\n[НОВЫЙ ЭКРАН]\n\n'.join(pages)])
 # Replace text spans, leaving all surrounding source bytes/commands untouched.
 it=iter(trans)
 new=pattern.sub(lambda m:page_separator(block_meta(old,m)).join('\n'.join('\t'+l for l in page.splitlines()) for page in next(it)),old)
 # Nameplates use approved short forms. Only these fields may change in original commands.
 def rename(m):
  d=json.loads(m[1]);name=d.get('label')
  if name not in label_map:return m[0]
  d['label']=label_map[name]
  return '@@message'+json.dumps(d,ensure_ascii=False,separators=(',',':'))
 new=re.sub(r'(?m)^@@message(\{[^\n]*\})',rename,new)
 oldcmd=get_commands(old);newcmd=get_commands(new)
 expected=[]
 for k,d in oldcmd:
  d=d.copy()
  if k=='message' and d.get('label') in label_map:d['label']=label_map[d['label']]
  expected.append((k,d))
 assert [x for x in newcmd if x[0]!='message']==[x for x in expected if x[0]!='message']
 special=lambda seq:collections.Counter(json.dumps(x,ensure_ascii=False,sort_keys=True) for x in seq if x[0]=='message' and x[1]!={'target':'message'})
 assert special(newcmd)==special(expected+extra_label_commands)
 assert len(newcmd)==len(expected)+extra
 assert get_voices(new)==get_voices(old)
 # Independently reverse every text replacement/page insertion and nameplate.
 # Exact source reconstruction also verifies placement of ALL commands, not only order.
 output_blocks=list(pattern.finditer(new));cursor=0;restore_spans=[]
 assert len(output_blocks)==sum(map(len,trans))
 for original_block,pages in zip(blocks,trans):
  group=output_blocks[cursor:cursor+len(pages)];cursor+=len(pages)
  expected_span=page_separator(block_meta(old,original_block),True).join('\n'.join('\t'+l for l in page.splitlines()) for page in pages)
  assert new[group[0].start():group[-1].end()]==expected_span
  restore_spans.append((group[0].start(),group[-1].end(),original_block[0]))
 restored=new
 for aa,zz,text in reversed(restore_spans):restored=restored[:aa]+text+restored[zz:]
 reverse_labels={v:k for k,v in label_map.items()}
 def restore_label(m):
  d=json.loads(m[1]);name=d.get('label')
  if name not in reverse_labels:return m[0]
  d['label']=reverse_labels[name]
  return '@@message'+json.dumps(d,ensure_ascii=False,separators=(',',':'))
 restored=re.sub(r'(?m)^@@message(\{[^\n]*\})',restore_label,restored)
 assert restored==old, 'Source structure not exactly reconstructed'
 assert [l for l in new.splitlines() if l.startswith('//')]==[l for l in old.splitlines() if l.startswith('//')]
 assembled=new
 new=display_localize(new,key)
 display_audit(new,key)
 assert display_unlocalize(new)==assembled,('Display localization touched non-display bytes',key)
 previous_keys={x['scene'] for x in json.loads(Path('LuckyDog_RU_patch_021/validation.json').read_text())['scene_statistics']}
 if key in previous_keys:
  previous=Path('LuckyDog_RU_patch_021/materials')/(key[2:]+'_ru_script.txt')
  assert previous.is_file(), 'Missing previous baseline script'
  assert display_unlocalize(new)==previous.read_text(), 'All previous text sections must remain exactly020'
 assert 'Дейбан' not in new
 new_scenes[key]=new
 (MAT/(key[2:]+'_ru_script.txt')).write_text(new,encoding='utf8',newline='')
 (MAT/(key[2:]+'_ja_script.txt')).write_text(old,encoding='utf8',newline='')
 scene_stats.append({'scene':key,'source_blocks':len(blocks),'translated_screens':sum(map(len,trans)),'added_narration_pages':extra-named_extra,'added_unvoiced_dialogue_pages':named_extra,'added_unvoiced_pages':extra,'voiced_blocks':voiced_count,'voiced_block_indices':voice_blocks,'voiced_blocks_split':0})
# Only visible choice labels may change in these four independent control sections.
UI_KEYS=['__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL','__prison02_01AM01_intro_CTRL','__prison02_02PM01_intro_CTRL','__prison03_02PM01_intro12_CTRL','__prison04_01AM01_intro02_CTRL','__prison04_02PM04_intro02_CTRL','__prison05_01AM01_intro_CTRL','__prison05_02PM01_intro_CTRL','__prison06_01AM03_checkpoint_CTRL_SUB','__rockwell01_01ambush05_CTRL','__rockwell01_01ambush07_CTRL','__rockwell01_02baksi01_CTRL','__rockwell01_02baksi02_CTRL','__rockwell03_02safehouse04_CTRL','__rockwell03_02safehouse04_b01_CTRL','__rockwell03_02safehouse04_b01_b01_CTRL','__rockwell03_02safehouse05_CTRL','__rockwell03_02safehouse06_CTRL','__rockwell03_03dianapalace09_CTRL','__rockwell03_03dianapalace09_b01_CTRL','__rockwell03_03dianapalace09_b01_b01_CTRL','__rockwell03_03dianapalace17_CTRL','__rockwell03_03dianapalace18_CTRL','__rockwell03_03dianapalace19_CTRL','__rockwell03_03dianapalace20_CTRL','__rockwell04_03town_CTRL','__divan02_02town01_CTRL','__divan02_08utopia06_b_CTRL']
CHOICE_MAP={'ベルナルド':'Бернардо','ルキーノ':'Лукино','イヴァン':'Иван','囚人':'Заключённый','看守':'Надзиратель','ジュリオ':'Джулио','シモン爺':'Старик Саймон','ＣＲ：５囚人':'Заключённые CR:5'}
CHOICE_MAP['食堂']='Столовая'
CHOICE_MAP.update({'独房棟':'Камерный корпус','木工作業場':'Столярная мастерская','スクラップ置場':'Свалка металлолома'})
CHOICE_MAP.update({'バクシーの野郎のせいで':'Из-за Бакши','帳簿って何のことだよ':'Что за бухгалтерия?'})
CHOICE_MAP.update({'手錠をどうにかしないと':'Надо что-то сделать с наручниками','この先、どうやって逃げる':'А дальше — как бежать?'})
CHOICE_MAP.update({'やっぱりヤク中かよ':'Всё же наркоман?','麻薬――か':'Наркотики――?'})
CHOICE_MAP.update({'俺は知らねぇ':'Я не знаю','身内の裏切りだろ':'Предательство своих же, верно?'})
CHOICE_MAP.update({'話聞いてる場合じゃねえ':'Не время слушать','デイバンで、何を――？':'В Дайване, что――?'})
CHOICE_MAP.update({'これ以上聞いても無駄だ':'Дальше слушать бесполезно','もっと情報が要る':'Нужна ещё информация'})
CHOICE_MAP.update({'あのバケモノを、どうやったら殺せる？':'Как убить того монстра?','誇りもなにもあったもんじゃねぇ':'Никакой гордости нет'})
CHOICE_MAP.update({'知ったことじゃねぇ':'Не моё дело','眼鏡野郎？':'Очкарик?'})
CHOICE_MAP.update({'……ヴァ・カガーレ……':'……Va a cagare……','お前に何がわかる':'Что ты понимаешь'})
CHOICE_MAP.update({'めんどくせぇ':'Надоело','しょうがねぇ':'Нельзя иначе'})
CHOICE_MAP.update({'飽きたな':'Надоело ведь','投げる':'Бросать'})
CHOICE_MAP.update({'やめる':'Прекратить'})
CHOICE_MAP.update({'イーサンに伝える':'Итану','バクシーに伝える':'Бакши','黙っておく':'Промолчать'})
CHOICE_MAP.update({'俺はもうＣＲ：５じゃねえ':'Не CR:5 уже','用件言ってくれ':'Говори дело'})
CHOICE_MAP.update({'言わねぇ':'Не скажу','知らねぇ':'Не знаю'})
CHOICE_MAP.update({'デイバンには戻らねえ':'Не вернусь','殺す価値もねぇ、ってのか？':'Убить не стоит?'})
CHOICE_MAP.update({'デラウェア川……':'Река Делавэр……','そんなことより':'Лучше другое'})
CHOICE_MAP.update({'ぴょこぴょこネズミ':'Топ-топ мышь','キモい足音':'Мерзкий топот'})
CHOICE_MAP.update({'バクシーが見えた……':'Видел Бакши……','拳銃が見えた……':'Видел пистолет……'})
def localize_choices(text,mapping):
 def sub(m):
  d=json.loads(m[1]);assert d['label'] in mapping
  d['label']=mapping[d['label']]
  return '@@selectlabel'+json.dumps(d,ensure_ascii=False,separators=(',',':'))
 return re.sub(r'(?m)^@@selectlabel(\{[^\n]*\})',sub,text)
def choice_ready(call):
 pm21='__prison04_02PM'
 complete={pm21+'05_canteen_ep02_CTRL':[pm21+'05_canteen_ep02']+[pm21+'05_canteen_ep02_01on_'+f'{i:02}' for i in range(1,5)]+[pm21+'05_canteen_ep02_02off'],pm21+'06_cellblock_baksi_ep02_01_CTRL':[pm21+'06_cellblock_baksi_ep02_01',pm21+'06_cellblock_baksi_ep02_02'],pm21+'04_intro02_CTRL_SUB':[pm21+'07_woodwork_ep02_01on',pm21+'07_woodwork_ep02_02off_01',pm21+'07_woodwork_ep02_02off_02']}
 complete['__prison05_01AM01_intro_CTRL_SUB']=['__prison05_01AM02_canteen_ep03_01on','__prison05_01AM02_canteen_ep03_02off']
 complete['__prison05_01AM03_cellblock_baksi_ep03_CTRL']=['__prison05_01AM03_cellblock_baksi_ep03','__prison05_01AM03_cellblock_baksi_ep03_MemPart']
 complete['__prison05_01AM04_woodwork_ep03_off_CTRL']=['__prison05_01AM04_woodwork_ep03_off']
 complete['__prison05_01AM04_woodwork_ep03_on_CTRL']=['__prison05_01AM04_woodwork_ep03_on']
 complete['__prison06_01AM03_checkpoint_CTRL_SUB_wood']=['__prison06_01AM04_woodwork_ep04_pickingtool','__prison06_01AM04_woodwork_ep05']
 complete['__prison06_01AM03_checkpoint_CTRL_SUB_scrapyard']=['__prison06_01AM05_scrapyard_ep04','__prison06_01AM05_scrapyard_ep05']
 if call in complete:return all(k in new_scenes for k in complete[call])
 if call=='__prison04_01AM01_intro02_CTRL_SUB':
  return all(k in new_scenes for k in ['__prison04_01AM03_cellblock_simon_ep02','__prison04_01AM04_cellblock_baksi_ep01'])
 return call.removesuffix('_CTRL') in new_scenes
ui_choices=[]
for UI_KEY in UI_KEYS:
 a,z=points[UI_KEY];old_ui=orig[a:z].decode('utf8')
 assert not pattern.search(old_ui),'Do not overwrite a text section with UI-only processing'
 new_ui=localize_choices(old_ui,CHOICE_MAP)
 assert localize_choices(new_ui,{v:k for k,v in CHOICE_MAP.items()})==old_ui
 oc=get_commands(old_ui);nc=get_commands(new_ui);assert len(oc)==len(nc)
 local_choices=[]
 for (ok,od),(nk,nd) in zip(oc,nc):
  assert ok==nk
  if ok=='selectlabel':
   assert nd['label']==CHOICE_MAP[od['label']]
   assert {k:v for k,v in od.items() if k!='label'}=={k:v for k,v in nd.items() if k!='label'}
   local_choices.append({'section':UI_KEY,'ja':od['label'],'ru':nd['label'],'call':nd['call'],'branch_translated_035':choice_ready(nd['call'])})
  else:assert od==nd
  expected_labels={0:['Бернардо','Лукино','Иван','Заключённый','Надзиратель'],1:['Бернардо','Лукино','Иван','Заключённый','Надзиратель'],2:['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'],3:['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель'],4:['Камерный корпус','Столярная мастерская','Свалка металлолома'],5:['Столовая','Камерный корпус','Свалка металлолома'],6:['Столовая','Камерный корпус','Столярная мастерская'],7:['Столовая','Камерный корпус','Столярная мастерская','Столярная мастерская'],8:['Столовая','Столярная мастерская','Свалка металлолома'],9:['Столярная мастерская','Свалка металлолома'],10:['Из-за Бакши','Что за бухгалтерия?'],11:['Надо что-то сделать с наручниками','А дальше — как бежать?'],12:['Всё же наркоман?','Наркотики――?'],13:['Я не знаю','Предательство своих же, верно?'],14:['Не время слушать','В Дайване, что――?'],15:['Дальше слушать бесполезно','Нужна ещё информация'],16:['Как убить того монстра?','Никакой гордости нет'],17:['Не моё дело','Очкарик?'],18:['……Va a cagare……','Что ты понимаешь'],19:['Надоело','Нельзя иначе'],20:['Надоело ведь','Бросать'],21:['Прекратить','Бросать'],22:['Итану','Бакши','Промолчать'],23:['Не CR:5 уже','Говори дело'],24:['Не скажу','Не знаю'],25:['Не вернусь','Убить не стоит?'],26:['Река Делавэр……','Лучше другое'],27:['Топ-топ мышь','Мерзкий топот'],28:['Видел Бакши……','Видел пистолет……']}
 assert [x['ru'] for x in local_choices]==expected_labels[UI_KEYS.index(UI_KEY)]
 ui_choices.extend(local_choices);new_scenes[UI_KEY]=new_ui
 (MAT/(UI_KEY[2:]+'_ru_script.txt')).write_text(new_ui,encoding='utf8',newline='')
 (MAT/(UI_KEY[2:]+'_ja_script.txt')).write_text(old_ui,encoding='utf8',newline='')
# Compare original/translated second-menu eligibility for all eight flag combinations.
FLAGS=['TextControl_Bernardo_EP01','TextControl_Luchino_EP01','TextControl_Ivan_EP01']
def evaluate(condition,state):
 assert condition['type'] in ('or','and')
 values=[]
 for q in condition['query']:
  assert q['exp']=='==' and q['name'] in FLAGS+['Flag_P_Giulio_01','TextControl_Bernardo_EP03','StandardPlay','TextControl_CellBlockReview']
  values.append(str(state[q['name']])==str(q['value']))
 return (any if condition['type']=='or' else all)(values)
def visible_choices(text,state):
 stack=[];result=[]
 for cmd,d in get_commands(text):
  if cmd=='if':stack.append(evaluate(d,state))
  elif cmd=='else':stack[-1]=not stack[-1]
  elif cmd=='endif':stack.pop()
  elif cmd=='selectlabel' and all(stack):result.append((d['label'],d['call']))
 assert not stack
 return result
from itertools import product
pm_ui=UI_KEYS[1];a,z=points[pm_ui];pm_source=orig[a:z].decode('utf8')
for values in product((0,1),repeat=3):
 state=dict(zip(FLAGS,values))
 expected=[(CHOICE_MAP[label],call) for label,call in visible_choices(pm_source,state)]
 assert visible_choices(new_scenes[pm_ui],state)==expected
menu_availability=[]
for label in ['Бернардо','Лукино','Иван','Заключённый','Надзиратель']:
 state={k:int(label==v) for k,v in zip(FLAGS,['Бернардо','Лукино','Иван'])}
 menu_availability.append({'first_choice':label,'flags':state,'second_choices':[x[0] for x in visible_choices(new_scenes[pm_ui],state)]})
assert [x['second_choices'] for x in menu_availability]==[['Лукино','Заключённый','Надзиратель'],['Бернардо','Заключённый','Надзиратель'],['Бернардо','Лукино','Иван','Заключённый','Надзиратель'],['Бернардо','Лукино','Заключённый','Надзиратель'],['Бернардо','Лукино','Заключённый','Надзиратель']]
(MAT/'menu_availability.json').write_text(json.dumps(menu_availability,ensure_ascii=False,indent=2))
# Day2: different destinations, not cosmetic aliases, for known/unknown Giulio.
day2_key=UI_KEYS[2];a,z=points[day2_key];day2_source=orig[a:z].decode()
day2_availability=[]
for met in (0,1):
 state={'Flag_P_Giulio_01':met}
 actual=visible_choices(new_scenes[day2_key],state)
 assert actual==[(CHOICE_MAP[label],call) for label,call in visible_choices(day2_source,state)]
 assert [x[0] for x in actual]==(['Бернардо','Лукино','Иван','Заключённый','Надзиратель'] if not met else ['Бернардо','Лукино','Джулио','Иван','Надзиратель'])
 expected='__prison02_01AM04_giulio_ep03_CTRL' if met else '__prison02_01AM04_giulio_epxx_CTRL'
 assert next(call for label,call in actual if label in ('Джулио','Заключённый'))==expected
 day2_availability.append({'Flag_P_Giulio_01':met,'choices':[{'label':label,'call':call} for label,call in actual]})
(MAT/'day2_menu_availability.json').write_text(json.dumps(day2_availability,ensure_ascii=False,indent=2))
# Shared dialogue is followed by the original +10 LuckyPoint logic. No global walker.
giulio_ctrl='__prison01_02PM04_giulio_ep02_CTRL';a,z=points[giulio_ctrl]
giulio_commands=get_commands(orig[a:z].decode())
assert [d['id'] for k,d in giulio_commands if k=='call']==['__prison01_02PM04_giulio_ep02','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison01_03Night_CTRL']
assert any(k=='params' and d.get('parameter',{}).get('LuckyPoint')=='+10' for k,d in giulio_commands)
assert any(k=='params' and d.get('parameter',{}).get('Flag_P_Giulio_01')=='=1' for k,d in giulio_commands)
assert giulio_ctrl not in new_scenes

# Record exact source conditions for the new alternative prose, not a flattened path.
conditional_blocks={}
for key in ['__prison01_02PM01_intro','__prison01_02PM02_bernardo_ep02','__prison01_02PM03_luchino_ep02','__prison02_01AM06_guard_ep03','__prison03_01AM03','__prison03_02PM02_cellblock_hallman_ep01_01','__prison04_01AM03_cellblock_simon_ep02','__prison04_01AM04_cellblock_baksi_ep01']:
 a,z=points[key];text=orig[a:z].decode();events=[];stack=[];byblock={}
 for bi,m in enumerate(pattern.finditer(text),1):events.append((m.start(),'block',bi))
 for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',text):events.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 for _,cmd,d in sorted(events):
  if cmd=='if':stack.append((d,True))
  elif cmd=='else':cond,branch=stack.pop();assert branch;stack.append((cond,False))
  elif cmd=='endif':stack.pop()
  elif stack:byblock[d]=[{'condition':cond,'then_branch':branch} for cond,branch in stack]
 assert not stack
 conditional_blocks[key]=byblock
assert [list(x) for x in conditional_blocks.values()]==[[5,6,7,8],[4,5],[5,6],[26,27,28,29],[18,19,20,21],[15,16,17,18,19,22,23],[4,5,6],[8,9,10,11,12]]
(MAT/'conditional_blocks.json').write_text(json.dumps(conditional_blocks,ensure_ascii=False,indent=2))
# PM day2: one conditional call at source block96, not two sequential inserts.
pm_guard='__prison02_02PM05_guard_ep04';aa,zz=points[pm_guard];pgsrc=orig[aa:zz].decode()
pgevents=[]
for m in re.finditer(r'(?m)^@@(if|else|endif|call)(\{[^\n]*\})?$',pgsrc):
 pgevents.append({'after_source_block':len(list(pattern.finditer(pgsrc[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
expected_condition={'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'}
assert [x['command'] for x in pgevents]==['if','call','else','call','endif']
assert all(x['after_source_block']==96 for x in pgevents)
assert pgevents[0]['data']==expected_condition
assert pgevents[1]['data']=={'id':pm_guard+'_Giulio_ON','clearAfter':False}
assert pgevents[3]['data']=={'id':pm_guard+'_Giulio_OFF','clearAfter':False}
conditional_calls=[{'section':pm_guard,'after_source_block':96,'condition':expected_condition,'then_call':pm_guard+'_Giulio_ON','else_call':pm_guard+'_Giulio_OFF','resume_block':97}]
(MAT/'conditional_calls.json').write_text(json.dumps(conditional_calls,ensure_ascii=False,indent=2))
key=UI_KEYS[3];aa,zz=points[key];src=orig[aa:zz].decode()
assert visible_choices(new_scenes[key],{})==[(CHOICE_MAP[label],call) for label,call in visible_choices(src,{})]
assert all('disabled' not in d for cmd,d in get_commands(new_scenes[key]) if cmd=='selectlabel')
assert ('select',{'leading':8}) in get_commands(new_scenes[key])
(MAT/'day2_pm_menu_availability.json').write_text(json.dumps([{'label':label,'call':call} for label,call in visible_choices(new_scenes[key],{})],ensure_ascii=False,indent=2))
# All four branch controllers return to Night01; Simon additionally updates luck.
for k in ['simon','prisoner','cr5','guard']:
 key={'simon':'__prison02_02PM02_simon_ep01_CTRL','prisoner':'__prison02_02PM03_prisoner_ep01_CTRL','cr5':'__prison02_02PM04_cr5_ep01_CTRL','guard':'__prison02_02PM05_guard_ep04_CTRL'}[k]
 aa,zz=points[key];commands=get_commands(orig[aa:zz].decode());calls=[d['id'] for c,d in commands if c=='call']
 assert key not in new_scenes
 assert calls==[key.removesuffix('_CTRL')]+(['__LuckyProcess'] if k=='simon' else [])+['__prison02_03Night01_CTRL']
 if k=='simon':
  assert any(c=='params' and d.get('parameter',{}).get('LuckyPoint')=='+10' for c,d in commands)
  assert any(c=='params' and d.get('parameter',{}).get('Flag_P_Simon_01')=='=1' for c,d in commands)
# Preserve all previously modified sections, including any UI-only sections.
previous_files=list(Path('LuckyDog_RU_patch_040/materials').glob('*_ru_script.txt'))
assert len(previous_files)==615
REV039=set()
_skipped039=0
def _prior_text(key):
 if key in new_scenes:return new_scenes[key]
 a,z=points[key];return display_localize(orig[a:z].decode('utf8'),key)
for p in previous_files:
 key='__'+p.name.removesuffix('_ru_script.txt')
 if key in REV039:
  _skipped039+=1;continue
 assert _prior_text(key).encode('utf8')==p.read_bytes(),('Changed previous section',key)
assert _skipped039==0,_skipped039
# The checkpoint was display-only in 023 and is a translated body here; the
# Japanese text of every 022 section is still reproduced exactly.
prior22=list(Path('LuckyDog_RU_patch_022/materials').glob('*_ru_script.txt'))
assert len(prior22)==124
for p in prior22:
 key='__'+p.name.removesuffix('_ru_script.txt')
 assert display_unlocalize(_prior_text(key)).encode('utf8')==p.read_bytes(),('Changed 022 section',key)

# Display strings also appear in one control section (the scrapyard wire memo).
# Such a section may change ONLY in those display strings, nothing else.
display_only={}
for key,(aa,zz) in points.items():
 if key in new_scenes:continue
 text=orig[aa:zz].decode('utf8')
 if not any('"%s":"%s"'%(k,ja) in text for (k,ja) in DISPLAY):continue
 local=display_localize(text,key)
 assert display_unlocalize(local)==text,(key,'display-only section changed beyond display strings')
 display_audit(local,key)
 display_only[key]=local
all_display_only=sorted(display_only)
assert all_display_only==['__prison04_02PM01_intro','__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON'],all_display_only
for key,text in display_only.items():
 new_scenes[key]=text
 (MAT/(key[2:]+'_ru_script.txt')).write_text(text,encoding='utf8',newline='')
 (MAT/(key[2:]+'_ja_script.txt')).write_text(orig[points[key][0]:points[key][1]].decode('utf8'),encoding='utf8',newline='')
# Replace in descending byte order so original offsets remain valid during edits.
blob=orig
for key in sorted(new_scenes,key=lambda k:points[k][0],reverse=True):
 a,z=points[key];blob=blob[:a]+new_scenes[key].encode('utf8')+blob[z:]
newpoints={}
for m in re.finditer(rb'^(__[^\r\n]+)\n',blob,re.M):
 key=m[1].decode();assert key not in newpoints
 end=blob.find(b'\n__\n',m.end());assert end>=0
 newpoints[key]=[m.end(),end]
assert set(newpoints)==set(points)
for key,(a,z) in newpoints.items():
 payload=blob[a:z];payload.decode('utf8')
 if key in new_scenes:assert payload==new_scenes[key].encode('utf8')
 else:
  oa,oz=points[key];assert payload==orig[oa:oz],key
newpoints={k:newpoints[k] for k in points}
for name,text in [('scriptdatas',blob.decode('utf8')),('scriptpoints',json.dumps(newpoints,ensure_ascii=False,separators=(',',':')))]:
 env=UnityPy.load(str(SRC/name));paths=list(env.container)
 before={o.path_id:(o.type.name,o.get_raw_data()) for o in env.objects}
 obj=next(o for o in env.objects if o.type.name=='TextAsset');data=obj.read();data.m_Script=text;data.save()
 out=OUT/'package'/name;out.write_bytes(env.file.save(packer='lz4'))
 check=UnityPy.load(str(out));assert list(check.container)==paths
 assert {o.path_id:o.type.name for o in check.objects}=={k:v[0] for k,v in before.items()}
 assert load_text(out)==text
 for o in check.objects:
  if o.type.name!='TextAsset':assert o.get_raw_data()==before[o.path_id][1]
for filename,head,data in [
 ('layout_audit.tsv',['scene','source_block','page','line','speaker','text','characters','width_surrogate_px','voice','layout_profile','width_limit_surrogate_px'],audit),
 ('translation_ja_ru.tsv',['scene','source_block','speaker','voice','japanese','russian'],table)]:
 with (MAT/filename).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(data)
report={'patch':'041','cumulative':True,'scene_statistics':scene_stats,'total_source_blocks':sum(s['source_blocks'] for s in scene_stats),'new_source_blocks':1455,'new_voiced_blocks':819,'revision_of':'040','total_screens':sum(s['translated_screens'] for s in scene_stats),'all_scene_ranges_verified':len(points),'untouched_sections_verified':len(points)-len(new_scenes),'all_previous_sections_match_040_except_localized_memo_display_and_divan041_added_sections':True,'reading_order_derived_from_source_calls':True,'original_voice_sequence_preserved':True,'original_non_message_commands_preserved_except_choice_labels':True,'control_flow_and_nontext_fields_preserved':True,'localized_ui_sections':UI_KEYS,'second_menu_all_8_flag_combinations_verified':True,'day2_menu_both_giulio_states_verified':True,'shared_scene_call_order_and_luck_commands_preserved':True,'day2_guard_both_text_states_preserved':True,'day2_giulio_shared_reuse_not_counted_twice':True,'day2_pm_conditional_calls':conditional_calls,'conditional_text_blocks':conditional_blocks,'localized_choices':ui_choices,'ui_source_exactly_reconstructed':True,'modified_sections':len(new_scenes),'source_structure_exactly_reconstructed':True,'unvoiced_dialogue_continuations_preserve_metadata':True,'named_dialogue_continuations':named_continuations,'luchino_italian_retained':['Maestro','Cazzo','Cavolo','cavolo','Fanculo','l’uomo'],'voiced_blocks_split':0,'max_lines_per_screen':3,'layout_surrogate_font':'DejaVu Serif 24px; game font not independently identified','max_line_width_surrogate_px':max(r[7] for r in audit),'max_line_characters':max(r[6] for r in audit),'runtime_tested_041':False,'narration_limit_surrogate_px':570,'voice_limits_surrogate_px':[900,900,700],'voice_line_character_cap':None,'max_voiced_width_surrogate_px':max(r[7] for r in audit if r[8]),'max_narration_width_surrogate_px':max(r[7] for r in audit if not r[8]),'roundtrip_bundles_verified':True,'city_spelling':'Дайван','total_voiced_blocks':sum(s['voiced_blocks'] for s in scene_stats),'sha256':{}}
for name in ['scriptdatas','scriptpoints']:
 report['sha256'][name]={'original':hashlib.sha256((SRC/name).read_bytes()).hexdigest(),'patch041':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()}
(OUT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
# Narrative order follows calls, not physical bundle order. Scene 06 calls
# its MemPart after block 1, then resumes with blocks 2–4.
reading=[];page_reading=[]
lookup={(r[0],r[1]):r for r in table}
order=[]
def walk_section(key,stack=()):
 assert key not in stack, ('Recursive narrative call',key)
 aa,zz=points[key];source=orig[aa:zz].decode('utf8');events=[]
 for bi,m in enumerate(pattern.finditer(source),1):events.append((m.start(),'block',bi))
 for m in re.finditer(r'(?m)^@@call(\{[^\n]*\})',source):events.append((m.start(),'call',json.loads(m[1])['id']))
 for _,kind,value in sorted(events):
  if kind=='block':
   assert key in translations, ('Missing narrative section',key)
   yield (key,value)
  else:
   yield from walk_section(value,stack+(key,))
for number in range(1,21):
 order.append(('heading',f'{number:02}'))
 order.extend(walk_section(f'__prison00_prologue{number:02}'))
for number in range(1,4):
 order.append(('chapter',f'День 1 — вступление, часть {number}'))
 order.extend(walk_section(f'__prison01_01AM01_intro{number:02}'))
order.append(('chapter','Первый выбор'))
order.append(('note','Бернардо · Лукино · Иван · Заключённый · Надзиратель. Ниже — пять АЛЬТЕРНАТИВНЫХ веток одного выбора, а не последовательные встречи. Все пять переведены.'))
for key,title in [('__prison01_01AM02_bernardo_ep01','Бернардо'),('__prison01_01AM03_luchino_ep01','Лукино'),('__prison01_01AM05_ivan_ep01','Иван'),('__prison01_01AM04_giulio_ep01','Заключённый'),('__prison01_01AM06_guard_ep01','Надзиратель')]:
 order.append(('chapter','Ветка первого выбора: '+title))
 order.append(('note','Альтернатива в меню после общего вступления. После неё игра переходит к дневному вступлению, а не к следующей ветке этого файла.'))
 order.extend(walk_section(key))
def walk_conditional_section(key):
 previous=None
 for section,bi in walk_section(key):
  if section!=key:
   assert key=='__prison02_01AM06_guard_ep03' and section==key+'_MemPart'
   yield (section,bi);continue
  current=conditional_blocks[key].get(bi,[])
  if current!=previous and (current or previous):
   if not current:note='Далее — общий текст этой сцены.'
   else:
    assert len(current)==1
    cond=current[0];q=cond['condition']['query'];assert cond['condition']['type']=='or'
    titles=[]
    for clause in q:
     assert clause['exp']=='==' and str(clause['value'])=='1'
     titles.append((dict(zip(FLAGS,['Бернардо','Лукино','Иван']))|{'TextControl_Bernardo_EP03':'Бернардо (флаг разговора о коррупции)','Flag_P_Giulio_01':'Джулио (флаг знакомства)','TextControl_CellBlockReview':'осмотр камерного корпуса'})[clause['name']])
    names=' или '.join(titles)
    note=('Условный вариант: ранее выбран '+names+'.') if cond['then_branch'] else ('Альтернативный вариант: ранее НЕ выбран ни один из вариантов — '+names+'.')
   if key=='__prison02_01AM06_guard_ep03' and current:
    note=('Условный вариант: флаг разговора с Бернардо о коррупции TextControl_Bernardo_EP03 = 1.' if current[0]['then_branch'] else 'Альтернативный вариант: флаг разговора с Бернардо о коррупции TextControl_Bernardo_EP03 не равен 1.')
   if key=='__prison03_01AM03' and current:
    note=('Условный вариант: Джан уже знаком с Джулио (Flag_P_Giulio_01 = 1); исходные блоки 18–19.' if current[0]['then_branch'] else 'Альтернативный вариант: Джан ещё не знаком с Джулио (Flag_P_Giulio_01 не равен 1); исходные блоки 20–21. В игре показывается только один вариант.')
   if key=='__prison03_02PM02_cellblock_hallman_ep01_01' and current:
    note=('Повторный осмотр: TextControl_CellBlockReview = 1; исходный блок 15.' if current[0]['then_branch'] else ('Первый осмотр: TextControl_CellBlockReview не равен 1; исходные блоки 16–19. В игре это альтернатива блоку 15.' if bi==16 else 'Только при первом осмотре: исходные блоки 22–23. Затем исходная команда отмечает корпус как осмотренный.'))
   if key=='__prison04_01AM03_cellblock_simon_ep02' and current:
    note='Только при первом осмотре камерного корпуса: исходные блоки 4–6. После блока 6 устанавливается TextControl_CellBlockReview = 1. При повторном осмотре эта вставка пропускается.'
   if key=='__prison04_01AM04_cellblock_baksi_ep01' and current:
    note=('Повторный осмотр корпуса: TextControl_CellBlockReview = 1; исходный блок 8.' if current[0]['then_branch'] else 'Первый осмотр корпуса: исходные блоки 9–12 вместо блока 8. После блока 12 устанавливается TextControl_CellBlockReview = 1.')
   yield ('note',note)
  yield (section,bi);previous=current
order.append(('chapter','День 1 — перед вторым выбором'))
order.append(('note','Эта сцена содержит условные вставки. Они зависят от первого выбора; в одном прохождении показываются не все приведённые ниже абзацы.'))
order.extend(walk_conditional_section('__prison01_02PM01_intro'))
order.append(('chapter','Второй выбор'))
order.append(('note','Бернардо и Лукино доступны, только если их не выбирали в первый раз. Иван доступен, только если его уже выбирали. Заключённый и надзиратель доступны независимо от первого выбора. В этом меню теперь переведены все пять возможных веток.'))
for key,title in [('__prison01_02PM02_bernardo_ep02','Бернардо'),('__prison01_02PM03_luchino_ep02','Лукино'),('__prison01_02PM05_ivan_ep02','Иван'),('__prison01_02PM04_giulio_ep02','Заключённый'),('__prison01_02PM06_guard_ep02','Надзиратель')]:
 order.append(('chapter','Ветка второго выбора: '+title))
 order.append(('note','Альтернатива второго меню. После встречи игра переходит к общей ночной сцене, а не к следующей ветке в этом файле. Условные варианты текста, где они есть, отмечены отдельно.'))
 order.extend(walk_conditional_section(key) if key in conditional_blocks else walk_section(key))
 if key=='__prison01_02PM04_giulio_ep02':
  order.append(('note','Продолжение той же встречи — общая часть сценария.'))
  order.extend(walk_section('__prison01_02PM04_giulio_ep02_subcommonpart'))
order.append(('chapter','День 1 — ночь'))
order.append(('note','Общее продолжение после любой ветки второго выбора.'))
order.extend(walk_section('__prison01_03Night'))
order.append(('chapter','День 2 — утреннее вступление'))
order.extend(walk_section('__prison02_01AM01_intro'))
order.append(('chapter','День 2 — первый выбор'))
order.append(('note','Бернардо · Лукино · Иван · Надзиратель, а также Джулио ИЛИ Заключённый. Если Джан уже познакомился с Джулио, доступна именная ветка; иначе — отдельная ветка неизвестного заключённого. Порядок пунктов следует исходнику. Теперь переведены все варианты этого меню, включая обе разные встречи с Джулио. Ниже — альтернативы, а не последовательные встречи.'))
order.append(('chapter','День 2 — ветка Бернардо'))
order.append(('note','После встречи — переведённое дневное вступление второго дня, ниже в этом файле.'))
order.extend(walk_section('__prison02_01AM02_bernardo_ep03'))
# The epXX route REUSES day1's common part; do not double-count/retranslate it.
for key,title in [('__prison02_01AM03_luchino_ep03','Лукино'),('__prison02_01AM04_giulio_ep03','Джулио — уже знакомы'),('__prison02_01AM05_ivan_ep03','Иван'),('__prison02_01AM04_giulio_epxx','Заключённый — первое знакомство'),('__prison02_01AM06_guard_ep03','Надзиратель')]:
 order.append(('chapter','День 2 — ветка '+title))
 order.append(('note','Альтернатива утреннего меню второго дня. После завершения всей встречи — переведённое дневное вступление ниже в этом файле.'))
 if key=='__prison02_01AM06_guard_ep03':
  order.append(('note','Блоки 26 и 27–29 — варианты IF/ELSE, не последовательные мысли. После блока 31 игра показывает отдельную сцену Брукса и Нормана; это не подслушанный Джаном разговор.'))
 order.extend(walk_conditional_section(key) if key in conditional_blocks else walk_section(key))
 if key=='__prison02_01AM04_giulio_epxx':
  order.append(('note','Далее игра вызывает уже переведённую [общую часть знакомства с Джулио](#ветка-второго-выбора-заключённый): в разделе «Ветка второго выбора: Заключённый» читайте 63 блока после пометки «Продолжение той же встречи — общая часть сценария». Это продолжение ТОГО ЖЕ знакомства, а не повторная встреча. Здесь текст не дублируется; он побайтно сохранён из 012. После общей части идут исходный расчёт удачи и дневное вступление дня 2, а не ночь дня 1.'))
reading_references=[{'after_scene':'__prison02_01AM04_giulio_epxx','after_block':21,'reuse_scene':'__prison01_02PM04_giulio_ep02_subcommonpart','source_blocks':63,'rendering':'explicit_reference_to_existing_text','next_control':'__prison02_02PM01_intro_CTRL'}]
(MAT/'reading_references.json').write_text(json.dumps(reading_references,ensure_ascii=False,indent=2))
# Verify the bounded controller and its helper rather than walking into untranslated PM.
key='__prison02_01AM04_giulio_epxx_CTRL';aa,zz=points[key];cmds=get_commands(orig[aa:zz].decode())
assert key not in new_scenes
assert [d['id'] for c,d in cmds if c=='call']==['__prison02_01AM04_giulio_epxx','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison02_02PM01_intro_CTRL']
assert any(c=='params' and d.get('parameter',{}).get('LuckyPoint')=='+10' for c,d in cmds)
assert any(c=='params' and d.get('parameter',{}).get('Flag_P_Giulio_01')=='=1' for c,d in cmds)
key='__prison01_02PM04_giulio_ep02_subcommonpart_CTRL';aa,zz=points[key]
assert [d['id'] for c,d in get_commands(orig[aa:zz].decode()) if c=='call']==['__prison01_02PM04_giulio_ep02_subcommonpart']
order.append(('chapter','День 2 — перед вторым выбором'))
order.extend(walk_section('__prison02_02PM01_intro'))
order.append(('chapter','День 2 — второй выбор'))
order.append(('note','Старик Саймон · Заключённый · Заключённые CR:5 · Надзиратель. Четыре альтернативные ветки; все переведены. После любой из них игра переходит к общей ночной сцене второго дня, которая теперь переведена, а не к следующей встрече в этом файле.'))
def walk_pm_guard():
 key=pm_guard;aa,zz=points[key];src=orig[aa:zz].decode();events=[];stack=[]
 for bi,m in enumerate(pattern.finditer(src),1):events.append((m.start(),'block',bi))
 for m in re.finditer(r'(?m)^@@(if|else|endif|call)(\{[^\n]*\})?$',src):events.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 for _,cmd,d in sorted(events):
  if cmd=='block':
   assert not stack
   yield (key,d)
  elif cmd=='if':
   assert d==expected_condition and not stack;stack.append(True)
  elif cmd=='else':assert stack==[True];stack[-1]=False
  elif cmd=='endif':
   assert stack==[False];stack.pop()
   yield ('note','Далее — общий текст встречи, после одного из двух вариантов (основной блок 97).')
  elif cmd=='call':
   assert len(stack)==1
   expected=pm_guard+('_Giulio_ON' if stack[0] else '_Giulio_OFF')
   assert d['id']==expected
   yield ('note','Условная вставка после основного блока 96: Джан уже знаком с Джулио (Flag_P_Giulio_01 = 1).' if stack[0] else 'Альтернативная вставка в том же месте: Джан ещё не знаком с Джулио (Flag_P_Giulio_01 не равен 1). В игре показывается только одна вставка, не обе подряд.')
   yield from walk_section(expected)
 assert not stack
for key,title in [('__prison02_02PM02_simon_ep01','Старик Саймон'),('__prison02_02PM03_prisoner_ep01','Заключённый'),('__prison02_02PM04_cr5_ep01','Заключённые CR:5'),(pm_guard,'Надзиратель')]:
 order.append(('chapter','День 2 — дневная ветка: '+title))
 order.append(('note','Альтернатива второго меню дня 2. После неё — общая ночная сцена, приведённая ниже.'))
 order.extend(walk_pm_guard() if key==pm_guard else walk_section(key))
# Previous release linear sequence; append the bounded day3 continuation below.
new_linear=['__prison02_03Night01','__prison02_03Night02','__prison02_03Night03','__prison03_01AM01','__prison03_01AM02','__prison03_01AM03','__prison03_01AM04']
nexts=new_linear[1:]+['__prison03_01AM05']
linear_transitions=[]
for key,nextkey in zip(new_linear,nexts):
 ctrl=key+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 calls=[d for c,d in cmds if c=='call']
 assert calls==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nextkey+'_CTRL'}]
 linear_transitions.append({'scene':key,'next':nextkey,'control_unchanged':True})
 title=('День 2 — ночь, часть '+key[-2:].lstrip('0')) if key.startswith('__prison02_') else ('День 3 — утро, часть '+key[-2:].lstrip('0'))
 order.append(('chapter',title))
 if key=='__prison02_03Night01':order.append(('note','Общее продолжение после любой дневной ветки второго дня. Далее — последовательные сцены, не альтернативы.'))
 if key=='__prison02_03Night02':order.append(('note','Смена точки зрения: события вне камеры Джана. Они не являются его личными наблюдениями.'))
 if key=='__prison03_01AM03':order.append(('note','Текст о Джулио зависит от знакомства с ним Джана. Два варианта помечены отдельно; не читать их как последовательные мысли.'))
 order.extend(walk_conditional_section(key) if key in conditional_blocks else walk_section(key))
# Keep the exact previous transition audit as a separate historical artifact.
shutil.copy('LuckyDog_RU_patch_021/materials/linear_transitions_015.json',MAT/'linear_transitions_015.json')
assert json.loads((MAT/'linear_transitions_015.json').read_text())==linear_transitions
am_new=[f'__prison03_01AM{i:02}' for i in range(5,9)]
pm='__prison03_02PM01_'
known=pm+'intro02_01_giulio';unknown=pm+'intro02_02_nogiulio'
linear016=[]
def check_linear016(key,nxt):
 ctrl=key+'_CTRL';aa,zz=points[ctrl]
 assert ctrl not in new_scenes
 cmds=get_commands(orig[aa:zz].decode())
 assert not any(c in ('if','else','endif') for c,d in cmds)
 assert [d for c,d in cmds if c=='call']==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 linear016.append({'scene':key,'next':nxt,'control_unchanged':True})
for key,nxt in zip(am_new,am_new[1:]+[pm+'intro01']):
 check_linear016(key,nxt)
 order.append(('chapter','День 3 — утро, часть '+key[-2:].lstrip('0')))
 order.extend(walk_section(key))
order.append(('chapter','День 3 — день: вступление, часть 1'))
order.extend(walk_section(pm+'intro01'))
branch_ctrl=pm+'intro01_CTRL';aa,zz=points[branch_ctrl]
cmds=get_commands(orig[aa:zz].decode());branchcmd=[(c,d) for c,d in cmds if c!='params']
assert branch_ctrl not in new_scenes
assert branchcmd==[('call',{'clearAfter':False,'id':pm+'intro01'}),('if',expected_condition),('call',{'id':known+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':unknown+'_CTRL','clearAfter':True}),('endif',{})]
assert type(branchcmd[1][1]['query'][0]['value']) is int
check_linear016(known,pm+'intro03')
ctrl=unknown+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
assert ctrl not in new_scenes
assert cmds==[('params',{'randomFlg':False,'parameter':{'DebugIDView':'prison03_02PM01_intro02_02_nogiulio'},'global':False}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'-10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':False,'id':unknown}),('call',{'clearAfter':True,'id':pm+'intro03_CTRL'})]
assert '__LuckyProcess' not in new_scenes
for key in am_new+[pm+'intro01',known,unknown,pm+'intro03',pm+'intro04']:
 aa,zz=points[key]
 assert not any(c in ('call','if','else','endif','params','select','selectlabel') for c,d in get_commands(orig[aa:zz].decode()))
for key,title,note in [(known,'Джан уже знаком с Джулио','Flag_P_Giulio_01 = 1. Первый вариант сцены появления Джулио.'),(unknown,'Джан ещё не знаком с Джулио','Flag_P_Giulio_01 не равен 1. Альтернатива предыдущей сцене, не её продолжение. Перед ней исходный контроллер задаёт LuckyPoint = "-10" и вызывает __LuckyProcess. Логика не менялась.')]:
 order.append(('chapter','День 3 — появление Джулио: '+title))
 order.append(('note',note+' В игре показывается только один из этих двух вариантов. После него — общее вступление, часть 3.'))
 order.extend(walk_section(key))
for num in (3,4):
 key=pm+f'intro{num:02}';check_linear016(key,pm+f'intro{num+1:02}')
 order.append(('chapter',f'День 3 — день: вступление, часть {num}'))
 if num==3:order.append(('note','Общее продолжение после любого из двух вариантов появления Джулио. Приведено один раз.'))
 order.extend(walk_section(key))

(MAT/'linear_transitions_016.json').write_text(json.dumps(linear016,ensure_ascii=False,indent=2))
branch_record={'section':branch_ctrl,'after_scene':pm+'intro01','condition':expected_condition,'then_control':known+'_CTRL','else_control':unknown+'_CTRL','else_luck_parameter':'-10','else_luck_helper':'__LuckyProcess','luck_before_scene':unknown,'common_next_control':pm+'intro03_CTRL','stop_before_control':pm+'intro05_CTRL','controls_and_helper_unchanged':True}
(MAT/'day3_pm_branch_016.json').write_text(json.dumps(branch_record,ensure_ascii=False,indent=2))
report.update({'day3_pm_branch':branch_record,'day3_pm_both_giulio_states_verified':True,'day3_am_complete':True,'new_linear_transitions':linear016})
# Release017: six sequential parts, with MemPart at the end of intro06.
linear017=[]
mem=pm+'intro06_MemPart'
for num in range(5,11):
 key=pm+f'intro{num:02}';nxt=pm+f'intro{num+1:02}';ctrl=key+'_CTRL'
 aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 assert [d for c,d in cmds if c=='call']==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 assert not any(c in ('if','else','endif','select','selectlabel') for c,d in cmds)
 linear017.append({'scene':key,'next':nxt,'control_unchanged':True})
 aa,zz=points[key];src=orig[aa:zz].decode()
 control=[(c,d) for c,d in get_commands(src) if c in ('params','call','if','else','endif','select','selectlabel')]
 if num==6:
  assert control==[('params',{'randomFlg':False,'global':False,'parameter':{'StandardPlay':'=1'}}),('call',{'clearAfter':False,'id':mem})]
  for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',src):
   assert len(list(pattern.finditer(src[:m.start()])))==45
 else:assert not control
 order.append(('chapter',f'День 3 — день: вступление, часть {num}'))
 for item in walk_section(key):
  if item==(mem,1):order.append(('note','Вложенный MemPart: непосредственное продолжение разговора, не флешбэк. В игре этот фрагмент также доступен для повторного просмотра.'))
  if item==(pm+'intro08',20):order.append(('note','Смена точки зрения: Джулио после ухода остальных. Этот короткий фрагмент не является наблюдением или знанием Джана.'))
  order.append(item)
aa,zz=points[mem];src=orig[aa:zz].decode();mode_events=[]
for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',src):
 mode_events.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
mode_condition={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
assert mode_events==[{'after_source_block':bi,'command':cmd,'data':mode_condition if cmd=='if' else {}} for bi in (0,41) for cmd in ('if','else','endif')]
assert all(type(x['data']['query'][0]['value']) is int for x in mode_events if x['command']=='if')
assert not any(c in ('call','params','select','selectlabel') for c,d in get_commands(src))
mem_record={'caller':pm+'intro06','after_source_block':45,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem},'source_blocks':41,'mode_events':mode_events,'text_identical_in_both_modes':True,'next_scene':pm+'intro07','replay_is_not_narrative_flashback':True}
(MAT/'linear_transitions_017.json').write_text(json.dumps(linear017,ensure_ascii=False,indent=2))
(MAT/'mempart_017.json').write_text(json.dumps(mem_record,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_016':linear016,'new_linear_transitions':linear017,'new_mempart':mem_record,'mempart_normal_and_replay_commands_preserved':True})

# Release018: finish the introduction; two of the three new menu branches.
intro11=pm+'intro11';intro12=pm+'intro12';mem18=intro12+'_MemPart'
cell='__prison03_02PM02_cellblock_hallman_ep01_01';cell2=cell[:-2]+'02'
wood='__prison03_02PM03_woodwork_ep01';scrap='__prison03_02PM04_scrapyard_ep01_01';night='__prison03_03Night01'
linear018=[]
for key,nxt in [(intro11,intro12),(cell,cell2),(cell2,night),(wood,night)]:
 ctrl=key+'_CTRL';aa,zz=points[ctrl]
 assert ctrl not in new_scenes
 assert [d for c,d in get_commands(orig[aa:zz].decode()) if c=='call']==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 linear018.append({'scene':key,'next':nxt,'control_unchanged':True})
menu18=UI_KEYS[4];aa,zz=points[menu18];cmds=get_commands(orig[aa:zz].decode())
assert [d for c,d in cmds if c=='call']==[{'clearAfter':False,'id':intro12}]
assert [d for c,d in cmds if c=='select']==[{}]
assert all(set(d)=={'label','call'} for c,d in cmds if c=='selectlabel')
assert visible_choices(new_scenes[menu18],{})==[(CHOICE_MAP[d['label']],d['call']) for c,d in cmds if c=='selectlabel']
choices18=[x for x in ui_choices if x['section']==menu18]
assert [x['call'] for x in choices18]==[cell+'_CTRL',wood+'_CTRL',scrap+'_CTRL']
assert [x['branch_translated_035'] for x in choices18]==[True,True,True]
(MAT/'day3_menu_availability.json').write_text(json.dumps(choices18,ensure_ascii=False,indent=2))
aa,zz=points[intro12];src=orig[aa:zz].decode();control=[]
for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',src):
 control.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2])})
assert control==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}},{'after_source_block':0,'command':'call','data':{'clearAfter':False,'id':mem18}},{'after_source_block':16,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
aa,zz=points[mem18];src=orig[aa:zz].decode();mode18=[]
for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',src):
 mode18.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
assert mode18==[{'after_source_block':bi,'command':c,'data':mode_condition if c=='if' else {}} for bi in (0,18) for c in ('if','else','endif')]
mem_record18={'caller':intro12,'after_source_block':0,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem18},'source_blocks':18,'mode_events':mode18,'text_identical_in_both_modes':True,'resume_caller_block':1,'caller_control_events':control}
(MAT/'mempart_018.json').write_text(json.dumps(mem_record18,ensure_ascii=False,indent=2))
aa,zz=points[wood];src=orig[aa:zz].decode();gate=[]
for m in re.finditer(r'(?m)^@@(params|if|else|endif|call)(\{[^\n]*\})?$',src):
 gate.append({'after_source_block':len(list(pattern.finditer(src[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
assert all(e['after_source_block']==41 for e in gate)
assert [e['command'] for e in gate]==['params','if','params','params','params','call','endif']
assert gate[0]['data']=={'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}
assert gate[1]['data']=={'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}
assert type(gate[1]['data']['query'][0]['value']) is str
assert gate[2]['data']=={'parameter':{'Flag_P_Lynch_01':'=1'},'global':False}
assert gate[3]['data']=={'randomFlg':False,'global':False,'parameter':{'Memo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01':'‐${DayPrison}${ActionPrison}木工作業場：構成員への通達'}}
assert gate[4]['data']=={'global':False,'randomFlg':False,'parameter':{'LuckyPoint':'+10'}}
assert gate[5]['data']=={'id':'__LuckyProcess','clearAfter':False}
assert '__LuckyProcess' not in new_scenes
(MAT/'random_gate_018.json').write_text(json.dumps({'section':wood,'events':gate,'affects_text':False,'rng_distribution_not_assumed':True,'helper_unchanged':True},ensure_ascii=False,indent=2))
order.append(('chapter','День 3 — день: вступление, часть 11'));order.extend(walk_section(intro11))
order.append(('chapter','День 3 — день: вступление, часть 12'))
order.append(('note','Вложенный MemPart идёт перед первым блоком основного тела части 12. Это продолжение текущей сцены, не флешбэк.'))
order.extend(walk_section(intro12))
order.append(('chapter','День 3 — выбор места работы'))
order.append(('note','Камерный корпус · Столярная мастерская · Свалка металлолома. Три АЛЬТЕРНАТИВНЫЕ ветки одного выбора, не последовательные посещения. Все три переведены. После любой ветки — общая ночь третьего дня; ниже она приведена один раз.'))
order.append(('chapter','День 3 — ветка: Камерный корпус'))
order.append(('note','Текст начала зависит от предыдущего осмотра корпуса. Условные варианты помечены; это не повтор одного действия.'))
order.extend(walk_conditional_section(cell));order.extend(walk_section(cell2))
order.append(('chapter','День 3 — ветка: Столярная мастерская'))
order.append(('note','Альтернатива камерному корпусу, не продолжение той встречи. Внутреннее случайное условие влияет на флаг и удачу, но весь диалог общий.'))
# Do not recursively walk the luck helper as though it were narrative.
order.extend((wood,i) for i in range(1,len(translations[wood])+1))
order.append(('chapter','День 3 — ветка: Свалка металлолома'))
order.append(('note','Третья альтернатива того же выбора, не продолжение мастерской. После обеих частей — общая ночь. Команды флага и удачи сохранены отдельно от диалога.'))
order.extend(walk_section(scrap));order.extend(walk_section(scrap[:-2]+'02'))
for num in range(1,5):
 order.append(('chapter',f'День 3 — ночь, часть {num}'))
 if num==1:order.append(('note','Общий фрагмент после любой рабочей ветки, а не только после свалки.'))
 if num==2:order.append(('note','Смена точки зрения: кабинет начальника тюрьмы. Джан не присутствует при этом разговоре.'))
 order.extend(walk_section('__prison03_03Night'+f'{num:02}'))
# The historical019 reading boundary is extended below with day4 morning.
(MAT/'linear_transitions_018.json').write_text(json.dumps(linear018,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_017':linear017,'new_linear_transitions':linear018,'prior_mempart_017':mem_record,'new_mempart':mem_record18,'day3_new_menu':choices18,'day3_cell_review_condition_preserved':True,'woodwork_random_gate':gate,'woodwork_probability_not_claimed':True,'day3_pm_intro_complete':True})

# Release019: complete scrapyard, then the common night and the day4 boundary.
scrap2=scrap[:-2]+'02';nights=['__prison03_03Night'+f'{i:02}' for i in range(1,5)]
day4='__prison04_01AM01_intro01'
linear019=[]
for key,nxt in [(scrap,scrap2),(scrap2,night)]+list(zip(nights,nights[1:]+[day4])):
 ctrl=key+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 expected=[{'clearAfter':False,'id':key}]+([{'clearAfter':False,'id':'__LuckyProcess'}] if key==scrap2 else [])+[{'clearAfter':True,'id':nxt+'_CTRL'}]
 assert [d for c,d in cmds if c=='call']==expected
 assert not any(c in ('if','else','endif','select','selectlabel') for c,d in cmds)
 linear019.append({'scene':key,'next':nxt,'control_unchanged':True})
 aa,zz=points[key];text=orig[aa:zz].decode();events=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  events.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 if key==scrap2:journal19=events;assert len(events)==1 and events[0]['command']=='params' and events[0]['after_source_block']==50
 else:assert not events
ctrl=scrap2+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
assert cmds==[
 ('params',{'randomFlg':False,'parameter':{'DebugIDView':scrap2[2:]},'global':False}),
 ('params',{'randomFlg':False,'parameter':{'Flag_P_Lynch_01':'=1'},'global':False}),
 ('call',{'clearAfter':False,'id':scrap2}),
 ('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),
 ('call',{'clearAfter':False,'id':'__LuckyProcess'}),
 ('call',{'clearAfter':True,'id':night+'_CTRL'})]
luck19={'controller':ctrl,'commands':[{'command':c,'data':d} for c,d in cmds],'body_journal_events':journal19,'flag_before_body':True,'luck_request_after_body':True,'helper_unchanged':True,'helper_execution_not_simulated':True}
all_day3={k for k,(a,z) in points.items() if k.startswith('__prison03_') and pattern.search(orig[a:z].decode())}
assert all_day3=={k for k in translations if k.startswith('__prison03_')}
assert sum(len(translations[k]) for k in all_day3)==1268
assert day4 in new_scenes and day4+'_CTRL' not in new_scenes
coverage19={'prefix':'__prison03_','sections':sorted(all_day3),'source_blocks':1268,'all_text_sections_translated':True,'next_untranslated_control':day4+'_CTRL','includes_all_alternatives':True}
for name,data in [('linear_transitions_019',linear019),('scrapyard_luck_019',luck19),('day3_coverage_019',coverage19)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_018':linear018,'new_linear_transitions':linear019,'prior_mempart_018':report.pop('new_mempart'),'scrapyard_luck':luck19,'day3_coverage':coverage19,'day3_complete':True,'day3_all_work_branches_translated':True})


# Release020: complete day4 morning, preserving a conditional destination controller.
am4='__prison04_01AM';i401=am4+'01_intro01';i402=am4+'01_intro02'
c401=am4+'02_canteen_ep01_01';c402=c401[:-2]+'02';c403=c401[:-2]+'03'
simon4=am4+'03_cellblock_simon_ep02';baksi4=am4+'04_cellblock_baksi_ep01';scrap4=am4+'05_scrapyard_ep02'
menu20=i402+'_CTRL';sub20=menu20+'_SUB';pm4='__prison04_02PM01_intro_CTRL'
all_am4={k for k,(a,z) in points.items() if k.startswith(am4) and pattern.search(orig[a:z].decode())}
assert all_am4=={'__'+k for k in NEW020}
assert sum(len(translations[k]) for k in all_am4)==276
_pm4body=pm4.removesuffix('_CTRL')
assert _pm4body in display_only and pm4 not in new_scenes
assert display_unlocalize(new_scenes[_pm4body])==orig[points[_pm4body][0]:points[_pm4body][1]].decode('utf8')
edges20=[(i401,i402),(c401,c402),(c402,c403),(c403,pm4.removesuffix('_CTRL')),(simon4,pm4.removesuffix('_CTRL')),(baksi4,pm4.removesuffix('_CTRL')),(scrap4,pm4.removesuffix('_CTRL'))]
linear20=[];controllers20={}
for key,nxt in edges20:
 ctrl=key+'_CTRL';aa,zz=points[ctrl];cmds=get_commands(orig[aa:zz].decode())
 assert ctrl not in new_scenes
 flagluck={c403:('Flag_P_Gonzalez_01','-20'),simon4:('Flag_P_Simon_01','+10')}.get(key)
 expected=[('params',{'randomFlg':False,'parameter':{'DebugIDView':key[2:]},'global':False})]
 if flagluck:expected.append(('params',{'randomFlg':False,'parameter':{flagluck[0]:'=1'},'global':False}))
 expected.append(('call',{'clearAfter':False,'id':key}))
 if flagluck:expected.extend([('params',{'randomFlg':False,'parameter':{'LuckyPoint':flagluck[1]},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'})])
 expected.append(('call',{'clearAfter':True,'id':nxt+'_CTRL'}))
 assert cmds==expected,(ctrl,cmds)
 controllers20[ctrl]=[{'command':c,'data':d} for c,d in cmds]
 linear20.append({'scene':key,'next':nxt,'control_unchanged':True})
aa,zz=points[sub20];subcmd=get_commands(orig[aa:zz].decode())
simoncond={'query':[{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'or'}
assert subcmd==[('if',simoncond),('call',{'id':baksi4+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':simon4+'_CTRL','clearAfter':True}),('endif',{})]
assert sub20 not in new_scenes
menucmd=get_commands(new_scenes[menu20]);choices20=[x for x in ui_choices if x['section']==menu20]
assert [d for c,d in menucmd if c=='select']==[{}]
assert [d for c,d in menucmd if c=='call']==[{'clearAfter':False,'id':i402}]
assert [d for c,d in menucmd if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',c401+'_CTRL'),('Камерный корпус',sub20),('Свалка металлолома',scrap4+'_CTRL')]]
assert all(x['branch_translated_035'] for x in choices20)
menu20record={'section':menu20,'choices':choices20,'conditional_destination':{'section':sub20,'condition':simoncond,'then_call':baksi4+'_CTRL','else_call':simon4+'_CTRL','unchanged':True},'all_routes_translated':True}
body20={}
for key in sorted(all_am4):
 aa,zz=points[key];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body20[key]=ev
assert body20[i401]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'４日目／'},'global':False}}]
assert body20[i402]==[{'after_source_block':32,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
assert not body20[c401] and not body20[c402] and not body20[scrap4]
assert [(e['after_source_block'],e['command']) for e in body20[c403]]==[(10,'params')]
assert [(e['after_source_block'],e['command']) for e in body20[simon4]]==[(3,'if'),(3,'else'),(6,'params'),(6,'endif'),(22,'params')]
assert [(e['after_source_block'],e['command']) for e in body20[baksi4]]==[(7,'if'),(8,'else'),(12,'params'),(12,'endif')]
coverage20={'prefix':am4,'sections':sorted(all_am4),'source_blocks':276,'all_text_sections_translated':True,'stop_before_control':pm4,'includes_all_alternatives':True}
logic20={'controllers':controllers20,'body_control_events':body20,'luck_helper_unchanged':True,'luck_helper_not_executed':True}
for name,data in [('linear_transitions_020',linear20),('day4_am_menu_020',menu20record),('day4_am_logic_020',logic20),('day4_am_coverage_020',coverage20)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
# Identical source passages in the distinct day2/day4 Simon scenes use identical RU.
reuse20=[{'scene':simon4,'source_block':n,'matches_scene':'__prison02_02PM02_simon_ep01','matches_block':o} for n,o in [(1,7),(2,8),(3,9),(4,10),(5,11),(7,13),(10,16),(11,17),(15,20),(17,22)]]
for e in reuse20:
 a=(e['scene'],e['source_block']);b=(e['matches_scene'],e['matches_block'])
 assert re.sub(r'\s','',lookup[a][4])==re.sub(r'\s','',lookup[b][4])
 assert translations[a[0]][a[1]-1]==translations[b[0]][b[1]-1]
(MAT/'text_reuse_020.json').write_text(json.dumps(reuse20,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_019':linear019,'new_linear_transitions':linear20,'day4_am_complete':True,'day4_am_menu':menu20record,'day4_am_logic':logic20,'day4_am_coverage':coverage20})
for key,title in [(i401,'часть 1'),(i402,'часть 2')]:
 order.append(('chapter','День 4 — утреннее вступление, '+title));order.extend(walk_section(key))
order.append(('chapter','День 4 — утренний выбор'))
order.append(('note','Столовая · Камерный корпус · Свалка металлолома. Это три альтернативы, не последовательные посещения. В камерном корпусе встреча зависит от Flag_P_Simon_01. Все четыре возможные встречи переведены; после каждой — дневное вступление.'))
order.append(('chapter','День 4 — утренняя ветка: Столовая'))
for key in (c401,c402,c403):order.extend(walk_section(key))
order.append(('chapter','День 4 — утренняя ветка: Камерный корпус — Саймон'))
order.append(('note','Пункт «Камерный корпус» при Flag_P_Simon_01 не равном 1. При установленном флаге игра вместо этой встречи выбирает следующую альтернативу, с Бакши. Это условие служебного флага, не утверждение, что Джан вообще впервые знакомится с Саймоном.'))
order.extend(walk_conditional_section(simon4))
order.append(('chapter','День 4 — утренняя ветка: Камерный корпус — Бакши'))
order.append(('note','Альтернатива при Flag_P_Simon_01 = 1. Не продолжение разговора с Саймоном. Условие осмотра корпуса внутри встречи — отдельный флаг.'))
order.extend(walk_conditional_section(baksi4))
order.append(('chapter','День 4 — утренняя ветка: Свалка металлолома'));order.extend(walk_section(scrap4))
# Historical020 boundary; current PM sections follow below.


# Release021: two PM entry variants, common menu, complete canteen branch.
pm21='__prison04_02PM';entry21=pm21+'01_intro';entryctrl21=entry21+'_CTRL'
on21=pm21+'02_on_01';on212=pm21+'02_on_02';off21=pm21+'03_off';common21=pm21+'04_intro02';menu21=common21+'_CTRL';woodsub21=menu21+'_SUB'
can21=pm21+'05_canteen_ep02';canons21=[can21+'_01on_'+f'{i:02}' for i in range(1,5)];canoff21=can21+'_02off';night21='__prison04_03Night_CTRL'
cell21=pm21+'06_cellblock_baksi_ep02_01_CTRL';woodon21=pm21+'07_woodwork_ep02_01on_CTRL';woodoff21=pm21+'07_woodwork_ep02_02off_01_CTRL'
keys21={'__'+k for k in NEW021}
allpm21={k for k,(a,z) in points.items() if k.startswith(pm21) and pattern.search(orig[a:z].decode())}
assert len(allpm21)==15 and sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in allpm21)==528
assert keys21=={on21,on212,off21,common21,can21,*canons21,canoff21}
assert sum(len(translations[k]) for k in keys21)==329
untranslated21=sorted(allpm21-keys21-{'__'+k for k in NEW022});assert not untranslated21 and allpm21<=set(new_scenes)
assert night21 not in new_scenes
assert entry21 in display_only and entryctrl21 not in new_scenes and woodsub21 not in new_scenes
qg21={'query':[{'value':1,'name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'or'}
qs21={'query':[{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'or'}
def source_commands21(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
assert source_commands21(entryctrl21)==[('params',{'randomFlg':False,'parameter':{'DebugIDView':entry21[2:]},'global':False}),('call',{'clearAfter':False,'id':entry21}),('if',qg21),('call',{'id':on21+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':off21+'_CTRL','clearAfter':True}),('endif',{})]
assert source_commands21(woodsub21)==[('if',qs21),('call',{'id':woodon21,'clearAfter':True}),('else',{}),('call',{'id':woodoff21,'clearAfter':True}),('endif',{})]
choices21=[x for x in ui_choices if x['section']==menu21]
assert [x['branch_translated_035'] for x in choices21]==[True,True,True]
assert [d for c,d in get_commands(new_scenes[menu21]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',can21+'_CTRL'),('Камерный корпус',cell21),('Столярная мастерская',woodsub21)]]
assert [d for c,d in get_commands(new_scenes[menu21]) if c=='select']==[{}]
linear21=[{'scene':a,'next_control':z,'control_unchanged':True} for a,z in [(on21,on212+'_CTRL'),(on212,menu21),(off21,menu21)]+list(zip(canons21,[x+'_CTRL' for x in canons21[1:]]+[night21]))+[(canoff21,night21)]]
controllers21={}
for key in [entryctrl21,woodsub21,can21+'_CTRL']+[e['scene']+'_CTRL' for e in linear21]:
 assert key not in new_scenes
 controllers21[key]=[{'command':c,'data':d} for c,d in source_commands21(key)]
for edge in linear21:
 key=edge['scene'];calls=[d for c,d in source_commands21(key+'_CTRL') if c=='call']
 expected=([{'clearAfter':False,'id':'__LuckyProcess'}]*2 if key==canons21[-1] else [])+[{'clearAfter':False,'id':key},{'clearAfter':True,'id':edge['next_control']}]
 assert calls==expected
body21={}
for key in sorted(keys21|{entry21}):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body21[key]=ev
assert body21[entry21]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動２／'},'global':False}}]
for key,bi in [(canons21[0],19),(canons21[1],8),(canons21[2],53),(canoff21,9)]:
 assert [(e['after_source_block'],e['command']) for e in body21[key]]==[(bi,'params')]
assert all(not ev for k,ev in body21.items() if k not in {entry21,canoff21,*canons21[:3]})
logic21={'controllers':controllers21,'body_control_events':body21,'entry_condition':qg21,'canteen_continuation_condition':qg21,'woodwork_condition':qs21,'luck_helper_not_executed':True,'luck_calls_not_combined':True}
coverage21={'translated_text_sections':sorted(keys21),'new_source_blocks':329,'pm_all_source_blocks':528,'pm_all_text_sections':15,'untranslated_text_sections':untranslated21,'canteen_complete':True,'pm_all_branches_complete':True,'night_text_translated':True,'night_control_unchanged':night21}
menu21record={'section':menu21,'choices':choices21,'woodwork_dispatcher':woodsub21,'woodwork_condition':qs21,'then_call':woodon21,'else_call':woodoff21,'all_menu_branches_translated':True}
# Explicit shared prose across mutually exclusive sections; never merge voice slots.
reuse21=[{'scene':off21,'source_block':a,'matches_scene':on21,'matches_block':b} for a,b in [(5,10),(11,13),(13,17),(14,21)]]+ [{'scene':canoff21,'source_block':a,'matches_scene':canons21[0],'matches_block':b} for a,b in [(1,6),(4,8),(7,17),(8,18),(9,19),(10,20)]]
for e in reuse21:
 a=(e['scene'],e['source_block']);b=(e['matches_scene'],e['matches_block'])
 assert re.sub(r'\s','',lookup[a][4])==re.sub(r'\s','',lookup[b][4])
 assert translations[a[0]][a[1]-1]==translations[b[0]][b[1]-1]
for name,data in [('linear_transitions_021',linear21),('day4_pm_logic_021',logic21),('day4_pm_menu_021',menu21record),('day4_pm_coverage_021',coverage21),('text_reuse_021',reuse21)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_020':linear20,'new_linear_transitions':linear21,'day4_pm_intro_complete':True,'day4_pm_canteen_complete':True,'day4_pm_menu':menu21record,'day4_pm_logic':logic21,'day4_pm_coverage':coverage21})
order.append(('chapter','День 4 — дневное вступление: вариант после утренней столовой'))
order.append(('note','Только при Flag_P_Gonzalez_01 = 1. После утреннего контакта с Бобом: размышления Джана, затем отдельная сцена агентов. При другом значении флага весь этот вариант заменяется коротким вступлением ниже.'))
order.extend(walk_section(on21))
order.append(('note','Смена точки зрения: комната свиданий. Джан здесь не присутствует и не получает автоматически сведения этого разговора.'))
order.extend(walk_section(on212))
order.append(('chapter','День 4 — дневное вступление: альтернативный вариант'))
order.append(('note','Flag_P_Gonzalez_01 не равен 1. Это альтернатива предыдущему вступлению, не его продолжение.'))
order.extend(walk_section(off21))
order.append(('chapter','День 4 — дневное вступление: общая часть'));order.extend(walk_section(common21))
order.append(('chapter','День 4 — дневной выбор'))
order.append(('note','Столовая · Камерный корпус · Столярная мастерская. Три альтернативные ветки. Все три переведены; каждая заканчивается общей ночью четвёртого дня.'))
order.append(('chapter','День 4 — дневная ветка: Столовая — общая часть'));order.extend(walk_section(can21))
order.append(('chapter','День 4 — столовая: продолжение после утреннего контакта'))
order.append(('note','Только при Flag_P_Gonzalez_01 = 1. Четыре последовательные части. Другой исход приведён отдельно ниже; он не идёт следом в игровом пути.'))
for k in canons21:order.extend(walk_section(k))
order.append(('chapter','День 4 — столовая: альтернативное продолжение'))
order.append(('note','Flag_P_Gonzalez_01 не равен 1. После общей части столовой игра показывает эти десять блоков вместо четырёх предыдущих частей.'))
order.extend(walk_section(canoff21))

# Release022: the remaining day4 PM branches (cellblock, woodwork) and the common night.
pm22='__prison04_02PM'
cell22a=pm22+'06_cellblock_baksi_ep02_01';cell22b=pm22+'06_cellblock_baksi_ep02_02'
woodon22=pm22+'07_woodwork_ep02_01on'
woodoff22a=pm22+'07_woodwork_ep02_02off_01';woodoff22b=pm22+'07_woodwork_ep02_02off_02'
night22='__prison04_03Night';nightctrl22=night22+'_CTRL'
keys22={'__'+k for k in NEW022}
assert keys22=={cell22a,cell22b,woodon22,woodoff22a,woodoff22b,night22}
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in keys22)==214
assert sum(len(translations[k]) for k in keys22)==214
assert sum(sum(map(len,translations[k])) for k in keys22)==313
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys22)==65
allpm22={k for k,(a,z) in points.items() if k.startswith(pm22) and pattern.search(orig[a:z].decode())}
assert len(allpm22)==15 and allpm22<=set(new_scenes)
assert [x['branch_translated_035'] for x in ui_choices if x['section']==menu21]==[True,True,True]
assert woodsub21 not in new_scenes
def source_commands22(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
def debugid22(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
assert source_commands22(cell22a+'_CTRL')==[debugid22(cell22a),('call',{'clearAfter':False,'id':cell22a}),('call',{'clearAfter':True,'id':cell22b+'_CTRL'})]
assert source_commands22(cell22b+'_CTRL')==[debugid22(cell22b),('call',{'clearAfter':False,'id':cell22b}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(woodon22+'_CTRL')==[debugid22(woodon22),('params',{'randomFlg':False,'parameter':{'Flag_P_Simon_02':'=1'},'global':False}),('call',{'clearAfter':False,'id':woodon22}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(woodoff22a+'_CTRL')==[debugid22(woodoff22a),('call',{'clearAfter':False,'id':woodoff22a}),('call',{'clearAfter':True,'id':woodoff22b+'_CTRL'})]
assert source_commands22(woodoff22b+'_CTRL')==[debugid22(woodoff22b),('call',{'clearAfter':False,'id':woodoff22b}),('call',{'clearAfter':True,'id':nightctrl22})]
assert source_commands22(nightctrl22)==[debugid22(night22),('call',{'clearAfter':False,'id':night22}),('call',{'clearAfter':True,'id':'__prison05_01AM01_intro_CTRL'})]
for key in [cell22a+'_CTRL',cell22b+'_CTRL',woodon22+'_CTRL',woodoff22a+'_CTRL',woodoff22b+'_CTRL',nightctrl22]:
 assert key not in new_scenes
body22={}
for key in sorted(keys22):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body22[key]=ev
journal22={'after_source_block':35,'command':'params','data':{'randomFlg':False,'parameter':{'Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on':'‐${DayPrison}${ActionPrison}木工作業場：シモン爺の移動を手配'},'global':False}}
assert body22[woodon22]==[journal22]
assert all(not ev for k,ev in body22.items() if k!=woodon22)
assert '__LuckyProcess' not in new_scenes
linear22=[{'scene':a,'next':b,'control_unchanged':True} for a,b in [(cell22a,cell22b),(cell22b,night22),(woodon22,night22),(woodoff22a,woodoff22b),(woodoff22b,night22)]]
for edge in linear22:
 key=edge['scene'];calls=[d for c,d in source_commands22(key+'_CTRL') if c=='call']
 expected=[{'clearAfter':False,'id':key}]+([{'clearAfter':False,'id':'__LuckyProcess'}] if key==woodon22 else [])+[{'clearAfter':True,'id':edge['next']+'_CTRL'}]
 assert calls==expected
controllers22={k:[{'command':c,'data':d} for c,d in source_commands22(k)] for k in [cell22a+'_CTRL',cell22b+'_CTRL',woodon22+'_CTRL',woodoff22a+'_CTRL',woodoff22b+'_CTRL',nightctrl22]}
logic22={'controllers':controllers22,'body_control_events':body22,'woodwork_journal':journal22,'simon02_flag_before_body':True,'luck_request_after_body':True,'luck_helper_not_executed':True,'woodwork_dispatcher_unchanged':True,'day5_entry_control':'__prison05_01AM01_intro_CTRL'}
all_day4={k for k,(a,z) in points.items() if k.startswith('__prison04_') and pattern.search(orig[a:z].decode())}
assert len(all_day4)==24
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in all_day4)==819
assert all_day4<=set(new_scenes)
coverage22={'prefix':'__prison04_','text_sections':sorted(all_day4),'source_blocks':819,'all_text_sections_translated':True,'day4_complete':True,'pm_remaining_branches_complete':True,'night_translated':True,'next_control':'__prison05_01AM01_intro_CTRL'}
night22record={'section':night22,'source_blocks':15,'screens':25,'voiced_blocks':0,'next_control':'__prison05_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
# Historical record: at build 022 no other translated scene repeated these lines.
# Day-5 reuse is recorded separately in text_reuse_023.json.
reuse22=json.loads(Path('LuckyDog_RU_patch_022/materials/text_reuse_022.json').read_text())
assert reuse22==[]
for name,data in [('linear_transitions_022',linear22),('day4_pm_remaining_logic_022',logic22),('day4_pm_coverage_022',coverage22),('day4_night_022',night22record),('text_reuse_022',reuse22)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_021':linear21,'new_linear_transitions':linear22,'day4_pm_remaining_branches_complete':True,'day4_complete':True,'day4_night':night22record,'day4_pm_remaining_logic':logic22,'day4_coverage':coverage22,'text_reuse_pairs_found':len(reuse22)})
order.append(('chapter','День 4 — дневная ветка: Камерный корпус, часть 1'))
order.append(('note','Третья альтернатива дневного меню четвёртого дня, а не продолжение столовой. В коридоре корпуса Джан натыкается на больного заключённого и на бандитов GD. Имя Старк произносит один из них; рассказчик не знает больше, чем видит.'))
order.extend(walk_section(cell22a))
order.append(('chapter','День 4 — дневная ветка: Камерный корпус, часть 2'))
order.append(('note','Непосредственное продолжение предыдущей части: тот же коридор, те же люди. После неё игра переходит к общей ночи четвёртого дня, а не к мастерской.'))
order.extend(walk_section(cell22b))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант с просьбой о Саймоне'))
order.append(('note','Этот вариант показывается, когда Flag_P_Simon_01 = 1, то есть когда утром Джан застал Саймона в корпусе. Ниже приведена альтернатива, а не следующая встреча. Контроллер ставит Flag_P_Simon_02 = 1 и добавляет +10 к удаче; служебный расчёт удачи при проверке не исполняется.'))
order.extend(walk_section(woodon22))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть 1'))
order.append(('note','Flag_P_Simon_01 не равен 1. Просьбы о переводе Саймона здесь нет: Джан пришёл за сведениями о расписании обходов. Обе части относятся к одной ветке.'))
order.extend(walk_section(woodoff22a))
order.append(('chapter','День 4 — дневная ветка: Столярная мастерская — вариант без утреннего Саймона, часть 2'))
order.append(('note','Продолжение той же встречи, не вторая встреча. Здесь Лукино говорит l’uomo по-итальянски; слово сохранено, как и прежние его итальянские вставки.'))
order.extend(walk_section(woodoff22b))
order.append(('chapter','День 4 — ночь'))
order.append(('note','Общий финал четвёртого дня после любой из трёх дневных веток. Не продолжение конкретной мастерской.'))
order.extend(walk_section(night22))
order.append(('note','День 4 полностью переведён. Дальше начинается день 5.'))

# Release023: the whole of day 5 — morning choice, afternoon choice, common night.
d5='__prison05_'
intro23=d5+'01AM01_intro';introctrl23=intro23+'_CTRL';sub23=introctrl23+'_SUB'
canon23=d5+'01AM02_canteen_ep03_01on';canoff23=d5+'01AM02_canteen_ep03_02off'
cell23=d5+'01AM03_cellblock_baksi_ep03';mem23=cell23+'_MemPart'
woodon23=d5+'01AM04_woodwork_ep03_on';woodoff23=d5+'01AM04_woodwork_ep03_off'
introP=d5+'02PM01_intro';introPctrl=introP+'_CTRL'
canA=d5+'02PM02_canteen_ep04_01';canB=d5+'02PM02_canteen_ep04_02';canC=d5+'02PM02_canteen_ep04_03'
wbA=d5+'02PM03_woodwork_baksi_ep04_01';wbB=d5+'02PM03_woodwork_baksi_ep04_02'
scrap=d5+'02PM04_scrapyard_ep03';scrapOn=scrap+'_CTRL_SUB_Giulio_ON';scrapOff=scrap+'_CTRL_SUB_Giulio_OFF'
night23=d5+'03Night';night23ctrl=night23+'_CTRL'
keys23={'__'+k for k in NEW023}
assert len(keys23)==15
assert keys23=={intro23,canon23,canoff23,cell23,mem23,woodon23,woodoff23,introP,canA,canB,canC,wbA,wbB,scrap,night23}
assert not (keys23 & {'__'+k for k in NEW022})
all_d5={k for k,(a,z) in points.items() if k.startswith(d5) and pattern.search(orig[a:z].decode())}
assert all_d5==keys23
assert sum(len(pattern.findall(orig[points[k][0]:points[k][1]].decode())) for k in keys23)==541
assert sum(len(translations[k]) for k in keys23)==541
assert sum(sum(map(len,translations[k])) for k in keys23)==790
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys23)==197
assert sum(s['added_unvoiced_pages'] for s in scene_stats if s['scene'] in keys23)==249
def source_commands23(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
qg23={'query':[{'value':1,'name':'Flag_P_Gonzalez_02','exp':'=='}],'type':'or'}
qn23={'query':[{'value':0,'name':'Flag_P_Simon_02','exp':'=='},{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}
qg1_23={'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'}
qtun={'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='}],'type':'and'}
# Morning entry controller: body first, then three tunnel transfers, then the menu.
assert source_commands23(introctrl23)==[('params',{'randomFlg':False,'parameter':{'DebugIDView':intro23[2:]},'global':False}),('call',{'clearAfter':False,'id':intro23}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':0,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}),('call',{'id':woodon23+'_CTRL','clearAfter':True}),('endif',{}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':1,'name':'Flag_P_Simon_02','exp':'=='}],'type':'and'}),('call',{'id':woodon23+'_CTRL','clearAfter':True}),('endif',{}),
 ('if',{'query':[{'value':1,'name':'Flag_P_Tunnel','exp':'=='},{'value':0,'name':'Flag_P_Simon_02','exp':'=='},{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'and'}),('call',{'id':woodoff23+'_CTRL','clearAfter':True}),('endif',{}),
 ('select',{}),('selectlabel',{'label':'食堂','call':sub23}),('selectlabel',{'label':'独房棟','call':cell23+'_CTRL'}),
 ('if',qn23),('selectlabel',{'label':'木工作業場','call':woodoff23+'_CTRL'}),('else',{}),('selectlabel',{'label':'木工作業場','call':woodon23+'_CTRL'}),('endif',{}),('endselect',{})]
assert source_commands23(sub23)==[('if',qg23),('call',{'id':canon23+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':canoff23+'_CTRL','clearAfter':True}),('endif',{})]
assert [d for c,d in get_commands(new_scenes[introctrl23]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',sub23),('Камерный корпус',cell23+'_CTRL'),('Столярная мастерская',woodoff23+'_CTRL'),('Столярная мастерская',woodon23+'_CTRL')]]
assert [d for c,d in get_commands(new_scenes[introPctrl]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столовая',canA+'_CTRL'),('Столярная мастерская',wbA+'_CTRL'),('Свалка металлолома',scrap+'_CTRL')]]
# Luck and flag order in the four morning controllers.
for key,pars,nextc in [
 (canon23,[{'Flag_P_Tunnel':'=1'},{'LuckyPoint':'+10'}],introPctrl),
 (canoff23,[{'Flag_P_Tunnel':'=1'},{'LuckyPoint':'+10'}],introPctrl),
 (cell23,[{'Flag_P_Baxy_01':'=1'},{'Flag_P_Tunnel':'=1'},{'LuckyPoint':'+30'}],introPctrl),
 (woodoff23,[{'Flag_P_Simon_02':'=1'},{'LuckyPoint':'+10'}],introPctrl)]:
 cmd=source_commands23(key+'_CTRL')
 assert [d['id'] for c,d in cmd if c=='call']==[key,'__LuckyProcess',nextc],key
 assert [d['parameter'] for c,d in cmd if c=='params']==[{'DebugIDView':key[2:]}]+pars,key
assert [d['id'] for c,d in source_commands23(woodon23+'_CTRL') if c=='call']==[woodon23,introPctrl]
assert [d['id'] for c,d in source_commands23(night23ctrl) if c=='call']==[night23,'__prison06_01AM01_intro_CTRL']
assert source_commands23(scrapOn)==[('params',{'parameter':{'Flag_P_Tool_01':'=1'},'global':False}),
 ('params',{'randomFlg':False,'global':False,'parameter':{'Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03':'‐${DayPrison}${ActionPrison}スクラップ置場：針金を手配'}}),
 ('params',{'global':False,'randomFlg':False,'parameter':{'LuckyPoint':'+10'}}),('call',{'id':'__LuckyProcess','clearAfter':False})]
assert source_commands23(scrapOff)==[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',{'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}),('call',{'clearAfter':False,'id':scrapOn}),('endif',{})]
assert source_commands23(scrap+'_CTRL')==[('params',{'randomFlg':False,'parameter':{'DebugIDView':scrap[2:]},'global':False}),('call',{'clearAfter':False,'id':scrap}),('call',{'clearAfter':True,'id':night23ctrl})]
# Bodies: no text sits inside an if-branch anywhere in day 5.
for key in sorted(keys23):
 a,z=points[key];text=orig[a:z].decode();depth=0;prev=''
 for line in text.splitlines():
  if line.startswith('\t'):
   if not prev.startswith('\t') and depth>0:raise AssertionError((key,'text inside conditional'))
  elif line.startswith('@@if'):depth+=1
  elif line.startswith('@@endif'):depth-=1
  prev=line
 assert depth==0
body23={}
for key in sorted(keys23):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body23[key]=ev
assert body23[intro23]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'５日目／'},'global':False}},{'after_source_block':29,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
assert body23[introP]==[{'after_source_block':1,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動２／'},'global':False}}]
journals23=[]
for key,bi,flag,text_ja in [
 (canon23,24,'Flag_P_Tunnel','‐${DayPrison}${ActionPrison}食堂：８番房のトンネルを確認'),
 (canoff23,49,'Flag_P_Tunnel','‐${DayPrison}${ActionPrison}食堂：８番房のトンネルを確認'),
 (cell23,27,'Flag_P_Tunnel','‐${DayPrison}${ActionPrison}独房棟：８番房のトンネルを確認'),
 (cell23,54,'Flag_P_Baxy_01','‐${DayPrison}${ActionPrison}独房棟：バクシーの有効利用'),
 (woodoff23,32,'Flag_P_Simon_02','‐${DayPrison}${ActionPrison}木工作業場：シモン爺の移動を手配'),
 (wbA,30,'Flag_P_Baxy_02','‐${DayPrison}${ActionPrison}木工作業場：バクシーを観察')]:
 ev=[e for e in body23[key] if e['command']=='params' and any(k.startswith('Memo_') or k.startswith('Memo_p') for k in e['data'].get('parameter',{}))]
 assert len(ev)==1 or len([e for e in ev if e['after_source_block']==bi])==1,(key,bi)
 e=[e for e in ev if e['after_source_block']==bi][0]
 assert e['data']['parameter']['X' if False else list(e['data']['parameter'])[0]].endswith(text_ja)
 _pname=list(e['data']['parameter'])[0];_pja=list(e['data']['parameter'].values())[0]
 journals23.append({'section':key,'after_source_block':bi,'parameter':_pname,'japanese_value':_pja,'russian_value':DISPLAY[(_pname,_pja)],'text_moved_into_russian':True})
assert body23[cell23][1]=={'after_source_block':43,'command':'params','data':{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}}
assert body23[cell23][2]=={'after_source_block':43,'command':'call','data':{'clearAfter':False,'id':mem23}}
assert [ (e['after_source_block'],e['command']) for e in body23[scrap]]==[(35,'if'),(35,'call'),(35,'else'),(35,'call'),(35,'endif')]
assert body23[mem23]==[{'after_source_block':0,'command':'if','data':{'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}},{'after_source_block':0,'command':'else','data':{}},{'after_source_block':0,'command':'endif','data':{}},{'after_source_block':43,'command':'if','data':{'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}},{'after_source_block':43,'command':'else','data':{}},{'after_source_block':43,'command':'endif','data':{}}]
for key in [woodon23,canA,canB,canC,wbB,night23]:
 assert body23[key]==[],key
controllers23={}
assert introctrl23 in new_scenes and introPctrl in new_scenes and introctrl23 not in translations and introPctrl not in translations
assert introctrl23 in set(UI_KEYS) and introPctrl in set(UI_KEYS)
for key in [sub23,canon23+'_CTRL',canoff23+'_CTRL',cell23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL',canA+'_CTRL',canB+'_CTRL',canC+'_CTRL',wbA+'_CTRL',wbB+'_CTRL',scrap+'_CTRL',scrapOff,night23ctrl]:
 assert key not in new_scenes
 controllers23[key]=[{'command':c,'data':d} for c,d in source_commands23(key)]
assert scrapOn in new_scenes and display_unlocalize(new_scenes[scrapOn])==orig[points[scrapOn][0]:points[scrapOn][1]].decode('utf8')
assert 'Свалка металлолома: проволока раздобыта' in new_scenes[scrapOn]
controllers23[scrapOn]=[{'command':c,'data':d} for c,d in source_commands23(scrapOn)]
linear23=[{'scene':intro23,'next_control':None,'menu_control':introctrl23,'control_unchanged':True}]+[{'scene':s,'next_control':n,'control_unchanged':True} for s,n in [
 (canon23,introPctrl),(canoff23,introPctrl),(cell23,introPctrl),(woodoff23,introPctrl),(woodon23,introPctrl),
 (introP,introPctrl),(canA,canB+'_CTRL'),(canB,canC+'_CTRL'),(canC,night23ctrl),
 (wbA,wbB+'_CTRL'),(wbB,night23ctrl),(scrap,night23ctrl),(night23,'__prison06_01AM01_intro_CTRL')]]
menu23am={'section':introctrl23,'menu_shown_when_tunnel_unconfirmed':True,'tunnel_transfers_precede_menu':[woodon23+'_CTRL',woodon23+'_CTRL',woodoff23+'_CTRL'],'choices':[{'ja':'食堂','ru':'Столовая','call':sub23,'canteen_variant_condition':qg23,'variants':[canon23,canoff23]},{'ja':'独房棟','ru':'Камерный корпус','call':cell23+'_CTRL'},{'ja':'木工作業場','ru':'Столярная мастерская','call_when_help_pending':woodoff23+'_CTRL','call_otherwise':woodon23+'_CTRL','condition':qn23}],'woodwork_dispatcher_unchanged':True,'every_choice_ends_in_afternoon_intro':True}
menu23pm={'section':introPctrl,'choices':[{'ja':'食堂','ru':'Столовая','call':canA+'_CTRL'},{'ja':'木工作業場','ru':'Столярная мастерская','call':wbA+'_CTRL'},{'ja':'スクラップ置場','ru':'Свалка металлолома','call':scrap+'_CTRL'}],'every_choice_ends_in_night':True}
coverage23={'prefix':d5,'text_sections':sorted(all_d5),'source_blocks':541,'morning_blocks':295,'afternoon_blocks':240,'night_blocks':6,'all_text_sections_translated':True,'day5_complete':True,'includes_all_alternatives':True,'next_control':'__prison06_01AM01_intro_CTRL'}
gate23={'section':scrapOff,'random_parameter':{'Xaicologic':'=8'},'condition':{'value':'3','name':'Xaicologic','exp':'<='},'then_call':scrapOn,'otherwise_nothing':True,'affects_text':False,'rng_distribution_not_assumed':True,'flag_set_only_in_on_branch':'Flag_P_Tool_01'}
night23record={'section':night23,'source_blocks':6,'screens':9,'voiced_blocks':0,'next_control':'__prison06_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
logic23={'controllers':controllers23,'body_control_events':body23,'journals':journals23,'morning_menu':menu23am,'afternoon_menu':menu23pm,'giulio_random_gate':gate23,'day5_entry_control':introctrl23,'luck_helper_not_executed':True,'luck_calls_not_combined':True,'tunnel_flag_set_by_every_morning_branch':True}
# Cross-build reuse: day5 workshop repeats day4's Simon request word for word, with the same voices.
old_wood='__prison04_02PM07_woodwork_ep02_01on'
reuse23=[]
pairs=[(7,10)]+[(a,a+3) for a in range(11,31)]+[(32,35),(33,36),(34,37)]
for si,oi in pairs:
 assert re.sub(r'\s','',lookup[(woodoff23,si)][4])==re.sub(r'\s','',lookup[(old_wood,oi)][4]),(si,oi)
 assert translations[woodoff23][si-1]==translations[old_wood][oi-1],(si,oi)
 reuse23.append({'scene':woodoff23[2:],'source_block':si,'matches_scene':old_wood[2:],'matches_block':oi})
assert len(reuse23)==24
assert len(set(map(lambda e:(e['source_block'],e['matches_block']),reuse23)))==24
memo_display=[]
for (k,ja),ru in DISPLAY.items():
 _secs=sorted(s for s in display_sections.get((k,ja),()) if s in new_scenes)
 assert _secs,(k,ja)
 memo_display.append({'parameter':k,'japanese':ja,'russian':ru,'occurrences':len(_secs),'sections':_secs})
assert len(memo_display)==56
assert sum(e['occurrences'] for e in memo_display)==64
assert all(s in new_scenes for e in memo_display for s in e['sections'])
for name,data in [('linear_transitions_023',linear23),('day5_menus_023',{'morning':menu23am,'afternoon':menu23pm}),('day5_logic_023',logic23),('day5_coverage_023',coverage23),('day5_journals_023',journals23),('text_reuse_023',reuse23),('day5_random_gate_023',gate23),('day5_night_023',night23record),('memo_display_024',memo_display)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_022':report.pop('new_linear_transitions'),'prior_day4_night':report.pop('day4_night'),'prior_day4_pm_remaining_logic':report.pop('day4_pm_remaining_logic'),'prior_day4_coverage':report.pop('day4_coverage'),'prior_text_reuse_pairs_022':report.pop('text_reuse_pairs_found'),'new_linear_transitions':linear23,'day5_menus':{'morning':menu23am,'afternoon':menu23pm},'day5_logic':logic23,'day5_coverage':coverage23,'day5_journals':journals23,'day5_night':night23record,'day5_random_gate':gate23,'day5_complete':True,'day5_all_alternatives_translated':True,'day5_day6_entry_control':'__prison06_01AM01_intro_CTRL','text_reuse_pairs_found':len(reuse23),'memo_display_localized':True,'memo_display_entries':len(memo_display),'memo_display_replacements':sum(e['occurrences'] for e in memo_display),'memo_display_material':'memo_display_024.json','localized_display_only_sections':sorted(display_only),'display_only_sections_change_only_display_strings':True})
order.append(('chapter','День 5 — утреннее вступление'))
order.append(('note','Общее утро пятого дня. Если тоннель из восьмой камеры уже найден (Flag_P_Tunnel = 1), исходный контроллер по своим условиям уводит игру в мастерскую, и меню не показывается; меню ниже относится к случаю, когда тоннель ещё не подтверждён.'))
order.extend(walk_section(intro23))
order.append(('chapter','День 5 — утренний выбор'))
order.append(('note','Столовая · Камерный корпус · Столярная мастерская. Это альтернативы, а не последовательные встречи: каждая заканчивается переходом к дневному вступлению. Пункт «Столовая» внутри делится по Flag_P_Gonzalez_02, пункт «Столярная мастерская» ведёт в разные сцены в зависимости от флагов Саймона. Удача: +10 в столовой и мастерской, +30 в камерном корпусе; служебный расчёт удачи при проверке не исполняется.'))
order.append(('chapter','День 5 — утренняя ветка: Столовая — вариант после встречи с Гонсалесом'))
order.append(('note','Flag_P_Gonzalez_02 = 1. В игре показывается только один из двух вариантов столовой; ниже приведена альтернатива, а не продолжение.'))
order.extend(walk_section(canon23))
order.append(('chapter','День 5 — утренняя ветка: Столовая — альтернативный вариант'))
order.append(('note','Flag_P_Gonzalez_02 не равен 1. Здесь Джан уже видит, что тоннель занят людьми Гонсалеса, и решает, что козырь всё равно жив.'))
order.extend(walk_section(canoff23))
order.append(('chapter','День 5 — утренняя ветка: Камерный корпус'))
order.append(('note','Вторая альтернатива утреннего меню. В середине сцены, после 43-го исходного блока, вызывается отдельная сцена-воспоминание о Бакши; она приведена здесь же, в порядке вызова, и не является отдельным событием дня.'))
order.extend(walk_section(cell23))
order.append(('chapter','День 5 — утренняя ветка: Столярная мастерская — просьба о Симоне'))
order.append(('note','Flag_P_Simon_01 = 1 и Flag_P_Simon_02 = 0: Джан уже знает о беде старика, но перевод ещё не устроен. Контроллер ставит Flag_P_Simon_02 = 1 и добавляет +10 к удаче. Диалог тот же, что в четвёртый день в варианте с просьбой, и повторяется с теми же голосовыми файлами: обе сцены взаимоисключающие, поэтому аудио не дублируется в одном прохождении.'))
order.extend(walk_section(woodoff23))
order.append(('chapter','День 5 — утренняя ветка: Столярная мастерская — разговор без просьбы'))
order.append(('note','Все остальные комбинации флагов Саймона. Это альтернатива предыдущей сцене, а не её продолжение.'))
order.extend(walk_section(woodon23))
order.append(('chapter','День 5 — день: вступление'))
order.extend(walk_section(introP))
order.append(('chapter','День 5 — дневной выбор'))
order.append(('note','Столовая · Столярная мастерская · Свалка металлолома. Три альтернативы; каждая заканчивается общей ночью пятого дня.'))
order.append(('chapter','День 5 — дневная ветка: Столовая — общая часть'))
order.extend(walk_section(canA))
order.append(('chapter','День 5 — дневная ветка: Столовая — агенты BOI'))
order.append(('note','Продолжение той же ветки. В комнате свиданий Хомер, Ллойд и Джошуа; Джан при этом стоит в коридоре и этого разговора не слышит. Часть сведений здесь — утверждения персонажей, а не подтверждённые факты.'))
order.extend(walk_section(canB))
order.append(('chapter','День 5 — дневная ветка: Столовая — окончание разговора'))
order.append(('note','Непосредственное продолжение предыдущей части. После неё игра переходит к общей ночи пятого дня.'))
order.extend(walk_section(canC))
order.append(('chapter','День 5 — дневная ветка: Столярная мастерская — наблюдение за Бакши, часть 1'))
order.append(('note','Альтернатива дневного меню. Джан ищет годные материалы и видит, как свои же гэдэшники избивают Бакши. Он не вмешивается.'))
order.extend(walk_section(wbA))
order.append(('chapter','День 5 — дневная ветка: Столярная мастерская — часть 2'))
order.append(('note','Продолжение той же сцены: к Бакши подходит старик Саймон. После неё — общая ночь пятого дня.'))
order.extend(walk_section(wbB))
order.append(('chapter','День 5 — дневная ветка: Свалка металлолома'))
order.append(('note','Третья альтернатива дневного меню: Джан просит Джулио и Ивана сделать отмычки. Ветка Джулио в исходнике случайная: при Flag_P_Giulio_01 = 1 она срабатывает сразу, иначе — по случайному значению; флаг инструмента и +10 к удаче ставятся только в сработавшем варианте. Текст от этого не меняется.'))
order.extend(walk_section(scrap))
order.append(('chapter','День 5 — ночь'))
order.append(('note','Общий финал пятого дня после любой из трёх дневных веток; контроллер не изменён и ведёт к началу шестого дня.'))
order.extend(walk_section(night23))

# Release024: the whole of day 6 — morning, both work branches, night and the escape hand-off.
d6='__prison06_'
i6=d6+'01AM01_intro';i6c=i6+'_CTRL'
sa=d6+'01AM02_simon_ep03_01';sb=d6+'01AM02_simon_ep03_02';sc=d6+'01AM02_simon_ep03_03'
cp=d6+'01AM03_checkpoint';cpc=cp+'_CTRL';cps=cpc+'_SUB';cpw=cps+'_wood';cpx=cps+'_scrapyard'
pt=d6+'01AM04_woodwork_ep04_pickingtool';w5=d6+'01AM04_woodwork_ep05'
y4=d6+'01AM05_scrapyard_ep04';y4m=y4+'_MemPart';y5=d6+'01AM05_scrapyard_ep05';y5s=y5+'_CTRL_SUB'
gt=d6+'01AM06_guard_timeover';bt=d6+'01AM99_badend_timeover';cp2=d6+'02_checkpoint_CTRL'
c1=d6+'03Night01_canteen_01';c2=d6+'03Night01_canteen_02';c3=d6+'03Night01_canteen_03';c4=d6+'03Night01_canteen_04'
c5=d6+'03Night01_canteen_05';c5m=c5+'_MemPart'
bob=d6+'03Night01_canteen_06_bob_ep';bobBad=d6+'03Night01_canteen_badend_bob'
sim=[d6+'03Night01_canteen_07_simon_0%d'%i for i in range(1,9)]
sim7m=sim[6]+'_MemPart';sim8s=sim[7]+'_CTRL_SUB'
mo=[d6+'03Night02_morgue0%d'%i for i in range(1,9)]
mo2m=mo[1]+'_MemPart';mo6m=mo[5]+'_MemPart'
bak=d6+'03Night03_baksi';cr5=d6+'03Night99_badend_cr5rinchi'
esc='__prison07_01escape01_CTRL'
keys24={'__'+k for k in NEW024}
assert len(keys24)==40
assert keys24=={i6,sa,sb,sc,cp,pt,w5,y4,y4m,y5,gt,bt,c1,c2,c3,c4,c5m,bob,bobBad,sim7m,bak,cr5,mo2m,mo6m}|set(sim)|set(mo)
all_d6={k for k,(a,z) in points.items() if k.startswith(d6) and pattern.search(orig[a:z].decode())}
assert all_d6==keys24
assert not (all_d6 & {k for k in new_scenes if k.startswith('__prison0') and k not in keys24})
def blocks24(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks24(k) for k in keys24)==1550
assert sum(len(translations[k]) for k in keys24)==1550
assert sum(sum(map(len,translations[k])) for k in keys24)==2451
assert sum(1 for s in scene_stats if s['scene'] in keys24)==40
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys24)==359
assert sum(s['added_unvoiced_pages'] for s in scene_stats if s['scene'] in keys24)==901
def source_commands24(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
def debug24(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
qsim={'query':[{'value':1,'name':'Flag_P_Simon_02','exp':'=='}],'type':'or'}
qtool={'query':[{'value':1,'name':'Flag_P_Tool_01','exp':'=='}],'type':'or'}
qbaxy={'query':[{'value':1,'name':'Flag_P_Baxy_01','exp':'=='}],'type':'or'}
qcp={'query':[{'value':'1','name':'Flag_P_Tool_01','exp':'=='},{'value':'1','name':'Flag_P_Baxy_01','exp':'=='}],'type':'or'}
qready={'query':[{'value':'1','name':'Flag_P_Tool_02','exp':'=='},{'value':'1','name':'Flag_P_Simon_02','exp':'=='},{'value':'1','name':'Flag_P_Tunnel','exp':'=='}],'type':'and'}
qplain={'query':[{'value':'0','name':'Flag_P_Bob','exp':'=='},{'value':'0','name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'and'}
qbob={'query':[{'value':'0','name':'Flag_P_Bob','exp':'=='},{'value':'1','name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'and'}
qmorgue={'query':[{'value':'0','name':'Flag_P_Gonzalez_01','exp':'=='},{'value':'0','name':'Flag_P_Gonzalez_02','exp':'=='}],'type':'and'}
qlynch={'query':[{'value':1,'name':'Flag_P_Lynch_01','exp':'=='}],'type':'or'}
def chain24(key,nxt):return [debug24(key),('call',{'clearAfter':False,'id':key}),('call',{'clearAfter':True,'id':nxt})]
expect24={}
expect24[i6c]=[debug24(i6),('call',{'clearAfter':False,'id':i6}),('if',qsim),
 ('call',{'id':sa+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':cpc,'clearAfter':True}),('endif',{})]
expect24[sa+'_CTRL']=chain24(sa,sb+'_CTRL');expect24[sb+'_CTRL']=chain24(sb,sc+'_CTRL');expect24[sc+'_CTRL']=chain24(sc,cpc)
expect24[cpc]=[debug24(cp),('if',qcp),('call',{'id':cps,'clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':gt+'_CTRL'}),('endif',{})]
expect24[cps]=[('call',{'clearAfter':False,'id':cp}),('select',{}),
 ('selectlabel',{'label':'木工作業場','call':cpw}),('selectlabel',{'label':'スクラップ置場','call':cpx}),('endselect',{})]
expect24[cpw]=[('if',qtool),('call',{'id':pt+'_CTRL','clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':w5+'_CTRL'}),('endif',{})]
expect24[cpx]=[('if',qbaxy),('call',{'id':y4+'_CTRL','clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':y5+'_CTRL'}),('endif',{})]
expect24[pt+'_CTRL']=[debug24(pt),('params',{'randomFlg':False,'parameter':{'Flag_P_Tool_02':'=1'},'global':False}),
 ('call',{'clearAfter':False,'id':pt}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),
 ('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':cp2})]
expect24[w5+'_CTRL']=chain24(w5,cp2);expect24[y4+'_CTRL']=chain24(y4,cp2)
expect24[y5+'_CTRL']=[debug24(y5),('call',{'clearAfter':False,'id':y5}),('if',qtool),
 ('call',{'id':y5s,'clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':cp2}),('endif',{})]
expect24[y5s]=[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',{'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}),
 ('call',{'id':pt+'_CTRL','clearAfter':True}),('else',{}),('call',{'clearAfter':True,'id':cp2}),('endif',{})]
expect24[gt+'_CTRL']=chain24(gt,bt+'_CTRL')
expect24[bt+'_CTRL']=chain24(bt,'__GameOver')
expect24[cp2]=[('params',{'randomFlg':False,'parameter':{'DebugIDView':'prison06_02_checkpoint'},'global':False}),
 ('call',{'clearAfter':False,'id':'__prison06_02_checkpoint'}),('if',qready),
 ('call',{'clearAfter':True,'id':c1+'_CTRL'}),('else',{}),('call',{'clearAfter':True,'id':bt+'_CTRL'}),('endif',{})]
for a,b in [(c1,c2),(c2,c3),(c3,c4)]:expect24[a+'_CTRL']=chain24(a,b+'_CTRL')
expect24[c4+'_CTRL']=chain24(c4,c5+'_CTRL')
expect24[c5+'_CTRL']=[debug24(c5),('call',{'clearAfter':False,'id':c5}),('if',qplain),
 ('call',{'clearAfter':True,'id':sim[0]+'_CTRL'}),('endif',{}),('if',qbob),
 ('call',{'clearAfter':True,'id':bob+'_CTRL'}),('else',{}),('call',{'clearAfter':True,'id':bobBad+'_CTRL'}),('endif',{})]
expect24[bob+'_CTRL']=chain24(bob,sim[0]+'_CTRL')
expect24[bobBad+'_CTRL']=chain24(bobBad,'__GameOver')
for i in range(7):expect24[sim[i]+'_CTRL']=chain24(sim[i],sim[i+1]+'_CTRL')
expect24[sim[7]+'_CTRL']=[debug24(sim[7]),('call',{'clearAfter':False,'id':sim[7]}),('if',qmorgue),
 ('call',{'clearAfter':True,'id':mo[0]+'_CTRL'}),('else',{}),('call',{'clearAfter':True,'id':sim8s}),('endif',{})]
expect24[sim8s]=[('if',qlynch),('call',{'id':mo[0]+'_CTRL','clearAfter':True}),('else',{}),
 ('call',{'clearAfter':True,'id':cr5+'_CTRL'}),('endif',{})]
for i in range(7):expect24[mo[i]+'_CTRL']=chain24(mo[i],mo[i+1]+'_CTRL')
expect24[mo[7]+'_CTRL']=chain24(mo[7],bak+'_CTRL')
expect24[bak+'_CTRL']=chain24(bak,esc)
expect24[cr5+'_CTRL']=chain24(cr5,'__GameOver')
for key,expected in expect24.items():
 assert key in points,key
 assert source_commands24(key)==expected,(key,source_commands24(key))
 # Only the checkpoint menu is a localized section; every other controller is unchanged bytes.
 if key!=cps:assert key not in new_scenes,key
# Bodies hold no text inside conditionals and no control commands beyond the known ones.
for key in sorted(keys24):
 a,z=points[key];text=orig[a:z].decode();depth=0;prev=''
 for line in text.splitlines():
  if line.startswith('\t'):
   if not prev.startswith('\t') and depth>0:raise AssertionError((key,'text inside conditional'))
  elif line.startswith('@@if'):depth+=1
  elif line.startswith('@@endif'):depth-=1
  prev=line
 assert depth==0
body24={}
for key in sorted(keys24|{c5}):
 a,z=points[key];text=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body24[key]=ev
assert body24[i6]==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'DayPrison':'６日目／'},'global':False}}]
assert body24[cp]==[{'after_source_block':1,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
memo_ev=[e for e in body24[pt] if e['command']=='params' and any(p.startswith('Memo_') for p in e['data'].get('parameter',{}))]
assert len(memo_ev)==1 and memo_ev[0]['after_source_block']==30
mname=list(memo_ev[0]['data']['parameter'])[0];mja=list(memo_ev[0]['data']['parameter'].values())[0]
assert mname=='Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool'
assert mja=='‐${DayPrison}${ActionPrison}木工作業場：針金を入手'
assert DISPLAY[(mname,mja)]=='‐${DayPrison}${ActionPrison}Столярная мастерская: проволока добыта'
journals24=[{'section':pt,'after_source_block':30,'parameter':mname,'japanese_value':mja,
 'russian_value':DISPLAY[(mname,mja)],'text_moved_into_russian':True}]
assert [(e['after_source_block'],e['command']) for e in body24[y4]]==[(100,'params'),(100,'call')]
assert body24[y4][1]['data']=={'clearAfter':False,'id':y4m}
assert [(e['after_source_block'],e['command']) for e in body24[y4m]]==[(0,'if'),(0,'else'),(0,'endif'),(21,'if'),(21,'else'),(21,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[c5]]==[(0,'params'),(0,'call')]
assert body24[c5][1]['data']=={'clearAfter':False,'id':c5m}
assert [(e['after_source_block'],e['command']) for e in body24[c5m]]==[(0,'if'),(0,'else'),(0,'endif'),(14,'if'),(14,'else'),(14,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[sim[6]]]==[(0,'params'),(6,'params'),(6,'call')]
assert body24[sim[6]][2]['data']=={'clearAfter':False,'id':sim7m}
assert [(e['after_source_block'],e['command']) for e in body24[sim7m]]==[(0,'if'),(0,'else'),(0,'endif'),(22,'if'),(22,'else'),(22,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[mo[1]]]==[(0,'params'),(0,'call')]
assert body24[mo[1]][1]['data']=={'clearAfter':False,'id':mo2m}
# morgue02_MemPart carries only the closing mode triple; the others bracket the body twice.
assert [(e['after_source_block'],e['command']) for e in body24[mo2m]]==[(34,'if'),(34,'else'),(34,'endif')]
assert [(e['after_source_block'],e['command']) for e in body24[mo[5]]]==[(0,'params'),(0,'call')]
assert body24[mo[5]][1]['data']=={'clearAfter':False,'id':mo6m}
assert [(e['after_source_block'],e['command']) for e in body24[mo6m]]==[(0,'if'),(0,'else'),(0,'endif'),(40,'if'),(40,'else'),(40,'endif')]
_known={i6,cp,pt,y4,y4m,c5m,sim[6],sim7m,mo[1],mo2m,mo[5],mo6m}
assert all(body24[k]==[] for k in keys24-_known)
assert all(e['data']['parameter']['StandardPlay']=='=1' for k in (y4,c5,sim[6],mo[1],mo[5]) for e in body24[k] if e['command']=='params')
assert '__LuckyProcess' not in new_scenes
# The checkpoint menu is localized; its targets and order are untouched.
menu24={'section':cps,'shown_only_when_tool_or_baxy_known':True,'choices':[
 {'ja':'木工作業場','ru':'Столярная мастерская','call':cpw,'condition':qtool,'variants':[pt,w5]},
 {'ja':'スクラップ置場','ru':'Свалка металлолома','call':cpx,'condition':qbaxy,'variants':[y4,y5]}],
 'both_choices_end_in_the_afternoon_checkpoint':True,'tool_route_may_repeat_after_scrapyard':True}
assert [d for c,d in get_commands(new_scenes[cps]) if c=='selectlabel']==[{'label':label,'call':call} for label,call in [('Столярная мастерская',cpw),('Свалка металлолома',cpx)]]
assert [d for c,d in get_commands(new_scenes[cps]) if c=='select']==[{}]
assert [d for c,d in get_commands(new_scenes[cps]) if c=='call']==[{'clearAfter':False,'id':cp}]
assert all(x['branch_translated_035'] for x in ui_choices if x['section']==cps)
gate24={'section':y5s,'random_parameter':{'Xaicologic':'=8'},'condition':{'value':'3','name':'Xaicologic','exp':'<='},
 'then_call':pt+'_CTRL','other_branch':cp2,'affects_text':False,'rng_distribution_not_assumed':True,
 'flag_set_only_in_the_tool_branch':'Flag_P_Tool_02','no_loop_without_the_gate':True}
morning_keys=[i6,sa,sb,sc,cp,pt,w5,y4,y4m,y5,gt,bt]
night_keys=sorted(keys24-set(morning_keys))
assert sum(blocks24(k) for k in morning_keys)==472
assert sum(blocks24(k) for k in night_keys)==1078
assert set(night_keys)=={c1,c2,c3,c4,c5m,bob,bobBad,sim7m,bak,cr5,mo2m,mo6m}|set(sim)|set(mo)
coverage24={'prefix':d6,'text_sections':sorted(all_d6),'source_blocks':1550,'morning_blocks':472,'night_blocks':1078,
 'all_text_sections_translated':True,'day6_complete':True,'includes_all_alternatives':True,'day6_bad_ends':[bt,bobBad,cr5],
 'next_control':esc}
night24={'sections':len(night_keys),'source_blocks':1078,'screens':sum(sum(map(len,translations[k])) for k in night_keys),
 'voiced_blocks':sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in night_keys),'next_control':esc,
 'all_night_branches_translated':True,'bad_ends_included':[bobBad,cr5],'early_bad_end':bt}
assert night24['screens']==2451-sum(sum(map(len,translations[k])) for k in morning_keys)
linear24=[{'scene':s,'next_control':n,'control_unchanged':True} for s,n in [
 (i6,cpc),(sa,sb+'_CTRL'),(sb,sc+'_CTRL'),(sc,cpc),(cp,cps),(pt,cp2),(w5,cp2),(y4,cp2),(y5,y5s),
 (gt,bt+'_CTRL'),(bt,'__GameOver'),(c1,c2+'_CTRL'),(c2,c3+'_CTRL'),(c3,c4+'_CTRL'),(c4,c5+'_CTRL'),
 (bob,sim[0]+'_CTRL'),(bobBad,'__GameOver'),(sim[7],sim8s),
 (mo[7],bak+'_CTRL'),(bak,esc),(cr5,'__GameOver')]]
controllers24={k:[{'command':c,'data':d} for c,d in source_commands24(k)] for k in expect24 if k!=cps}
logic24={'controllers':controllers24,'body_control_events':body24,'checkpoint_menu':menu24,'journals':journals24,
 'scrapyard_random_gate':gate24,'day6_entry_control':i6c,'day7_entry_control':esc,
 'luck_helper_not_executed':True,'luck_calls_not_combined':True,'all_text_sections_translated':True}
# One cross-build reuse pair: the canteen prisoner's greeting is prologue text.
reuse24=[]
for si,oi in [(5,11)]:
 assert re.sub(r'\s','',lookup[(pt,si)][4])==re.sub(r'\s','',lookup[('__prison00_prologue04',oi)][4]),(si,oi)
 assert translations[pt][si-1]==translations['__prison00_prologue04'][oi-1],(si,oi)
 assert lookup[(pt,si)][3]==lookup[('__prison00_prologue04',oi)][3],(si,oi)
 reuse24.append({'scene':pt[2:],'source_block':si,'matches_scene':'prison00_prologue04','matches_block':oi})
assert len(reuse24)==1
for name,data in [('linear_transitions_024',linear24),('day6_menus_024',{'checkpoint':menu24}),
 ('day6_logic_024',logic24),('day6_coverage_024',coverage24),('day6_journals_024',journals24),
 ('text_reuse_024',reuse24),('day6_random_gate_024',gate24),('day6_night_024',night24)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_023':report.pop('new_linear_transitions'),
 'prior_day5_menus':report.pop('day5_menus'),'prior_day5_logic':report.pop('day5_logic'),
 'prior_day5_coverage':report.pop('day5_coverage'),'prior_day5_journals':report.pop('day5_journals'),
 'prior_day5_night':report.pop('day5_night'),'prior_day5_random_gate':report.pop('day5_random_gate'),
 'prior_text_reuse_pairs_023':report.pop('text_reuse_pairs_found'),
 'new_linear_transitions':linear24,'day6_menus':{'checkpoint':menu24},'day6_logic':logic24,
 'day6_coverage':coverage24,'day6_journals':journals24,'day6_night':night24,'day6_random_gate':gate24,
 'day6_complete':True,'day6_all_alternatives_translated':True,'day6_day7_entry_control':esc,
 'text_reuse_pairs_found':len(reuse24),'text_reuse_material':'text_reuse_024.json'})
order.append(('chapter','День 6 — утреннее вступление'))
order.append(('note','Общее утро шестого дня: сирена, коридор, умывальник. Метка дня в журнале теперь русская («День 6 /»).'))
order.extend(walk_section(i6))
order.append(('chapter','День 6 — утро: старик Саймон'))
order.append(('note','Сцена показывается только при Flag_P_Simon_02 = 1, то есть когда переброска Саймона в мастерскую уже устроена. При другом значении флага игра сразу переходит к проверке ниже; это альтернатива, а не пропущенное продолжение.'))
for k in (sa,sb,sc):order.extend(walk_section(k))
order.append(('chapter','День 6 — проверка и выбор работы'))
order.append(('note','Контрольная реплика и меню «Столярная мастерская» / «Свалка металлолома». Меню появляется, только если у Джана уже есть либо инструмент (Flag_P_Tool_01), либо сведения Бакши (Flag_P_Baxy_01); иначе исходный контроллер сразу уводит к досрочному концу «время вышло». Это проверка флагов, а не выбор игрока.'))
order.extend(walk_section(cp))
order.append(('chapter','День 6 — ветка: Столярная мастерская — инструмент от Джулио'))
order.append(('note','Flag_P_Tool_01 = 1. Джан получает от Джулио булавки, спрятанные в сигаретах; контроллер ставит Flag_P_Tool_02 = 1 и +10 к удаче. Журнал получает запись «Столярная мастерская: проволока добыта».'))
order.extend(walk_section(pt))
order.append(('chapter','День 6 — ветка: Столярная мастерская — без инструмента'))
order.append(('note','Flag_P_Tool_01 не равен 1: мастерская пуста, и Джан уходит ни с чем. Альтернатива предыдущей сцене, а не её продолжение.'))
order.extend(walk_section(w5))
order.append(('chapter','День 6 — ветка: Свалка металлолома — вместе с Бакши'))
order.append(('note','Flag_P_Baxy_01 = 1. Самая длинная сцена дня: свалка, драка и добытая арматура. Внутри, после 100-го исходного блока, вызывается отдельная сцена-воспоминание о Бакши; она приведена здесь же, в порядке вызова.'))
order.extend(walk_section(y4))
order.append(('chapter','День 6 — ветка: Свалка металлолома — без Бакши'))
order.append(('note','Flag_P_Baxy_01 не равен 1. Альтернатива предыдущей ветке. Если при этом инструмент уже есть, исходный контроллер бросает случайное значение (Xaicologic = 8, порог <= 3) и при удаче отправляет Джана в мастерскую за булавками. Текст от случайного выбора не зависит, распределение вероятности не подразумевается.'))
order.extend(walk_section(y5))
order.append(('chapter','День 6 — досрочный конец: время вышло'))
order.append(('note','Ни инструмента, ни сведений Бакши: Джан тянет до вечера, и его накрывает проверка. Общий плохой конец для обоих рабочих меню, а не отдельная ветка.'))
order.extend(walk_section(gt));order.extend(walk_section(bt))
order.append(('chapter','День 6 — ночь: столовая, части 1–4'))
order.append(('note','Общая ночь после любой рабочей ветки. Гэдэшники в столовой ждут сигнала; часы спрятаны за фальшивым нёбом.'))
for k in (c1,c2,c3,c4):order.extend(walk_section(k))
order.append(('chapter','День 6 — ночь: столовая, воспоминание'))
order.append(('note','Вложенная сцена в обоих режимах воспроизведения; текст одинаков, служебный флаг StandardPlay не менялся.'))
order.extend(walk_section(c5))
order.append(('chapter','День 6 — ночь: Боб'))
order.append(('note','Только при Flag_P_Bob = 0 и Flag_P_Gonzalez_01 = 1: Боб зовёт Джана с собой. После этого разговора игра всё равно показывает сцену с Саймоном ниже.'))
order.extend(walk_section(bob))
order.append(('chapter','День 6 — ночь: плохой конец — Боб'))
order.append(('note','Flag_P_Bob не равен 0. Альтернатива предыдущему разговору: Боб раскрывает Джана, и всё кончается в углу столовой.'))
order.extend(walk_section(bobBad))
order.append(('chapter','День 6 — ночь: старик Саймон, части 1–8'))
order.append(('note','Сцена идёт после столовой и при Flag_P_Gonzalez_01 = 0, и после разговора с Бобом. Седьмая часть вызывает вложенное воспоминание; восьмая проверяет флаги Гонсалеса и готовности тоннеля.'))
for k in sim:order.extend(walk_section(k))
order.append(('chapter','День 6 — ночь: морг, части 1–8'))
order.append(('note','Если Flag_P_Gonzalez_01 и Flag_P_Gonzalez_02 равны 0, Джан попадает в морг сразу; иначе только при Flag_P_Lynch_01 = 1, а при нуле — в плохой конец CR:5 ниже. Первая часть морга — продолжение пути, дальше Джан находит тело Саймона, убивает двух надзирателей за золотые зубы и уходит в форме.'))
for k in mo:order.extend(walk_section(k))
order.append(('chapter','День 6 — ночь: плохой конец — расправа CR:5'))
order.append(('note','Flag_P_Lynch_01 не равен 1 при ненулевом флаге Гонсалеса: Джана вталкивают в камеру CR:5 и убивают. Это альтернатива моргу, а не его продолжение.'))
order.extend(walk_section(cr5))
order.append(('chapter','День 6 — ночь: камерный корпус GD'))
order.append(('note','Общий финал шестого дня после морга. Контроллер не изменён и ведёт к побегу седьмого дня.'))
order.extend(walk_section(bak))

# Release025: the whole of day 7 — the escape — and the first four afterstory scenes.
e=lambda n:'__prison07_01escape%02d'%n
em=lambda n:e(n)+'_MemPart'
bad='__prison07_01escape99_badend_hit'
a=lambda n:'__as01_bernardo_%03d'%n
keys25={'__'+k for k in NEW025}
assert len(keys25)==40
all_d7={k for k,(aa,zz) in points.items() if k.startswith('__prison07_') and pattern.search(orig[aa:zz].decode())}
assert all_d7=={k for k in keys25 if k.startswith('__prison07_')}
assert all(len(translations[k])>0 for k in keys25)
def blocks25(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks25(k) for k in keys25)==1429
assert sum(len(translations[k]) for k in keys25)==1429
assert sum(sum(map(len,translations[k])) for k in keys25)==2736
assert sum(1 for s in scene_stats if s['scene'] in keys25)==40
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys25)==598
def source_commands25(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def debug25(k):return ('params',{'randomFlg':False,'parameter':{'DebugIDView':k[2:]},'global':False})
def debuga25(k):return ('params',{'parameter':{'DebugIDView':k[2:]},'global':False})
def chain25(key,nxt):return [debug25(key),('call',{'clearAfter':False,'id':key}),('call',{'clearAfter':True,'id':nxt})]
def chaina25(key,nxt):return [debuga25(key),('call',{'clearAfter':False,'id':key}),('call',{'clearAfter':True,'id':nxt})]
qB1={'query':[{'value':1,'name':'Flag_P_Baxy_01','exp':'=='}],'type':'or'}
qB2={'query':[{'value':1,'name':'Flag_P_Baxy_02','exp':'=='}],'type':'or'}
qX3={'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}
expect25={}
for n in range(1,31):
 if n==22:continue
 expect25[e(n)+'_CTRL']=chain25(e(n),e(n+1)+'_CTRL' if n<30 else '__prison99_clear_CTRL')
expect25[e(22)+'_CTRL']=[debug25(e(22)),('call',{'clearAfter':False,'id':e(22)}),
 ('if',qB1),('call',{'id':e(23)+'_CTRL','clearAfter':True}),('else',{}),
 ('call',{'id':e(22)+'_CTRL_SUB','clearAfter':True}),('endif',{})]
expect25[e(22)+'_CTRL_SUB']=[('if',qB2),('call',{'id':e(22)+'_CTRL_SUB02','clearAfter':True}),
 ('else',{}),('call',{'id':bad+'_CTRL','clearAfter':True}),('endif',{})]
expect25[e(22)+'_CTRL_SUB02']=[('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}),
 ('if',qX3),('call',{'id':e(23)+'_CTRL','clearAfter':True}),('else',{}),
 ('call',{'id':bad+'_CTRL','clearAfter':True}),('endif',{})]
expect25[bad+'_CTRL']=[debug25(bad),('call',{'clearAfter':False,'id':bad}),('call',{'clearAfter':True,'id':'__GameOver'})]
expect25[a(1)+'_CTRL']=[('params',{'parameter':{'RouteName':'ベルナルド：アフター'},'global':False}),debuga25(a(1)),
 ('call',{'clearAfter':False,'id':a(1)}),('call',{'clearAfter':True,'id':a(2)+'_CTRL'})]
for n in range(2,5):expect25[a(n)+'_CTRL']=chaina25(a(n),a(n+1)+'_CTRL')
assert len(expect25)==37,len(expect25)
for key,expected in expect25.items():
 assert key in points,key
 assert source_commands25(key)==expected,(key,source_commands25(key))
 assert key not in new_scenes,key
# Bodies: only the five MemPart hosts carry control events; as01 bodies carry none.
body25={}
for key in sorted(keys25):
 aa,zz=points[key];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body25[key]=ev
stdif={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hosts={e(4):16,e(10):0,e(14):25,e(21):19,e(23):0}
mpos={em(4):33,em(10):29,em(14):22,em(21):13,em(23):22}
for k,pos in hosts.items():
 assert [(x['after_source_block'],x['command']) for x in body25[k]]==[(pos,'params'),(pos,'call')],k
 assert body25[k][0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
 assert body25[k][1]['data']=={'clearAfter':False,'id':k+'_MemPart'}
for k,pos in mpos.items():
 assert [(x['after_source_block'],x['command']) for x in body25[k]]==[(0,'if'),(0,'else'),(0,'endif'),(pos,'if'),(pos,'else'),(pos,'endif')],k
 assert all(x['data']==stdif for x in body25[k] if x['command']=='if')
assert all(body25[k]==[] for k in keys25-set(hosts)-set(mpos))
# Reading order follows the controller chain; MemParts sit at their call position.
order.append(('chapter','День 7 — побег: вступление'))
order.append(('note','Общее начало седьмого дня: Джошуа и Ллойд выводят Джана из камеры, отряд собирается у ворот, начинается бунт. Ветвей и флагов здесь нет — сцены идут подряд.'))
for k in (e(1),e(2),e(3)):order.extend(walk_section(k))
order.append(('chapter','День 7 — бунт'))
order.append(('note','Тюремный бунт: пожарная тревога, заложники, первые потери. После 16-го блока четвёртой сцены вызывается вложенное воспоминание; служебный флаг StandardPlay не менялся, обе части воспроизведения текстом не расходятся.'))
for k in (e(4),e(5),e(6),e(7),e(8),e(9)):order.extend(walk_section(k))
order.append(('chapter','День 7 — огонь и выезд'))
order.append(('note','Пожар в мастерской, огнетушители и грузовик у ворот. В десятой и четырнадцатой сценах воспоминание вызывается в начале и в середине тела сцены соответственно — порядок блоков следует позиции вызова, а не файлу.'))
for k in (e(10),e(11),e(12),e(13),e(14),e(15),e(16)):order.extend(walk_section(k))
order.append(('chapter','День 7 — штурм'))
order.append(('note','Банда Рокуэлла атакует корпус: драка, обвал, отступление к тоннелю. Итальянские междометия Cazzo и Cavolo оставлены по-итальянски.'))
for k in (e(17),e(18),e(19),e(20)):order.extend(walk_section(k))
order.append(('chapter','День 7 — решение Бакши'))
order.append(('note','Бакши держит крышу обрушенного тоннеля, пока товарищи уходят. После 22-й сцены контроллер ветвится по флагам Бакши: при Flag_P_Baxy_01 = 1 путь идёт дальше; иначе ветка через Flag_P_Baxy_02 и случайное значение (Xaicologic = 8, порог <= 3) ведёт либо к продолжению, либо к плохому концу ниже. Распределение вероятности не подразумевается.'))
order.extend(walk_section(e(21)))
order.extend(walk_section(e(22)))
order.append(('chapter','День 7 — плохой конец: у выхода'))
order.append(('note','Альтернатива продолжению: при ненулевых флагах Бакши, ведущих мимо тоннеля, Джана расстреливают у выхода. Это плохой конец, а не пропущенная сцена пути.'))
order.extend(walk_section(bad))
order.append(('chapter','День 7 — тоннель'))
order.append(('note','Путь к свободе: обвалы, задержавшиеся товарищи, выход на поверхность. В двадцать третьей сцене воспоминание вызывается до первого блока тела.'))
for k in (e(23),e(24),e(25),e(26),e(27)):order.extend(walk_section(k))
order.append(('chapter','День 7 — выход'))
order.append(('note','Финал побега: обвал тоннеля, вынос раненого, выход к свету. Контроллер следующей сцены (__prison99_clear_CTRL) не изменён и в этой сборке не приведён.'))
for k in (e(28),e(29),e(30)):order.extend(walk_section(k))
order.append(('chapter','Эпилог Бернардо — сцена 001'))
order.append(('note','Октябрь 1933 года, после истории побега: Джан приносит бумаги Бернардо в комнату связи. Начало послеигрового эпилога; читается после дня 7.'))
order.extend(walk_section(a(1)))
order.append(('chapter','Эпилог Бернардо — сцена 002'))
order.append(('note','Телефонные звонки: Иван на патруле, Джулио и Алессандро возвращаются из Нью-Йорка, Лукино напоминает про четверг. Итальянская вставка Лукино сохранена.'))
order.extend(walk_section(a(2)))
order.append(('chapter','Эпилог Бернардо — сцена 003'))
order.append(('note','Джан выбирает наряд и строит планы на вечер — бытовая сцена без ветвлений.'))
order.extend(walk_section(a(3)))
order.append(('chapter','Эпилог Бернардо — сцена 004'))
order.append(('note','Четверг: ужин у Алессандро. Папа непосредственно режет ростбиф, Джан распределяет куски, Ивану достаются окорочка — шутка про мальчика из трущоб с трубой.'))
order.extend(walk_section(a(4)))

# Release026: afterstory scenes 005-025 — the hunt for Ernesto and the fall of Capone.
keys26={'__'+k for k in NEW026}
assert len(keys26)==21
assert all(len(translations[k])>0 for k in keys26)
def blocks26(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks26(k) for k in keys26)==1013
assert sum(len(translations[k]) for k in keys26)==1013
assert sum(sum(map(len,translations[k])) for k in keys26)==1107
assert sum(1 for s in scene_stats if s['scene'] in keys26)==21
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys26)==497
def source_commands26(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
# Controllers: every afterstory controller is the uniform debug+call chain.
expect26={}
for n in range(5,26):expect26[a(n)+'_CTRL']=chaina25(a(n),a(n+1)+'_CTRL')
assert len(expect26)==21,len(expect26)
for key,expected in expect26.items():
 assert key in points,key
 assert source_commands26(key)==expected,(key,source_commands26(key))
 assert key not in new_scenes,key
assert a(26)+'_CTRL' in points
assert source_commands26(a(26)+'_CTRL')==chaina25(a(26),a(27)+'_CTRL')
# Bodies: no params/if/call/select events anywhere in scenes 005-025.
body26={}
for key in sorted(keys26):
 aa,zz=points[key];text=orig[aa:zz].decode()
 body26[key]=[{'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1]}
  for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text)]
assert all(v==[] for v in body26.values())
order.append(('chapter','Эпилог Бернардо — сцена 005: побег'))
order.append(('note','Выход из тюрьмы: вечеринка у ворот, погоня в горах, переход через хребет к дому смотрителя. Начало послеигрового сюжета охоты на Эрнесто.'))
order.extend(walk_section(a(5)))
order.append(('chapter','Эпилог Бернардо — сцена 006: преследование'))
order.append(('note','Охота на даче: пастухи, повар-наблюдатель и наёмники Эрнесто. Бернардо и Иван уходят к своим; солдаты получают приказ зачищать следы.'))
order.extend(walk_section(a(6)))
order.append(('chapter','Эпилог Бернардо — сцена 007: совет Капоне'))
order.append(('note','Совет правления: Эрнесто объявлен враждебным активом, Бернардо — главный агент по его поимке. Условное ветвление по тексту сцены не требуется.'))
order.extend(walk_section(a(7)))
order.append(('chapter','Эпилог Бернардо — сцена 008: пастух'))
order.append(('note','Пастух заходит следом к дому смотрителя; Бернардо уходит к Ивану на встречу с Капоне.'))
order.extend(walk_section(a(8)))
order.append(('chapter','Эпилог Бернардо — сцена 009: крыша'))
order.append(('note','Крыша дома: повар оказался заговорщиком, Эльвин отчитывает солдат за потерянный след.'))
order.extend(walk_section(a(9)))
order.append(('chapter','Эпилог Бернардо — сцена 010: Настасья'))
order.append(('note','Настасья идёт по следу Бернардо; солдаты Эрнесто прибывают на место. Сцена без ветвлений.'))
order.extend(walk_section(a(10)))
order.append(('chapter','Эпилог Бернардо — сцена 011: свидание'))
order.append(('note','Свидание Бернардо и Лукино: CR:5 перехватывает Эрнесто, Капоне остаётся у власти. Итальянские вставки отсутствуют.'))
order.extend(walk_section(a(11)))
order.append(('chapter','Эпилог Бернардо — сцена 012: вилла'))
order.append(('note','Вилла Коза Ностры: план убийства Капоне. «Коза Ностра» оставлено кириллицей как устойчивое название.'))
order.extend(walk_section(a(12)))
order.append(('chapter','Эпилог Бернардо — сцена 013: дом доктора'))
order.append(('note','Дом доктора: бармен-наблюдатель, подброшенные улики и отравленный напиток.'))
order.extend(walk_section(a(13)))
order.append(('chapter','Эпилог Бернардо — сцена 014: нападение'))
order.append(('note','Нападение на дом: Казначейство врывается в бункер, Эрнесто выходит наверх. Термин Казначейство соответствует принятому переводу названия Казначейства.'))
order.extend(walk_section(a(14)))
order.append(('chapter','Эпилог Бернардо — сцена 015: бой в подвале'))
order.append(('note','Бой в подвале: Дзанни и солдаты Эрнесто против охраны. Сцена без ветвлений.'))
order.extend(walk_section(a(15)))
order.append(('chapter','Эпилог Бернардо — сцена 016: дорога домой'))
order.append(('note','Дорога домой: Капоне отстранён от власти, Лукино ранен. Бернардо возвращается в тюрьму.'))
order.extend(walk_section(a(16)))
order.append(('chapter','Эпилог Бернардо — сцена 017: путь Эрнесто'))
order.append(('note','Эрнесто идёт к тюрьме Мэдисон через ограбленный банк; солдаты получают приказ не трогать тело.'))
order.extend(walk_section(a(17)))
order.append(('chapter','Эпилог Бернардо — сцена 018: письмо Ивана'))
order.append(('note','Письмо Ивана: снайперы Казначейства у стен тюрьмы, Иван ранен. Сцена без ветвлений.'))
order.extend(walk_section(a(18)))
order.append(('chapter','Эпилог Бернардо — сцена 019: диверсия'))
order.append(('note','Диверсия в тюрьме: Бернардо устраивает потасовку, Эрнесто врывается в отсек. Служебные флаги ActionPrison не менялись — порядок блоков следует файлу.'))
order.extend(walk_section(a(19)))
order.append(('chapter','Эпилог Бернардо — сцена 020: визит'))
order.append(('note','Эрнесто в отсеке Бернардо: визит, допрос, память о Капоне и Бруксе. Сцена без ветвлений.'))
order.extend(walk_section(a(20)))
order.append(('chapter','Эпилог Бернардо — сцена 021: плац'))
order.append(('note','Разборка на плацу: Эрнесто разоблачён как убийца Капоне, толпа требует крови.'))
order.extend(walk_section(a(21)))
order.append(('chapter','Эпилог Бернардо — сцена 022: бой у ограды'))
order.append(('note','Лукино против Эрнесто: бой у ограды, вмешательство Бернардо и Джана. Итальянская ругань оставлена по-итальянски.'))
order.extend(walk_section(a(22)))
order.append(('chapter','Эпилог Бернардо — сцена 023: выстрел'))
order.append(('note','Выстрел в Эрнесто: Капоне наверху с винтовкой, раненый умирает в снегу.'))
order.extend(walk_section(a(23)))
order.append(('chapter','Эпилог Бернардо — сцена 024: разговор'))
order.append(('note','Разговор с Эрнесто: смерть Капоне по радио, омерта и кодекс Коза Ностры. Служебные флаги ActionPrison не менялись.'))
order.extend(walk_section(a(24)))
order.append(('chapter','Эпилог Бернардо — сцена 025: расстрел'))
order.append(('note','Расстрел Эрнесто: Казначейство отступает, Бернардо остаётся в тюрьме. Финал переведённой части эпилога.'))
order.extend(walk_section(a(25)))

# Release027: afterstory scenes 026-049 — the end of Bernardo's epilogue.
keys27={'__'+k for k in NEW027}
assert len(keys27)==26
assert all(len(translations[k])>0 for k in keys27)
def blocks27(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks27(k) for k in keys27)==957
assert sum(len(translations[k]) for k in keys27)==957
assert sum(sum(map(len,translations[k])) for k in keys27)==1020
assert sum(1 for s in scene_stats if s['scene'] in keys27)==26
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys27)==459
def source_commands27(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
R27=['as01_bernardo_%03d'%i for i in range(26,42)]+['as01_bernardo_042','as01_bernardo_042_A_MemPart','as01_bernardo_042_B_MemPart']+['as01_bernardo_%03d'%i for i in range(43,49)]+['as01_bernardo_049_MemPart']
assert R27==NEW027
C27=['as01_bernardo_%03d'%i for i in range(26,49)]
assert len(C27)==23
expect27={}
for x,y in zip(C27,C27[1:]):expect27['__'+x+'_CTRL']=chaina25('__'+x,'__'+y+'_CTRL')
expect27['__as01_bernardo_048_CTRL']=chaina25('__as01_bernardo_048','__as01_bernardo_049_CTRL')
expect27['__as01_bernardo_049_CTRL']=chaina25('__as01_bernardo_049','__as01_bernardo_END_CTRL')
assert len(expect27)==24,len(expect27)
for key,expected in expect27.items():
 assert key in points,key
 assert source_commands27(key)==expected,(key,source_commands27(key))
 assert key not in new_scenes,key
body27={}
for key in sorted(keys27):
 aa,zz=points[key];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 body27[key]=ev
stdif27={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hosts27={'__as01_bernardo_042':61}
mpos27={'__as01_bernardo_042_A_MemPart':25,'__as01_bernardo_042_B_MemPart':26}
for k,pos in hosts27.items():
 assert [(x['after_source_block'],x['command']) for x in body27[k]]==[(pos,'params'),(pos,'call'),(pos,'call')],k
 assert body27[k][0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
 assert body27[k][1]['data']=={'clearAfter':False,'id':k+'_A_MemPart'}
 assert body27[k][2]['data']=={'clearAfter':False,'id':k+'_B_MemPart'}
for k,pos in mpos27.items():
 assert [(x['after_source_block'],x['command']) for x in body27[k]]==[(0,'if'),(0,'else'),(0,'endif'),(pos,'if'),(pos,'else'),(pos,'endif')],k
 assert all(x['data']==stdif27 for x in body27[k] if x['command']=='if')
assert [(x['after_source_block'],x['command']) for x in body27['__as01_bernardo_049_MemPart']]==[(0,'if'),(0,'else'),(0,'endif')]
assert all(x['data']==stdif27 for x in body27['__as01_bernardo_049_MemPart'] if x['command']=='if')
assert all(body27[k]==[] for k in keys27-set(hosts27)-set(mpos27)-{'__as01_bernardo_049_MemPart'})
order.append(('chapter','Эпилог Бернардо — сцена 026: утро'))
order.append(('note','Утро после попойки: Бернардо в вине, Настасья в смятении, вокруг суетятся люди.'))
order.extend(walk_section('__'+R27[0]))
order.append(('chapter','Эпилог Бернардо — сцена 027: снаружи'))
order.append(('note','Иван и его люди снаружи у Бернардо: тревога, переходящая в гнев.'))
order.extend(walk_section('__'+R27[1]))
order.append(('chapter','Эпилог Бернардо — сцена 028: правление'))
order.append(('note','Утро и переговоры: обыски, „проверенные“ адвокаты и частная армия правления Бондоне.'))
order.extend(walk_section('__'+R27[2]))
order.append(('chapter','Эпилог Бернардо — сцена 029: комната связи'))
order.append(('note','Сообщения из города и указания по телефону; Джан уходит собирать информацию в комнату связи.'))
order.extend(walk_section('__'+R27[3]))
order.append(('chapter','Эпилог Бернардо — сцена 030: лавка Бамби'))
order.append(('note','Чикагцы разгромили магазин Бамби; хозяин лавки скрипит зубами от злости.'))
order.extend(walk_section('__'+R27[4]))
order.append(('chapter','Эпилог Бернардо — сцена 031: Чикаго'))
order.append(('note','Комната отеля в Чикаго: Алессандро и переговоры.'))
order.extend(walk_section('__'+R27[5]))
order.append(('chapter','Эпилог Бернардо — сцена 032: ночной город'))
order.append(('note','Ночной Дайван: беспризорники, улицы и чикагская мафия.'))
order.extend(walk_section('__'+R27[6]))
order.append(('chapter','Эпилог Бернардо — сцена 033: чистильщик'))
order.append(('note','Беспризорник с щётками для обуви окликает идущего чикагского мафиози.'))
order.extend(walk_section('__'+R27[7]))
order.append(('chapter','Эпилог Бернардо — сцена 034: телефонный король'))
order.append(('note','Джан, временный телефонный король, раздаёт указания по городу, как прежде Бернардо.'))
order.extend(walk_section('__'+R27[8]))
order.append(('chapter','Эпилог Бернардо — сцена 035: грохот'))
order.append(('note','Грохот в городе: страх жителей и новые налёты чикагцев.'))
order.extend(walk_section('__'+R27[9]))
order.append(('chapter','Эпилог Бернардо — сцена 036: координация'))
order.append(('note','В невидимости рождается координация против „Колледы Нелло“.'))
order.extend(walk_section('__'+R27[10]))
order.append(('chapter','Эпилог Бернардо — сцена 037: окружение'))
order.append(('note','Джанмарко возвращается в сжимающееся окружение и выводит раненых и девочку; Леви на грузовике прорывает кольцо.'))
order.extend(walk_section('__'+R27[11]))
order.append(('chapter','Эпилог Бернардо — сцена 038: телефонная комната'))
order.append(('note','Телефонная комната на верхнем этаже отеля Дайван: звонки и решения.'))
order.extend(walk_section('__'+R27[12]))
order.append(('chapter','Эпилог Бернардо — сцена 039: посетитель'))
order.append(('note','Гость у Джана: Бенджамин и швейцар.'))
order.extend(walk_section('__'+R27[13]))
order.append(('chapter','Эпилог Бернардо — сцена 040: звонок'))
order.append(('note','Джанмарко выходит на связь; разговоры о плане и сроках.'))
order.extend(walk_section('__'+R27[14]))
order.append(('chapter','Эпилог Бернардо — сцена 041: укрытие'))
order.append(('note','Бернардо из укрытия: связь со штабом поддерживается через Ивана.'))
order.extend(walk_section('__'+R27[15]))
order.append(('chapter','Эпилог Бернардо — сцена 042: ночь'))
order.append(('note','Ночь перед днём рождения: Бернардо на свободе, объяснения и близость. После 61-го блока вызываются оба вложенных воспоминания (части A и B) — порядок блоков следует позиции вызова, как в хостовых сценах дня 7.'))
order.extend(walk_section('__'+R27[16]))
order.append(('chapter','Эпилог Бернардо — сцена 043: второй раунд'))
order.append(('note','Утро после ночи: отец в Чикаго и обещания „второго раунда“ на годы вперёд.'))
order.extend(walk_section('__'+R27[19]))
order.append(('chapter','Эпилог Бернардо — сцена 044: канун дня рождения'))
order.append(('note','Погода, десятое октября и признание Бернардо: куда делись деньги на подарок.'))
order.extend(walk_section('__'+R27[20]))
order.append(('chapter','Эпилог Бернардо — сцена 045: бальный зал'))
order.append(('note','Особняк Бондоне: Эрнесто требует вечеринку на день рождения — ловушка затягивается.'))
order.extend(walk_section('__'+R27[21]))
order.append(('chapter','Эпилог Бернардо — сцена 046: арест'))
order.append(('note','Федералы и Казначейство арестовывают Эрнесто за уклонение от налогов; правление разбегается.'))
order.extend(walk_section('__'+R27[22]))
order.append(('chapter','Эпилог Бернардо — сцена 047: больница'))
order.append(('note','Иван и Лукино с цветами у раненых якудза в мемориальной больнице Святого Андрея.'))
order.extend(walk_section('__'+R27[23]))
order.append(('chapter','Эпилог Бернардо — сцена 048: ракета'))
order.append(('note','Ночь перед днём рождения: дорога к морю, квитанции Годдарда и жидкостная ракета.'))
order.extend(walk_section('__'+R27[24]))
order.append(('chapter','Эпилог Бернардо — сцена 049 (финал): запуск'))
order.append(('note','Полночь, день рождения Джана: совместный пуск ракеты — „наш ребёнок“. Эпилог завершён.'))
order.extend(walk_section('__'+R27[25]))


# Release028: Luchino epilogue scenes 001-018 (surname unified to Ortolani).
keys28={'__'+k for k in NEW028}
assert len(keys28)==18
assert all(len(translations[k])>0 for k in keys28)
def blocks28(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks28(k) for k in keys28)==1046
assert sum(len(translations[k]) for k in keys28)==1046
assert sum(sum(map(len,translations[k])) for k in keys28)==1152
assert sum(1 for s in scene_stats if s['scene'] in keys28)==18
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys28)==456
def source_commands28(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
C28=['as02_luchino_%03d'%i for i in range(1,19)]
assert len(C28)==18
expect28={}
expect28['__as02_luchino_001_CTRL']=[('params',{'parameter':{'RouteName':'ルキーノ：アフター'},'global':False}),debuga25('__as02_luchino_001'),('call',{'clearAfter':False,'id':'__as02_luchino_001'}),('call',{'clearAfter':True,'id':'__as02_luchino_002_CTRL'})]
for n in range(2,18):
 expect28['__as02_luchino_%03d_CTRL'%n]=chaina25('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1))
expect28['__as02_luchino_018_CTRL']=chaina25('__as02_luchino_018','__as02_luchino_019_CTRL')
assert len(expect28)==18,len(expect28)
for key,expected in expect28.items():
 assert key in points,key
 assert source_commands28(key)==expected,(key,source_commands28(key))
 assert key not in new_scenes,key
def body_events28(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif28={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hostev28=body_events28('__as02_luchino_009')
assert [(x['after_source_block'],x['command']) for x in hostev28]==[(0,'params'),(0,'call')]
assert hostev28[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert hostev28[1]['data']=={'clearAfter':False,'id':'__as02_luchino_009_MemPart'}
mpev28=body_events28('__as02_luchino_009_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev28]==[(0,'if'),(0,'else'),(0,'endif'),(150,'if'),(150,'else'),(150,'endif')]
assert all(x['data']==stdif28 for x in mpev28 if x['command']=='if')
assert all(body_events28(k)==[] for k in keys28-{'__as02_luchino_009_MemPart'})
order.append(('chapter','Эпилог Лукино — сцена 001: прибытие'))
order.append(('note','Джан прибывает в Дайван; встречает его Лукино. Вечер перед приёмом супругов Бандини.'))
order.extend(walk_section('__as02_luchino_001'))
order.append(('chapter','Эпилог Лукино — сцена 002: конференция'))
order.append(('note','Конференция Восточного союза: Лукино и отец времён ученичества, вице-мэр и члены горсовета.'))
order.extend(walk_section('__as02_luchino_002'))
order.append(('chapter','Эпилог Лукино — сцена 003: капо'))
order.append(('note','Разговор о капо и капо-режиме; Лукино объясняет устройство организации.'))
order.extend(walk_section('__as02_luchino_003'))
order.append(('chapter','Эпилог Лукино — сцена 004: ожидание'))
order.append(('note','Джан ждёт прибытия Бандини; водитель и Лукино рядом.'))
order.extend(walk_section('__as02_luchino_004'))
order.append(('chapter','Эпилог Лукино — сцена 005: вечер'))
order.append(('note','Вечерний приём в «Дайване»: госпожа Бандини и Беатриче.'))
order.extend(walk_section('__as02_luchino_005'))
order.append(('chapter','Эпилог Лукино — сцена 006: комплимент'))
order.append(('note','Неудачный комплимент Мисс Нью-Йорк оборачивается триумфом.'))
order.extend(walk_section('__as02_luchino_006'))
order.append(('chapter','Эпилог Лукино — сцена 007: звонок'))
order.append(('note','Вечерний звонок Бернардо: «хани» и «дарлинг»; приём прошёл успешно.'))
order.extend(walk_section('__as02_luchino_007'))
order.append(('chapter','Эпилог Лукино — сцена 008: душ'))
order.append(('note','Возвращение в штаб: душ и мысли о прошлом Лукино.'))
order.extend(walk_section('__as02_luchino_008'))
order.append(('chapter','Эпилог Лукино — сцена 009 (воспоминание): ванная'))
order.append(('note','Хост сцены 009 вызывает вложенное воспоминание в самом начале: ночь после приёма, ванная комната и зеркало.'))
order.extend(walk_section('__as02_luchino_009'))
order.append(('chapter','Эпилог Лукино — сцена 010: ссора'))
order.append(('note','После близости Лукино внезапно уходит; Джин пьёт один и вспоминает первую совместную ночь.'))
order.extend(walk_section('__as02_luchino_010'))
order.append(('chapter','Эпилог Лукино — сцена 011: бар'))
order.append(('note','Лукино один в баре мадам: ни вино, ни женщины не заполняют пустоту. На выходе — обстрел из пулемёта.'))
order.extend(walk_section('__as02_luchino_011'))
order.append(('chapter','Эпилог Лукино — сцена 012: пять часов утра'))
order.append(('note','Утро: Бернардо будит Джана; Лукино подстрелили, он в больнице Святой Клары.'))
order.extend(walk_section('__as02_luchino_012'))
order.append(('chapter','Эпилог Лукино — сцена 013: палата'))
order.append(('note','Палата Лукино и инспектор Штрайф городской полиции Дайвана.'))
order.extend(walk_section('__as02_luchino_013'))
order.append(('chapter','Эпилог Лукино — сцена 014: Бугатти'))
order.append(('note','Ночная поездка с Кавалли: правда о Штрайфе как выжившем полицейском той трагедии и чёрное подозрение.'))
order.extend(walk_section('__as02_luchino_014'))
order.append(('chapter','Эпилог Лукино — сцена 015: женитьба'))
order.append(('note','Разговор о женитьбе на Мисс Нью-Йорк; намёк на вторую жену Алессандро.'))
order.extend(walk_section('__as02_luchino_015'))
order.append(('chapter','Эпилог Лукино — сцена 016: Вашингтон'))
order.append(('note','Вашингтон: Гувер и Норман выбирают «Лакки Дога» Джанкарло целью; Хомер возражает.'))
order.extend(walk_section('__as02_luchino_016'))
order.append(('chapter','Эпилог Лукино — сцена 017: газеты'))
order.append(('note','Утренние газеты: «Дайван Дейли Ньюз» фабрикует сращивание Греголетти с полицией.'))
order.extend(walk_section('__as02_luchino_017'))
order.append(('chapter','Эпилог Лукино — сцена 018: вторжение DOI'))
order.append(('note','Отдел расследований врывается в DSP: Норман предъявляет газете обвинения; Бернардо прикрывает Джана.'))
order.extend(walk_section('__as02_luchino_018'))


# Release029: Luchino epilogue scenes 019-047; the epilogue is now complete.
keys29={'__'+k for k in NEW029}
assert len(keys29)==30
def blocks29(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks29(k) for k in keys29)==1439
assert sum(len(translations[k]) for k in keys29)==1439
assert sum(sum(map(len,translations[k])) for k in keys29)==1774
assert sum(1 for s in scene_stats if s['scene'] in keys29)==30
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys29)==679
def source_commands29(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect29={}
for n in range(19,47):
 expect29['__as02_luchino_%03d_CTRL'%n]=chaina25('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1))
expect29['__as02_luchino_047_CTRL']=chaina25('__as02_luchino_047','__as02_luchino_END_CTRL')
expect29['__as02_luchino_END_CTRL']=[debuga25('__as02_luchino_END_CTRL'),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
assert len(expect29)==30,len(expect29)
for key,expected in expect29.items():
 assert key in points,key
 assert source_commands29(key)==expected,(key,source_commands29(key))
 assert key not in new_scenes,key
def body_events29(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif29={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
hostev29=body_events29('__as02_luchino_038')
assert [(x['after_source_block'],x['command']) for x in hostev29]==[(77,'params'),(77,'call')]
assert hostev29[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert hostev29[1]['data']=={'clearAfter':False,'id':'__as02_luchino_038_MemPart'}
mpev29=body_events29('__as02_luchino_038_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev29]==[(0,'if'),(0,'else'),(0,'endif')]
assert all(x['data']==stdif29 for x in mpev29 if x['command']=='if')
hostev47=body_events29('__as02_luchino_047')
assert [(x['after_source_block'],x['command']) for x in hostev47]==[(0,'params'),(0,'call')]
assert hostev47[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert hostev47[1]['data']=={'clearAfter':False,'id':'__as02_luchino_047_MemPart'}
assert body_events29('__as02_luchino_047_MemPart')==[]
assert all(body_events29(k)==[] for k in keys29-{'__as02_luchino_038','__as02_luchino_038_MemPart','__as02_luchino_047_MemPart'})
order.append(('chapter','Эпилог Лукино — сцена 019: самоуправство'))
order.append(('note','Кавалли называет самоуправство бандитов возмутительным; штаб CR:5 переходит в наступление.'))
order.extend(walk_section('__as02_luchino_019'))
order.append(('chapter','Эпилог Лукино — сцена 020: больница'))
order.append(('note','Больница Святой Клары: Лукино идёт на поправку после покушения.'))
order.extend(walk_section('__as02_luchino_020'))
order.append(('chapter','Эпилог Лукино — сцена 021: отель'))
order.append(('note','Возвращение в отель «Дайван» с его неизменным качеством воздуха.'))
order.extend(walk_section('__as02_luchino_021'))
order.append(('chapter','Эпилог Лукино — сцена 022: звонок в темноте'))
order.append(('note','В темноте раздаётся звонок вызова; неспокойная ночь в отеле.'))
order.extend(walk_section('__as02_luchino_022'))
order.append(('chapter','Эпилог Лукино — сцена 023: ошеломление'))
order.append(('note','Джан стоит ошеломлённый известием.'))
order.extend(walk_section('__as02_luchino_023'))
order.append(('chapter','Эпилог Лукино — сцена 024: телефон'))
order.append(('note','Телефонный звонок будит Джана от неглубокого сна.'))
order.extend(walk_section('__as02_luchino_024'))
order.append(('chapter','Эпилог Лукино — сцена 025: лобби'))
order.append(('note','В лобби ожидаемо много солдат CR:5.'))
order.extend(walk_section('__as02_luchino_025'))
order.append(('chapter','Эпилог Лукино — сцена 026: машина'))
order.append(('note','Лукино без жалоб садится с Джаном на заднее сиденье машины, присланной Бернардо.'))
order.extend(walk_section('__as02_luchino_026'))
order.append(('chapter','Эпилог Лукино — сцена 027: управление полиции'))
order.append(('note','Управление городской полиции Дайвана; этаж с ограниченным доступом для посторонних.'))
order.extend(walk_section('__as02_luchino_027'))
order.append(('chapter','Эпилог Лукино — сцена 028: вторая переговорная'))
order.append(('note','Штаб CR:5, вторая переговорная комната.'))
order.extend(walk_section('__as02_luchino_028'))
order.append(('chapter','Эпилог Лукино — сцена 029: ночной город'))
order.append(('note','Ночной Дайван во тьме; нападения на город продолжаются.'))
order.extend(walk_section('__as02_luchino_029'))
order.append(('chapter','Эпилог Лукино — сцена 030: охрана ребёнка'))
order.append(('note','Джан по телефону подтверждает: охрану ребёнка продолжать.'))
order.extend(walk_section('__as02_luchino_030'))
order.append(('chapter','Эпилог Лукино — сцена 031: звонок'))
order.append(('note','Внезапно раздаётся телефонный звонок.'))
order.extend(walk_section('__as02_luchino_031'))
order.append(('chapter','Эпилог Лукино — сцена 032: Иван с книгами'))
order.append(('note','Иван действительно появляется — с коробкой, битком набитой бухгалтерскими книгами.'))
order.extend(walk_section('__as02_luchino_032'))
order.append(('chapter','Эпилог Лукино — сцена 033: «Дом мечты Анны»'))
order.append(('note','Оставшись один в комнате Джана, Лукино читает «Дом мечты Анны» с самого начала.'))
order.extend(walk_section('__as02_luchino_033'))
order.append(('chapter','Эпилог Лукино — сцена 034: книги до рассвета'))
order.append(('note','Иван и Джан до рассвета разбирают его бухгалтерские книги.'))
order.extend(walk_section('__as02_luchino_034'))
order.append(('chapter','Эпилог Лукино — сцена 035: объяснение'))
order.append(('note','В ожидании Кавалли Джан собирает всех и заново объясняет события прошлой ночи.'))
order.extend(walk_section('__as02_luchino_035'))
order.append(('chapter','Эпилог Лукино — сцена 036: стук в дверь'))
order.append(('note','Торопливый стук — и дверь переговорной открывается.'))
order.extend(walk_section('__as02_luchino_036'))
order.append(('chapter','Эпилог Лукино — сцена 037: серия нападений'))
order.append(('note','После госпожи Штрайф в городе друг за другом происходят нападения.'))
order.extend(walk_section('__as02_luchino_037'))
order.append(('chapter','Эпилог Лукино — сцена 038 (воспоминание): отель'))
order.append(('note','Хост сцены 038 после последнего блока вызывает вложенное воспоминание: ресторан отеля «Дайван» и ночь, о которой Лукино молчал.'))
order.extend(walk_section('__as02_luchino_038'))
order.append(('chapter','Эпилог Лукино — сцена 039: утро'))
order.append(('note','Утро после ночи с Лукино; его признание и сон о Шарлин, Джине и Аличе — «ずっと、お前と».'))
order.extend(walk_section('__as02_luchino_039'))
order.append(('chapter','Эпилог Лукино — сцена 040: звонки Бернардо'))
order.append(('note','Бернардо обзванивает офицеров; Штрайф не вышел на работу — кто-то вызвал его телефонным звонком. Джан срывается с места.'))
order.extend(walk_section('__as02_luchino_040'))
order.append(('chapter','Эпилог Лукино — сцена 041: штурм'))
order.append(('note','«Приказ капо! Идём на штурм!» — Джан бросается к дому, с которого звонили Штрайфу.'))
order.extend(walk_section('__as02_luchino_041'))
order.append(('chapter','Эпилог Лукино — сцена 042: засада'))
order.append(('note','Пулемётная угроза задерживает Штрайфа со сменой магазина; появившийся Норман называет себя главарём.'))
order.extend(walk_section('__as02_luchino_042'))
order.append(('chapter','Эпилог Лукино — сцена 043: гибель Штрайфа'))
order.append(('note','Бой в здании; умирающий Штрайф называет дочь Аличе. Норман расстрелян — «сценарий» для газет продиктован на месте.'))
order.extend(walk_section('__as02_luchino_043'))
order.append(('chapter','Эпилог Лукино — сцена 044: газеты'))
order.append(('note','Спецрепортаж «Дайван Трибюн»: герои и чудесно спасённый младенец; версия согласована Бернардо.'))
order.extend(walk_section('__as02_luchino_044'))
order.append(('chapter','Эпилог Лукино — сцена 045: церковь Святой Лючии'))
order.append(('note','Объявление у церкви: пенсия CR:5, фонд Грегоретти и Джанкарло Дель Монте — впервые крёстный отец Аличе.'))
order.extend(walk_section('__as02_luchino_045'))
order.append(('chapter','Эпилог Лукино — сцена 046: после крещения'))
order.append(('note','Поздравления четы Бандини; шутка Алессандро о беременности мисс Нью-Йорк дорого обходится. Лукино возвращается в часовню.'))
order.extend(walk_section('__as02_luchino_046'))
order.append(('chapter','Эпилог Лукино — сцена 047 (воспоминание): Киара'))
order.append(('note','Хост сцены 047 (без единого блока текста) вызывает вложенное воспоминание: пустая часовня, спящая Киара и клятва двух крёстных отцов — «Пока Господь не призовёт нас».'))
order.extend(walk_section('__as02_luchino_047'))


# Release030: Giuliano epilogue scenes 001-030; the epilogue is now complete.
keys30={'__'+k for k in NEW030}
assert len(keys30)==33
def blocks30(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks30(k) for k in keys30)==1694
assert sum(len(translations[k]) for k in keys30)==1694
assert sum(sum(map(len,translations[k])) for k in keys30)==2083
assert sum(1 for s in scene_stats if s['scene'] in keys30)==33
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys30)==958
def source_commands30(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect30={}
for n in range(1,30):
 expect30['__as03_giulio_%03d_CTRL'%n]=chaina25('__as03_giulio_%03d'%n,'__as03_giulio_%03d_CTRL'%(n+1))
expect30['__as03_giulio_030_CTRL']=chaina25('__as03_giulio_030','__as03_giulio_END_CTRL')
expect30['__as03_giulio_END_CTRL']=[debuga25('__as03_giulio_END_CTRL'),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
expect30['__as03_giulio_001_CTRL']=[('params',{'parameter':{'RouteName':'ジュリオ：アフター'},'global':False})]+expect30['__as03_giulio_001_CTRL']
assert len(expect30)==31,len(expect30)
for key,expected in expect30.items():
 assert key in points,key
 assert source_commands30(key)==expected,(key,source_commands30(key))
 assert key not in new_scenes,key
def body_events30(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif30={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mp_hosts30={1:(5,56),2:(20,28),28:(27,24)}
for hn,(hp,mlen) in mp_hosts30.items():
 hostev=body_events30('__as03_giulio_%03d'%hn)
 assert [(x['after_source_block'],x['command']) for x in hostev]==[(hp,'params'),(hp,'call')],hn
 assert hostev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert hostev[1]['data']=={'clearAfter':False,'id':'__as03_giulio_%03d_MemPart'%hn},hn
 mpev=body_events30('__as03_giulio_%03d_MemPart'%hn)
 expev=[(0,'if'),(0,'else'),(0,'endif')]
 if mlen==hp+51 or hn in (1,28):expev+=[(mlen,'if'),(mlen,'else'),(mlen,'endif')]
 assert [(x['after_source_block'],x['command']) for x in mpev]==expev,hn
 assert all(x['data']==stdif30 for x in mpev if x['command']=='if'),hn
assert all(body_events30(k)==[] for k in keys30-{'__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart','__as03_giulio_028','__as03_giulio_028_MemPart'})
order.append(('chapter','Эпилог Джулио — сцена 001: «Каракум»'))
order.append(('note','Май 1937 года: «Каракум» выходит из Санта-Марты, заходит в Майами и берёт нового пассажира — курс на Дайван. В конце сцены — вложенное воспоминание (001_MemPart).'))
order.extend(walk_section('__as03_giulio_001'))
order.append(('chapter','Эпилог Джулио — сцена 002: ванная комната'))
order.append(('note','Джан и Джулио в ванной «Каракума»; в конце сцены — вложенное воспоминание (002_MemPart).'))
order.extend(walk_section('__as03_giulio_002'))
order.append(('chapter','Эпилог Джулио — сцена 003: Майами'))
order.append(('note','Майами, лаунж отеля: разговоры в ожидании отплытия.'))
order.extend(walk_section('__as03_giulio_003'))
order.append(('chapter','Эпилог Джулио — сцена 004: прощание'))
order.append(('note','Прощание с Козимо: советник, последние распоряжения.'))
order.extend(walk_section('__as03_giulio_004'))
order.append(('chapter','Эпилог Джулио — сцена 005: кабинет Бернардо'))
order.append(('note','Кабинет Бернардо в штабе CR:5.'))
order.extend(walk_section('__as03_giulio_005'))
order.append(('chapter','Эпилог Джулио — сцена 006: на борту «Каракума»'))
order.append(('note','Путь на «Каракуме» к Дайвану.'))
order.extend(walk_section('__as03_giulio_006'))
order.append(('chapter','Эпилог Джулио — сцена 007: налёт'))
order.append(('note','Налёт Бюро: агент Харви и обыск.'))
order.extend(walk_section('__as03_giulio_007'))
order.append(('chapter','Эпилог Джулио — сцена 008: засада в порту'))
order.append(('note','Засада нападавших в порту Додж-Айленд.'))
order.extend(walk_section('__as03_giulio_008'))
order.append(('chapter','Эпилог Джулио — сцена 009: побег на сайдкаре'))
order.append(('note','Джулио увозит Джана на сайдкаре из-под огня.'))
order.extend(walk_section('__as03_giulio_009'))
order.append(('chapter','Эпилог Джулио — сцена 010: Нью-Йорк'))
order.append(('note','Нью-Йорк: Ллойд и Алессандро.'))
order.extend(walk_section('__as03_giulio_010'))
order.append(('chapter','Эпилог Джулио — сцена 011: осада штаба'))
order.append(('note','Штаб CR:5 окружён; у ворот — Харви и его люди.'))
order.extend(walk_section('__as03_giulio_011'))
order.append(('chapter','Эпилог Джулио — сцена 012: погоня'))
order.append(('note','Сайдкар Джулио несётся через Дайван под сиюминутную опасность.'))
order.extend(walk_section('__as03_giulio_012'))
order.append(('chapter','Эпилог Джулио — сцена 013: телефонная комната'))
order.append(('note','Телефонная комната штаба; Бернардо и телефонный розыгрыш с Рагтрифом.'))
order.extend(walk_section('__as03_giulio_013'))
order.append(('chapter','Эпилог Джулио — сцена 014: привал'))
order.append(('note','Остановка на отдыхе: доклад Джулио.'))
order.extend(walk_section('__as03_giulio_014'))
order.append(('chapter','Эпилог Джулио — сцена 015: «Юнкерс»'))
order.append(('note','Над Дайваном появляется «Юнкерс» — и начинает преследование.'))
order.extend(walk_section('__as03_giulio_015'))
order.append(('chapter','Эпилог Джулио — сцена 016: Пенн-Стейшн'))
order.append(('note','Нью-Йорк, стоянка у Пенсильвания-стейшн: Алессандро и Ллойд едят галетту в машине.'))
order.extend(walk_section('__as03_giulio_016'))
order.append(('chapter','Эпилог Джулио — сцена 017: конверт из Гуантанамо'))
order.append(('note','Джошуа находит конверт Майерса из Гуантанамо; звонок Веспуччи во Флориду.'))
order.extend(walk_section('__as03_giulio_017'))
order.append(('chapter','Эпилог Джулио — сцена 018: ночлег в лесу'))
order.append(('note','Ночь в лесу под дубом: рана Джулио, консервы и воспоминания о прошлом побеге на сайдкаре.'))
order.extend(walk_section('__as03_giulio_018'))
order.append(('chapter','Эпилог Джулио — сцена 019: ночной звонок'))
order.append(('note','Штаб CR:5 ночью: радиозвонок Дзанни и разведка о Гуантанамо.'))
order.extend(walk_section('__as03_giulio_019'))
order.append(('chapter','Эпилог Джулио — сцена 020: Флорида'))
order.append(('note','Майами, отель «Сансет»: рыбалка на рыбу-меч и известие из Дайвана; Веспуччи собирается в путь.'))
order.extend(walk_section('__as03_giulio_020'))
order.append(('chapter','Эпилог Джулио — сцена 021: сожжённая ферма'))
order.append(('note','Пепелище фермы после налёта самолёта; решение Джана — возвращаться в Дайван.'))
order.extend(walk_section('__as03_giulio_021'))
order.append(('chapter','Эпилог Джулио — сцена 022: звонок под прослушкой'))
order.append(('note','Джан звонит в штаб с заправки — и открыто бросает вызов прослушивающим.'))
order.extend(walk_section('__as03_giulio_022'))
order.append(('chapter','Эпилог Джулио — сцена 023: Гуантанамо'))
order.append(('note','Штурм санатория Святого Кристобаля: Майерс взят, за дверью палаты — правда о Козимо.'))
order.extend(walk_section('__as03_giulio_023'))
order.append(('chapter','Эпилог Джулио — сцена 024: грузовики и самолёт'))
order.append(('note','Засада двух грузовиков на шоссе и атака «Юнкерса» с воздуха.'))
order.extend(walk_section('__as03_giulio_024'))
order.append(('chapter','Эпилог Джулио — сцена 025: бутылка'))
order.append(('note','Пустая бутылка колы на асфальте: прыжок сайдкара — и «Юнкерс» разбит.'))
order.extend(walk_section('__as03_giulio_025'))
order.append(('chapter','Эпилог Джулио — сцена 026: итоги'))
order.append(('note','Встреча с Алмазной компанией состоялась; Козимо Бондоне задержан и будет доставлен в Дайван.'))
order.extend(walk_section('__as03_giulio_026'))
order.append(('chapter','Эпилог Джулио — сцена 027: смертное ложе'))
order.append(('note','Палата Козимо: Джулио не может простить — и не добивает; оставить жить и мучиться.'))
order.extend(walk_section('__as03_giulio_027'))
order.append(('chapter','Эпилог Джулио — сцена 028: Колумбия и фонд'))
order.append(('note','Изумрудный рудник продан Алмазной компании, концерн Бондоне распущен, фонд учрежден от имени дона Козимо. В конце сцены — вложенное воспоминание (028_MemPart): «Каракум» увезёт в Колумбию Тиэко с мальчишками.'))
order.extend(walk_section('__as03_giulio_028'))
order.append(('chapter','Эпилог Джулио — сцена 029: бар'))
order.append(('note','Бар отеля «Дайван»: старый дворецкий Беретто вспоминает пятьдесят лет службы.'))
order.extend(walk_section('__as03_giulio_029'))
order.append(('chapter','Эпилог Джулио — сцена 030: дети'))
order.append(('note','Больница Святой Клары: сироты из фонда Бондоне навещают дона Козимо и поют ему «Twinkle, twinkle, little star».'))
order.extend(walk_section('__as03_giulio_030'))


# Release031: Ivan epilogue scenes 001-041; the epilogue is now complete.
keys31={'__'+k for k in NEW031}
assert len(keys31)==42
def blocks31(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks31(k) for k in keys31)==2107
assert sum(len(translations[k]) for k in keys31)==2107
assert sum(sum(map(len,translations[k])) for k in keys31)==2265
assert sum(1 for s in scene_stats if s['scene'] in keys31)==42
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys31)==966
def source_commands31(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect31={}
for n in range(1,41):
 expect31['__as04_ivan_%03d_CTRL'%n]=chaina25('__as04_ivan_%03d'%n,'__as04_ivan_%03d_CTRL'%(n+1))
expect31['__as04_ivan_041_CTRL']=chaina25('__as04_ivan_041','__as04_ivan_END_CTRL')
expect31['__as04_ivan_END_CTRL']=[debuga25('__as04_ivan_END_CTRL'),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
expect31['__as04_ivan_001_CTRL']=[('params',{'parameter':{'RouteName':'イヴァン：アフター'},'global':False})]+expect31['__as04_ivan_001_CTRL']
assert len(expect31)==42,len(expect31)
for key,expected in expect31.items():
 assert key in points,key
 assert source_commands31(key)==expected,(key,source_commands31(key))
 assert key not in new_scenes,key
def body_events31(k):
 aa,zz=points[k];text=orig[aa:zz].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append({'after_source_block':len(list(pattern.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return ev
stdif31={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
for hn,hp in ((9,0),(17,99),(41,0)):
 hostev=body_events31('__as04_ivan_%03d'%hn)
 assert [(x['after_source_block'],x['command']) for x in hostev]==[(hp,'params'),(hp,'call')],hn
 assert hostev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert hostev[1]['data']=={'clearAfter':False,'id':'__as04_ivan_%03d_MemPart'%hn},hn
mpev9=body_events31('__as04_ivan_009_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev9]==[(0,'if'),(0,'else'),(0,'endif')]
assert all(x['data']==stdif31 for x in mpev9 if x['command']=='if')
mpev17=body_events31('__as04_ivan_017_MemPart')
assert [(x['after_source_block'],x['command']) for x in mpev17]==[(0,'if'),(0,'else'),(0,'endif'),(8,'if'),(8,'else'),(8,'endif')]
assert all(x['data']==stdif31 for x in mpev17 if x['command']=='if')
assert body_events31('__as04_ivan_041_MemPart')==[]
assert all(body_events31(k)==[] for k in keys31-{'__as04_ivan_009_MemPart','__as04_ivan_017','__as04_ivan_017_MemPart','__as04_ivan_041_MemPart'})
order.append(('chapter','Эпилог Ивана — сцена 001: DOI и BOI'))
order.append(('note','Поздняя осень 1933 года: Иван рассказывает Джану об инспекторах DOI и их шутке про BOI.'))
order.extend(walk_section('__as04_ivan_001'))
order.append(('chapter','Эпилог Ивана — сцена 002: телефон и дела'))
order.append(('note','Звонки и текущие дела штаба CR:5.'))
order.extend(walk_section('__as04_ivan_002'))
order.append(('chapter','Эпилог Ивана — сцена 003: полное имя'))
order.append(('note','Джанкарло Бурбон дель Монте — полное имя как пароль и шутка.'))
order.extend(walk_section('__as04_ivan_003'))
order.append(('chapter','Эпилог Ивана — сцена 004: бумажная работа'))
order.append(('note','Документы до темноты за окном.'))
order.extend(walk_section('__as04_ivan_004'))
order.append(('chapter','Эпилог Ивана — сцена 005: бар старейшин'))
order.append(('note','Даунтаун за монастырём Святой Риты: совет старейшин, Кавалли собирается в Нью-Йорк, объявляют об освобождении Росси.'))
order.extend(walk_section('__as04_ivan_005'))
order.append(('chapter','Эпилог Ивана — сцена 006: клуб «Бьянканеве»'))
order.append(('note','Клуб «Бьянканеве»: Веспуччи за стойкой, глянцевый, гробовой и голем-деды; в углу одиноко сидит Росси.'))
order.extend(walk_section('__as04_ivan_006'))
order.append(('chapter','Эпилог Ивана — сцена 007: дело Росси'))
order.append(('note','Совет старейшин: Росси убил Фирелли при самообороне, двенадцать лет в Синг-Синге, помилование; Джан берётся принять его у себя.'))
order.extend(walk_section('__as04_ivan_007'))
order.append(('chapter','Эпилог Ивана — сцена 008: квартира Ивана'))
order.append(('note','Квартира Ивана в Даунтауне.'))
order.extend(walk_section('__as04_ivan_008'))
order.append(('chapter','Эпилог Ивана — сцена 009: вокзал (воспоминание)'))
order.append(('note','Вложенное воспоминание 009_MemPart: Центральный вокзал, прибытие дедушки Пилоты, экстренный вызов.'))
order.extend(walk_section('__as04_ivan_009'))
order.append(('chapter','Эпилог Ивана — сцена 010: продолжение'))
order.append(('note','Продолжение сцены в квартире Ивана.'))
order.extend(walk_section('__as04_ivan_010'))
order.append(('chapter','Эпилог Ивана — сцена 011: порт Локфорт'))
order.append(('note','Подготовка в порту; Бенджамин предупреждает одним словом.'))
order.extend(walk_section('__as04_ivan_011'))
order.append(('chapter','Эпилог Ивана — сцена 012: вокзал'))
order.append(('note','Центральный вокзал: Росси с картой «Эстремита» и пятидолларовой купюрой, ребёнок Топо; Росси избивает торговцев людьми.'))
order.extend(walk_section('__as04_ivan_012'))
order.append(('chapter','Эпилог Ивана — сцена 013: переулок'))
order.append(('note','Телефон Бернардо: неприятности в порту — дело рук Росси.'))
order.extend(walk_section('__as04_ivan_013'))
order.append(('chapter','Эпилог Ивана — сцена 014: сдача'))
order.append(('note','Росси сдаётся без выстрела; его ведут в особую приёмную — звукоизоляцию для допроса и казни. Джулио встревожен.'))
order.extend(walk_section('__as04_ivan_014'))
order.append(('chapter','Эпилог Ивана — сцена 015: гость'))
order.append(('note','Встреча с Росси и Топо: Джан принимает Росси своим гостем, комнату выделяют в Даунтауне; Джулио предупреждает — пуля Росси попадает прежде, чем спущен курок.'))
order.extend(walk_section('__as04_ivan_015'))
order.append(('chapter','Эпилог Ивана — сцена 016: правление против'))
order.append(('note','Кабинет советника Кавалли: Босконо и члены правления против приёма Росси; дедушку Пилоту уводят на вечеринку правления.'))
order.extend(walk_section('__as04_ivan_016'))
order.append(('chapter','Эпилог Ивана — сцена 017: лифт и виски'))
order.append(('note','Лифт: Пилота выжил из ума. Иван тайком возвращается с виски, они пьют; в конце сцены — вложенное воспоминание 017_MemPart.'))
order.extend(walk_section('__as04_ivan_017'))
order.append(('chapter','Эпилог Ивана — сцена 018: квартира Росси'))
order.append(('note','Временное жильё Росси в Даунтауне: чистка револьвера и молчаливый Топо.'))
order.extend(walk_section('__as04_ivan_018'))
order.append(('chapter','Эпилог Ивана — сцена 019: отель «Дайван»'))
order.append(('note','Утро: личный визит к дедушке Пилоте в отель «Дайван».'))
order.extend(walk_section('__as04_ivan_019'))
order.append(('chapter','Эпилог Ивана — сцена 020: звонок отца'))
order.append(('note','Заграничный звонок Алессандро: тётки, жара, две сотни миль ради телефонного кабеля.'))
order.extend(walk_section('__as04_ivan_020'))
order.append(('chapter','Эпилог Ивана — сцена 021: протест правления'))
order.append(('note','Босконо приносит протест совета правления; звонок Ивана — Росси вышел из квартиры.'))
order.extend(walk_section('__as04_ivan_021'))
order.append(('chapter','Эпилог Ивана — сцена 022: прогулка'))
order.append(('note','Прогулка с Росси по Даунтауну: разговор о плате за пыль и просьбы разыскать Камиллу и Марию.'))
order.extend(walk_section('__as04_ivan_022'))
order.append(('chapter','Эпилог Ивана — сцена 023: приём Пилоты'))
order.append(('note','Вечер в отеле «Дайван»: шестерых дам приводит Лукино, Пилота не реагирует.'))
order.extend(walk_section('__as04_ivan_023'))
order.append(('chapter','Эпилог Ивана — сцена 024: Камилла и Мария'))
order.append(('note','После приёма Кавалли рассказывает: жена Росси счастливо перебралась второй раз замуж, дочь Мария учится в школе Святой Патрисии.'))
order.extend(walk_section('__as04_ivan_024'))
order.append(('chapter','Эпилог Ивана — сцена 025: академия'))
order.append(('note','Академия Святой Патрисии в пятницу: Росси издали видит дочь Марию и Розалию.'))
order.extend(walk_section('__as04_ivan_025'))
order.append(('chapter','Эпилог Ивана — сцена 026: Камилла'))
order.append(('note','Камилла приходит в квартиру Росси: годы молчания, крик, Топо швыряет банки.'))
order.extend(walk_section('__as04_ivan_026'))
order.append(('chapter','Эпилог Ивана — сцена 027: «Пиккола Сирена»'))
order.append(('note','Клуб «Пиккола Сирена»: Пилота вянет на глазах; телефонный звонок Бернардо — женщина.'))
order.extend(walk_section('__as04_ivan_027'))
order.append(('chapter','Эпилог Ивана — сцена 028: ночная дорога'))
order.append(('note','Ночная поездка на мерседесе Ивана: разговор о том, что лучше бы умереть сейчас.'))
order.extend(walk_section('__as04_ivan_028'))
order.append(('chapter','Эпилог Ивана — сцена 029: суббота'))
order.append(('note','Суббота: короткий звонок Росси — «я здесь умру»; тревога по штабу.'))
order.extend(walk_section('__as04_ivan_029'))
order.append(('chapter','Эпилог Ивана — сцена 030: Босконо'))
order.append(('note','Пункт взимания платы на шоссе: Росси расстреливает охрану и избивает Босконо, требуя мести за брата.'))
order.extend(walk_section('__as04_ivan_030'))
order.append(('chapter','Эпилог Ивана — сцена 031: шестое дело'))
order.append(('note','Штаб: серия нападений на членов правления, уже шестое дело.'))
order.extend(walk_section('__as04_ivan_031'))
order.append(('chapter','Эпилог Ивана — сцена 032: особняк Бондоне'))
order.append(('note','Особняк Бондоне: Росси против Козиммо; раненый Джулио отказывается идти против приказа капо.'))
order.extend(walk_section('__as04_ivan_032'))
order.append(('chapter','Эпилог Ивана — сцена 033: кровавое воскресенье'))
order.append(('note','Кровавое воскресенье: правление требует ответственности капо и грозит отдать организацию Восточному берегу.'))
order.extend(walk_section('__as04_ivan_033'))
order.append(('chapter','Эпилог Ивана — сцена 034: Розалия и Росси'))
order.append(('note','Особняк Кавалли: Росси с ножом против Розалии — и объятие вместо убийства.'))
order.extend(walk_section('__as04_ivan_034'))
order.append(('chapter','Эпилог Ивана — сцена 035: вторжение'))
order.append(('note','Совещание в раздоре; Розалия врывается с посланием от Росси.'))
order.extend(walk_section('__as04_ivan_035'))
order.append(('chapter','Эпилог Ивана — сцена 036: вызов'))
order.append(('note','Особый приёмный покой: послание о дуэли в полночь на девятом пирсе Локфорта; побег на мерседесе под погоню.'))
order.extend(walk_section('__as04_ivan_036'))
order.append(('chapter','Эпилог Ивана — сцена 037: дуэль'))
order.append(('note','Девятый пирс Локфорта: дуэль Джан против Росси; Росси падает в море.'))
order.extend(walk_section('__as04_ivan_037'))
order.append(('chapter','Эпилог Ивана — сцена 038: крейсер'))
order.append(('note','Каюта крейсера Алессандро: Росси жив — пулю остановила карманная Библия; Топо наконец плачет.'))
order.extend(walk_section('__as04_ivan_038'))
order.append(('chapter','Эпилог Ивана — сцена 039: итоги'))
order.append(('note','Дело закрыто: Бондоне поглощает бизнесы погибших членов правления, Джулио — следующий хозяин дома Бондоне.'))
order.extend(walk_section('__as04_ivan_039'))
order.append(('chapter','Эпилог Ивана — сцена 040: вечер Бенджамина'))
order.append(('note','Вечер у Бенджамина: Пилота оживает; Иван приглашает его на хот-доги.'))
order.extend(walk_section('__as04_ivan_040'))
order.append(('chapter','Эпилог Ивана — сцена 041: деревня Боуик (воспоминание)'))
order.append(('note','Вложенное воспоминание 041_MemPart: две недели спустя, поездка в Нью-Йорк и праздник в деревне Боуик.'))
order.extend(walk_section('__as04_ivan_041'))

order.append(('note','Эпилог Бернардо переведён полностью: сцены 001–049, включая воспоминания MemPart. Эпилог Лукино переведён полностью: сцены 001–047, включая вложенные воспоминания 009, 038 и 047. Эпилог Джулио переведён полностью: сцены 001–030, включая вложенные воспоминания 001, 002 и 028. Эпилог Ивана переведён полностью: сцены 001–041, включая вложенные воспоминания 009, 017 и 041.'))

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

order.append(('note','Роквелл переведён частично: rockwell01 (засада и Бакши), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Далее — rockwell03_03dianapalace01.'))

# Release033: Diana Palace hotel — card game with Magro and the bad-end branch.
keys33={'__'+k for k in NEW033}
assert len(keys33)==29
def blocks33(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks33(k) for k in keys33)==686
assert sum(len(translations[k]) for k in keys33)==686
assert sum(sum(map(len,translations[k])) for k in keys33)==796
assert sum(1 for s in scene_stats if s['scene'] in keys33)==29
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys33)==249
def source_commands33(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _p33(**kw):return ('params',{'randomFlg':False,'parameter':kw,'global':False})
def _lp33():return ('call',{'clearAfter':False,'id':'__LuckyProcess'})
def _sel33(scene,labels,disabled=False):
 ev=[debug25(scene),('call',{'clearAfter':False,'id':scene}),('select',{})]
 for l,c in labels:
  d={'disabled':False,'label':l,'call':c} if disabled else {'label':l,'call':c}
  ev.append(('selectlabel',d))
 ev.append(('endselect',{}));return ev
def _cr533(v):return {'query':[{'value':str(v),'exp':'>=','name':'Count_CR5'}],'type':'and'}
def _gate33(scene,cond,thenid,elseid):
 return [debug25(scene),('call',{'clearAfter':False,'id':scene}),('if',cond),('call',{'id':thenid,'clearAfter':True}),('else',{}),('call',{'id':elseid,'clearAfter':True}),('endif',{})]
expect33={}
P33='__rockwell03_03dianapalace'
for _a,_b in ((P33+'01',P33+'02_CTRL'),(P33+'02',P33+'03_CTRL'),(P33+'03',P33+'04_CTRL')):
 expect33[_a+'_CTRL']=chain25(_a,_b)
expect33[P33+'04_CTRL']=_gate33(P33+'04',_cr533(4),P33+'04_sub_cr5_CTRL',P33+'05_CTRL')
expect33[P33+'04_sub_cr5_CTRL']=chain25(P33+'04_sub_cr5',P33+'05_CTRL')
expect33[P33+'05_CTRL']=chain25(P33+'05',P33+'06_CTRL')
expect33[P33+'06_CTRL']=[debug25(P33+'06'),('call',{'clearAfter':False,'id':P33+'06'}),_p33(LuckyPoint='+10'),_lp33(),('if',_cr533(3)),('call',{'id':P33+'07_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'06_sub01_ethan_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'06_sub01_ethan_CTRL']=chain25(P33+'06_sub01_ethan',P33+'07_CTRL')
expect33[P33+'07_CTRL']=_gate33(P33+'07',_cr533(4),P33+'07_b_CTRL',P33+'07_a_CTRL')
expect33[P33+'07_a_CTRL']=[debug25(P33+'07_a'),('call',{'clearAfter':False,'id':P33+'07_a'}),_p33(LuckyPoint='+15'),_lp33(),('call',{'clearAfter':True,'id':P33+'08_CTRL'})]
expect33[P33+'07_b_CTRL']=[debug25(P33+'07_b'),('call',{'clearAfter':False,'id':P33+'07_b'}),_p33(LuckyPoint='+50'),_lp33(),('call',{'clearAfter':True,'id':P33+'08_CTRL'})]
expect33[P33+'08_CTRL']=_gate33(P33+'08',_cr533(5),P33+'08_sub_CTRL',P33+'09_CTRL')
expect33[P33+'08_sub_CTRL']=chain25(P33+'08_sub',P33+'09_CTRL')
expect33[P33+'09_CTRL']=_sel33(P33+'09',(('めんどくせぇ',P33+'09_a01_CTRL'),('しょうがねぇ',P33+'09_b01_CTRL')))
expect33[P33+'09_a01_CTRL']=chain25(P33+'09_a01',P33+'10_CTRL')
expect33[P33+'09_b01_CTRL']=[debug25(P33+'09_b01'),_p33(Count_CR5='+1'),_p33(LuckyPoint='+10'),_lp33()]+_sel33(P33+'09_b01',(('飽きたな',P33+'09_b01_a01_CTRL'),('投げる',P33+'09_b01_b01_CTRL')))[1:]
expect33[P33+'09_b01_a01_CTRL']=chain25(P33+'09_b01_a01',P33+'10_CTRL')
expect33[P33+'09_b01_b01_CTRL']=[debug25(P33+'09_b01_b01'),_p33(Count_CR5='+1'),_p33(LuckyPoint='+10'),_lp33()]+_sel33(P33+'09_b01_b01',(('やめる',P33+'09_b01_a01_CTRL'),('投げる',P33+'09_b01_b02_CTRL')))[1:]
expect33[P33+'09_b01_b02_CTRL']=[debug25(P33+'09_b01_b02'),_p33(Count_CR5='+1'),_p33(Flag_P_Dice_01='=1'),_p33(LuckyPoint='+10'),_lp33(),('call',{'clearAfter':False,'id':P33+'09_b01_b02'}),_p33(LuckyPoint='+80'),_lp33(),('call',{'clearAfter':True,'id':P33+'10_CTRL'})]
expect33[P33+'10_CTRL']=[debug25(P33+'10'),('call',{'clearAfter':False,'id':P33+'10'}),_p33(LuckyPoint='+25'),_lp33(),('if',_cr533(5)),('call',{'id':P33+'11_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'10_sub_ethan_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'10_sub_ethan_CTRL']=chain25(P33+'10_sub_ethan',P33+'11_CTRL')
expect33[P33+'11_CTRL']=_gate33(P33+'11',_cr533(5),P33+'12_CTRL',P33+'11_sub_ethan_CTRL')
expect33[P33+'11_sub_ethan_CTRL']=chain25(P33+'11_sub_ethan',P33+'12_CTRL')
expect33[P33+'12_CTRL']=_gate33(P33+'12',_cr533(10),P33+'12_badend01_CTRL',P33+'12_CTRL_SUB')
_hotel33={'query':[{'value':'1','exp':'==','name':'Flag_P_Hotel_01'},{'value':'1','exp':'==','name':'Flag_P_Hotel_03'}],'type':'or'}
expect33[P33+'12_CTRL_SUB']=[('if',_hotel33),('call',{'id':P33+'13_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'12_CTRL_SUB02','clearAfter':True}),('endif',{})]
_rand33=('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False})
_xaic33={'query':[{'value':'3','exp':'<=','name':'Xaicologic'}],'type':'and'}
expect33[P33+'12_CTRL_SUB02']=[_rand33,('if',_xaic33),('call',{'id':P33+'12_CTRL_SUB02_dice','clearAfter':True}),('else',{}),('call',{'id':P33+'12_badend01_CTRL','clearAfter':True}),('endif',{})]
_dice33={'query':[{'value':1,'exp':'==','name':'Flag_P_Dice_01'}],'type':'or'}
expect33[P33+'12_CTRL_SUB02_dice']=[('if',_dice33),('call',{'id':P33+'12_CTRL_SUB02_dice_sub','clearAfter':True}),('else',{}),('call',{'id':P33+'13_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'12_CTRL_SUB02_dice_sub']=[_rand33,('if',_xaic33),('call',{'id':P33+'13_CTRL','clearAfter':True}),('else',{}),('call',{'id':P33+'12_badend01_CTRL','clearAfter':True}),('endif',{})]
expect33[P33+'12_badend01_CTRL']=_gate33(P33+'12_badend01',_dice33,P33+'12_badend01_sub_CTRL',P33+'12_badend02_CTRL')
expect33[P33+'12_badend01_sub_CTRL']=[debug25(P33+'12_badend01_sub'),('call',{'clearAfter':False,'id':P33+'12_badend01_sub'}),_p33(LuckyPoint='+150'),_lp33(),('call',{'clearAfter':True,'id':P33+'12_badend02_CTRL'})]
expect33[P33+'12_badend02_CTRL']=chain25(P33+'12_badend02',P33+'12_badend03_CTRL')
expect33[P33+'12_badend03_CTRL']=chain25(P33+'12_badend03','__EndingNormal')
assert len(expect33)==32,len(expect33)
for key,expected in expect33.items():
 assert key in points,key
 assert source_commands33(key)==expected,(key,source_commands33(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif33={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mp33={P33+'04_MemPart':30,P33+'11_MemPart':11,P33+'12_badend03_MemPart':14}
for k,nb in mp33.items():
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif33 for x in ev if x['command']=='if'),k
for hn,mp,hp in ((P33+'04',P33+'04_MemPart',0),(P33+'11',P33+'11_MemPart',14),(P33+'12_badend03',P33+'12_badend03_MemPart',55)):
 ev=body_events31(hn)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(hp,'params'),(hp,'call')],hn
 assert ev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert ev[1]['data']=={'clearAfter':False,'id':mp},hn
ev8=body_events31(P33+'08')
assert [(x['after_source_block'],x['command']) for x in ev8]==[(44,'params'),(44,'call')]
assert ev8[0]['data']=={'randomFlg':False,'parameter':{'LuckyPoint':'+20'},'global':False}
assert ev8[1]['data']=={'clearAfter':False,'id':'__LuckyProcess'}
memo33={P33+'09_b01':[(20,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A'),(24,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B')],P33+'09_b01_b01':[(2,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01')],P33+'09_b01_b02':[(5,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02'),(16,'Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02')]}
for k,mems in memo33.items():
 ev=body_events31(k)
 for pos,mk in mems:
  assert any(x['after_source_block']==pos and x['command']=='params' and list(x['data']['parameter'].keys())[0]==mk for x in ev),(k,pos)
special33=set(mp33)|{P33+'08',P33+'11',P33+'12_badend03'}|set(memo33)
assert all(body_events31(k)==[] for k in keys33-special33)
order.append(('chapter','Роквелл — отель «Дайана Палас»'))
order.append(('note','История Роквелла и отеля: бывшая гордость города стала базой GD. Дейв приводит Джана перед чикагскими гостями и Итаном Маккроа и называет его настоящим Лаки-Догом. Хозяин dianapalace04 — событийная оболочка без блоков: текст целиком в MemPart.'))
order.extend(walk_section(P33+'01'))
order.extend(walk_section(P33+'02'))
order.extend(walk_section(P33+'03'))
order.extend(walk_section(P33+'04'))
order.extend(walk_section(P33+'04_sub_cr5'))
order.extend(walk_section(P33+'05'))
order.append(('chapter','Роквелл — карточная игра с Марго'))
order.append(('note','Марго играет с Джаном в закрытый дро-покер на пальцы; дилер Дейва подтасовывает колоду, но Джан выигрывает и с пары двоек, и с фора из двух. В 07_a — короткая ветка, в 07_b (Count_CR5>=4) — полная.'))
order.extend(walk_section(P33+'06'))
order.extend(walk_section(P33+'06_sub01_ethan'))
order.extend(walk_section(P33+'07_a'))
order.extend(walk_section(P33+'07_b'))
order.extend(walk_section(P33+'08'))
order.extend(walk_section(P33+'08_sub'))
order.append(('chapter','Роквелл — кости и револьвер: выборы'))
order.append(('note','Три выбора подряд: «Надоело» сразу ведёт к угрозе Марго, «Нельзя иначе» — к игре в кости; внутри неё «Надоело ведь» останавливает игру, «Бросать» продолжает подтасованные броски. Финал ветки — рулетка револьвера с одним пустым патронником.'))
order.extend(walk_section(P33+'09'))
order.extend(walk_section(P33+'09_a01'))
order.extend(walk_section(P33+'09_b01'))
order.extend(walk_section(P33+'09_b01_a01'))
order.extend(walk_section(P33+'09_b01_b01'))
order.extend(walk_section(P33+'09_b01_b02'))
order.extend(walk_section(P33+'10'))
order.extend(walk_section(P33+'10_sub_ethan'))
order.extend(walk_section(P33+'11'))
order.extend(walk_section(P33+'11_sub_ethan'))
order.extend(walk_section(P33+'12'))
order.append(('chapter','Роквелл — «Дайана Палас»: плохая концовка'))
order.append(('note','При Count_CR5>=10 после dianapalace12 начинается ветка bad-end: Джан выигрывает кошелёк Марго, чикагцы гибнут в лифте и от пожара, а сам Джан срывает наручники и уходит в противопожарную дверь. При Count_CR5<10 управление уходит в 12_CTRL_SUB и далее к dianapalace13.'))
order.extend(walk_section(P33+'12_badend01'))
order.extend(walk_section(P33+'12_badend01_sub'))
order.extend(walk_section(P33+'12_badend02'))
order.extend(walk_section(P33+'12_badend03'))


# Release034: Diana Palace — Chicago talks, Ethan reveals Gian as Lucky Dog, four choices.
keys34={'__'+k for k in NEW034}
assert len(keys34)==22
def blocks34(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks34(k) for k in keys34)==471
assert sum(len(translations[k]) for k in keys34)==471
assert sum(sum(map(len,translations[k])) for k in keys34)==515
assert sum(1 for s in scene_stats if s['scene'] in keys34)==22
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys34)==311
def source_commands34(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _p34(**kw):return ('params',{'randomFlg':False,'parameter':kw,'global':False})
def _lp34():return ('call',{'clearAfter':False,'id':'__LuckyProcess'})
def _sel34(scene,labels,disabled=False):
 ev=[debug25(scene),('call',{'clearAfter':False,'id':scene}),('select',{})]
 for l,c in labels:
  d={'disabled':False,'label':l,'call':c} if disabled else {'label':l,'call':c}
  ev.append(('selectlabel',d))
 ev.append(('endselect',{}));return ev
def _br34(scene,prms,nxt):
 return [debug25(scene)]+[_p34(**p) for p in prms]+[_lp34(),('call',{'clearAfter':False,'id':scene}),('call',{'clearAfter':True,'id':nxt})]
P34='__rockwell03_03dianapalace'
expect34={}
for _a,_b in ((P34+'13',P34+'14_CTRL'),(P34+'14',P34+'15_CTRL'),(P34+'15',P34+'16_CTRL'),(P34+'16',P34+'17_CTRL')):
 expect34[_a+'_CTRL']=chain25(_a,_b)
expect34[P34+'17_CTRL']=_sel34(P34+'17',(('イーサンに伝える',P34+'17_a_CTRL'),('バクシーに伝える',P34+'17_b_CTRL'),('黙っておく',P34+'17_c_CTRL')))
expect34[P34+'17_a_CTRL']=_br34(P34+'17_a',[{'Count_Baxy':'+3'},{'LuckyPoint':'+5'}],P34+'18_CTRL')
expect34[P34+'17_b_CTRL']=_br34(P34+'17_b',[{'Count_Baxy':'+3'},{'LuckyPoint':'+5'}],P34+'18_CTRL')
expect34[P34+'17_c_CTRL']=chain25(P34+'17_c',P34+'18_CTRL')
expect34[P34+'18_CTRL']=_sel34(P34+'18',(('俺はもうＣＲ：５じゃねえ',P34+'18_a_CTRL'),('用件言ってくれ',P34+'18_b_CTRL')))
expect34[P34+'18_a_CTRL']=_br34(P34+'18_a',[{'Count_Baxy':'+1'},{'LuckyPoint':'+5'}],P34+'19_CTRL')
expect34[P34+'18_b_CTRL']=_br34(P34+'18_b',[{'Count_CR5':'+1'},{'LuckyPoint':'+3'}],P34+'19_CTRL')
expect34[P34+'19_CTRL']=_sel34(P34+'19',(('言わねぇ',P34+'19_a_CTRL'),('知らねぇ',P34+'19_b_CTRL')))
expect34[P34+'19_a_CTRL']=_br34(P34+'19_a',[{'Count_Baxy':'+1'},{'LuckyPoint':'+5'}],P34+'20_CTRL')
expect34[P34+'19_b_CTRL']=chain25(P34+'19_b',P34+'20_CTRL')
expect34[P34+'20_CTRL']=_sel34(P34+'20',(('デイバンには戻らねえ',P34+'20_a_CTRL'),('殺す価値もねぇ、ってのか？',P34+'20_b_CTRL')))
expect34[P34+'20_a_CTRL']=_br34(P34+'20_a',[{'Count_Baxy':'+1'},{'LuckyPoint':'+5'}],P34+'21_CTRL')
expect34[P34+'20_b_CTRL']=_br34(P34+'20_b',[{'Count_CR5':'+1'},{'LuckyPoint':'+3'}],P34+'21_CTRL')
_cr5le34={'query':[{'value':'5','exp':'<=','name':'Count_CR5'}],'type':'and'}
expect34[P34+'21_CTRL']=_gate33(P34+'21',_cr5le34,P34+'21_a_CTRL',P34+'21_b_CTRL')
expect34[P34+'21_a_CTRL']=chain25(P34+'21_a',P34+'22_CTRL')
expect34[P34+'21_b_CTRL']=chain25(P34+'21_b',P34+'22_CTRL')
expect34[P34+'22_CTRL']=chain25(P34+'22','__rockwell04_01town_CTRL')
assert len(expect34)==21,len(expect34)
for key,expected in expect34.items():
 assert key in points,key
 assert source_commands34(key)==expected,(key,source_commands34(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif34={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
evmp=body_events31(P34+'14_MemPart')
assert [(x['after_source_block'],x['command']) for x in evmp]==[(0,'if'),(0,'else'),(0,'endif'),(21,'if'),(21,'else'),(21,'endif')],evmp
assert all(x['data']==stdif34 for x in evmp if x['command']=='if'),evmp
ev14=body_events31(P34+'14')
assert [(x['after_source_block'],x['command']) for x in ev14]==[(11,'params'),(11,'if'),(11,'params'),(11,'endif'),(11,'call'),(11,'params'),(11,'call')],ev14
assert ev14[0]['data']=={'randomFlg':False,'parameter':{'LuckyExceed':'=0'},'global':False},ev14[0]
assert ev14[1]['data']=={'query':[{'value':70,'name':'LuckyPoint','exp':'>'}],'type':'or'},ev14[1]
assert ev14[2]['data']=={'randomFlg':False,'parameter':{'LuckyPoint':'=70'},'global':False},ev14[2]
assert ev14[4]['data']=={'clearAfter':False,'id':'__LuckyProcess'},ev14[4]
assert ev14[5]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},ev14[5]
assert ev14[6]['data']=={'clearAfter':False,'id':P34+'14_MemPart'},ev14[6]
memo34={P34+'17_a':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a')],P34+'17_b':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b')],P34+'18_a':[(5,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a')],P34+'18_b':[(1,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b')],P34+'19_a':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a')],P34+'20_a':[(1,'Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a')],P34+'20_b':[(7,'Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b')]}
for k,mems in memo34.items():
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev if x['command']!='message']==[(p,'params') for p,_m in mems],(k,ev)
 for pos,mk in mems:
  assert any(x['after_source_block']==pos and x['command']=='params' and list(x['data']['parameter'].keys())[0]==mk for x in ev),(k,pos)
special34={P34+'14',P34+'14_MemPart'}|set(memo34)
assert all(body_events31(k)==[] for k in keys34-special34),[k for k in keys34-special34 if body_events31(k)]
order.append(('chapter','Роквелл — «Дайана Палас»: переговоры с Чикаго'))
order.append(('note','После плохой концовки-альтернативы Дейв приводит Джана к Итану; Бакши пугает чикагских боссов маской содранного лица Гонсалеса и удерживает бухгалтерию как залог. В dianapalace14 после 11-го блока LuckyPoint обрезается до 70 и идёт вложенное воспоминание MemPart.'))
order.extend(walk_section(P34+'13'))
order.extend(walk_section(P34+'14'))
order.extend(walk_section(P34+'15'))
order.extend(walk_section(P34+'16'))
order.append(('chapter','Роквелл — «Дайана Палас»: Итан и Лаки-Дог'))
order.append(('note','Четыре выбора подряд: рассказать Итану или Бакши про Дейва (или промолчать), заявить «Не CR:5 уже» или спросить дело, «Не скажу» или «Не знаю», «Не вернусь» в Дайван или «Убить не стоит?». Итан освобождает Джана, называет его Лаки-Догом Алессандро и предлагает любой путь; при Count_CR5<=5 Бакши получает щенка поиграть подольше (21_a), иначе — короче (21_b). Финал: бухгалтерия спрятана в холстере на груди Джана, выход по пожарной лестнице к rockwell04_01town.'))
order.extend(walk_section(P34+'17'))
order.extend(walk_section(P34+'17_a'))
order.extend(walk_section(P34+'17_b'))
order.extend(walk_section(P34+'17_c'))
order.extend(walk_section(P34+'18'))
order.extend(walk_section(P34+'18_a'))
order.extend(walk_section(P34+'18_b'))
order.extend(walk_section(P34+'19'))
order.extend(walk_section(P34+'19_a'))
order.extend(walk_section(P34+'19_b'))
order.extend(walk_section(P34+'20'))
order.extend(walk_section(P34+'20_a'))
order.extend(walk_section(P34+'20_b'))
order.extend(walk_section(P34+'21'))
order.extend(walk_section(P34+'21_a'))
order.extend(walk_section(P34+'21_b'))
order.extend(walk_section(P34+'22'))


# Release035: Rockwell04 — Casablanca, Max the necklace, Norman's phone deal.
keys35={'__'+k for k in NEW035}
assert len(keys35)==23
def blocks35(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks35(k) for k in keys35)==787
assert sum(len(translations[k]) for k in keys35)==787
assert sum(sum(map(len,translations[k])) for k in keys35)==972
assert sum(1 for s in scene_stats if s['scene'] in keys35)==23
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys35)==314
def source_commands35(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
def _gd35(bv,cv):
 return {'query':[{'value':str(bv),'exp':'>=','name':'Count_Baxy'},{'value':str(cv),'exp':'<=','name':'Count_CR5'}],'type':'and'}
expect35={}
P35='__rockwell04_'
def _ch35(a,b):expect35[P35+a+'_CTRL']=chain25(P35+a,P35+b)
_ch35('01town','02casablanca01_CTRL')
_ch35('02casablanca01','02casablanca02_CTRL')
expect35[P35+'02casablanca02_CTRL']=_gate33(P35+'02casablanca02',_gd35(6,7),P35+'02casablanca02_sub_necklace_CTRL',P35+'02casablanca03_CTRL')
_ch35('02casablanca02_sub_necklace','02casablanca03_CTRL')
_ch35('02casablanca03','02casablanca04_CTRL')
_bx35={'query':[{'value':'3','exp':'>=','name':'Count_Baxy'}],'type':'and'}
expect35[P35+'02casablanca04_CTRL']=_gate33(P35+'02casablanca04',_bx35,P35+'02casablanca04_a01_CTRL',P35+'02casablanca04_b_CTRL')
_ch35('02casablanca04_a01','02casablanca04_a02_CTRL')
_ch35('02casablanca04_a02','02casablanca04_a03_CTRL')
_ch35('02casablanca04_a03','02casablanca05_CTRL')
_ch35('02casablanca04_b','02casablanca05_CTRL')
expect35[P35+'02casablanca05_CTRL']=_gate33(P35+'02casablanca05',_gd35(6,7),P35+'02casablanca05_sub_ethan_CTRL',P35+'02casablanca06_01_CTRL')
_ch35('02casablanca05_sub_ethan','02casablanca06_01_CTRL')
_ch35('02casablanca06_01','02casablanca06_02_CTRL')
_nm35={'query':[{'value':'5','exp':'<=','name':'Count_Baxy'},{'value':'8','exp':'>=','name':'Count_CR5'}],'type':'and'}
expect35[P35+'02casablanca06_02_CTRL']=_gate33(P35+'02casablanca06_02',_nm35,P35+'02casablanca06_sub_nightmare_CTRL',P35+'02casablanca07_CTRL')
_ch35('02casablanca06_sub_nightmare','02casablanca07_CTRL')
_ch35('02casablanca07','03town_CTRL')
expect35[P35+'03town_CTRL']=_sel34(P35+'03town',(('デラウェア川……',P35+'03town_a_CTRL'),('そんなことより',P35+'03town_b_CTRL')))
expect35[P35+'03town_a_CTRL']=[debug25(P35+'03town_a'),_p33(Count_CR5='-2'),('call',{'clearAfter':False,'id':P35+'03town_a'}),('call',{'clearAfter':True,'id':P35+'04casablanca_CTRL'})]
_ch35('03town_b','04casablanca_CTRL')
expect35[P35+'04casablanca_CTRL']=chain25(P35+'04casablanca','__rockwell05_01casablanca01_CTRL')
assert len(expect35)==20,len(expect35)
for key,expected in expect35.items():
 assert key in points,key
 assert source_commands35(key)==expected,(key,source_commands35(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif35={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
for k,nb in ((P35+'02casablanca03_MemPart',25),(P35+'02casablanca04_a03_MemPart',6),(P35+'02casablanca06_sub_nightmare_MemPart',8)):
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif35 for x in ev if x['command']=='if'),k
for hn,mp,hp in ((P35+'02casablanca03',P35+'02casablanca03_MemPart',29),(P35+'02casablanca04_a03',P35+'02casablanca04_a03_MemPart',43),(P35+'02casablanca06_sub_nightmare',P35+'02casablanca06_sub_nightmare_MemPart',15)):
 ev=body_events31(hn)
 assert [(x['after_source_block'],x['command']) for x in ev[:2]]==[(hp,'params'),(hp,'call')],hn
 assert ev[0]['data']=={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False},hn
 assert ev[1]['data']=={'clearAfter':False,'id':mp},hn
ev03=body_events31(P35+'02casablanca03')
assert [(x['after_source_block'],x['command']) for x in ev03]==[(29,'params'),(29,'call'),(44,'if'),(45,'endif')],ev03
assert ev03[2]['data']=={'query':[{'value':1,'name':'TextControl_MaxNecklace','exp':'=='}],'type':'or'},ev03[2]
evnk=body_events31(P35+'02casablanca02_sub_necklace')
assert [(x['after_source_block'],x['command']) for x in evnk]==[(18,'params')],evnk
assert evnk[0]['data']=={'randomFlg':False,'parameter':{'TextControl_MaxNecklace':'+1'},'global':False},evnk[0]
evma=body_events31(P35+'03town_a')
assert [(x['after_source_block'],x['command']) for x in evma]==[(18,'params')],evma
assert list(evma[0]['data']['parameter'].items())==[('Memo_Rockwell_Count_CR5_rockwell04_03town_a',chr(0x2010)+'脳内市長')],evma[0]
special35={P35+'02casablanca02_sub_necklace',P35+'02casablanca03',P35+'02casablanca03_MemPart',P35+'02casablanca04_a03',P35+'02casablanca04_a03_MemPart',P35+'02casablanca06_sub_nightmare',P35+'02casablanca06_sub_nightmare_MemPart',P35+'03town_a'}
assert all(body_events31(k)==[] for k in keys35-special35),[k for k in keys35-special35 if body_events31(k)]
order.append(('chapter','Роквелл — «Касабланка»: бордель Лили и Макс'))
order.append(('note','Джан и Бакши ночуют в бывшем борделе Лили-Ураган; Макс с медальоном удачи из журнала «Атлантис» оскорбляет Дейван и CR:5, за что получает по лицу от Джана и становится его «младшим братом». При Count_Baxy>=6 и Count_CR5<=7 Макс получает ожерелье (TextControl_MaxNecklace), от чего зависит одна строка в casablanca03.'))
order.extend(walk_section(P35+'01town'))
order.extend(walk_section(P35+'02casablanca01'))
order.extend(walk_section(P35+'02casablanca02'))
order.extend(walk_section(P35+'02casablanca02_sub_necklace'))
order.extend(walk_section(P35+'02casablanca03'))
order.append(('chapter','Роквелл — «Касабланка»: кухня Бакши и звонок Нормана'))
order.append(('note','Джан избивает Макса, но Бакши перевязывает ему разорванную руку и кормит «блинчиками» из капусты, картошки, бекона, муки и пива с вустерским соусом Ли-Перрин (ветка a при Count_Baxy>=3 длиннее, ветка b короче). Дейву звонит следователь Норман Эйнсуорт и предлагает сделку: бухгалтерию в обмен на арест Итана. При Count_Baxy<=5 и Count_CR5>=8 Джан видит кошмар с голосами братьев из семейства (sub_nightmare с MemPart).'))
order.extend(walk_section(P35+'02casablanca04'))
order.extend(walk_section(P35+'02casablanca04_a01'))
order.extend(walk_section(P35+'02casablanca04_a02'))
order.extend(walk_section(P35+'02casablanca04_a03'))
order.extend(walk_section(P35+'02casablanca04_b'))
order.extend(walk_section(P35+'02casablanca05'))
order.extend(walk_section(P35+'02casablanca05_sub_ethan'))
order.extend(walk_section(P35+'02casablanca06_01'))
order.extend(walk_section(P35+'02casablanca06_02'))
order.extend(walk_section(P35+'02casablanca06_sub_nightmare'))
order.extend(walk_section(P35+'02casablanca07'))
order.append(('chapter','Роквелл — город и возвращение в «Касабланку»'))
order.append(('note','Джан находит на столе пистолет, 50 долларов и записку Итана «Это дарю. Остальное как хочешь — E.M» и уходит бродить по умирающему Роквеллу. Выбор у Делавэра: ветка a (Count_CR5−2, журнал ‐Мэр в собственной голове, размышления о водных правах) или ветка b («Лучше другое» — сразу к Итану). Финал участка: Джан возвращается в «Касабланку» и Лили кормит его саламинным хлебом с чили и кукурузным сиропом; дальше — rockwell05_01casablanca01.'))
order.extend(walk_section(P35+'03town'))
order.extend(walk_section(P35+'03town_a'))
order.extend(walk_section(P35+'03town_b'))
order.extend(walk_section(P35+'04casablanca'))
P36='__rockwell05_'
order.append(('chapter','Роквелл — «Касабланка» и погоня с Бакши'))
order.append(('note','Джан и Бакши живут в «Касабланке» у Лили, когда чикагцы Дейва находят девочку Лили и открывают огонь; Макс привозит их на грузовике, и начинается погоня: Бакши, Макс и Джан уходят от чикагских машин по заводской зоне Роквелла.'))
order.extend(walk_section(P36+'01casablanca01'))
order.extend(walk_section(P36+'01casablanca02'))
order.extend(walk_section(P36+'01casablanca03'))
order.extend(walk_section(P36+'01casablanca04'))
order.extend(walk_section(P36+'02baksi01'))
order.extend(walk_section(P36+'02baksi02'))
order.append(('chapter','Роквелл — штурм штаба GD'))
order.append(('note','Грузовик Макса таранит здание штаба GD; Джан и Бакши врываются внутрь, поднимаются на четвёртый этаж и застают Дейва и Коломби, держащих Итана с ножом в столе. Джан показывает бухгалтерскую книгу и «стриптизом» отвлекает Коломби, а Бакши возвращает ему пулю, проглоченную в тюрьме.'))
order.extend(walk_section(P36+'02baksi03'))
order.extend(walk_section(P36+'02baksi04'))
order.extend(walk_section(P36+'02baksi05'))
order.extend(walk_section(P36+'03gdhq01'))
order.extend(walk_section(P36+'03gdhq02'))
order.extend(walk_section(P36+'03gdhq03'))
order.extend(walk_section(P36+'03gdhq04'))
order.extend(walk_section(P36+'03gdhq05'))
order.extend(walk_section(P36+'03gdhq06'))
order.extend(walk_section(P36+'03gdhq07'))
order.extend(walk_section(P36+'03gdhq08'))
order.append(('chapter','Роквелл — канал: драка с Итаном'))
order.append(('note','Итан вырывает нож из своей руки и приковывает им Дейва к столу, затем вместе с Джаном и Бакши прыгает из горящего офиса в канал. Джан и Итан дерутся на бетонной набережной канала, пока Бакши не поднимает раненого Джана на плечо. При Count_Baxy>=6 дальше — rockwell06, иначе — нормальный финал (normalend).'))
order.extend(walk_section(P36+'03gdhq09'))
order.extend(walk_section(P36+'04canal01'))
order.extend(walk_section(P36+'04canal02'))
order.extend(walk_section(P36+'04canal03'))
order.extend(walk_section(P36+'04canal04'))
order.extend(walk_section(P36+'04canal04_normalend'))
P37='__rockwell06_'
order.append(('chapter','Роквелл — «Касабланка»: татуировка GD'))
order.append(('note','Джан соглашается вступить в GD: Бакши раскалённым ножом вырезает ему татуировку «GD» на животе (при Count_Baxy>=8 — ветка 08_sub с душем у Боуика, иначе Джан сразу засыпает в «Касабланке»). Итан отдаёт чикагцам бухгалтерскую книгу и поручает Джану и Бакши идти в Дэ́йван войной на CR:5 под прикрытием старого контракта с Капоне.'))
order.extend(walk_section(P37+'01casablanca01'))
order.extend(walk_section(P37+'01casablanca02'))
order.extend(walk_section(P37+'01casablanca03'))
order.extend(walk_section(P37+'01casablanca04'))
order.extend(walk_section(P37+'01casablanca05'))
order.extend(walk_section(P37+'01casablanca06'))
order.extend(walk_section(P37+'01casablanca07'))
order.extend(walk_section(P37+'01casablanca08'))
order.extend(walk_section(P37+'01casablanca08_sub'))
order.extend(walk_section(P37+'01casablanca09'))
order.extend(walk_section(P37+'02book'))
order.append(('chapter','Роквелл — Дэ́йван: новый план Итана'))
order.extend(walk_section('__rockwell07_01casablanca01'))
order.extend(walk_section('__rockwell07_01casablanca02'))
order.extend(walk_section('__rockwell07_01casablanca03'))
order.append(('chapter','Роквелл — Боуик: ловушка Нормана'))
order.extend(walk_section('__rockwell08_02bowick'))
order.append(('chapter','Ветка Дайван — начало (батч 040)'))
order.append(('note','Секции divan01_01cantare01–divan02_05gamba02 в порядке следования контроллеров; MemPart-сцены вызываются из родительских секций, поэтому здесь не дублируются. Дальше ветка продолжается следующими сборками.'))
for _s in NEW040:
 if not _s.endswith('_MemPart'):order.extend(walk_section('__'+_s))
for _s in NEW041:
 if not _s.endswith('_MemPart'):order.extend(walk_section('__'+_s))
order.extend(walk_section('__divan02_08utopia06_a_flashback'))
order.append(('note','Роквелл переведён целиком: rockwell01–rockwell08, включая ветку душа у Боуика (Count_Baxy>=8), бухгалтерскую книгу Итана, поход в Дэ́йван и сцену в Боуике, где следователь Норман Эйнсуорт убивает семью фермеров и подставляет Джана. Далее — ветка divan (__divan00_start).'))
# Release037: Rockwell06-08 -- GD tattoo, Ethan book, Dawan plan, Bowick trap.
keys37={'__'+k for k in NEW037}
assert len(keys37)==16
def blocks37(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks37(k) for k in keys37)==838
assert sum(len(translations[k]) for k in keys37)==838
assert sum(sum(map(len,translations[k])) for k in keys37)==1044
assert sum(1 for s in scene_stats if s['scene'] in keys37)==16
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys37)==463
def source_commands37(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect37={}
def _ch37(a,b):expect37[P37+a+'_CTRL']=chain25(P37+a,P37+b)
_ch37('01casablanca01','01casablanca02_CTRL')
_ch37('01casablanca02','01casablanca03_CTRL')
_ch37('01casablanca03','01casablanca04_CTRL')
def _lck37(a,b,v='-10'):expect37[P37+a+'_CTRL']=[debug25(P37+a),('call',{'clearAfter':False,'id':P37+a}),('params',{'global':False,'randomFlg':False,'parameter':{'LuckyPoint':v}}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':P37+b})]
_lck37('01casablanca04','01casablanca05_CTRL')
_ch37('01casablanca05','01casablanca06_CTRL')
_lck37('01casablanca06','01casablanca07_CTRL')
_ch37('01casablanca07','01casablanca08_CTRL')
_bx8={'query':[{'value':'8','exp':'>=','name':'Count_Baxy'}],'type':'and'}
expect37[P37+'01casablanca08_CTRL']=_gate33(P37+'01casablanca08',_bx8,P37+'01casablanca08_sub_CTRL',P37+'01casablanca09_CTRL')
_lck37('01casablanca08_sub','01casablanca09_CTRL','-20')
_ch37('01casablanca09','02book_CTRL')
expect37[P37+'02book_CTRL']=chain25(P37+'02book','__rockwell07_01casablanca01_CTRL')
expect37['__rockwell07_01casablanca01_CTRL']=chain25('__rockwell07_01casablanca01','__rockwell07_01casablanca02_CTRL')
expect37['__rockwell07_01casablanca02_CTRL']=chain25('__rockwell07_01casablanca02','__rockwell07_01casablanca03_CTRL')
expect37['__rockwell07_01casablanca03_CTRL']=chain25('__rockwell07_01casablanca03','__rockwell08_02bowick_CTRL')
expect37['__rockwell08_02bowick_CTRL']=chain25('__rockwell08_02bowick','__rockwell99_clear_CTRL')
expect37['__rockwell99_clear_CTRL']=chain25('__rockwell99_clear','__divan00_start_CTRL')
assert len(expect37)==16,len(expect37)
for key,expected in expect37.items():
 assert key in points,key
 assert source_commands37(key)==expected,(key,source_commands37(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif37={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
for k,nb in ((P37+'01casablanca02_MemPart',14),(P37+'01casablanca04_MemPart',69),(P37+'01casablanca06_MemPart',103),(P37+'01casablanca08_sub_MemPart',86)):
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif37 for x in ev if x['command']=='if'),k
for hn,mp,hp in ((P37+'01casablanca02',P37+'01casablanca02_MemPart',41),(P37+'01casablanca04',P37+'01casablanca04_MemPart',0),(P37+'01casablanca06',P37+'01casablanca06_MemPart',0),(P37+'01casablanca08_sub',P37+'01casablanca08_sub_MemPart',0)):
 ev=body_events31(hn)
 assert (hp,'params') in [(x['after_source_block'],x['command']) for x in ev],hn
 assert (hp,'call') in [(x['after_source_block'],x['command']) for x in ev],hn
special37={P37+'01casablanca02',P37+'01casablanca02_MemPart',P37+'01casablanca04_MemPart',P37+'01casablanca06_MemPart',P37+'01casablanca08_sub_MemPart',P37+'01casablanca09'}
assert all(body_events31(k)==[] for k in keys37-special37),[k for k in keys37-special37 if body_events31(k)]
# Release036: Rockwell05 — Casablanca siege, Baksi chase, GD HQ assault, canal fight.
keys36={'__'+k for k in NEW036}
assert len(keys36)==27
def blocks36(k):return len(pattern.findall(orig[points[k][0]:points[k][1]].decode()))
assert sum(blocks36(k) for k in keys36)==1256
assert sum(len(translations[k]) for k in keys36)==1256
assert sum(sum(map(len,translations[k])) for k in keys36)==1647
assert sum(1 for s in scene_stats if s['scene'] in keys36)==27
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys36)==556
def source_commands36(k):
 aa,zz=points[k];return get_commands(orig[aa:zz].decode())
expect36={}
def _ch36(a,b):expect36[P36+a+'_CTRL']=chain25(P36+a,P36+b)
_ch36('01casablanca01','01casablanca02_CTRL')
_ch36('01casablanca02','01casablanca03_CTRL')
_ch36('01casablanca03','01casablanca04_CTRL')
_ch36('01casablanca04','02baksi01_CTRL')
_ch36('02baksi01','02baksi02_CTRL')
_ch36('02baksi02','02baksi03_CTRL')
_ch36('02baksi03','02baksi04_CTRL')
_ch36('02baksi04','02baksi05_CTRL')
_ch36('02baksi05','03gdhq01_CTRL')
_ch36('03gdhq01','03gdhq02_CTRL')
_ch36('03gdhq02','03gdhq03_CTRL')
_ch36('03gdhq03','03gdhq04_CTRL')
_ch36('03gdhq04','03gdhq05_CTRL')
_ch36('03gdhq05','03gdhq06_CTRL')
_ch36('03gdhq06','03gdhq07_CTRL')
_ch36('03gdhq07','03gdhq08_CTRL')
_ch36('03gdhq08','03gdhq09_CTRL')
_ch36('03gdhq09','04canal01_CTRL')
_ch36('04canal01','04canal02_CTRL')
_ch36('04canal02','04canal03_CTRL')
_ch36('04canal03','04canal04_CTRL')
_bx36={'query':[{'value':'6','exp':'>=','name':'Count_Baxy'}],'type':'and'}
expect36[P36+'04canal04_CTRL']=_gate33(P36+'04canal04',_bx36,'__rockwell06_01casablanca01_CTRL',P36+'04canal04_normalend_CTRL')
expect36[P36+'04canal04_normalend_CTRL']=chain25(P36+'04canal04_normalend','__EndingNormal')
assert len(expect36)==23,len(expect36)
for key,expected in expect36.items():
 assert key in points,key
 assert source_commands36(key)==expected,(key,source_commands36(key))
 if key not in UI_KEYS:assert key not in new_scenes,key
stdif36={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
for k,nb in ((P36+'02baksi02_MemPart',62),(P36+'03gdhq08_MemPart',9),(P36+'04canal01_A_MemPart',4),(P36+'04canal01_B_MemPart',13)):
 ev=body_events31(k)
 assert [(x['after_source_block'],x['command']) for x in ev]==[(0,'if'),(0,'else'),(0,'endif'),(nb,'if'),(nb,'else'),(nb,'endif')],k
 assert all(x['data']==stdif36 for x in ev if x['command']=='if'),k
for hn,mp,hp in ((P36+'02baksi02',P36+'02baksi02_MemPart',23),(P36+'03gdhq08',P36+'03gdhq08_MemPart',47),(P36+'04canal01',P36+'04canal01_A_MemPart',11),(P36+'04canal01',P36+'04canal01_B_MemPart',39)):
 ev=body_events31(hn)
 assert (hp,'params') in [(x['after_source_block'],x['command']) for x in ev],hn
 assert (hp,'call') in [(x['after_source_block'],x['command']) for x in ev],hn
special36={P36+'02baksi02',P36+'02baksi02_MemPart',P36+'03gdhq08',P36+'03gdhq08_MemPart',P36+'04canal01',P36+'04canal01_A_MemPart',P36+'04canal01_B_MemPart'}
assert all(body_events31(k)==[] for k in keys36-special36),[k for k in keys36-special36 if body_events31(k)]


def positions25():
 pos={}
 for i,(k,b) in enumerate(x for x in order if x[0] not in ('chapter','note','heading')):
  pos[(k,b)]=i
 return pos
pos25=positions25()
def first25(k):
 if k in hosts and hosts[k]==0:return (k+'_MemPart',1)
 return (k,1)
def last25(k):
 if k in hosts and hosts[k]==len(translations[k]):return (k+'_MemPart',len(translations[k+'_MemPart']))
 return (k,len(translations[k]))
def adj25(prev,nxt):
 i1=pos25[last25(prev)];i2=pos25[first25(nxt)]
 assert i1<i2,(prev,nxt)
 assert i2==i1+1,(prev,nxt)
# Linear reading chain; MemPart-first and MemPart-last hosts are anchored by their MemPart.
seq25=[e(n) for n in range(1,23)]+[bad]+[e(n) for n in range(23,31)]+[a(n) for n in range(1,5)]
for x,y in zip(seq25,seq25[1:]):adj25(x,y)
for k,pos in hosts.items():
 if pos==0:
  assert pos25[(k+'_MemPart',len(translations[k+'_MemPart']))]+1==pos25[(k,1)],k
 elif pos==len(translations[k]):
  assert pos25[(k+'_MemPart',1)]==pos25[(k,pos)]+1,k
 else:
  assert pos25[(k+'_MemPart',1)]==pos25[(k,pos)]+1,k
  assert pos25[(k,pos+1)]==pos25[(k+'_MemPart',len(translations[k+'_MemPart']))]+1,k
# Every day-7 and afterstory block appears exactly once, ascending.
_seen25={}
for key,bi in order:
 if key in ('chapter','note','heading'):continue
 _seen25.setdefault(key,[]).append(bi)
assert all(v==list(range(1,len(v)+1)) for v in _seen25.values())
assert {k:len(v) for k,v in _seen25.items() if k in keys25}=={k:len(translations[k]) for k in keys25}
assert set(_seen25)==set(translations)

# Linear reading chain for Luchino scenes 001-018 and coverage materials.
seq28=['__as01_bernardo_049_MemPart']+['__as02_luchino_%03d'%i for i in range(1,9)]+['__as02_luchino_009_MemPart']+['__as02_luchino_%03d'%i for i in range(10,19)]
for x,y in zip(seq28,seq28[1:]):adj25(x,y)
linear28=[('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)) for n in range(1,18)]+[('__as02_luchino_018','__as02_luchino_019_CTRL')]
assert len(linear28)==18
linear28=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear28]
as02cov28={'prefix':'__as02_luchino_','sections':['__'+k for k in NEW028],'source_blocks':1046,
 'voiced_blocks':456,'screens':1152,'complete':False,'next_untranslated':'__as02_luchino_019',
 'route_name':'ルキーノ：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as02_coverage_028.json').write_text(json.dumps(as02cov28,ensure_ascii=False,indent=2))
(MAT/'as02_linear_transitions_028.json').write_text(json.dumps(linear28,ensure_ascii=False,indent=2))
report.update({'as02_028_sections':18,'as02_028_source_blocks':1046,'as02_028_voiced_blocks':456,
 'as02_028_screens':1152,'as02_afterstory_sections':18,'as02_afterstory_complete':False,
 'as02_next_untranslated':'__as02_luchino_019'})

# Linear reading chain for Luchino scenes 019-047 and coverage materials.
seq29=['__as02_luchino_018']+['__as02_luchino_%03d'%i for i in range(19,39)]
for x,y in zip(seq29,seq29[1:]):adj25(x,y)
assert pos25[('__as02_luchino_038_MemPart',1)]==pos25[('__as02_luchino_038',77)]+1
adj25('__as02_luchino_038_MemPart','__as02_luchino_039')
seq29b=['__as02_luchino_%03d'%i for i in range(39,47)]+['__as02_luchino_047_MemPart']
for x,y in zip(seq29b,seq29b[1:]):adj25(x,y)
linear29=[('__as02_luchino_018','__as02_luchino_019_CTRL')]+[('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)) for n in range(19,47)]+[('__as02_luchino_047','__as02_luchino_END_CTRL')]
assert len(linear29)==30
linear29=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear29]
as02cov29={'prefix':'__as02_luchino_','sections':['__'+k for k in NEW028+NEW029],'source_blocks':2485,
 'voiced_blocks':1135,'screens':2926,'complete':True,'next_untranslated':None,
 'route_name':'ルキーノ：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as02_coverage_029.json').write_text(json.dumps(as02cov29,ensure_ascii=False,indent=2))
(MAT/'as02_linear_transitions_029.json').write_text(json.dumps(linear29,ensure_ascii=False,indent=2))
report.update({'as02_029_sections':30,'as02_029_source_blocks':1439,'as02_029_voiced_blocks':679,
 'as02_029_screens':1774,'as02_afterstory_sections':48,'as02_afterstory_complete':True,
 'as02_next_untranslated':None})

# Linear reading chain for Giuliano scenes 001-030 and coverage materials.
assert pos25[('__as03_giulio_001_MemPart',1)]==pos25[('__as03_giulio_001',5)]+1
adj25('__as03_giulio_001_MemPart','__as03_giulio_002')
assert pos25[('__as03_giulio_002_MemPart',1)]==pos25[('__as03_giulio_002',20)]+1
adj25('__as03_giulio_002_MemPart','__as03_giulio_003')
seq30=['__as03_giulio_%03d'%i for i in range(3,29)]
for x,y in zip(seq30,seq30[1:]):adj25(x,y)
assert pos25[('__as03_giulio_028_MemPart',1)]==pos25[('__as03_giulio_028',27)]+1
adj25('__as03_giulio_028_MemPart','__as03_giulio_029')
adj25('__as03_giulio_029','__as03_giulio_030')
linear30=[('__as03_giulio_%03d'%n,'__as03_giulio_%03d_CTRL'%(n+1)) for n in range(1,30)]+[('__as03_giulio_030','__as03_giulio_END_CTRL')]
assert len(linear30)==30
linear30=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear30]
as03cov30={'prefix':'__as03_giulio_','sections':['__'+k for k in NEW030],'source_blocks':1694,
 'voiced_blocks':958,'screens':2083,'complete':True,'next_untranslated':None,
 'route_name':'ジュリオ：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as03_coverage_030.json').write_text(json.dumps(as03cov30,ensure_ascii=False,indent=2))
(MAT/'as03_linear_transitions_030.json').write_text(json.dumps(linear30,ensure_ascii=False,indent=2))
report.update({'as03_030_sections':33,'as03_030_source_blocks':1694,'as03_030_voiced_blocks':958,
 'as03_030_screens':2083,'as03_afterstory_sections':64,'as03_afterstory_complete':True,
 'as03_next_untranslated':None})

# Linear reading chain for Ivan scenes 001-041 and coverage materials.
seq31=['__as04_ivan_%03d'%i for i in range(1,9)]+['__as04_ivan_009_MemPart']+['__as04_ivan_%03d'%i for i in range(10,18)]
for x,y in zip(seq31,seq31[1:]):adj25(x,y)
assert pos25[('__as04_ivan_017_MemPart',1)]==pos25[('__as04_ivan_017',99)]+1
assert pos25[('__as04_ivan_017',100)]==pos25[('__as04_ivan_017_MemPart',8)]+1
adj25('__as04_ivan_017','__as04_ivan_018')
seq31b=['__as04_ivan_%03d'%i for i in range(18,41)]+['__as04_ivan_041_MemPart']
for x,y in zip(seq31b,seq31b[1:]):adj25(x,y)
linear31=[('__as04_ivan_%03d'%n,'__as04_ivan_%03d_CTRL'%(n+1)) for n in range(1,41)]+[('__as04_ivan_041','__as04_ivan_END_CTRL')]
assert len(linear31)==41
linear31=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear31]
as04cov31={'prefix':'__as04_ivan_','sections':['__'+k for k in NEW031],'source_blocks':2107,
 'voiced_blocks':966,'screens':2265,'complete':True,'next_untranslated':None,
 'route_name':'イヴァン：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as04_coverage_031.json').write_text(json.dumps(as04cov31,ensure_ascii=False,indent=2))
(MAT/'as04_linear_transitions_031.json').write_text(json.dumps(linear31,ensure_ascii=False,indent=2))
report.update({'as04_031_sections':42,'as04_031_source_blocks':2107,'as04_031_voiced_blocks':966,
 'as04_031_screens':2265,'as04_afterstory_sections':86,'as04_afterstory_complete':True,
 'as04_next_untranslated':None})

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

# Linear reading chain for Diana Palace and coverage materials.
seq33=[P33+'01',P33+'02',P33+'03',P33+'04_MemPart',P33+'04_sub_cr5',P33+'05',P33+'06',P33+'06_sub01_ethan',P33+'07_a',P33+'07_b',P33+'08',P33+'08_sub',P33+'09',P33+'09_a01',P33+'09_b01',P33+'09_b01_a01',P33+'09_b01_b01',P33+'09_b01_b02',P33+'10',P33+'10_sub_ethan',P33+'11',P33+'11_sub_ethan',P33+'12',P33+'12_badend01',P33+'12_badend01_sub',P33+'12_badend02',P33+'12_badend03']
for x,y in zip(seq33,seq33[1:]):adj25(x,y)
assert pos25[(P33+'11_MemPart',1)]==pos25[(P33+'11',14)]+1
assert pos25[(P33+'11',15)]==pos25[(P33+'11_MemPart',11)]+1
assert pos25[(P33+'12_badend03_MemPart',1)]==pos25[(P33+'12_badend03',55)]+1
transitions33=[]
for _k,_exp in expect33.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions33.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions33)==32
rockwellcov33={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033],'source_blocks':2199,
 'voiced_blocks':790,'screens':2606,'complete':False,'next_untranslated':'__rockwell03_03dianapalace13',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_033.json').write_text(json.dumps(rockwellcov33,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_033.json').write_text(json.dumps(transitions33,ensure_ascii=False,indent=2))
report.update({'rockwell_033_sections':29,'rockwell_033_source_blocks':686,'rockwell_033_voiced_blocks':249,
 'rockwell_033_screens':796,'rockwell_033_complete':False,
 'rockwell_next_untranslated':'__rockwell03_03dianapalace13',
 'rockwell_afterstory_sections':82})

# Linear reading chain for Diana Palace continuation and coverage materials.
seq34=[P34+'13',P34+'14',P34+'15',P34+'16',P34+'17',P34+'17_a',P34+'17_b',P34+'17_c',P34+'18',P34+'18_a',P34+'18_b',P34+'19',P34+'19_a',P34+'19_b',P34+'20',P34+'20_a',P34+'20_b',P34+'21',P34+'21_a',P34+'21_b',P34+'22']
for x,y in zip(seq34,seq34[1:]):adj25(x,y)
assert pos25[(P34+'14_MemPart',1)]==pos25[(P34+'14',11)]+1
assert pos25[(P34+'14',12)]==pos25[(P34+'14_MemPart',21)]+1
transitions34=[]
for _k,_exp in expect34.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions34.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions34)==21
rockwellcov34={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034],'source_blocks':3356,
 'voiced_blocks':1350,'screens':3917,'complete':False,'next_untranslated':'__rockwell04_01town',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_034.json').write_text(json.dumps(rockwellcov34,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_034.json').write_text(json.dumps(transitions34,ensure_ascii=False,indent=2))
report.update({'rockwell_034_sections':22,'rockwell_034_source_blocks':471,'rockwell_034_voiced_blocks':311,
 'rockwell_034_screens':515,'rockwell_034_complete':False,
 'rockwell_next_untranslated':'__rockwell04_01town',
 'rockwell_afterstory_sections':104})

# Linear reading chain for Rockwell04 and coverage materials.
seq35=[P35+'01town',P35+'02casablanca01',P35+'02casablanca02',P35+'02casablanca02_sub_necklace',P35+'02casablanca03',P35+'02casablanca04',P35+'02casablanca04_a01',P35+'02casablanca04_a02',P35+'02casablanca04_a03',P35+'02casablanca04_b',P35+'02casablanca05',P35+'02casablanca05_sub_ethan',P35+'02casablanca06_01',P35+'02casablanca06_02',P35+'02casablanca06_sub_nightmare',P35+'02casablanca06_sub_nightmare_MemPart',P35+'02casablanca07',P35+'03town',P35+'03town_a',P35+'03town_b',P35+'04casablanca']
for x,y in zip(seq35,seq35[1:]):adj25(x,y)
assert pos25[(P35+'02casablanca03_MemPart',1)]==pos25[(P35+'02casablanca03',29)]+1
assert pos25[(P35+'02casablanca03',30)]==pos25[(P35+'02casablanca03_MemPart',25)]+1
assert pos25[(P35+'02casablanca04_a03_MemPart',1)]==pos25[(P35+'02casablanca04_a03',43)]+1
assert pos25[(P35+'02casablanca04_a03',44)]==pos25[(P35+'02casablanca04_a03_MemPart',6)]+1
assert pos25[(P35+'02casablanca06_sub_nightmare_MemPart',1)]==pos25[(P35+'02casablanca06_sub_nightmare',15)]+1
transitions35=[]
for _k,_exp in expect35.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions35.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions35)==20
rockwellcov35={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034+NEW035],'source_blocks':4143,
 'voiced_blocks':1664,'screens':4889,'complete':False,'next_untranslated':'__rockwell05_01casablanca01',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_035.json').write_text(json.dumps(rockwellcov35,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_035.json').write_text(json.dumps(transitions35,ensure_ascii=False,indent=2))
report.update({'rockwell_035_sections':23,'rockwell_035_source_blocks':787,'rockwell_035_voiced_blocks':314,
 'rockwell_035_screens':972,'rockwell_035_complete':False,
 'rockwell_next_untranslated':'__rockwell05_01casablanca01',
 'rockwell_afterstory_sections':127})
# Linear reading chain for Rockwell05 and coverage materials.
seq36=[P36+'01casablanca01',P36+'01casablanca02',P36+'01casablanca03',P36+'01casablanca04',P36+'02baksi01',P36+'02baksi02',P36+'02baksi02_MemPart',P36+'02baksi03',P36+'02baksi04',P36+'02baksi05',P36+'03gdhq01',P36+'03gdhq02',P36+'03gdhq03',P36+'03gdhq04',P36+'03gdhq05',P36+'03gdhq06',P36+'03gdhq07',P36+'03gdhq08',P36+'03gdhq08_MemPart',P36+'03gdhq09',P36+'04canal01',P36+'04canal02',P36+'04canal03',P36+'04canal04',P36+'04canal04_normalend_MemPart']
for x,y in zip(seq36,seq36[1:]):adj25(x,y)
assert pos25[(P36+'04canal01_A_MemPart',1)]==pos25[(P36+'04canal01',11)]+1
assert pos25[(P36+'04canal01',12)]==pos25[(P36+'04canal01_A_MemPart',4)]+1
assert pos25[(P36+'04canal01_B_MemPart',1)]==pos25[(P36+'04canal01',39)]+1
assert pos25[(P36+'04canal01',40)]==pos25[(P36+'04canal01_B_MemPart',13)]+1
transitions36=[]
for _k,_exp in expect36.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions36.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions36)==23
rockwellcov36={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034+NEW035+NEW036],'source_blocks':5399,
 'voiced_blocks':2220,'screens':6536,'complete':False,'next_untranslated':'__rockwell06_01casablanca01',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_036.json').write_text(json.dumps(rockwellcov36,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_036.json').write_text(json.dumps(transitions36,ensure_ascii=False,indent=2))
report.update({'rockwell_036_sections':27,'rockwell_036_source_blocks':1256,'rockwell_036_voiced_blocks':556,
 'rockwell_036_screens':1647,'rockwell_036_complete':False,
 'rockwell_next_untranslated':'__rockwell06_01casablanca01',
 'rockwell_afterstory_sections':154})
# Linear reading chain for Rockwell06-08 and coverage materials.
seq37=[P37+'01casablanca01',P37+'01casablanca02',P37+'01casablanca03',P37+'01casablanca04_MemPart',P37+'01casablanca05',P37+'01casablanca06_MemPart',P37+'01casablanca07',P37+'01casablanca08',P37+'01casablanca08_sub_MemPart',P37+'01casablanca09',P37+'02book','__rockwell07_01casablanca01','__rockwell07_01casablanca02','__rockwell07_01casablanca03','__rockwell08_02bowick']
for x,y in zip(seq37,seq37[1:]):adj25(x,y)
assert pos25[(P37+'01casablanca02_MemPart',1)]==pos25[(P37+'01casablanca02',41)]+1
assert pos25[(P37+'01casablanca02',42)]==pos25[(P37+'01casablanca02_MemPart',14)]+1
transitions37=[]
for _k,_exp in expect37.items():
 _nxts=[_d['id'] for _c,_d in _exp if _c=='call' and _d.get('clearAfter')]
 transitions37.append({'control':_k,'next_controls':_nxts,'control_unchanged':_k not in UI_KEYS,'source_chain_verified':True})
assert len(transitions37)==16
rockwellcov37={'prefix':'__rockwell','sections':['__'+k for k in NEW032+NEW033+NEW034+NEW035+NEW036+NEW037],'source_blocks':6237,
 'voiced_blocks':2683,'screens':7580,'complete':True,'next_untranslated':'__divan00_start',
 'route_name':'ロックウェル編','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'rockwell_coverage_037.json').write_text(json.dumps(rockwellcov37,ensure_ascii=False,indent=2))
(MAT/'rockwell_transitions_037.json').write_text(json.dumps(transitions37,ensure_ascii=False,indent=2))
report.update({'rockwell_037_sections':16,'rockwell_037_source_blocks':838,'rockwell_037_voiced_blocks':463,
 'rockwell_037_screens':1044,'rockwell_037_complete':True,
 'rockwell_next_untranslated':'__divan00_start',
 'rockwell_afterstory_sections':170})
keys40={'__'+k for k in NEW040}
assert len(keys40)==33
assert sum(len(translations[k]) for k in keys40)==1479
assert sum(sum(map(len,translations[k])) for k in keys40)==1780
assert sum(1 for s in scene_stats if s['scene'] in keys40)==33
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys40)==798
coverage40={'prefix':'__divan','text_sections':sorted(keys40),'source_blocks':1479,'voiced_blocks':798,'screens':1780,'all_text_sections_translated':True,'batch':'040','includes_all_alternatives':True,'next_batch':'divan02_05gamba03 onward (suffix 041)'}
(MAT/'divan_coverage_040.json').write_text(json.dumps(coverage40,ensure_ascii=False,indent=1),encoding='utf-8')
report.update({'divan_040':True,'divan_sections_040':33,'divan_blocks_040':1479,'divan_voiced_040':798,'divan_screens_040':1780,
 'revision_note':'Divan branch batch 040: new quality translations from JP blocks of divan00_start..divan02_05gamba02 (33 text sections, 1479 blocks; divan00_start is a zero-block host). Natural pagination (rewrap_divan: voiced 1 page <=3 lines 900/900/700px, unvoiced <=41 chars/570px). All previous sections keep their 039 texts.'})
report.update({'divan_coverage_040':coverage40,'divan_batch_040_complete':True})
keys41={'__'+k for k in NEW041}
assert len(keys41)==31
assert sum(len(translations[k]) for k in keys41)==1455
assert sum(sum(map(len,translations[k])) for k in keys41)==1693
assert sum(1 for s in scene_stats if s['scene'] in keys41)==31
assert sum(s['voiced_blocks'] for s in scene_stats if s['scene'] in keys41)==819
coverage41={'prefix':'__divan','text_sections':sorted(keys41),'source_blocks':1455,'voiced_blocks':819,'screens':1693,'all_text_sections_translated':True,'batch':'041','includes_all_alternatives':True,'next_batch':'divan03_03portoffice onward (suffix 042)'}
(MAT/'divan_coverage_041.json').write_text(json.dumps(coverage41,ensure_ascii=False,indent=1),encoding='utf-8')
report.update({'divan_041':True,'divan_sections_041':31,'divan_blocks_041':1455,'divan_voiced_041':819,'divan_screens_041':1693,
 'revision_note':'Divan branch batches 040-041: new translations from JP blocks (040: divan00_start..divan02_05gamba02, 1479 blocks; 041: divan02_05gamba03..divan03_02force, 1455 blocks). Natural pagination (rewrap_divan). All previous sections keep their 040 texts.'})
report.update({'divan_coverage_041':coverage41,'divan_batch_041_complete':True})









# Linear reading chain for scenes 026-049 and coverage materials.
seq27=['__as01_bernardo_025']+['__'+k for k in C27]+['__as01_bernardo_049_MemPart']
for x,y in zip(seq27,seq27[1:]):adj25(x,y)
linear27=[('__'+x,'__'+y+'_CTRL') for x,y in zip(C27,C27[1:])]+[('__as01_bernardo_048','__as01_bernardo_049_CTRL')]
assert len(linear27)==23
linear27=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear27]
as01cov27={'prefix':'__as01_bernardo_','sections':['__'+k for k in R27],'source_blocks':957,
 'voiced_blocks':459,'screens':1020,'complete':True,'next_untranslated':'',
 'route_name':'ベルナルド：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as01_coverage_027.json').write_text(json.dumps(as01cov27,ensure_ascii=False,indent=2))
(MAT/'as01_linear_transitions_027.json').write_text(json.dumps(linear27,ensure_ascii=False,indent=2))
report.update({'as01_027_sections':26,'as01_027_source_blocks':957,'as01_027_voiced_blocks':459,
 'as01_027_screens':1020})


# Linear reading chain for scenes 005-025 and coverage materials.
seq26=[a(n) for n in range(4,26)]
for x,y in zip(seq26,seq26[1:]):adj25(x,y)
linear26=[(a(n),a(n+1)+'_CTRL') for n in range(5,25)]
assert len(linear26)==20
linear26=[{'scene':s,'next_control':n,'control_unchanged':True,'source_chain_verified':True} for s,n in linear26]
as01cov26={'prefix':'__as01_bernardo_','sections':[a(n) for n in range(5,26)],'source_blocks':1013,
 'voiced_blocks':497,'screens':1107,'complete':False,'next_untranslated':'__as01_bernardo_026',
 'route_name':'ベルナルド：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
(MAT/'as01_coverage_026.json').write_text(json.dumps(as01cov26,ensure_ascii=False,indent=2))
(MAT/'as01_linear_transitions_026.json').write_text(json.dumps(linear26,ensure_ascii=False,indent=2))
report.update({'as01_026_sections':21,'as01_026_source_blocks':1013,'as01_026_voiced_blocks':497,
 'as01_026_screens':1107})

linear25=[(e(n),e(n+1)+'_CTRL') for n in range(1,22)]+[(e(22),e(23)+'_CTRL'),(bad,'__GameOver')]+ \
          [(e(n),e(n+1)+'_CTRL') for n in range(23,30)]+[(e(30),'__prison99_clear_CTRL')]+ \
          [(a(n),a(n+1)+'_CTRL') for n in range(1,5)]
assert len(linear25)==35
linear25=[{'scene':s,'next_control':n,'control_unchanged':True} for s,n in linear25]
coverage25={'prefix':'__prison07_01escape','text_sections':sorted(all_d7),'source_blocks':1243,
 'all_text_sections_translated':True,'day7_complete':True,'includes_all_alternatives':True,
 'day7_bad_ends':[bad],'next_control':'__prison99_clear_CTRL',
 'mem_part_hosts':sorted(hosts),'mem_part_call_positions':{k:hosts[k] for k in sorted(hosts)}}
gate25={'section':e(22)+'_CTRL_SUB02','random_parameter':{'Xaicologic':'=8'},
 'condition':{'value':'3','name':'Xaicologic','exp':'<='},'then_call':e(23)+'_CTRL',
 'other_branch':bad+'_CTRL','affects_text':False,'rng_distribution_not_assumed':True,
 'flag_branches':[e(22)+'_CTRL',e(22)+'_CTRL_SUB'],'no_loop_without_the_gate':True}
controllers25={k:[{'command':c,'data':d} for c,d in source_commands25(k)] for k in expect25}
logic25={'controllers':controllers25,'body_control_events':body25,'day7_entry_control':e(1)+'_CTRL',
 'day7_exit_control':'__prison99_clear_CTRL','badend_entry':bad+'_CTRL',
 'as01_entry_control':a(1)+'_CTRL','as01_next_control':a(5)+'_CTRL',
 'luck_helper_not_executed':True,'all_text_sections_translated':True}
as01cov={'prefix':'__as01_bernardo_','sections':[a(n) for n in range(1,5)],'source_blocks':186,
 'complete':False,'next_untranslated':'__as01_bernardo_005',
 'route_name':'ベルナルド：アフター','route_name_localized':False,
 'reason':'RouteName lives in an unchanged controller; only Memo_/DayPrison/ActionPrison display strings are localized by standing rule'}
for name,data in [('linear_transitions_025',linear25),('day7_logic_025',logic25),
 ('day7_coverage_025',coverage25),('day7_random_gate_025',gate25),
 ('as01_coverage_025',as01cov)]:
 (MAT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
report.update({'prior_linear_transitions_024':report.pop('new_linear_transitions'),
 'prior_day6_menus':report.pop('day6_menus'),'prior_day6_logic':report.pop('day6_logic'),
 'prior_day6_coverage':report.pop('day6_coverage'),'prior_day6_journals':report.pop('day6_journals'),
 'prior_day6_night':report.pop('day6_night'),'prior_day6_random_gate':report.pop('day6_random_gate'),
 'new_linear_transitions':linear25,'day7_logic':logic25,'day7_coverage':coverage25,
 'day7_random_gate':gate25,'day7_complete':True,'day7_all_alternatives_translated':True,
 'day7_bad_ends':[bad],'as01_afterstory_sections':51,'as01_afterstory_complete':True,
 'as01_next_untranslated':'','day7_italian_retained':['Cazzo','Cavolo','Стронцо'],
 'route_name_left_japanese':True})

# Every day-6 block appears exactly once, in ascending order, in the reading order.
_seen={}
for key,bi in order:
 if key in ('chapter','note','heading'):continue
 _seen.setdefault(key,[]).append(bi)
assert all(v==list(range(1,len(v)+1)) for v in _seen.values())
assert {k:len(v) for k,v in _seen.items() if k in keys24}=={k:len(translations[k]) for k in keys24}
def positions24():
 pos={}
 for i,(k,b) in enumerate(x for x in order if x[0] not in ('chapter','note','heading')):
  pos[(k,b)]=i
 return pos
pos24=positions24()
_chain=[(i6,sa),(sa,sb),(sb,sc),(sc,cp),(cp,pt),(pt,w5),(w5,y4),(y4,y5),(y5,gt),(gt,bt),(bt,c1),(c1,c2),(c2,c3),
 (c3,c4),(c4,c5m),(c5m,bob),(bob,bobBad),(bobBad,sim[0])]+[(sim[i],sim[i+1]) for i in range(6)]+[(sim[7],mo[0]),
 (mo[0],mo2m),(mo2m,mo[1]),(mo[1],mo[2]),(mo[2],mo[3]),(mo[3],mo[4]),(mo[4],mo6m),(mo6m,mo[5]),(mo[5],mo[6]),
 (mo[6],mo[7]),(mo[7],cr5),(cr5,bak)]
for a,b in _chain:
 assert pos24[(a,1)]<pos24[(b,1)],(a,b)
 assert pos24[(b,1)]==pos24[(a,len(translations[a]))]+1,(a,b)



flat=[x for x in order if x[0] not in ('heading','chapter','note')]
assert len(flat)==len(table)==24655
assert len(set(flat))==len(table)
assert sum(s['voiced_blocks'] for s in scene_stats)==10615
# Check source-derived boundaries explicitly, including prior06/07.
for before,after in [
 (('__prison00_prologue06',1),('__prison00_prologue06_MemPart',1)),
 (('__prison00_prologue06_MemPart',24),('__prison00_prologue06',2)),
 (('__prison00_prologue07_MemPart',45),('__prison00_prologue07',1)),
 (('__prison00_prologue14',1),('__prison00_prologue14_MemPart',1)),
 (('__prison00_prologue14_MemPart',22),('__prison00_prologue14',2)),
 (('__prison00_prologue15_MemPart',19),('__prison00_prologue15',1)),
 (('__prison00_prologue16',16),('__prison00_prologue16_MemPart',1)),
 (('__prison00_prologue16_MemPart',12),('__prison00_prologue17',1)),
 (('__prison00_prologue17',21),('__prison00_prologue17_MemPart',1)),
 (('__prison00_prologue17_MemPart',23),('__prison00_prologue18',1)),
 (('__prison00_prologue18',49),('__prison00_prologue19_MemPart',1)),
 (('__prison00_prologue19_MemPart',18),('__prison00_prologue20',1)),
 (('__prison00_prologue20',14),('__prison00_prologue20_MemPart',1)),
 (('__prison00_prologue20_MemPart',11),('__prison01_01AM01_intro01',1)),
 (('__prison01_01AM01_intro01',22),('__prison01_01AM01_intro02',1)),
 (('__prison01_01AM01_intro02',62),('__prison01_01AM01_intro03',1)),
 (('__prison01_02PM04_giulio_ep02',31),('__prison01_02PM04_giulio_ep02_subcommonpart',1)),
 (('__prison01_03Night',25),('__prison02_01AM01_intro',1)),
 (('__prison02_01AM06_guard_ep03',31),('__prison02_01AM06_guard_ep03_MemPart',1)),
 ((pm_guard,96),(pm_guard+'_Giulio_ON',1)),
 ((pm_guard+'_Giulio_ON',4),(pm_guard+'_Giulio_OFF',1)),
 ((pm_guard+'_Giulio_OFF',4),(pm_guard,97))]:
 assert flat.index(after)==flat.index(before)+1
for before,after in zip(new_linear,new_linear[1:]):
 last=len(translations[before]);assert flat.index((after,1))==flat.index((before,last))+1
assert flat.index((new_linear[0],1))==flat.index((pm_guard,127))+1
for before,after in [(new_linear[-1],am_new[0])]+list(zip(am_new,am_new[1:]+[pm+'intro01']))+[(pm+'intro01',known),(known,unknown),(unknown,pm+'intro03'),(pm+'intro03',pm+'intro04')]:
 assert flat.index((after,1))==flat.index((before,len(translations[before])))+1
for before,after in [(pm+'intro04',pm+'intro05'),(pm+'intro05',pm+'intro06'),(pm+'intro06',mem),(mem,pm+'intro07'),(pm+'intro07',pm+'intro08'),(pm+'intro08',pm+'intro09'),(pm+'intro09',pm+'intro10')]:
 assert flat.index((after,1))==flat.index((before,len(translations[before])))+1
for before,after in [(pm+'intro10',intro11),(intro11,mem18),(mem18,intro12),(intro12,cell),(cell,cell2),(cell2,wood)]:
 assert flat.index((after,1))==flat.index((before,len(translations[before])))+1
assert 'Ciao' in translations[wood][42][0]
assert 'Vaffanculo' in translations[pm+'intro05'][22][0]
assert all(token in translations[pm+'intro06'][24][0] for token in ('Cavolo','Cazzo'))
assert 'Cavolo' in translations[pm+'intro07'][44][0]
assert 'Ciao' in translations['__prison03_01AM07'][13][0]
assert 'Cavolo' in translations['__prison03_01AM08'][24][0]
assert 'Cavolo' in translations[pm+'intro04'][55][0]
assert translations['__prison02_03Night03'][31][0].startswith('«Certo,')
assert all(r[2]=='???' for r in table if r[0]=='__prison02_03Night03' and r[3])
assert 'Maestro' in new_scenes['__prison00_prologue07_MemPart']
assert 'Cazzo' in new_scenes['__prison00_prologue07_MemPart']
assert 'cavolo' in new_scenes['__prison00_prologue07_MemPart']
assert 'Fanculo' in new_scenes['__prison00_prologue08']
assert 'Fanculo' in new_scenes['__prison01_01AM03_luchino_ep01']
assert 'Signore' in new_scenes['__prison01_01AM02_bernardo_ep01']
assert 'Cavolo' in new_scenes['__prison01_02PM03_luchino_ep02']
assert 'Comandante' in new_scenes['__prison01_02PM03_luchino_ep02']
assert 'Ciao' in new_scenes['__prison01_02PM02_bernardo_ep02']
for key,bi in order:
 if key in ('chapter','note'):
  text=('## ' if key=='chapter' else '> ')+bi
  reading.extend([text,'']);page_reading.extend([text,'']);continue
 if key=='heading':
  reading.extend([f'## Сцена {bi}','']);page_reading.extend([f'## Сцена {bi}','']);continue
 row=lookup[(key,bi)];label=row[2];pages=translations[key][bi-1]
 if label:reading.append('**'+label+'**')
 reading.extend([' '.join(p.replace('\n',' ') for p in pages),''])
 for pi,page in enumerate(pages,1):
  page_reading.extend([f'### {key} · блок {bi}, экран {pi}'+(f' — {label}' if label else ''),'',page.replace('\n','  \n'),''])
header='# Lucky Dog + bad egg — пролог, семь дней, эпилоги Бернардо, Лукино, Джулио и Ивана полностью; Роквелл — начало\n\nРусский перевод, сборка 041. Утверждённые имена; город Дайван. Пролог, дни 1–7 и эпилоги Бернардо (001–049), Лукино (001–047, включая вложенные воспоминания 009, 038 и 047), Джулио (001–030, включая вложенные воспоминания 001, 002 и 028) и Ивана (001–041, включая вложенные воспоминания 009, 017 и 041) переведены полностью в прежних сборках. Сборка 032 открывает ветку Роквелла: rockwell01 (засада чикагских гангстеров и Бакши Кристенсен), rockwell02 (агенты BOI) и начало rockwell03 (вступление и сейфхаус до safehouse07), включая все альтернативные ветки выборов и вложенные воспоминания MemPart. Сборка 033 продолжает rockwell03: отель «Дайана Палас» (dianapalace01–12) — карточная игра с Марго, выборы костей и револьвера и ветка bad-end при Count_CR5≥10. Сборка 034 завершает «Дайана Палас» (dianapalace13–22): переговоры с Чикаго, маска Гонсалеса, четыре выбора перед Итаном и признание Джана Лаки-Догом. Сборка 035 завершает rockwell04: город Роквелл, бордель «Касабланка», Макс с медальоном удачи, звонок следователя Нормана Эйнсуорта Дейву и записка Итана «E.M». Сборка 037 завершает ветку Роквелла целиком: rockwell06 (татуировка GD в «Касабланке» и бухгалтерская книга Итана), rockwell07 (план похода в Дэ́йван) и rockwell08 (Боуик, ловушка Нормана). Сборка 038 — ревизия качества: имя «Бакши» вместо ошибочного «Бакси» в секциях 024–025 и начисто переписаны секции 001–011 эпилога Бернардо (остальные эпилоги — следующими сборками). Сборка 040 — начало ветки Дайван: новые качественные переводы с японского, батч 040 (divan00_start–divan02_05gamba02, 33 секции, 1479 блоков; естественная вёрстка). Сборка 041 продолжает ветку Дайван: батч 041 (divan02_05gamba03–divan03_02force, 32 секции, 1455 блоков; естественная вёрстка): штурм «Ла Кантере», основание банды Dog Grave, Рокфорт и логово в несуществующем на карте складе, дело о «бонусной армии», инспектор Штрейф и журналист Кларк. Ветка Дайван продолжается следующими сборками (042–049). Сборка 039 — ревизия качества эпилогов Джулио, Лукино, Ивана и Бернардо по манифесту rev039_manifest.txt. Имя «Бакши» проверено по исходным JSON (исправлено в 038), «Бакси» в переводе не осталось. Фамилия Ортолани унифицирована во всех сборках 024–041 по утверждённому глоссарию. Альтернативы, условные варианты и смены точки зрения отмечены отдельно. Метки дня и действия, а также строки журнала в интерфейсе переведены; OP, титры и меню вне перечисленных сцен не переводились.\n\n'
Path('LuckyDog_RU_041_reading.md').write_text(header+'\n'.join(reading))
(MAT/'translation_reading.md').write_text(header+'\n'.join(reading))
(MAT/'translation_screens.md').write_text(header+'\n'.join(page_reading))
shutil.copy('LuckyDog_RU_patch_021/materials/italian_notes.md',MAT/'italian_notes.md')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 022\n\nЛукино в столярной мастерской один раз произносит ル・オモ — l’uomo (luchino_0114.mp3, блок 27 ветки с просьбой о Саймоне). В 021 это же слово говорил Джан; здесь оно принадлежит Лукино и сохранено по-итальянски без пояснения в скобках, потому что рядом стоит его же намёк на «мужчину». Там же Лукино говорит Cazzo (luchino_0115.mp3), а Джан — Ciao (gian_0478.mp3). Новых итальянских вставок переводчик не добавлял; сцена без утреннего Саймона итальянских слов не содержит.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 034\n\nСборка 034 продолжает ветку Роквелла (rockwell03_03dianapalace). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (dianapalace20_b), «Cazzo» (dianapalace20, как катакана-транслитерация у Джана). Служебные аббревиатуры CR:5 и GD оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 023\n\nВ мастерской пятого дня (вариант с просьбой о Саймоне) Лукино говорит Cavolo (luchino_0145.mp3) и Cazzo (luchino_0150.mp3); в том же диалоге сохранено прежнее l’uomo из сборки 022, потому что это тот же самый разговор, повторённый в другой день. Джан по-прежнему вставляет Ciao и «Exactly». Новых итальянских слов переводчик не добавлял. Ночь, свалки и сцены с агентами BOI итальянских вставок не содержат; имена Ортолани и Грегоретти даны в русской транскрипции, «Коза Ностра» — как устойчивое название.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 024\n\nШестой день итальянских вставок не содержит: Лукино в нём вообще не появляется, а Джулио и Иван говорят только по-японски, поэтому в русском тексте нет ни Cazzo, ни Cavolo, ни l’uomo. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 025\n\nДень 7 насыщен итальянскими междометиями: Cazzo (escape12 блоки 9 и 28, escape16 блок 26, escape18 блок 20, escape20 блок 15, escape21 блок 28 и его MemPart блок 8, escape25 блок 11) и Cavolo (escape20 блоки 13 и 33) оставлены по-итальянски, как и в прежних сборках. В escape18 блок 22 русский текст даёт «Стронцо» — то же итальянское слово (ストронцо), набранное кириллицей по решению этой сборки. «Коза Ностра» (コーサ・ノストра) везде передано кириллицей: «Коза Ностра». В эпилоге по телефону говорит Cavolo (as01_bernardo_002, блок 32, Лукино) — его итальянские вставки сохранены. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 026\n\nСцены эпилога 005–025 содержат два итальянских вхождения. «Омерта» (オメルタ, as01_bernardo_024, блок 24) передано кириллицей без кавычек: «Нет. Омерта: нельзя трогать женщину товарища.» — итальянское слово omertà, набранное русскими буквами по решению этой сборки. «Коза Ностра» (コーサ・ノストラ) оставлено кириллицей: as01_bernardo_012 блоки 19, 20, 21, 50 и 58, as01_bernardo_024 блок 23, as01_bernardo_025 блок 58. Cazzo и Cavolo в этих сценах не встречаются. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 027\n\nСцены 026–049 содержат итальянские обращения, переданные кириллицей: «Грацие» (グラッチェ, as01_bernardo_048, блок 17) — grazie; «синьор» (シニョーレ, as01_bernardo_046, блок 22) — signore. Имена вина Петрюс и «Каол Ила» — собственные имена, а не итальянская лексика. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 028\\n\\nСборка 028 унифицирует фамилию Бернардо Ортолани (オルトラーニ) по утверждённому глоссарию (N003): во всех сборках 024–028 единообразно «Ортолани»; варианты прежних сборок — «Ольтрани» (026–027) и «Ортрани» (024) — устранены пересборкой соответствующих пакетов. «Отрани» в проекте никогда не встречалось. Сцены эпилога Лукино 001–018 латинских итальянских вставок не содержат; обращения «хани» (ハニー) и «дарлинг» (ダーリン) в as02_luchino_007 переданы кириллицей как прозвища. Новых итальянских слов переводчик не добавлял. Латинскими остаются только служебные идентификаторы звуков и файлов.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 029\\n\\nСборка 029 завершает перевод эпилога Лукино (сцены 019–047). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как цитата или восклицание: «Grazie mille!» (as02_luchino_031) и «cazzo» (as02_luchino_043); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Свадебная формула «something new, something old, something blue» (as02_luchino_047_MemPart) передана кириллической транслитерацией «Самсинг нью, самсинг олд, самсинг блю», поскольку в оригинале она дана японской катаканой. Служебные аббревиатуры CR:5, DOI, DDN и VIP оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 030\\n\\nСборка 030 завершает перевод эпилога Джулио (сцены 001–030). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как цитата или восклицание: «Fanculo» (as03_giulio_021), «Cazzo» (as03_giulio_026), «Stronzo» (as03_giulio_021, as03_giulio_025), «Dio mio» (as03_giulio_020), «Eccellente» (as03_giulio_022) и «l’uomo» (as03_giulio_020); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Детская песенка «Twinkle, twinkle, little star» (as03_giulio_030) в оригинале дана японской катаканой и передана кириллической транслитерацией «Твинкл, твинкл, литтл стар». Служебные аббревиатуры CR:5, DSP и GD оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 031\\n\\nСборка 031 завершает перевод эпилога Ивана (сцены 001–041). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как цитата или восклицание: «Cosa nostra» (as04_ivan_014, as04_ivan_015, as04_ivan_032, as04_ivan_034, as04_ivan_035), «Salute» (as04_ivan_017) и «Cazzo» (as04_ivan_030); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Служебные аббревиатуры CR:5, GD, DOI и BOI оставлены латиницей как идентификаторы; шутка «DOI с полицией никак не связаны» (as04_ivan_001) сохранена. Новых итальянских слов переводчик не добавлял.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 032\\n\\nСборка 032 открывает ветку Роквелла (rockwell01, rockwell02 и начало rockwell03). Латинские итальянские вставки оригинала сохранены латиницей там, где они звучат как восклицание: «Cazzo» (safehouse04_a02), «Cavolo» (safehouse05), «Fanculo» (safehouse04_b01_b01_b01, safehouse05, safehouse05_b), «Stronzo» (safehouse04_a04, safehouse04_b01_b01_b01), «Va a cagare» (выбор safehouse06 и блок safehouse06_b) и «Cosa Nostra» (safehouse04_b01_b01_b01); ранее утверждённые кириллические формы «Грацие» и «синьор» не затронуты. Журнальная строка «‐Омерта» (safehouse04_b01_b01_b01) передана кириллицей. Служебные аббревиатуры CR:5, GD и BOI оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 033\n\nСборка 033 продолжает ветку Роквелла (rockwell03_03dianapalace). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (dianapalace04_sub_cr5). Служебные аббревиатуры CR:5 и GD оставлены латиницей как идентификаторы; журнал «‐LUCKYDOG_1» (dianapalace09_b01_b02) — служебный идентификатор флага. Новых итальянских слов переводчик не добавлял.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 035\n\nСборка 035 продолжает ветку Роквелла (rockwell04). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (02casablanca05), «Fanculo» (04casablanca), «Cazzo» (02casablanca01, 03town), «Cavolo» (02casablanca07), «Cosa Nostra» (03town_a), «Che palle» (03town, блок 20). Служебные аббревиатуры CR:5, GD и BOI оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\n\n## Дополнение 036\n\nСборка 036 продолжает ветку Роквелла (rockwell05). Латинские итальянские вставки оригинала сохранены латиницей: «Vaffanculo» (04canal04, normalend_MemPart), «Cazzo» (04canal04), «Cavolo» (03gdhq08), «Stronzo» (04canal04, 03gdhq04), «Che palle» (03gdhq04), «Porca puttana» и «Merda» (03gdhq01). Служебные аббревиатуры CR:5, GD, DOI и BOI оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 037\\n\\nСборка 037 завершает ветку Роквелла (rockwell06–08). Латинские итальянские вставки оригинала сохранены латиницей: «Fanculo» (01casablanca04_MemPart, 01casablanca08_sub_MemPart), «Cazzo» (01casablanca02, 01casablanca03, 01casablanca08_sub_MemPart, 01casablanca09, 02book), «Va» (сокращение Vaffanculo; 01casablanca08_sub_MemPart). Служебные аббревиатуры CR:5 и GD оставлены латиницей как идентификаторы. Новых итальянских слов переводчик не добавлял.\\n')
with (MAT/'italian_notes.md').open('a',encoding='utf8') as f:
 f.write('\\n\\n## Дополнение 038\\n\\nСборка 038 — ревизия качества без новых секций. В переписанных секциях эпилога Бернардо (001–011) латинские вставки оригинала сохранены латиницей: «Cavolo» (02), «Cosa Nostra» (05). Новых итальянских слов переводчик не добавлял; прочие вставки без изменений относительно 037.\\n')
with (MAT/'choice_labels.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['section','japanese','russian','call','branch_translated_035','width_surrogate_px','runtime_layout_tested'])
 for choice in ui_choices:w.writerow([choice['section'],choice['ja'],choice['ru'],choice['call'],choice['branch_translated_035'],round(font.getlength(choice['ru']),2),False])
shutil.copy('translation_work/names_approved.tsv',MAT/'names_approved.tsv')
shutil.copy('translation_work/translation_style.md',MAT/'translation_style.md')
(OUT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
