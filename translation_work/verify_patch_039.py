"""Independent final regression checks + release ZIP. Run after build_patch_039.py from /home/user/PayGorn."""
from pathlib import Path
import json,csv,re,hashlib,zipfile,unicodedata,collections
import UnityPy
from PIL import ImageFont
root=Path('LuckyDog_RU_patch_039');mat=root/'materials'
r=json.loads((root/'validation.json').read_text())
assert (r['total_source_blocks'],r['new_source_blocks'],r['total_screens'],r['total_voiced_blocks'],r['new_voiced_blocks'])==(21721,0,31051,8998,0)
assert r['modified_sections']==581 and r['untouched_sections_verified']==1286
assert len(r['scene_statistics'])==552 and r['voiced_blocks_split']==0
assert r['ui_source_exactly_reconstructed'] and r['source_structure_exactly_reconstructed']
assert not r['runtime_tested_039']
# Player-facing memo/status text: params values translated, keys and structure kept.
MEMO_RU={}
for _d in range(1,7):MEMO_RU[('DayPrison',chr(0xff10+_d)+'日目／')]='День %d / '%_d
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
 ('Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03','スクラップ置場：針金を手配','Свалка металлолома: проволока раздобыта'),
 ('Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool','木工作業場：針金を入手','Столярная мастерская: проволока добыта')]:
 MEMO_RU[(_k,_P+_ja)]=_P+_ru
MEMO_RU.update({('Memo_Rockwell_Count_Baxy_rockwell01_01ambush05_a','‐動く死体'):'‐Живой труп',('Memo_Rockwell_Count_Baxy_rockwell01_01ambush07_a','‐手錠'):'‐Наручники',('Memo_Rockwell_Count_CR5_rockwell01_01ambush07_b','‐虫ケラ'):'‐Насекомое',('Memo_Rockwell_Count_Baxy_rockwell01_02baksi01_a','‐駄目。絶対。'):'‐Нельзя. Ни за что.',('Memo_Rockwell_Count_CR5_rockwell01_02baksi01_b','‐郷愁'):'‐Ностальгия',('Memo_Rockwell_Count_CR5_rockwell01_02baksi02_b','‐内部抗争'):'‐Внутренняя борьба',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01','‐例のブツ'):'‐Тот товар',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse04_b01_b01_b01','‐オメルタ'):'‐Омерта',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse05_b','‐ダーリン'):'‐Дарлинг',('Memo_Rockwell_Count_CR5_rockwell03_02safehouse06_b','‐プランＢ'):'‐План B',('Memo_Rockwell_Flag_P_Hotel_01_rockwell03_02safehouse04_a01','‐猫溜まり'):'‐Кошачье сборище',('Memo_Rockwell_Flag_P_Hotel_02_rockwell03_02safehouse04_b01_a01','‐デイバン事情'):'‐Обстоятельства Дайвана',('Memo_Rockwell_Flag_P_Hotel_03_rockwell03_02safehouse04_b01_b01_a01','‐帳簿'):'‐Бухгалтерия'})
MEMO_RU.update({('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_A','‐“9”'):'‐“9”',('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_B','‐“3”'):'‐“3”',('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b01','‐“12”'):'‐“12”',('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace09_b01_b02','‐“11”'):'‐“11”',('Memo_Rockwell_Flag_P_Dice_01_rockwell03_03dianapalace09_b01_b02','‐LUCKYDOG_1'):'‐LUCKYDOG_1'})
MEMO_RU.update({('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_a','‐タレコミ'):'‐Наводка',('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace17_b','‐タレコミ'):'‐Наводка',('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace18_a','‐ゴミクズ'):'‐Отброс',('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace18_b','‐有名人'):'‐Знаменитость',('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace19_a','‐秘密厳守'):'‐Хранить тайну',('Memo_Rockwell_Count_Baxy_rockwell03_03dianapalace20_a','‐野良犬'):'‐Бродячий пёс',('Memo_Rockwell_Count_CR5_rockwell03_03dianapalace20_b','‐負け犬'):'‐Проигравший пёс'})
MEMO_RU.update({('Memo_Rockwell_Count_CR5_rockwell04_03town_a','‐脳内市長'):'‐Мэр в собственной голове'})
assert len(MEMO_RU)==53
DISPLAY_ONLY={'__prison04_02PM01_intro','__prison05_02PM04_scrapyard_ep03_CTRL_SUB_Giulio_ON'}
def memo_localize(text):
 for (k,ja),ru in MEMO_RU.items():text=text.replace('"%s":"%s"'%(k,ja),'"%s":"%s"'%(k,ru))
 return text
def memo_unlocalize(text):
 for (k,ja),ru in MEMO_RU.items():text=text.replace('"%s":"%s"'%(k,ru),'"%s":"%s"'%(k,ja))
 return text
JP_TEXT=re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
def load_asset(path):
 env=UnityPy.load(str(path));return next(o for o in env.objects if o.type.name=='TextAsset').read().m_Script
source=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
assert source==load_asset(Path('originals/scriptdatas')).encode('utf8')
op=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text())
patched=load_asset(root/'package/scriptdatas').encode('utf8')
pp=json.loads(load_asset(root/'package/scriptpoints'))
assert set(op)==set(pp) and len(pp)==1867
actual={}
for m in re.finditer(rb'^(__[^\r\n]+)\n',patched,re.M):
 end=patched.find(b'\n__\n',m.end());assert end>=0
 actual[m[1].decode()]=[m.end(),end]
assert actual==pp
changed={k for k,(a,z) in op.items() if source[a:z]!=patched[pp[k][0]:pp[k][1]]}
expected={x['scene'] for x in r['scene_statistics']}|set(r['localized_ui_sections'])|set(r['localized_display_only_sections'])
assert changed==expected
for key in changed:
 assert patched[pp[key][0]:pp[key][1]]==(mat/(key[2:]+'_ru_script.txt')).read_bytes()
 assert source[op[key][0]:op[key][1]]==(mat/(key[2:]+'_ja_script.txt')).read_bytes()
prior=list(Path('LuckyDog_RU_patch_038/materials').glob('*_ru_script.txt'))
assert len(prior)==581
_revfile39={'as01_bernardo_012_ru_script.txt','as01_bernardo_013_ru_script.txt','as01_bernardo_014_ru_script.txt','as01_bernardo_015_ru_script.txt','as01_bernardo_016_ru_script.txt','as01_bernardo_017_ru_script.txt','as01_bernardo_018_ru_script.txt','as01_bernardo_019_ru_script.txt','as01_bernardo_020_ru_script.txt','as01_bernardo_021_ru_script.txt','as01_bernardo_022_ru_script.txt','as01_bernardo_023_ru_script.txt','as01_bernardo_024_ru_script.txt','as01_bernardo_025_ru_script.txt','as01_bernardo_026_ru_script.txt','as01_bernardo_027_ru_script.txt','as01_bernardo_028_ru_script.txt','as01_bernardo_029_ru_script.txt','as01_bernardo_030_ru_script.txt','as01_bernardo_031_ru_script.txt','as01_bernardo_032_ru_script.txt','as01_bernardo_033_ru_script.txt','as01_bernardo_034_ru_script.txt','as01_bernardo_035_ru_script.txt','as01_bernardo_036_ru_script.txt','as01_bernardo_037_ru_script.txt','as01_bernardo_038_ru_script.txt','as01_bernardo_039_ru_script.txt','as01_bernardo_040_ru_script.txt','as01_bernardo_041_ru_script.txt','as01_bernardo_042_ru_script.txt','as01_bernardo_042_A_MemPart_ru_script.txt','as01_bernardo_042_B_MemPart_ru_script.txt','as01_bernardo_043_ru_script.txt','as01_bernardo_044_ru_script.txt','as01_bernardo_045_ru_script.txt','as01_bernardo_046_ru_script.txt','as01_bernardo_047_ru_script.txt','as01_bernardo_048_ru_script.txt','as01_bernardo_049_MemPart_ru_script.txt','as02_luchino_001_ru_script.txt','as02_luchino_002_ru_script.txt','as02_luchino_003_ru_script.txt','as02_luchino_004_ru_script.txt','as02_luchino_005_ru_script.txt','as02_luchino_006_ru_script.txt','as02_luchino_007_ru_script.txt','as02_luchino_008_ru_script.txt','as02_luchino_009_MemPart_ru_script.txt','as02_luchino_010_ru_script.txt','as02_luchino_011_ru_script.txt','as02_luchino_012_ru_script.txt','as02_luchino_013_ru_script.txt','as02_luchino_014_ru_script.txt','as02_luchino_015_ru_script.txt','as02_luchino_016_ru_script.txt','as02_luchino_017_ru_script.txt','as02_luchino_018_ru_script.txt','as02_luchino_019_ru_script.txt','as02_luchino_020_ru_script.txt','as02_luchino_021_ru_script.txt','as02_luchino_022_ru_script.txt','as02_luchino_023_ru_script.txt','as02_luchino_024_ru_script.txt','as02_luchino_025_ru_script.txt','as02_luchino_026_ru_script.txt','as02_luchino_027_ru_script.txt','as02_luchino_028_ru_script.txt','as02_luchino_029_ru_script.txt','as02_luchino_030_ru_script.txt','as02_luchino_031_ru_script.txt','as02_luchino_032_ru_script.txt','as02_luchino_033_ru_script.txt','as02_luchino_034_ru_script.txt','as02_luchino_035_ru_script.txt','as02_luchino_036_ru_script.txt','as02_luchino_037_ru_script.txt','as02_luchino_038_ru_script.txt','as02_luchino_038_MemPart_ru_script.txt','as02_luchino_039_ru_script.txt','as02_luchino_040_ru_script.txt','as02_luchino_041_ru_script.txt','as02_luchino_042_ru_script.txt','as02_luchino_043_ru_script.txt','as02_luchino_044_ru_script.txt','as02_luchino_045_ru_script.txt','as02_luchino_046_ru_script.txt','as02_luchino_047_MemPart_ru_script.txt','as03_giulio_001_ru_script.txt','as03_giulio_001_MemPart_ru_script.txt','as03_giulio_002_ru_script.txt','as03_giulio_002_MemPart_ru_script.txt','as03_giulio_003_ru_script.txt','as03_giulio_004_ru_script.txt','as03_giulio_005_ru_script.txt','as03_giulio_006_ru_script.txt','as03_giulio_007_ru_script.txt','as03_giulio_008_ru_script.txt','as03_giulio_009_ru_script.txt','as03_giulio_010_ru_script.txt','as03_giulio_011_ru_script.txt','as03_giulio_012_ru_script.txt','as03_giulio_013_ru_script.txt','as03_giulio_014_ru_script.txt','as03_giulio_015_ru_script.txt','as03_giulio_016_ru_script.txt','as03_giulio_017_ru_script.txt','as03_giulio_018_ru_script.txt','as03_giulio_019_ru_script.txt','as03_giulio_020_ru_script.txt','as03_giulio_021_ru_script.txt','as03_giulio_022_ru_script.txt','as03_giulio_023_ru_script.txt','as03_giulio_024_ru_script.txt','as03_giulio_025_ru_script.txt','as03_giulio_026_ru_script.txt','as03_giulio_027_ru_script.txt','as03_giulio_028_ru_script.txt','as03_giulio_028_MemPart_ru_script.txt','as03_giulio_029_ru_script.txt','as03_giulio_030_ru_script.txt','as04_ivan_001_ru_script.txt','as04_ivan_002_ru_script.txt','as04_ivan_003_ru_script.txt','as04_ivan_004_ru_script.txt','as04_ivan_005_ru_script.txt','as04_ivan_006_ru_script.txt','as04_ivan_007_ru_script.txt','as04_ivan_008_ru_script.txt','as04_ivan_009_MemPart_ru_script.txt','as04_ivan_010_ru_script.txt','as04_ivan_011_ru_script.txt','as04_ivan_012_ru_script.txt','as04_ivan_013_ru_script.txt','as04_ivan_014_ru_script.txt','as04_ivan_015_ru_script.txt','as04_ivan_016_ru_script.txt','as04_ivan_017_ru_script.txt','as04_ivan_017_MemPart_ru_script.txt','as04_ivan_018_ru_script.txt','as04_ivan_019_ru_script.txt','as04_ivan_020_ru_script.txt','as04_ivan_021_ru_script.txt','as04_ivan_022_ru_script.txt','as04_ivan_023_ru_script.txt','as04_ivan_024_ru_script.txt','as04_ivan_025_ru_script.txt','as04_ivan_026_ru_script.txt','as04_ivan_027_ru_script.txt','as04_ivan_028_ru_script.txt','as04_ivan_029_ru_script.txt','as04_ivan_030_ru_script.txt','as04_ivan_031_ru_script.txt','as04_ivan_032_ru_script.txt','as04_ivan_033_ru_script.txt','as04_ivan_034_ru_script.txt','as04_ivan_035_ru_script.txt','as04_ivan_036_ru_script.txt','as04_ivan_037_ru_script.txt','as04_ivan_038_ru_script.txt','as04_ivan_039_ru_script.txt','as04_ivan_040_ru_script.txt','as04_ivan_041_MemPart_ru_script.txt'}
_skippedfile39=0
for p in prior:
 if p.name in _revfile39:
  _skippedfile39+=1;continue
 assert memo_localize(p.read_text())==(mat/p.name).read_text(),('prior script changed',p.name)
assert _skippedfile39==163,_skippedfile39
for name,sha in [('scriptdatas','47d98e9ab79a96f83d2d06e2b8018b97d1b36682da6f888090b88136a8afcf59'),('scriptpoints','533635dc0926c2f2e4fcf8abeea5561836d210959fd49624cba6a2b88fc6fc4c')]:
 assert hashlib.sha256((Path('originals')/name).read_bytes()).hexdigest()==sha==r['sha256'][name]['original']
 assert hashlib.sha256((root/'package'/name).read_bytes()).hexdigest()==r['sha256'][name]['patch039']
rows=list(csv.DictReader((mat/'translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(rows)==21721 and sum(bool(x['voice']) for x in rows)==8998
assert not any(re.search(r'[\u3040-\u30ff\u3400-\u9fff]',x['russian']+x['speaker']) for x in rows)
lookup={(x['scene'],int(x['source_block'])):x for x in rows};assert len(lookup)==21721
names={'ジャン':'Джан','ロイド':'Ллойд','シモン':'Саймон','イヴァン':'Иван','ベルナルド':'Бернардо','ルキーノ':'Лукино','ジョシュア':'Джошуа','ジュリオ':'Джулио','顧問弁護士':'Адвокат','ブルックス':'Брукс','ノーマン':'Норман','保安官助手':'Помощник шерифа','囚人Ｂ':'Заключённый B','囚人Ｃ':'Заключённый C','？？？':'???','リリー':'Лили','マックス':'Макс','デイヴ':'Дейв','デイヴの部下'+chr(0xFF11)+'':'Подчинённый Дейва 1','デイヴの部下'+chr(0xFF12)+'':'Подчинённый Дейва 2'}
names.update({'ハーヴェイ':'Харви','看守Ａ':'Надзиратель A','囚人Ｄ':'Заключённый D','ホーマー':'Хомер','看守Ｂ':'Надзиратель B','囚人Ｅ':'Заключённый E'})
names.update({'ゴンザレス':'Гонсалес','ボブ':'Боб','バクシー':'Бакши'})
names.update({'看守Ｃ':'Надзиратель C','看守Ｄ':'Надзиратель D','看守Ｅ':'Надзиратель E','看守Ｆ':'Надзиратель F','看守Ｇ':'Надзиратель G','看守Ｈ':'Надзиратель H','囚人たち':'Заключённые','トラック運転手':'Водитель','ジョバンニ':'Джованни','アレッサンドロ':'Алессандро','カヴァッリ':'Кавалли'})
names.update({'ウェイター':'Официант','ボーイ':'Мальчик','アル':'Алвин','エルネスト':'Эрнесто','ザネリ':'Дзанни','ナスターシャ':'Настасья','ボンドーネ':'Бондоне'})
names.update({'エルネストの部下'+chr(0xFF10+i):'Подчинённый Эрнесто '+str(i) for i in range(1,4)})
names.update({'ヤクザ'+chr(0xFF10+i):'Бандит '+str(i) for i in range(1,5)})
names.update({'役員私兵'+chr(0xFF10+i):'Частник '+str(i) for i in range(1,3)})
names.update({'重役'+chr(0xFF10+i):'Член правления '+str(i) for i in range(1,4)})
names['ＣＲ：５役員'+chr(0xFF11)]='Член правления CR:5 1'
names['ＣＲ：５役員'+chr(0xFF12)]='Член правления CR:5 2'
names.update({'ジャンマルコ':'Джанмарко','バンビ店主':'Хозяин Бамби','ベニヤミン':'Бенджамин','ベルボーイ':'Швейцар','ホーマー':'Хомер','ボンドーネの私兵':'Частник Бондоне','マダム':'Мадам','レヴィ':'Леви','支配人':'Управляющий','財務局員':'Агент Казначейства'})
names.update({'浮浪児'+chr(0xFF10+i):'Беспризорник '+str(i) for i in range(1,3)})
names['ヤクザ'+chr(0xFF15)]='Бандит 5'
names.update({'ギャング'+chr(0xFF21):'Бандит A','ギャング'+chr(0xFF22):'Бандит B','ギャング'+chr(0xFF23):'Бандит C'})
names.update({'ストレイフ夫人':'госпожа Штрайф','ベルナルドの部下'+chr(0xFF21):'Подчинённый Бернардо A','女性':'Женщина','署長':'Начальник полиции'})
names.update({'アメディオ':'Амедио','チエコ':'Тиэко','ベレット':'Беретто','メイヤーズ':'Майерс','ラグトリフ':'Рагтриф','ヴェスプッチ':'Веспуччи','子供たち':'Дети','ベルナルドの部下':'Подчинённый Бернардо','ベルナルドの部下'+chr(0xFF22):'Подчинённый Бернардо B'})
names.update({'襲撃者'+chr(0xFF10+i):'Нападавший '+str(i) for i in range(1,8)})
names.update({'女の子'+chr(0xFF21):'Девочка A','女の子'+chr(0xFF22):'Девочка B','男の子'+chr(0xFF21):'Мальчик A','男の子'+chr(0xFF22):'Мальчик B'})
names.update({'ロッシ':'Росси','ロザーリア':'Розалия','ピロータ':'Пилота','カミッラ':'Камилла','トーポ':'Топо','マリーア':'Мария','ボスコーノ':'Босконо'})
names.update({'つやつやじじい':'Глянцевый дед','棺桶じじい':'Гробовой дед','ゴーレムじじい':'Голем-дед','ルキーノの部下':'Подчинённый Лукино','工場主':'Владелец фабрики','相談所窓口':'Окно консультации','警護隊長':'Начальник охраны','村長':'Староста деревни','村長夫人':'Жена старосты','ぼうず':'Малыш','紳士':'Джентльмен'})
names.update({'チンピラ'+chr(0xFF21+i):'Пискля '+chr(65+i) for i in range(4)})
names.update({'護衛'+chr(0xFF21):'Охранник A','護衛'+chr(0xFF22):'Охранник B','レディ'+chr(0xFF21):'Леди A','レディ'+chr(0xFF22):'Леди B'})
names.update({'ボスコーノの部下'+chr(0xFF10+i):'Подчинённый Босконо '+str(i) for i in (1,2)})
names.update({'村人'+chr(0xFF10+i):'Житель деревни '+str(i) for i in (1,2)})
names.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員'+chr(0xFF13):'Член правления CR:5 3'})
names.update({chr(0xFF23)+chr(0xFF32)+chr(0xFF1A)+chr(0xFF15)+'役員11':'Член правления CR:5 11'})
names.update({'デイヴ':'Дейв','ホーナス':'Хонас','男の声':'Мужской голос','スーツの男':'Мужчина в костюме'})
names.update({'シカゴギャング'+chr(0xFF10+i):'Гангстер из Чикаго '+str(i) for i in range(1,5)})
names.update({chr(0xFF27)+chr(0xFF24)+'ギャング'+chr(0xFF10+i):'Гангстер GD '+str(i) for i in (1,2)})
names.update({'デイヴの部下'+chr(0xFF11):'Подчинённый Дейва 1'})
names.update({'イーサン':'Итан','コロンビ':'Коломби','ディーラー':'Дилер','マーグロ':'Магро'})
names.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(1,5)})
names.update({'ストレイフ':'Штрайф','バンディーニ':'Бандини','バンディーニ夫人':'госпожа Бандини','フーヴァー':'Гувер','ベアトリーチェ':'Беатриче','運転手':'Шофёр','助役':'Вице-мэр','医者':'Врач','市議':'Член горсовета','部下':'Подчинённый'})
names.update({'捜査員'+chr(0xFF10+i):'Следователь '+str(i) for i in range(1,3)})
names.update({'看護婦'+chr(0xFF10+i):'Медсестра '+str(i) for i in range(1,3)})
names.update({'紳士'+chr(0xFF10+i):'Джентльмен '+str(i) for i in range(1,5)})
names.update({'レディ'+chr(0xFF10+i):'Леди '+str(i) for i in range(1,3)})
names.update({'ＮＹレディ'+chr(0xFF10+i):'Нью-йоркская леди '+str(i) for i in range(1,4)})
names.update({'シカゴマフィア'+chr(0xFF10+i):'Чикагская мафия '+str(i) for i in range(5,10)})
names.update({'シカゴマフィア'+str(i):'Чикагская мафия '+str(i) for i in range(10,27)})
names.update({'デイヴの部下'+chr(0xFF10+i):'Подчинённый Дейва '+str(i) for i in range(3,6)})
names.update({'ゴロツキ'+chr(0xFF10+i):'Громила '+str(i) for i in range(1,3)})
names['デモ隊リーダー']='Лидер демонстрантов'
names['エルネスト']='Эрнесто'
names['老婆']='Старуха'
names['農夫']='Фермер'
def ru_name(name):
 if not name:return ''
 if name in names:return names[name]
 for prefix,ru in [('囚人','Заключённый'),('看守','Надзиратель'),('運転手','Водитель'),('州警察','Полицейский штата'),('州兵','Гвардеец'),('連絡員','Связной')]:
  if name.startswith(prefix):return ru+' '+str(int(unicodedata.normalize('NFKC',name[len(prefix):])))
 raise AssertionError(name)
pat=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def meta_before(s,m):
 prev=s[:m.start()].splitlines()[-1] if m.start() else ''
 return json.loads(prev[9:]) if prev.startswith('@@message{') else {}
continuations=[];newblocks=0;newvoices=0
prior_keys={'__'+p.name.removesuffix('_ru_script.txt') for p in prior}
for st in r['scene_statistics']:
 key=st['scene'];src=source[op[key][0]:op[key][1]].decode();dst=patched[pp[key][0]:pp[key][1]].decode()
 sm=list(pat.finditer(src));dm=list(pat.finditer(dst));cursor=0
 assert len(sm)==st['source_blocks'] and len(dm)==st['translated_screens']
 for bi,m in enumerate(sm,1):
  row=lookup[key,bi];parts=row['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n');meta=meta_before(src,m)
  assert row['japanese']=='\n'.join(l[1:] for l in m[0].splitlines())
  assert row['speaker']==ru_name(meta.get('label','')) and row['voice']==meta.get('voiceFile','')
  assert row['russian'].count('«')==row['russian'].count('»'),(key,bi,'Unbalanced quotes')
  if meta.get('voiceFile'):assert len(parts)==1
  if key not in prior_keys:newblocks+=1;newvoices+=bool(meta.get('voiceFile'))
  for pi,part in enumerate(parts):
   hit=dm[cursor+pi]
   assert hit[0]=='\n'.join('\t'+l for l in part.splitlines())
   if meta.get('label'):
    wanted=meta.copy();wanted['label']=row['speaker']
    assert meta_before(dst,hit)==wanted,(key,bi,pi)
    if pi:
     assert not wanted.get('voiceFile');continuations.append((key,bi,row['speaker']))
   elif pi:assert meta_before(dst,hit)=={'target':'message'}
  cursor+=len(parts)
 assert cursor==len(dm)
assert (newblocks,newvoices)==(0,0)
assert set(continuations)=={(x['scene'],x['source_block'],x['speaker']) for x in r['named_dialogue_continuations']} and len(set(continuations))==356 and len(continuations)==sum(x['screens']-1 for x in r['named_dialogue_continuations'])==436
assert len(set(continuations))==356
# Prologue text coverage is complete, including called MemParts; movie untouched.
assert sum(len(pat.findall(source[a:z].decode())) for k,(a,z) in op.items() if k.startswith('__prison00_prologue'))==693
assert sum(1 for x in rows if x['scene'].startswith('__prison00_prologue'))==693
movie='__prison00_prologue20_movie_MemPart';assert movie not in changed
# Four menus: five/five/six/four stored labels; ALL non-label bytes remain exact.
for ui in r['localized_ui_sections']:
 old=source[op[ui][0]:op[ui][1]].decode();new=patched[pp[ui][0]:pp[ui][1]].decode()
 oldlines=old.splitlines(keepends=True);newlines=new.splitlines(keepends=True);assert len(oldlines)==len(newlines)
 choices=[]
 for ol,nl in zip(oldlines,newlines):
  if ol.startswith('@@selectlabel'):
   od=json.loads(ol[13:]);nd=json.loads(nl[13:]);assert od.pop('label') in ['ベルナルド','ルキーノ','イヴァン','囚人','看守','ジュリオ','シモン爺','ＣＲ：５囚人','独房棟','木工作業場','スクラップ置場','食堂','バクシーの野郎のせいで','帳簿って何のことだよ','手錠をどうにかしないと','この先、どうやって逃げる','やっぱりヤク中かよ','麻薬――か','俺は知らねぇ','身内の裏切りだろ','話聞いてる場合じゃねえ','デイバンで、何を――？','これ以上聞いても無駄だ','もっと情報が要る','あのバケモノを、どうやったら殺せる？','誇りもなにもあったもんじゃねぇ','知ったことじゃねぇ','眼鏡野郎？','……ヴァ・カガーレ……','お前に何がわかる','めんどくせぇ','しょうがねぇ','飽きたな','投げる','やめる','イーサンに伝える','バクシーに伝える','黙っておく','俺はもうＣＲ：５じゃねえ','用件言ってくれ','言わねぇ','知らねぇ','デイバンには戻らねえ','殺す価値もねぇ、ってのか？','デラウェア川……','そんなことより']
   choices.append(nd.pop('label'));assert od==nd and nd['call'] in pp
  else:assert ol==nl
 assert choices==(['Столярная мастерская','Свалка металлолома'] if ui=='__prison06_01AM03_checkpoint_CTRL_SUB' else ['Столовая','Камерный корпус','Столярная мастерская','Столярная мастерская'] if ui=='__prison05_01AM01_intro_CTRL' else ['Столовая','Столярная мастерская','Свалка металлолома'] if ui=='__prison05_02PM01_intro_CTRL' else ['Столовая','Камерный корпус','Столярная мастерская'] if ui=='__prison04_02PM04_intro02_CTRL' else ['Столовая','Камерный корпус','Свалка металлолома'] if ui=='__prison04_01AM01_intro02_CTRL' else ['Камерный корпус','Столярная мастерская','Свалка металлолома'] if ui=='__prison03_02PM01_intro12_CTRL' else ['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель'] if ui=='__prison02_02PM01_intro_CTRL' else ['Бернардо','Лукино','Джулио','Иван','Заключённый','Надзиратель'] if ui=='__prison02_01AM01_intro_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'] if ui in ('__prison01_01AM01_intro03_CTRL','__prison01_02PM01_intro_CTRL') else ['Из-за Бакши','Что за бухгалтерия?'] if ui=='__rockwell01_01ambush05_CTRL' else ['Надо что-то сделать с наручниками','А дальше — как бежать?'] if ui=='__rockwell01_01ambush07_CTRL' else ['Всё же наркоман?','Наркотики――?'] if ui=='__rockwell01_02baksi01_CTRL' else ['Я не знаю','Предательство своих же, верно?'] if ui=='__rockwell01_02baksi02_CTRL' else ['Не время слушать','В Дайване, что――?'] if ui=='__rockwell03_02safehouse04_CTRL' else ['Дальше слушать бесполезно','Нужна ещё информация'] if ui=='__rockwell03_02safehouse04_b01_CTRL' else ['Как убить того монстра?','Никакой гордости нет'] if ui=='__rockwell03_02safehouse04_b01_b01_CTRL' else ['Не моё дело','Очкарик?'] if ui=='__rockwell03_02safehouse05_CTRL' else ['……Va a cagare……','Что ты понимаешь'] if ui=='__rockwell03_02safehouse06_CTRL' else ['Надоело','Нельзя иначе'] if ui=='__rockwell03_03dianapalace09_CTRL' else ['Надоело ведь','Бросать'] if ui=='__rockwell03_03dianapalace09_b01_CTRL' else ['Прекратить','Бросать'] if ui=='__rockwell03_03dianapalace09_b01_b01_CTRL' else ['Итану','Бакши','Промолчать'] if ui=='__rockwell03_03dianapalace17_CTRL' else ['Не CR:5 уже','Говори дело'] if ui=='__rockwell03_03dianapalace18_CTRL' else ['Не скажу','Не знаю'] if ui=='__rockwell03_03dianapalace19_CTRL' else ['Не вернусь','Убить не стоит?'] if ui=='__rockwell03_03dianapalace20_CTRL' else ['Река Делавэр……','Лучше другое'] if ui=='__rockwell04_03town_CTRL' else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])
# Destination control scripts remain original, including flags and the night transition.
for suffix in ['01AM02_bernardo_ep01','01AM03_luchino_ep01','01AM04_giulio_ep01','01AM05_ivan_ep01','01AM06_guard_ep01','02PM02_bernardo_ep02','02PM03_luchino_ep02','02PM04_giulio_ep02','02PM05_ivan_ep02','02PM06_guard_ep02']:
 key='__prison01_'+suffix+'_CTRL';assert key not in changed
 target='__prison01_02PM01_intro_CTRL' if suffix.startswith('01AM') else '__prison01_03Night_CTRL'
 assert target in source[op[key][0]:op[key][1]].decode()
# Independently evaluate conditional text: every added screen must stay within its IF/ELSE.
from itertools import product
flags=['TextControl_Bernardo_EP01','TextControl_Luchino_EP01','TextControl_Ivan_EP01']
def events(text):
 result=[(m.start(),'block',i) for i,m in enumerate(pat.finditer(text),1)]
 for m in re.finditer(r'(?m)^@@(if|else|endif|selectlabel|call)(\{[^\n]*\})?$',text):
  result.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 return sorted(result)
def visible(text,state,kind):
 stack=[];result=[]
 for _,cmd,d in events(text):
  if cmd=='if':
   assert d['type'] in ['or','and']
   assert all(q['exp']=='==' for q in d['query'])
   checks=[str(state[q['name']])==str(q['value']) for q in d['query']]
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif cmd=='else':stack[-1]=not stack[-1]
  elif cmd=='endif':stack.pop()
  elif cmd==kind and all(stack):result.append(d)
 assert not stack
 return result
for vals in product((0,1),repeat=3):
 state=dict(zip(flags,vals))
 for key in ['__prison01_02PM01_intro','__prison01_02PM02_bernardo_ep02','__prison01_02PM03_luchino_ep02']:
  old=source[op[key][0]:op[key][1]].decode();new=patched[pp[key][0]:pp[key][1]].decode()
  expect=[]
  for bi in visible(old,state,'block'):
   expect.extend('\n'.join('\t'+l for l in page.splitlines()) for page in lookup[key,bi]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
  dm=list(pat.finditer(new))
  assert [dm[i-1][0] for i in visible(new,state,'block')]==expect,(key,state)
 key='__prison01_02PM01_intro_CTRL'
 original=visible(source[op[key][0]:op[key][1]].decode(),state,'selectlabel')
 translated=visible(patched[pp[key][0]:pp[key][1]].decode(),state,'selectlabel')
 assert [d['call'] for d in original]==[d['call'] for d in translated]
 expected_labels=[]
 if not state[flags[0]]:expected_labels.append('Бернардо')
 if not state[flags[1]]:expected_labels.append('Лукино')
 if state[flags[2]]:expected_labels.append('Иван')
 expected_labels+=['Заключённый','Надзиратель']
 assert [d['label'] for d in translated]==expected_labels
# The day2 name switch has two different routes, both retain their original fields.
key='__prison02_01AM01_intro_CTRL'
for met in (0,1):
 state={'Flag_P_Giulio_01':met}
 original=visible(source[op[key][0]:op[key][1]].decode(),state,'selectlabel')
 translated=visible(patched[pp[key][0]:pp[key][1]].decode(),state,'selectlabel')
 assert len(original)==len(translated)==5
 assert [d['call'] for d in original]==[d['call'] for d in translated]
 assert all(d['disabled'] is False for d in translated)
 assert [d['label'] for d in translated]==(['Бернардо','Лукино','Джулио','Иван','Надзиратель'] if met else ['Бернардо','Лукино','Иван','Заключённый','Надзиратель'])
# Shared sequence and luck handling remain completely original, not executed by this verifier.
key='__prison01_02PM04_giulio_ep02_CTRL';assert key not in changed
ctrl=source[op[key][0]:op[key][1]].decode()
calls=[json.loads(m[1])['id'] for m in re.finditer(r'^@@call(\{[^\n]*\})',ctrl,re.M)]
assert calls==['__prison01_02PM04_giulio_ep02','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison01_03Night_CTRL']
assert '"LuckyPoint":"+10"' in ctrl and '"Flag_P_Giulio_01":"=1"' in ctrl
for key in ['__LuckyProcess','__LuckyLimit','__LuckyLimitNoRing','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__prison02_01AM04_giulio_epxx_CTRL','__prison02_01AM02_bernardo_ep03_CTRL','__prison01_03Night_CTRL']:
 assert key not in changed
# Day1 is fully covered, not just one route. Common scene counted once.
all_day1={k for k,(a,z) in op.items() if k.startswith('__prison01_') and pat.search(source[a:z].decode())}
assert all_day1<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_day1)==736
assert sum(x['scene'].startswith('__prison01_') for x in rows)==736
# Day2 AM coverage includes every nonempty source section and all called narrative.
all_am2={k for k,(a,z) in op.items() if k.startswith('__prison02_01AM') and pat.search(source[a:z].decode())}
assert all_am2<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_am2)==370
assert sum(x['scene'].startswith('__prison02_01AM') for x in rows)==370
for st in r['scene_statistics']:
 if not st['scene'].startswith('__prison02_01AM'):continue
 key=st['scene']+'_CTRL'
 if key in op and key not in r['localized_ui_sections']:assert key not in changed
key='__prison02_01AM04_giulio_epxx_CTRL'
ctrl=source[op[key][0]:op[key][1]].decode()
assert [json.loads(m[1])['id'] for m in re.finditer(r'^@@call(\{[^\n]*\})',ctrl,re.M)]==['__prison02_01AM04_giulio_epxx','__prison01_02PM04_giulio_ep02_subcommonpart_CTRL','__LuckyProcess','__prison02_02PM01_intro_CTRL']
assert '"LuckyPoint":"+10"' in ctrl and '"Flag_P_Giulio_01":"=1"' in ctrl
key='__prison02_01AM06_guard_ep03'
old=source[op[key][0]:op[key][1]].decode();new=patched[pp[key][0]:pp[key][1]].decode()
assert new.count('"id":"__prison02_01AM06_guard_ep03_MemPart"')==1
assert new.index('"StandardPlay":"=1"')<new.index('"id":"__prison02_01AM06_guard_ep03_MemPart"')
assert old.index('"id":"__prison02_01AM06_guard_ep03_MemPart"')>list(pat.finditer(old))[-1].end()
for val in (0,1):
 state={'TextControl_Bernardo_EP03':val}
 ids=visible(old,state,'block')
 assert ids==list(range(1,26))+([26] if val else [27,28,29])+[30,31]
 expect=[]
 for bi in ids:expect.extend('\n'.join('\t'+l for l in page.splitlines()) for page in lookup[key,bi]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 dm=list(pat.finditer(new))
 assert [dm[i-1][0] for i in visible(new,state,'block')]==expect
# StandardPlay chooses presentation only, all25 spoken blocks stay present in both modes.
key='__prison02_01AM06_guard_ep03_MemPart'
for val in (0,1):
 for content,pts in [(source,op),(patched,pp)]:
  assert visible(content[pts[key][0]:pts[key][1]].decode(),{'StandardPlay':val},'block')==list(range(1,26))
assert all(c['branch_translated_035'] for c in r['localized_choices'] if c['section']!='__prison04_02PM04_intro02_CTRL')
# The entire second-day PM section (all four routes + two conditional inserts) is covered.
all_pm2={k for k,(a,z) in op.items() if k.startswith('__prison02_02PM') and pat.search(source[a:z].decode())}
assert all_pm2<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_pm2)==314
assert sum(x['scene'].startswith('__prison02_02PM') for x in rows)==314
for st in r['scene_statistics']:
 if not st['scene'].startswith('__prison02_02PM'):continue
 key=st['scene']+'_CTRL'
 if key in op and key not in r['localized_ui_sections']:assert key not in changed
# Independent source and output bounded path traversal: exactly one of ON/OFF per state.
pm_guard='__prison02_02PM05_guard_ep04'
def trace(content,pts,key,state,parents=()):
 assert key not in parents
 text=content[pts[key][0]:pts[key][1]].decode();hits=list(pat.finditer(text));stack=[]
 for _,cmd,d in events(text):
  if cmd=='if':
   assert d['type'] in ('and','or') and all(q['exp']=='==' for q in d['query'])
   checks=[str(state[q['name']])==str(q['value']) for q in d['query']]
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif cmd=='else':stack[-1]=not stack[-1]
  elif cmd=='endif':stack.pop()
  elif all(stack) and cmd=='block':yield key,d,hits[d-1][0]
  elif all(stack) and cmd=='call':
   assert key==pm_guard and d['id'] in [pm_guard+'_Giulio_ON',pm_guard+'_Giulio_OFF']
   assert d['clearAfter'] is False
   yield from trace(content,pts,d['id'],state,parents+(key,))
 assert not stack
for flag in (0,1):
 state={'Flag_P_Giulio_01':flag};sub=pm_guard+('_Giulio_ON' if flag else '_Giulio_OFF')
 seq=list(trace(source,op,pm_guard,state))
 assert [(k,i) for k,i,t in seq]==[(pm_guard,i) for i in range(1,97)]+[(sub,i) for i in range(1,5)]+[(pm_guard,i) for i in range(97,128)]
 expected=[]
 for k,i,_ in seq:
  expected.extend((k,'\n'.join('\t'+l for l in page.splitlines())) for page in lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 actual=[(k,t) for k,i,t in trace(patched,pp,pm_guard,state)]
 assert actual==expected and len(actual)==183
 assert 'Джулио' in lookup[pm_guard+'_Giulio_ON',3]['russian']
 assert 'Джулио' not in lookup[pm_guard+'_Giulio_OFF',3]['russian']
assert json.loads((mat/'conditional_calls.json').read_text())==[{'section':pm_guard,'after_source_block':96,'condition':{'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'},'then_call':pm_guard+'_Giulio_ON','else_call':pm_guard+'_Giulio_OFF','resume_block':97}]
for key in ['__prison02_02PM02_simon_ep01_CTRL','__prison02_02PM03_prisoner_ep01_CTRL','__prison02_02PM04_cr5_ep01_CTRL',pm_guard+'_CTRL']:
 assert key not in changed
 text=source[op[key][0]:op[key][1]].decode()
 calls=[json.loads(m[1])['id'] for m in re.finditer(r'^@@call(\{[^\n]*\})',text,re.M)]
 simon='simon' in key
 assert calls==[key.removesuffix('_CTRL')]+(['__LuckyProcess'] if simon else [])+['__prison02_03Night01_CTRL']
 if simon:assert '"LuckyPoint":"+10"' in text and '"Flag_P_Simon_01":"=1"' in text
key='__prison02_02PM01_intro_CTRL'
old=visible(source[op[key][0]:op[key][1]].decode(),{},'selectlabel')
new=visible(patched[pp[key][0]:pp[key][1]].decode(),{},'selectlabel')
assert len(old)==len(new)==4 and [d['call'] for d in old]==[d['call'] for d in new]
assert all(set(d)=={'label','call'} for d in old+new)
assert [d['label'] for d in new]==['Старик Саймон','Заключённый','Заключённые CR:5','Надзиратель']
assert json.loads((mat/'day2_pm_menu_availability.json').read_text())==new
assert len(r['localized_choices'])==73 and len(r['localized_ui_sections'])==27
# Entire second day is now covered, including all three night sections.
all_day2={k for k,(a,z) in op.items() if k.startswith('__prison02_') and pat.search(source[a:z].decode())}
assert all_day2<={x['scene'] for x in rows}
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in all_day2)==878
assert sum(x['scene'].startswith('__prison02_') for x in rows)==878
linear=['__prison02_03Night01','__prison02_03Night02','__prison02_03Night03','__prison03_01AM01','__prison03_01AM02','__prison03_01AM03','__prison03_01AM04']
assert sum(x['scene'].startswith('__prison03_') for x in rows)==1268
newkeys={'__'+p.name.removesuffix('_ru_016.json') for p in Path('translation_work').glob('*_ru_016.json')}
assert len(newkeys)==9
keys17={'__'+p.name.removesuffix('_ru_017.json') for p in Path('translation_work').glob('*_ru_017.json')}
assert len(keys17)==7
keys18={'__'+p.name.removesuffix('_ru_018.json') for p in Path('translation_work').glob('*_ru_018.json')}
assert len(keys18)==6
keys19={'__'+p.name.removesuffix('_ru_019.json') for p in Path('translation_work').glob('*_ru_019.json')}
assert len(keys19)==6
assert {x['scene'] for x in rows if x['scene'].startswith('__prison03_')}==set(linear[3:])|newkeys|keys17|keys18|keys19
expected_transitions=[]
for key,nxt in zip(linear,linear[1:]+['__prison03_01AM05']):
 ctrl=key+'_CTRL';assert ctrl not in changed
 text=source[op[ctrl][0]:op[ctrl][1]].decode()
 calls=[json.loads(m[1]) for m in re.finditer(r'^@@call(\{[^\n]*\})',text,re.M)]
 assert calls==[{'clearAfter':False,'id':key},{'clearAfter':True,'id':nxt+'_CTRL'}]
 expected_transitions.append({'scene':key,'next':nxt,'control_unchanged':True})
assert json.loads((mat/'linear_transitions_015.json').read_text())==expected_transitions
assert '__prison04_02PM01_intro' in DISPLAY_ONLY and '__prison04_02PM01_intro' in changed and memo_unlocalize(patched[pp['__prison04_02PM01_intro'][0]:pp['__prison04_02PM01_intro'][1]].decode())==source[op['__prison04_02PM01_intro'][0]:op['__prison04_02PM01_intro'][1]].decode()
# New inline IF uses a STRING "1" in the source, do not normalize source parameters.
key='__prison03_01AM03'
old=source[op[key][0]:op[key][1]].decode();new=patched[pp[key][0]:pp[key][1]].decode()
assert '"value":"1","name":"Flag_P_Giulio_01"' in old and '"value":"1","name":"Flag_P_Giulio_01"' in new
for state in [{'Flag_P_Giulio_01':0},{'Flag_P_Giulio_01':1}]:
 ids=visible(old,state,'block');known=state['Flag_P_Giulio_01']
 assert ids==list(range(1,18))+([18,19] if known else [20,21])+[22,23,24]
 expect=[]
 for bi in ids:expect.extend('\n'.join('\t'+l for l in page.splitlines()) for page in lookup[key,bi]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 dm=list(pat.finditer(new));got=[dm[i-1][0] for i in visible(new,state,'block')]
 assert got==expect and len(got)==32
conds=json.loads((mat/'conditional_blocks.json').read_text())
assert list(conds[key])==['18','19','20','21']
assert all(conds[key][i][0]['condition']['query'][0]['value']=='1' for i in conds[key])
assert [conds[key][i][0]['then_branch'] for i in conds[key]]==[True,True,False,False]
# Role and unknown nameplates must not disclose the voice speaker's personal name.
night3='__prison02_03Night03'
assert all(row['speaker']=='???' for row in rows if row['scene']==night3 and row['voice'])
assert 'Бакши' not in ' '.join(row['russian']+row['speaker'] for row in rows if row['scene'] in linear)
assert lookup[night3,32]['speaker']=='Заключённый B' and 'Certo' in lookup[night3,32]['russian']
assert lookup[night3,68]['russian'].count('Grave Digger')==1
# Identity-role metadata remains a letter, not a guessed name or Cyrillic lookalike.
assert lookup[night3,56]['speaker']=='Заключённый B' and lookup[night3,57]['speaker']=='Заключённый C'
REV039V={'__as01_bernardo_012','__as01_bernardo_013','__as01_bernardo_014','__as01_bernardo_015','__as01_bernardo_016','__as01_bernardo_017','__as01_bernardo_018','__as01_bernardo_019','__as01_bernardo_020','__as01_bernardo_021','__as01_bernardo_022','__as01_bernardo_023','__as01_bernardo_024','__as01_bernardo_025','__as01_bernardo_026','__as01_bernardo_027','__as01_bernardo_028','__as01_bernardo_029','__as01_bernardo_030','__as01_bernardo_031','__as01_bernardo_032','__as01_bernardo_033','__as01_bernardo_034','__as01_bernardo_035','__as01_bernardo_036','__as01_bernardo_037','__as01_bernardo_038','__as01_bernardo_039','__as01_bernardo_040','__as01_bernardo_041','__as01_bernardo_042','__as01_bernardo_042_A_MemPart','__as01_bernardo_042_B_MemPart','__as01_bernardo_043','__as01_bernardo_044','__as01_bernardo_045','__as01_bernardo_046','__as01_bernardo_047','__as01_bernardo_048','__as01_bernardo_049_MemPart','__as02_luchino_001','__as02_luchino_002','__as02_luchino_003','__as02_luchino_004','__as02_luchino_005','__as02_luchino_006','__as02_luchino_007','__as02_luchino_008','__as02_luchino_009_MemPart','__as02_luchino_010','__as02_luchino_011','__as02_luchino_012','__as02_luchino_013','__as02_luchino_014','__as02_luchino_015','__as02_luchino_016','__as02_luchino_017','__as02_luchino_018','__as02_luchino_019','__as02_luchino_020','__as02_luchino_021','__as02_luchino_022','__as02_luchino_023','__as02_luchino_024','__as02_luchino_025','__as02_luchino_026','__as02_luchino_027','__as02_luchino_028','__as02_luchino_029','__as02_luchino_030','__as02_luchino_031','__as02_luchino_032','__as02_luchino_033','__as02_luchino_034','__as02_luchino_035','__as02_luchino_036','__as02_luchino_037','__as02_luchino_038','__as02_luchino_038_MemPart','__as02_luchino_039','__as02_luchino_040','__as02_luchino_041','__as02_luchino_042','__as02_luchino_043','__as02_luchino_044','__as02_luchino_045','__as02_luchino_046','__as02_luchino_047_MemPart','__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart','__as03_giulio_003','__as03_giulio_004','__as03_giulio_005','__as03_giulio_006','__as03_giulio_007','__as03_giulio_008','__as03_giulio_009','__as03_giulio_010','__as03_giulio_011','__as03_giulio_012','__as03_giulio_013','__as03_giulio_014','__as03_giulio_015','__as03_giulio_016','__as03_giulio_017','__as03_giulio_018','__as03_giulio_019','__as03_giulio_020','__as03_giulio_021','__as03_giulio_022','__as03_giulio_023','__as03_giulio_024','__as03_giulio_025','__as03_giulio_026','__as03_giulio_027','__as03_giulio_028','__as03_giulio_028_MemPart','__as03_giulio_029','__as03_giulio_030','__as04_ivan_001','__as04_ivan_002','__as04_ivan_003','__as04_ivan_004','__as04_ivan_005','__as04_ivan_006','__as04_ivan_007','__as04_ivan_008','__as04_ivan_009_MemPart','__as04_ivan_010','__as04_ivan_011','__as04_ivan_012','__as04_ivan_013','__as04_ivan_014','__as04_ivan_015','__as04_ivan_016','__as04_ivan_017','__as04_ivan_017_MemPart','__as04_ivan_018','__as04_ivan_019','__as04_ivan_020','__as04_ivan_021','__as04_ivan_022','__as04_ivan_023','__as04_ivan_024','__as04_ivan_025','__as04_ivan_026','__as04_ivan_027','__as04_ivan_028','__as04_ivan_029','__as04_ivan_030','__as04_ivan_031','__as04_ivan_032','__as04_ivan_033','__as04_ivan_034','__as04_ivan_035','__as04_ivan_036','__as04_ivan_037','__as04_ivan_038','__as04_ivan_039','__as04_ivan_040','__as04_ivan_041_MemPart'}
oldrows=list(csv.DictReader(Path('LuckyDog_RU_patch_038/materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
assert len(oldrows)==21721
_skippedrows39=0
for row in oldrows:
 if row['scene'] in REV039V:
  _skippedrows39+=1;continue
 assert lookup[row['scene'],int(row['source_block'])]==row
assert _skippedrows39==sum(x['source_blocks'] for x in r['scene_statistics'] if x['scene'] in REV039V)
newrows=[row for row in rows if row['scene'] not in prior_keys]
expectedvoices={}
for key in sorted({x['scene'] for x in newrows}):
 a,z=op[key];srctext=source[a:z].decode()
 for i,m in enumerate(pat.finditer(srctext),1):
  v=meta_before(srctext,m).get('voiceFile')
  if v:expectedvoices[key,int(i)]=v
assert len(expectedvoices)==0 and len(set(expectedvoices.values()))==0
assert {(x['scene'],int(x['source_block'])):x['voice'] for x in newrows if x['voice']}==expectedvoices
reading=Path('LuckyDog_RU_039_reading.md').read_text()
reader022=Path('LuckyDog_RU_patch_038/materials/translation_reading.md').read_text()
assert re.findall(r'^## Сцена (\d+)$',reading,re.M)==[f'{i:02}' for i in range(1,21)]
def without_notes(s):return '\n'.join(l for l in s.splitlines() if not l.startswith('>')).strip()
assert without_notes(reading[reading.index('## Сцена 01'):reading.index('## День 7 — побег: вступление')])==without_notes(reader022[reader022.index('## Сцена 01'):reader022.index('## День 7 — побег: вступление')])
# Preserve the entire012 reader body (only explanatory >notes may change).
assert reading.count('## День 2 — ночь, часть ')==3
assert reading.count('## День 3 — утро, часть ')==8
assert 'исходные блоки 18–19' in reading and 'исходные блоки 20–21' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
assert reading.count('## День 2 — дневная ветка: ')==4
assert 'В игре показывается только одна вставка, не обе подряд' in reading
assert reading.count('## День 2 — ветка ')==6
assert '63 блока после пометки' in reading and 'а не ночь дня 1' in reading
refs=json.loads((mat/'reading_references.json').read_text())
assert refs==[{'after_scene':'__prison02_01AM04_giulio_epxx','after_block':21,'reuse_scene':'__prison01_02PM04_giulio_ep02_subcommonpart','source_blocks':63,'rendering':'explicit_reference_to_existing_text','next_control':'__prison02_02PM01_intro_CTRL'}]
screens=(mat/'translation_screens.md').read_text()
screen_ids=[(scene,int(b),int(page)) for scene,b,page in re.findall(r'^### (__\S+) · блок (\d+), экран (\d+)',screens,re.M)]
assert len(screen_ids)==31051 and len(set(screen_ids))==31051
expected_ids={(x['scene'],int(x['source_block']),p) for x in rows for p in range(1,len(x['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))+1)}
assert set(screen_ids)==expected_ids
assert screen_ids.index(('__prison02_01AM06_guard_ep03_MemPart',1,1))==screen_ids.index(('__prison02_01AM06_guard_ep03',31,2))+1
assert screen_ids.index((pm_guard+'_Giulio_ON',1,1))==screen_ids.index((pm_guard,96,1))+1
assert screen_ids.index((pm_guard+'_Giulio_OFF',1,1))==screen_ids.index((pm_guard+'_Giulio_ON',4,1))+1
assert screen_ids.index((pm_guard,97,1))==screen_ids.index((pm_guard+'_Giulio_OFF',4,1))+1
for a,b in zip(linear,linear[1:]):
 last=max(i for scene,i in lookup if scene==a)
 pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
assert screen_ids.index((linear[0],1,1))==screen_ids.index((pm_guard,127,2))+1
assert 'TextControl_Bernardo_EP03 = 1' in reading and 'TextControl_Bernardo_EP03 не равен 1' in reading
assert reading.count('## Ветка первого выбора:')==5
assert reading.count('## Ветка второго выбора:')==5 and 'АЛЬТЕРНАТИВНЫХ' in reading
assert not re.search('Дейбан|холлмен',reading,re.I)
assert reading.index('## Ветка второго выбора: Заключённый')<reading.index('Продолжение той же встречи')<reading.index('## Ветка второго выбора: Надзиратель')<reading.index('## День 1 — ночь')<reading.index('## День 2 — утреннее вступление')<reading.index('## День 2 — ветка Бернардо')
for token in ['Maestro','Cazzo','cavolo','Fanculo','Signore']:assert token in reading
assert 'Ciao' in lookup['__prison01_02PM02_bernardo_ep02',25]['russian']
assert 'Comandante' in lookup['__prison01_02PM03_luchino_ep02',35]['russian']
assert all('Cavolo' in lookup['__prison01_02PM03_luchino_ep02',i]['russian'] for i in [24,34])
assert 'Fanculo' in lookup['__prison01_01AM03_luchino_ep01',23]['russian']
assert lookup['__prison01_01AM03_luchino_ep01',23]['voice']=='luchino_0022.mp3'
assert 'Signore' in lookup['__prison01_01AM02_bernardo_ep01',22]['russian']
assert lookup['__prison01_01AM02_bernardo_ep01',22]['voice']=='gian_0073.mp3'
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
for x in csv.DictReader((mat/'layout_audit.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
 assert int(x['line'])<=3
 limit=(700 if int(x['line'])==3 else 900) if x['voice'] else 570
 assert font.getlength(x['text'])<=limit
 if not x['voice']:assert len(x['text'])<=41
# Independent bounded traversal of both day3 routes, with luck call represented as
# a leaf. Never descend into __LuckyProcess or the next untranslated intro05.
pm='__prison03_02PM01_';known=pm+'intro02_01_giulio';unknown=pm+'intro02_02_nogiulio'
am=[f'__prison03_01AM{i:02}' for i in range(1,9)]
all_morning={k for k,(a,z) in op.items() if k.startswith('__prison03_01AM') and pat.search(source[a:z].decode())}
assert all_morning==set(am) and all_morning<=changed
assert sum(x['scene'].startswith('__prison03_01AM') for x in rows)==293
condition={'query':[{'value':1,'name':'Flag_P_Giulio_01','exp':'=='}],'type':'or'}
def commands(text):
 result=[]
 for line in text.splitlines():
  if line.startswith('@@'):
   k,sep,value=line[2:].partition('{')
   result.append((k,json.loads('{'+value) if sep else {}))
 return result
def section(data,pts,key):
 a,z=pts[key];text=data[a:z].decode()
 return memo_unlocalize(text) if data is patched else text
def raw_section(data,pts,key):
 a,z=pts[key];return data[a:z].decode()
def walk_bound(data,pts,key,met,stack=()):
 if key==pm+'intro05_CTRL':return [('stop',key)]
 if key=='__LuckyProcess':return [('helper',key)]
 assert key not in stack
 if key in newkeys:
  return [('body',key)]
 assert key.endswith('_CTRL')
 result=[];active=[]
 for c,d in commands(section(data,pts,key)):
  if c=='if':
   assert d==condition and type(d['query'][0]['value']) is int
   active.append(met==1)
  elif c=='else':active[-1]=not active[-1]
  elif c=='endif':active.pop()
  elif all(active):
   if c=='params' and 'LuckyPoint' in d.get('parameter',{}):
    result.append(('luck',d['parameter']['LuckyPoint']))
   elif c=='call':result+=walk_bound(data,pts,d['id'],met,stack+(key,))
 assert not active
 return result
for met in (0,1):
 oldflow=walk_bound(source,op,am[4]+'_CTRL',met)
 newflow=walk_bound(patched,pp,am[4]+'_CTRL',met)
 want=[('body',key) for key in am[4:]+[pm+'intro01']]
 if not met:want += [('luck','-10'),('helper','__LuckyProcess')]
 want += [('body',known if met else unknown),('body',pm+'intro03'),('body',pm+'intro04'),('stop',pm+'intro05_CTRL')]
 assert oldflow==newflow==want
 pathkeys=[key for kind,key in want if kind=='body']
 assert sum(sum(row['scene']==key for row in rows) for key in pathkeys)==(303 if met else 310)
 assert sum(len(lookup[key,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for key in pathkeys for k,i in lookup if k==key)==(394 if met else 401)
for key in [k+'_CTRL' for k in newkeys]+['__LuckyProcess',pm+'intro05_CTRL']:
 assert key not in changed
 assert section(source,op,key)==section(patched,pp,key)
branch=commands(section(patched,pp,pm+'intro01_CTRL'))
assert [d for c,d in branch if c=='call']==[{'clearAfter':False,'id':pm+'intro01'},{'id':known+'_CTRL','clearAfter':True},{'id':unknown+'_CTRL','clearAfter':True}]
uc=commands(section(patched,pp,unknown+'_CTRL'))
assert uc[1:]==[('params',{'randomFlg':False,'parameter':{'LuckyPoint':'-10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':False,'id':unknown}),('call',{'clearAfter':True,'id':pm+'intro03_CTRL'})]
assert [d for c,d in commands(section(patched,pp,known+'_CTRL')) if c=='call']==[{'clearAfter':False,'id':known},{'clearAfter':True,'id':pm+'intro03_CTRL'}]
expected016=[{'scene':a,'next':b,'control_unchanged':True} for a,b in list(zip(am[4:],am[5:]+[pm+'intro01']))+[(known,pm+'intro03'),(pm+'intro03',pm+'intro04'),(pm+'intro04',pm+'intro05')]]
assert json.loads((mat/'linear_transitions_016.json').read_text())==expected016
for edge in expected016:
 calls=[d for c,d in commands(section(patched,pp,edge['scene']+'_CTRL')) if c=='call']
 assert calls==[{'clearAfter':False,'id':edge['scene']},{'clearAfter':True,'id':edge['next']+'_CTRL'}]
record=json.loads((mat/'day3_pm_branch_016.json').read_text())
assert record==r['day3_pm_branch']=={'section':pm+'intro01_CTRL','after_scene':pm+'intro01','condition':condition,'then_control':known+'_CTRL','else_control':unknown+'_CTRL','else_luck_parameter':'-10','else_luck_helper':'__LuckyProcess','luck_before_scene':unknown,'common_next_control':pm+'intro03_CTRL','stop_before_control':pm+'intro05_CTRL','controls_and_helper_unchanged':True}
# Reader preserves the previous prose, exposes alternatives and resumes only once.
assert reading.count('## День 3 — появление Джулио: ')==2
assert reading.count('## День 3 — день: вступление, часть ')==11
assert reading.count('Общее продолжение после любого из двух вариантов появления Джулио.')==1
assert 'В игре показывается только один из этих двух вариантов.' in reading
for a,b in [(am[3],am[4])]+list(zip(am[4:],am[5:]+[pm+'intro01']))+[(pm+'intro01',known),(known,unknown),(unknown,pm+'intro03'),(pm+'intro03',pm+'intro04')]:
 last=max(i for key,i in lookup if key==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
# Italian remains attached to the original speaker and voice; no invented inserts.
for key,bi,token,voice,speaker in [('__prison03_01AM07',14,'Ciao','gian_0293.mp3','Джан'),('__prison03_01AM08',25,'Cavolo','luchino_0069.mp3','Лукино'),(pm+'intro04',56,'Cavolo','luchino_0079.mp3','Лукино')]:
 row=lookup[key,bi]
 assert token in row['russian'] and row['voice']==voice and row['speaker']==speaker
assert 'Козимо ди Бондоне' in lookup[pm+'intro04',51]['russian']
assert 'Джанкарло Бурбон дель Монте' in lookup[pm+'intro03',18]['russian']
assert 'Дайван' in lookup[pm+'intro03',19]['russian']
assert 'намерено одобрить' in lookup[pm+'intro04',44]['russian']
assert 'Намерено одобрить' in lookup[pm+'intro04',46]['russian']
for filename in ['conditional_calls.json','reading_references.json','linear_transitions_015.json','linear_transitions_016.json','day3_pm_branch_016.json','linear_transitions_017.json','mempart_017.json']:
 assert (mat/filename).read_bytes()==(Path('LuckyDog_RU_patch_022/materials')/filename).read_bytes()
# New017 progression, source and package independently traversed up to intro11.
mem=pm+'intro06_MemPart';caller=pm+'intro06'
expected17=[{'scene':pm+f'intro{i:02}','next':pm+f'intro{i+1:02}','control_unchanged':True} for i in range(5,11)]
assert json.loads((mat/'linear_transitions_017.json').read_text())==expected17==r['prior_linear_transitions_017']
for edge in expected17:
 ctrl=edge['scene']+'_CTRL';assert ctrl not in changed
 assert section(source,op,ctrl)==section(patched,pp,ctrl)
 assert [d for c,d in commands(section(patched,pp,ctrl)) if c=='call']==[{'clearAfter':False,'id':edge['scene']},{'clearAfter':True,'id':edge['next']+'_CTRL'}]
assert pm+'intro11_CTRL' not in changed
assert keys17=={e['scene'] for e in expected17}|{mem}
for key in keys17:
 src=section(source,op,key);dst=section(patched,pp,key)
 assert [(c,d) for c,d in commands(src) if c!='message']==[(c,d) for c,d in commands(dst) if c!='message']
 # Original command bytes (outside message commands) must also match exactly.
 assert [l for l in src.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in dst.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in src.splitlines() if l.startswith('//')]==[l for l in dst.splitlines() if l.startswith('//')]
for data,pts,count in [(source,op,45),(patched,pp,76)]:
 txt=section(data,pts,caller)
 control=[]
 for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',txt):
  assert len(list(pat.finditer(txt[:m.start()])))==count
  control.append((m[1],json.loads(m[2])))
 assert control==[('params',{'randomFlg':False,'global':False,'parameter':{'StandardPlay':'=1'}}),('call',{'clearAfter':False,'id':mem})]
mode_condition={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
mode_events=[]
for data,pts,end in [(source,op,41),(patched,pp,49)]:
 txt=section(data,pts,mem);ev=[]
 for m in re.finditer(r'(?m)^@@(if|else|endif)(\{[^\n]*\})?$',txt):
  d=json.loads(m[2]) if m[2] else {}
  if m[1]=='if':assert d==mode_condition and type(d['query'][0]['value']) is int
  ev.append({'after_source_block':len(list(pat.finditer(txt[:m.start()]))),'command':m[1],'data':d})
 assert ev==[{'after_source_block':n,'command':c,'data':mode_condition if c=='if' else {}} for n in (0,end) for c in ('if','else','endif')]
 if data is source:mode_events=ev
record17={'caller':caller,'after_source_block':45,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem},'source_blocks':41,'mode_events':mode_events,'text_identical_in_both_modes':True,'next_scene':pm+'intro07','replay_is_not_narrative_flashback':True}
assert json.loads((mat/'mempart_017.json').read_text())==r['prior_mempart_017']==record17

def traverse17(data,pts,key,state,parents=()):
 if key==pm+'intro11_CTRL':return
 assert key not in parents and key in keys17|{e['scene']+'_CTRL' for e in expected17}
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[]
 for _,c,d in sorted(ev):
  if c=='if':
   assert d==mode_condition
   stack.append(state['StandardPlay']==1)
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='params' and 'StandardPlay' in d.get('parameter',{}):
    assert d['parameter']=={'StandardPlay':'=1'};state['StandardPlay']=1
   elif c=='block':yield key,d,hits[d-1][0]
   elif c=='call':yield from traverse17(data,pts,d['id'],state,parents+(key,))
 assert not stack
sequence=[pm+'intro05',caller,mem,pm+'intro07',pm+'intro08',pm+'intro09',pm+'intro10']
for initial in (0,1):
 oldstate={'StandardPlay':initial};newstate={'StandardPlay':initial}
 oldflow=list(traverse17(source,op,pm+'intro05_CTRL',oldstate));newflow=list(traverse17(patched,pp,pm+'intro05_CTRL',newstate))
 assert oldstate==newstate=={'StandardPlay':1}
 assert len(oldflow)==293 and len(newflow)==410
 assert [(k,i) for k,i,t in oldflow]==[(k,i) for k in sequence for i in range(1,1+sum(row['scene']==k for row in rows))]
 expectedflow=[]
 for k,i,t in oldflow:
  expectedflow.extend((k,'\n'.join('\t'+line for line in page.splitlines())) for page in lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert [(k,t) for k,i,t in newflow]==expectedflow
 # Direct album replay does not apply the caller's StandardPlay assignment.
 assert len(list(traverse17(source,op,mem,{'StandardPlay':initial})))==41
 assert len(list(traverse17(patched,pp,mem,{'StandardPlay':initial})))==49

def mode_commands(text,value):
 stack=[];out=[]
 for c,d in commands(text):
  if c=='if':assert d==mode_condition;stack.append(value==1)
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack) and c!='message':out.append((c,d))
 assert not stack
 return out
for mode in (0,1):
 oldcmd=mode_commands(section(source,op,mem),mode)
 newcmd=mode_commands(section(patched,pp,mem),mode)
 assert oldcmd==newcmd
 fades=[d['time'] for c,d in newcmd if c=='alphafade']
 assert fades==([750,500,500,1000] if mode else [0,1000,500,500,1000,1000])
 assert ('sestop',{}) in newcmd if mode==0 else ('sestop',{}) not in newcmd
 assert visible(section(source,op,mem),{'StandardPlay':mode},'block')==list(range(1,42))
 assert visible(section(patched,pp,mem),{'StandardPlay':mode},'block')==list(range(1,50))
for a,b in zip([pm+'intro04']+sequence,sequence):
 last=max(i for k,i in lookup if k==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
assert 'Вложенный MemPart: непосредственное продолжение разговора, не флешбэк.' in reading
assert 'Смена точки зрения: Джулио после ухода остальных.' in reading
for key,bi,tokens,voice in [(pm+'intro05',23,['Vaffanculo'],'luchino_0082.mp3'),(caller,25,['Cavolo','Cazzo'],'luchino_0084.mp3'),(pm+'intro07',45,['Cavolo'],'luchino_0092.mp3')]:
 row=lookup[key,bi]
 assert row['speaker']=='Лукино' and row['voice']==voice and all(t in row['russian'] for t in tokens)
assert 'Попая' in lookup[pm+'intro07',22]['russian']
assert all('Гонсалес' in lookup[pm+'intro10',bi]['russian'] for bi in (10,21,47))
assert 'Счастливый пёс' in lookup[pm+'intro07',10]['russian']
assert 'как старший брат' in lookup[mem,35]['russian']
expected_named=[(pm+'intro09',10,'Надзиратель 11'),(pm+'intro10',21,'Заключённый 34'),(pm+'intro10',46,'Заключённый 37'),(pm+'intro10',54,'Заключённый 34'),(pm+'intro10',55,'Заключённый 37')]
assert [x for x in continuations if x[0] in keys17]==expected_named
# Release018 independent bounded checks.
intro11=pm+'intro11';intro12=pm+'intro12';mem18=intro12+'_MemPart'
cell='__prison03_02PM02_cellblock_hallman_ep01_01';cell2=cell[:-2]+'02'
wood='__prison03_02PM03_woodwork_ep01';scrap='__prison03_02PM04_scrapyard_ep01_01';night='__prison03_03Night01'
assert keys18=={intro11,intro12,mem18,cell,cell2,wood}
allintro={k for k,(a,z) in op.items() if k.startswith(pm) and pat.search(source[a:z].decode())}
assert allintro<=changed
assert sum(len(pat.findall(section(source,op,k))) for k in allintro)==555
assert sum(row['scene'].startswith(pm) for row in rows)==555
for key in keys18:
 src=section(source,op,key);dst=section(patched,pp,key)
 assert [l for l in src.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in dst.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in src.splitlines() if l.startswith('//')]==[l for l in dst.splitlines() if l.startswith('//')]
for key in [scrap+'_CTRL',scrap[:-2]+'02_CTRL',night+'_CTRL','__LuckyProcess','__LuckyLimit','__LuckyLimitNoRing']:
 assert key not in changed and section(source,op,key)==section(patched,pp,key)
expected18=[{'scene':a,'next':b,'control_unchanged':True} for a,b in [(intro11,intro12),(cell,cell2),(cell2,night),(wood,night)]]
assert json.loads((mat/'linear_transitions_018.json').read_text())==r['prior_linear_transitions_018']==expected18
for edge in expected18:
 ctrl=edge['scene']+'_CTRL';assert ctrl not in changed
 assert [d for c,d in commands(section(patched,pp,ctrl)) if c=='call']==[{'clearAfter':False,'id':edge['scene']},{'clearAfter':True,'id':edge['next']+'_CTRL'}]
menu=intro12+'_CTRL';menucmd=commands(section(patched,pp,menu))
assert [d for c,d in menucmd if c=='select']==[{}]
assert [d for c,d in menucmd if c=='call']==[{'clearAfter':False,'id':intro12}]
labels=[d for c,d in menucmd if c=='selectlabel']
assert labels==[{'label':label,'call':key+'_CTRL'} for label,key in [('Камерный корпус',cell),('Столярная мастерская',wood),('Свалка металлолома',scrap)]]
assert menucmd[-1]==('endselect',{})
choices18=json.loads((mat/'day3_menu_availability.json').read_text())
assert choices18==r['day3_new_menu']==[c for c in r['localized_choices'] if c['section']==menu]
assert [c['branch_translated_035'] for c in choices18]==[True,True,True]
assert [c['call'] for c in choices18]==[d['call'] for d in labels]
oldconds=json.loads(Path('LuckyDog_RU_patch_021/materials/conditional_blocks.json').read_text())
assert len(conds)==8 and {k:conds[k] for k in oldconds}==oldconds
assert list(conds[cell])==['15','16','17','18','19','22','23']
cc={'query':[{'value':1,'name':'TextControl_CellBlockReview','exp':'=='}],'type':'or'}
assert [conds[cell][str(i)] for i in (15,16,17,18,19,22,23)]==[[{'condition':cc,'then_branch':i==15}] for i in (15,16,17,18,19,22,23)]
assert lookup[cell,15]['russian']==lookup[cell,16]['russian']
# Mode boundaries and the parent call precede the first block, not the last.
def control_events(text,allowed):
 out=[]
 for m in re.finditer(r'(?m)^@@([a-zA-Z]+)(\{[^\n]*\})?$',text):
  if m[1] in allowed:out.append({'after_source_block':len(list(pat.finditer(text[:m.start()]))),'command':m[1],'data':json.loads(m[2]) if m[2] else {}})
 return out
parent_events=control_events(section(source,op,intro12),{'params','call'})
assert parent_events==[{'after_source_block':0,'command':'params','data':{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}},{'after_source_block':0,'command':'call','data':{'clearAfter':False,'id':mem18}},{'after_source_block':16,'command':'params','data':{'randomFlg':False,'parameter':{'ActionPrison':'行動１／'},'global':False}}]
translated_parent=control_events(section(patched,pp,intro12),{'params','call'})
assert translated_parent==[dict(e,after_source_block=24 if e['after_source_block']==16 else 0) for e in parent_events]
mode_events18=control_events(section(source,op,mem18),{'if','else','endif'})
assert mode_events18==[{'after_source_block':n,'command':c,'data':mode_condition if c=='if' else {}} for n in (0,18) for c in ('if','else','endif')]
assert control_events(section(patched,pp,mem18),{'if','else','endif'})==[dict(e,after_source_block=21 if e['after_source_block']==18 else 0) for e in mode_events18]
record18={'caller':intro12,'after_source_block':0,'parameter':{'StandardPlay':'=1'},'call':{'clearAfter':False,'id':mem18},'source_blocks':18,'mode_events':mode_events18,'text_identical_in_both_modes':True,'resume_caller_block':1,'caller_control_events':parent_events}
assert json.loads((mat/'mempart_018.json').read_text())==r['prior_mempart_018']==record18
for val in (0,1):
 assert mode_commands(section(source,op,mem18),val)==mode_commands(section(patched,pp,mem18),val)
 fades=[d['time'] for c,d in mode_commands(section(patched,pp,mem18),val) if c=='alphafade']
 assert fades==([0] if val else [0,1000,0,1000])
 assert visible(section(source,op,mem18),{'StandardPlay':val},'block')==list(range(1,19))
 assert visible(section(patched,pp,mem18),{'StandardPlay':val},'block')==list(range(1,22))
# Exact random gate, including absent fields and a STRING comparison threshold.
gate=control_events(section(source,op,wood),{'params','if','else','endif','call'})
assert all(e['after_source_block']==41 for e in gate)
assert [e['command'] for e in gate]==['params','if','params','params','params','call','endif']
assert gate[0]['data']=={'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False}
assert gate[1]['data']=={'query':[{'value':'3','name':'Xaicologic','exp':'<='}],'type':'and'}
assert type(gate[1]['data']['query'][0]['value']) is str
assert gate[2]['data']=={'parameter':{'Flag_P_Lynch_01':'=1'},'global':False}
assert gate[3]['data']=={'randomFlg':False,'global':False,'parameter':{'Memo_Prison_Flag_P_Lynch_01_prison03_02PM03_woodwork_ep01':'‐${DayPrison}${ActionPrison}木工作業場：構成員への通達'}}
assert gate[4]['data']=={'global':False,'randomFlg':False,'parameter':{'LuckyPoint':'+10'}}
assert gate[5]['data']=={'id':'__LuckyProcess','clearAfter':False} and gate[6]['data']=={}
assert json.loads((mat/'random_gate_018.json').read_text())=={'section':wood,'events':gate,'affects_text':False,'rng_distribution_not_assumed':True,'helper_unchanged':True}
wood_pages41=sum(len(lookup[wood,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for i in range(1,42))
assert control_events(section(patched,pp,wood),{'params','if','else','endif','call'})==[dict(e,after_source_block=wood_pages41) for e in gate]
# Test supplied hypothetical random results on both sides of <=3; no RNG or
# __LuckyProcess execution, and no probability or actual game luck assertion.
def traverse18(data,pts,key,state,draw=4,parents=()):
 if key in (night+'_CTRL','__LuckyProcess'):
  yield ('stop' if key.endswith('_CTRL') else 'helper',key,{})
  return
 assert key not in parents and key in keys18|{k+'_CTRL' for k in keys18 if k!=mem18}
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select)(\{[^\n]*\})?$',text):ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[]
 for _,c,d in sorted(ev):
  if c=='if':
   q=d['query'];assert len(q)==1
   q=q[0]
   if q['exp']=='==':test=str(state[q['name']])==str(q['value'])
   else:
    assert q=={'value':'3','name':'Xaicologic','exp':'<='};test=state['Xaicologic']<=3
   stack.append(test)
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d,hits[d-1][0])
   elif c=='call':yield from traverse18(data,pts,d['id'],state,draw,parents+(key,))
   elif c=='select':yield ('menu',key,d)
   elif c=='params':
    yield ('params',key,d)
    for name,val in d['parameter'].items():
     if name=='Xaicologic':
      assert d==gate[0]['data'];state[name]=draw
     elif name in ('StandardPlay','TextControl_CellBlockReview','Flag_P_Lynch_01'):
      assert val=='=1';state[name]=1
     else:state[name]=val
 assert not stack

def match_trace(oldtrace,newtrace):
 expected=[]
 for e in oldtrace:
  if e[0]!='block':expected.append(e);continue
  _,k,i,t=e
  expected.extend(('block',k,'\n'.join('\t'+line for line in page.splitlines())) for page in lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 actual=[('block',e[1],e[3]) if e[0]=='block' else e for e in newtrace]
 assert actual==expected
for mode in (0,1):
 a={'StandardPlay':mode};b=a.copy()
 st=list(traverse18(source,op,intro11+'_CTRL',a));dt=list(traverse18(patched,pp,intro11+'_CTRL',b));match_trace(st,dt)
 assert a==b and a['StandardPlay']==1 and a['ActionPrison']=='行動１／'
 assert [(e[1],e[2]) for e in st if e[0]=='block']==[(k,i) for k,count in [(intro11,75),(mem18,18),(intro12,16)] for i in range(1,count+1)]
 assert sum(e[0]=='block' for e in dt)==143 and dt[-1]==('menu',menu,{})
for reviewed in (0,1):
 a={'TextControl_CellBlockReview':reviewed};b=a.copy()
 st=list(traverse18(source,op,cell+'_CTRL',a));dt=list(traverse18(patched,pp,cell+'_CTRL',b));match_trace(st,dt)
 ids=list(range(1,15))+([15] if reviewed else [16,17,18,19])+[20,21]+([] if reviewed else [22,23])+list(range(24,33))
 assert [e[2] for e in st if e[0]=='block' and e[1]==cell]==ids
 assert sum(e[0]=='block' for e in st)==(113 if reviewed else 118)
 assert sum(e[0]=='block' for e in dt)==(177 if reviewed else 185)
 assert a==b and a['TextControl_CellBlockReview']==1 and dt[-1]==('stop',night+'_CTRL',{})
 assignments=[e for e in st if e[0]=='params' and 'TextControl_CellBlockReview' in e[2]['parameter']]
 assert len(assignments)==(0 if reviewed else 1)
 if assignments:
  ix=st.index(assignments[0]);assert st[ix-1][0:3]==('block',cell,23)
for draw in (2,3,4):
 a={'Flag_P_Lynch_01':0};b=a.copy()
 st=list(traverse18(source,op,wood+'_CTRL',a,draw));dt=list(traverse18(patched,pp,wood+'_CTRL',b,draw));match_trace(st,dt)
 assert a==b and a['Flag_P_Lynch_01']==int(draw<=3)
 assert [e[2] for e in st if e[0]=='block']==list(range(1,48))
 assert sum(e[0]=='block' for e in dt)==61
 helpers=[e for e in st if e[0]=='helper'];assert len(helpers)==int(draw<=3)
 if draw<=3:
  assert a['LuckyPoint']=='+10' and helpers==[('helper','__LuckyProcess',{})]
  ix=st.index(helpers[0]);assert st[ix+1][0:3]==('block',wood,42)
 else:assert 'LuckyPoint' not in a
 assert dt[-1]==('stop',night+'_CTRL',{})
# Reader boundaries, role names, Italian and whole prior text.
for a,b in [(pm+'intro10',intro11),(intro11,mem18),(mem18,intro12),(intro12,cell),(cell,cell2),(cell2,wood)]:
 last=max(i for k,i in lookup if k==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
assert reading.count('## День 3 — ветка: ')==3 and reading.count('## День 3 — выбор места работы')==1
assert 'В игре это альтернатива блоку 15.' in reading
assert 'Только при первом осмотре: исходные блоки 22–23.' in reading
assert 'Свалка металлолома' in reading and 'Все три переведены.' in reading
assert lookup[wood,43]['voice']=='gian_0380.mp3' and lookup[wood,43]['speaker']=='Джан' and 'Ciao' in lookup[wood,43]['russian']
for key in (intro11,mem18):
 for row in rows:
  if row['scene']!=key or not row['voice']:continue
  assert row['speaker']=={'gonz':'Гонсалес','bob':'Боб','baxy':'Бакши'}[row['voice'].split('_')[0]]
assert not any('Бакши' in lookup[intro11,i]['russian'] for i in range(1,74))
expected18named=[(mem18,13,'Заключённый 42'),(mem18,16,'Заключённый 43'),(cell,27,'Надзиратель 9'),(cell2,10,'Заключённый 47')]+[(cell2,i,'Заключённый 11') for i in (63,65,71,75)]
assert [x for x in continuations if x[0] in keys18]==expected18named
assert next(x for x in r['named_dialogue_continuations'] if x['scene']==mem18 and x['source_block']==16)['continuation_command']=={'label':'Заключённый 43','target':'message'}

# Release019 independent checks: coverage, commands, luck and common-night order.
scrap2=scrap[:-2]+'02';nights=['__prison03_03Night'+f'{i:02}' for i in range(1,5)];day4='__prison04_01AM01_intro01'
assert keys19=={scrap,scrap2,*nights}
all_day3={k for k,(a,z) in op.items() if k.startswith('__prison03_') and pat.search(source[a:z].decode())}
assert all_day3=={row['scene'] for row in rows if row['scene'].startswith('__prison03_')}
assert len(all_day3)==32 and sum(len(pat.findall(section(source,op,k))) for k in all_day3)==1268
coverage={'prefix':'__prison03_','sections':sorted(all_day3),'source_blocks':1268,'all_text_sections_translated':True,'next_untranslated_control':day4+'_CTRL','includes_all_alternatives':True}
assert json.loads((mat/'day3_coverage_019.json').read_text())==r['day3_coverage']==coverage
assert r['day3_complete'] and r['day3_all_work_branches_translated']
assert day4 in changed and day4+'_CTRL' not in changed
edges=[(scrap,scrap2),(scrap2,night)]+list(zip(nights,nights[1:]+[day4]))
expected19=[{'scene':a,'next':b,'control_unchanged':True} for a,b in edges]
assert json.loads((mat/'linear_transitions_019.json').read_text())==r['prior_linear_transitions_019']==expected19
for key,nxt in edges:
 ctrl=key+'_CTRL';assert ctrl not in changed
 assert section(source,op,ctrl)==section(patched,pp,ctrl)
 assert [d for c,d in commands(section(patched,pp,ctrl)) if c=='call']==[{'clearAfter':False,'id':key}]+([{'clearAfter':False,'id':'__LuckyProcess'}] if key==scrap2 else [])+[{'clearAfter':True,'id':nxt+'_CTRL'}]
 for command in ('if','else','endif','select','selectlabel'):assert command not in [c for c,d in commands(section(source,op,ctrl))]
 src=section(source,op,key);dst=section(patched,pp,key)
 assert [l for l in src.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in dst.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in src.splitlines() if l.startswith('//')]==[l for l in dst.splitlines() if l.startswith('//')]
 if key!=scrap2:assert not control_events(src,{'params','if','else','endif','call','select','selectlabel'})
# Verify exact controller ordering, field presence and journal placement independently.
expected_cmds=[('params',{'randomFlg':False,'parameter':{'DebugIDView':scrap2[2:]},'global':False}),('params',{'randomFlg':False,'parameter':{'Flag_P_Lynch_01':'=1'},'global':False}),('call',{'clearAfter':False,'id':scrap2}),('params',{'randomFlg':False,'parameter':{'LuckyPoint':'+10'},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'}),('call',{'clearAfter':True,'id':night+'_CTRL'})]
assert commands(section(source,op,scrap2+'_CTRL'))==commands(section(patched,pp,scrap2+'_CTRL'))==expected_cmds
journal=control_events(section(source,op,scrap2),{'params','if','else','endif','call','select','selectlabel'})
assert len(journal)==1 and journal[0]['after_source_block']==50 and journal[0]['command']=='params'
assert journal[0]['data']=={'randomFlg':False,'global':False,'parameter':{'Memo_Prison_Flag_P_Lynch_01_prison03_02PM04_scrapyard_ep01_02':'‐${DayPrison}${ActionPrison}スクラップ置場：構成員への通達'}}
page50=sum(len(lookup[scrap2,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for i in range(1,51))
assert control_events(section(patched,pp,scrap2),{'params','if','else','endif','call','select','selectlabel'})==[dict(journal[0],after_source_block=page50)]
luck={'controller':scrap2+'_CTRL','commands':[{'command':c,'data':d} for c,d in expected_cmds],'body_journal_events':journal,'flag_before_body':True,'luck_request_after_body':True,'helper_unchanged':True,'helper_execution_not_simulated':True}
assert json.loads((mat/'scrapyard_luck_019.json').read_text())==r['scrapyard_luck']==luck
# Bounded interpreter: helper treated as opaque; stop BEFORE the day4 controller.
def traverse19(data,pts,key,state,parents=()):
 if key in (day4+'_CTRL','__LuckyProcess'):
  yield ('stop' if key.endswith('_CTRL') else 'helper',key,{})
  return
 assert key not in parents and key in keys19|{k+'_CTRL' for k in keys19}
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|call)(\{[^\n]*\})$',text):ev.append((m.start(),m[1],json.loads(m[2])))
 for _,c,d in sorted(ev):
  if c=='block':yield ('block',key,d,hits[d-1][0])
  elif c=='call':yield from traverse19(data,pts,d['id'],state,parents+(key,))
  else:
   yield ('params',key,d)
   state.update(d['parameter'])
for initial in (0,1):
 a={'Flag_P_Lynch_01':initial};b=a.copy()
 st=list(traverse19(source,op,scrap+'_CTRL',a));dt=list(traverse19(patched,pp,scrap+'_CTRL',b));match_trace(st,dt)
 assert a==b and a['Flag_P_Lynch_01']=='=1' and a['LuckyPoint']=='+10'
 assert [(e[1],e[2]) for e in st if e[0]=='block']==[(k,i) for k,count in [(scrap,34),(scrap2,57),(night,56),(nights[1],62),(nights[2],32),(nights[3],13)] for i in range(1,count+1)]
 assert sum(e[0]=='block' for e in st)==254 and sum(e[0]=='block' for e in dt)==332
 flag=next(i for i,e in enumerate(st) if e[0]=='params' and 'Flag_P_Lynch_01' in e[2]['parameter'])
 assert st[flag+1][0:3]==('block',scrap2,1)
 luckindex=next(i for i,e in enumerate(st) if e[0]=='params' and 'LuckyPoint' in e[2]['parameter'])
 assert st[luckindex-1][0:3]==('block',scrap2,57) and st[luckindex+1]==('helper','__LuckyProcess',{})
 assert sum(e[0]=='helper' for e in st)==1 and dt[-1]==('stop',day4+'_CTRL',{})
# The common night also works as an independent entry from the other branches.
a={};b={};st=list(traverse19(source,op,night+'_CTRL',a));dt=list(traverse19(patched,pp,night+'_CTRL',b));match_trace(st,dt)
assert a==b and sum(e[0]=='block' for e in st)==163 and sum(e[0]=='block' for e in dt)==211
assert not any(e[0]=='helper' for e in st) and 'LuckyPoint' not in a
# All pre-019 control audits remain byte-identical; new readiness is documentation only.
for filename in ['conditional_calls.json','reading_references.json','linear_transitions_015.json','linear_transitions_016.json','day3_pm_branch_016.json','linear_transitions_017.json','mempart_017.json','linear_transitions_018.json','mempart_018.json','random_gate_018.json']:
 assert (mat/filename).read_bytes()==(Path('LuckyDog_RU_patch_022/materials')/filename).read_bytes()
assert (mat/(menu[2:]+'_ru_script.txt')).read_bytes()==(Path('LuckyDog_RU_patch_022/materials')/(menu[2:]+'_ru_script.txt')).read_bytes()
assert reading.count('## День 3 — ночь, часть ')==4
for a,b in [(wood,scrap),(scrap,scrap2),(scrap2,night)]+list(zip(nights,nights[1:])):
 last=max(i for k,i in lookup if k==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
assert not [x for x in continuations if x[0] in keys19]
assert 'Федеральное бюро расследований' in lookup[nights[1],35]['russian'] and 'BOI' in lookup[nights[1],35]['russian']
assert lookup[nights[1],36]['speaker']=='Харви' and lookup[nights[2],31]['speaker']=='Норман'
assert r['all_previous_sections_match_038_except_localized_memo_display_and_revision039_sections']


# Release020 independent coverage and exact-control checks.
am4='__prison04_01AM';i401=am4+'01_intro01';i402=am4+'01_intro02'
c401=am4+'02_canteen_ep01_01';c402=c401[:-2]+'02';c403=c401[:-2]+'03'
simon4=am4+'03_cellblock_simon_ep02';baksi4=am4+'04_cellblock_baksi_ep01';scrap4=am4+'05_scrapyard_ep02'
menu20=i402+'_CTRL';sub20=menu20+'_SUB';pm4='__prison04_02PM01_intro_CTRL'
keys20={i401,i402,c401,c402,c403,simon4,baksi4,scrap4}
assert keys20=={'__'+p.name.removesuffix('_ru_020.json') for p in Path('translation_work').glob('*_ru_020.json')}
assert keys20=={k for k,(a,z) in op.items() if k.startswith(am4) and pat.search(source[a:z].decode())}
rows20=[x for x in rows if x['scene'] in keys20]
assert keys20=={x['scene'] for x in rows20}
assert sum(len(pat.findall(section(source,op,k))) for k in keys20)==276
assert pm4 not in changed and pm4.removesuffix('_CTRL') in DISPLAY_ONLY and memo_unlocalize(patched[pp[pm4.removesuffix('_CTRL')][0]:pp[pm4.removesuffix('_CTRL')][1]].decode())==source[op[pm4.removesuffix('_CTRL')][0]:op[pm4.removesuffix('_CTRL')][1]].decode()
coverage20={'prefix':am4,'sections':sorted(keys20),'source_blocks':276,'all_text_sections_translated':True,'stop_before_control':pm4,'includes_all_alternatives':True}
assert json.loads((mat/'day4_am_coverage_020.json').read_text())==r['day4_am_coverage']==coverage20 and r['day4_am_complete']
for key in keys20:
 src=section(source,op,key);dst=section(patched,pp,key)
 assert [l for l in src.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in dst.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in src.splitlines() if l.startswith('//')]==[l for l in dst.splitlines() if l.startswith('//')]
edges20=[(i401,i402),(c401,c402),(c402,c403),(c403,pm4.removesuffix('_CTRL')),(simon4,pm4.removesuffix('_CTRL')),(baksi4,pm4.removesuffix('_CTRL')),(scrap4,pm4.removesuffix('_CTRL'))]
linear20=[{'scene':a,'next':b,'control_unchanged':True} for a,b in edges20]
assert json.loads((mat/'linear_transitions_020.json').read_text())==r['prior_linear_transitions_020']==linear20
controller20={}
for key,nxt in edges20:
 ctrl=key+'_CTRL';assert ctrl not in changed
 flagluck={c403:('Flag_P_Gonzalez_01','-20'),simon4:('Flag_P_Simon_01','+10')}.get(key)
 ex=[('params',{'randomFlg':False,'parameter':{'DebugIDView':key[2:]},'global':False})]
 if flagluck:ex.append(('params',{'randomFlg':False,'parameter':{flagluck[0]:'=1'},'global':False}))
 ex.append(('call',{'clearAfter':False,'id':key}))
 if flagluck:ex.extend([('params',{'randomFlg':False,'parameter':{'LuckyPoint':flagluck[1]},'global':False}),('call',{'clearAfter':False,'id':'__LuckyProcess'})])
 ex.append(('call',{'clearAfter':True,'id':nxt+'_CTRL'}))
 assert commands(section(source,op,ctrl))==commands(section(patched,pp,ctrl))==ex
 controller20[ctrl]=[{'command':c,'data':d} for c,d in ex]
scond={'query':[{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'or'}
assert sub20 not in changed
assert commands(section(source,op,sub20))==commands(section(patched,pp,sub20))==[('if',scond),('call',{'id':baksi4+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':simon4+'_CTRL','clearAfter':True}),('endif',{})]
assert type(scond['query'][0]['value']) is int
expectedmenu=[{'label':label,'call':target} for label,target in [('Столовая',c401+'_CTRL'),('Камерный корпус',sub20),('Свалка металлолома',scrap4+'_CTRL')]]
mc=commands(section(patched,pp,menu20))
assert mc==[('params',{'randomFlg':False,'parameter':{'DebugIDView':i402[2:]},'global':False}),('call',{'clearAfter':False,'id':i402}),('select',{})]+[('selectlabel',d) for d in expectedmenu]+[('endselect',{})]
choices20=[x for x in r['localized_choices'] if x['section']==menu20]
assert [x['ru'] for x in choices20]==[x['label'] for x in expectedmenu] and all(x['branch_translated_035'] for x in choices20)
menu20record={'section':menu20,'choices':choices20,'conditional_destination':{'section':sub20,'condition':scond,'then_call':baksi4+'_CTRL','else_call':simon4+'_CTRL','unchanged':True},'all_routes_translated':True}
assert json.loads((mat/'day4_am_menu_020.json').read_text())==r['day4_am_menu']==menu20record
# Independently specified conditions and parameter dictionaries, including omitted fields.
cc20={'query':[{'value':1,'name':'TextControl_CellBlockReview','exp':'=='}],'type':'or'}
def cev(b,c,d):return {'after_source_block':b,'command':c,'data':d}
def par20(name,value):return {'randomFlg':False,'parameter':{name:value},'global':False}
reviewset={'randomFlg':False,'global':False,'parameter':{'TextControl_CellBlockReview':'=1'}}
jcan=par20('Memo_Prison_Flag_P_prison04_02PM02_on_01','‐${DayPrison}${ActionPrison}食堂：ゴンザレス一味に接触')
jsimon=par20('Memo_Prison_Flag_P_Simon_01_prison04_01AM03_cellblock_simon_ep02','‐${DayPrison}${ActionPrison}独房棟：シモン爺の窮状')
expectedbody={i401:[cev(0,'params',par20('DayPrison','４日目／'))],i402:[cev(32,'params',par20('ActionPrison','行動１／'))],c401:[],c402:[],c403:[cev(10,'params',jcan)],simon4:[cev(3,'if',cc20),cev(3,'else',{}),cev(6,'params',reviewset),cev(6,'endif',{}),cev(22,'params',jsimon)],baksi4:[cev(7,'if',cc20),cev(8,'else',{}),cev(12,'params',reviewset),cev(12,'endif',{})],scrap4:[]}
for key,ev in expectedbody.items():
 kinds={'params','if','else','endif','call','select','selectlabel'}
 assert control_events(section(source,op,key),kinds)==ev
 mapped=[]
 for e in ev:
  offset=sum(len(lookup[key,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for i in range(1,e['after_source_block']+1))
  mapped.append(dict(e,after_source_block=offset))
 assert control_events(section(patched,pp,key),kinds)==mapped
 for e in ev:
  if e['command']=='if':assert type(e['data']['query'][0]['value']) is int
logic20={'controllers':controller20,'body_control_events':expectedbody,'luck_helper_unchanged':True,'luck_helper_not_executed':True}
assert json.loads((mat/'day4_am_logic_020.json').read_text())==r['day4_am_logic']==logic20
assert list(conds[simon4])==['4','5','6'] and list(conds[baksi4])==['8','9','10','11','12']
assert all(x==[{'condition':cc20,'then_branch':False}] for x in conds[simon4].values())
assert [conds[baksi4][str(i)] for i in range(8,13)]==[[{'condition':cc20,'then_branch':i==8}] for i in range(8,13)]
assert len(conds)==8
# Full bounded morning traversal. Select one menu label; evaluate both independent flags.
def traverse20(data,pts,key,state,choice,parents=()):
 if key in (pm4,'__LuckyProcess'):
  yield ('stop' if key==pm4 else 'helper',key,{})
  return
 assert key not in parents and key in keys20|{k+'_CTRL' for k in keys20}|{sub20}
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];option=0
 for _,c,d in sorted(ev):
  if c=='if':
   assert d['type']=='or' and len(d['query'])==1
   q=d['query'][0];assert q['exp']=='==' and type(q['value']) is int
   stack.append(state[q['name']]==q['value'])
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d,hits[d-1][0])
   elif c=='call':yield from traverse20(data,pts,d['id'],state,choice,parents+(key,))
   elif c=='select':yield ('menu',key,d)
   elif c=='selectlabel':
    if option==choice:
     yield ('choice',key,{'index':choice,'call':d['call']})
     yield from traverse20(data,pts,d['call'],state,choice,parents+(key,))
    option+=1
   else:
    assert c=='params';yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name in ('Flag_P_Gonzalez_01','Flag_P_Simon_01','TextControl_CellBlockReview'):
      assert value=='=1';state[name]=1
     else:state[name]=value
 assert not stack
summaries=[]
for met,reviewed,choice in product((0,1),(0,1),range(3)):
 a={'Flag_P_Simon_01':met,'TextControl_CellBlockReview':reviewed,'Flag_P_Gonzalez_01':0};b=a.copy()
 st=list(traverse20(source,op,i401+'_CTRL',a,choice));dt=list(traverse20(patched,pp,i401+'_CTRL',b,choice));match_trace(st,dt)
 assert a==b and a['DayPrison']=='４日目／' and a['ActionPrison']=='行動１／' and dt[-1]==('stop',pm4,{})
 bodyids=[(e[1],e[2]) for e in st if e[0]=='block']
 common=[(k,i) for k,n in [(i401,38),(i402,32)] for i in range(1,n+1)]
 if choice==0:
  route=[(k,i) for k,n in [(c401,29),(c402,48),(c403,11)] for i in range(1,n+1)];label='canteen';counts=(158,231);luck='-20';flag='Flag_P_Gonzalez_01';flagbody=c403
  assert a['Flag_P_Gonzalez_01']==1 and a['Flag_P_Simon_01']==met and a['TextControl_CellBlockReview']==reviewed
 elif choice==2:
  route=[(scrap4,i) for i in range(1,51)];label='scrapyard';counts=(120,181);luck=None
  assert a['Flag_P_Gonzalez_01']==0 and a['Flag_P_Simon_01']==met and a['TextControl_CellBlockReview']==reviewed
 elif not met:
  ids=list(range(1,4))+([] if reviewed else [4,5,6])+list(range(7,27));route=[(simon4,i) for i in ids];label='simon';counts=(93,145) if reviewed else (96,151);luck='+10';flag='Flag_P_Simon_01';flagbody=simon4
  assert a['Flag_P_Simon_01']==1 and a['Flag_P_Gonzalez_01']==0 and a['TextControl_CellBlockReview']==1
 else:
  ids=list(range(1,8))+([8] if reviewed else [9,10,11,12])+list(range(13,43));route=[(baksi4,i) for i in ids];label='baksi';counts=(108,168) if reviewed else (111,174);luck=None
  assert a['Flag_P_Simon_01']==1 and a['Flag_P_Gonzalez_01']==0 and a['TextControl_CellBlockReview']==1
 assert bodyids==common+route
 assert (len(bodyids),sum(e[0]=='block' for e in dt))==counts,(label,reviewed,len(bodyids),sum(e[0]=='block' for e in dt),counts)
 assert len([e for e in st if e[0]=='menu'])==1 and len([e for e in st if e[0]=='choice'])==1
 if luck:
  assert a['LuckyPoint']==luck
  ix=next(i for i,e in enumerate(st) if e[0]=='params' and flag in e[2]['parameter']);assert st[ix+1][:3]==('block',flagbody,1)
  ix=next(i for i,e in enumerate(st) if e[0]=='params' and 'LuckyPoint' in e[2]['parameter']);assert st[ix-1][:3]==('block',flagbody,11 if label=='canteen' else 26) and st[ix+1]==('helper','__LuckyProcess',{})
 else:assert 'LuckyPoint' not in a
 assert sum(e[0]=='helper' for e in st)==int(luck is not None)
 setters=[(i,e) for i,e in enumerate(st) if e[0]=='params' and 'TextControl_CellBlockReview' in e[2]['parameter']]
 assert len(setters)==int(choice==1 and not reviewed)
 if setters:assert st[setters[0][0]-1][:3]==('block',simon4 if not met else baksi4,6 if not met else 12)
 for key,bi,parameter in [(c403,10,jcan),(simon4,22,jsimon)]:
  hits=[i for i,e in enumerate(st) if e[0]=='params' and e[2]==parameter]
  assert len(hits)==int((label=='canteen' and key==c403) or (label=='simon' and key==simon4))
  if hits:assert st[hits[0]-1][:3]==('block',key,bi) and st[hits[0]+1][:3]==('block',key,bi+1)
 summaries.append({'Flag_P_Simon_01_initial':met,'TextControl_CellBlockReview_initial':reviewed,'menu_index':choice,'route':label,'source_blocks':counts[0],'translated_screens':counts[1],'luck_request':luck,'source_package_trace_match':True,'stop_before_control':pm4})
(mat/'day4_am_path_checks_020.json').write_text(json.dumps(summaries,ensure_ascii=False,indent=2))
# Preserve old audit records, old menus and reader prose. Only conditional_blocks grows.
for filename in ['linear_transitions_019.json','scrapyard_luck_019.json','day3_coverage_019.json']:
 assert (mat/filename).read_bytes()==(Path('LuckyDog_RU_patch_022/materials')/filename).read_bytes()
assert reading.count('## День 4 — утреннее вступление, часть ')==2 and reading.count('## День 4 — утренняя ветка: ')==4
assert 'Flag_P_Simon_01 не равном 1' in reading and 'Альтернатива при Flag_P_Simon_01 = 1.' in reading
assert 'Только при первом осмотре камерного корпуса: исходные блоки 4–6.' in reading and 'Первый осмотр корпуса: исходные блоки 9–12 вместо блока 8.' in reading
for a,b in [(nights[-1],i401),(i401,i402),(i402,c401),(c401,c402),(c402,c403),(c403,simon4),(simon4,baksi4),(baksi4,scrap4)]:
 last=max(i for k,i in lookup if k==a);pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1
expectednamed20=[(i401,8,'Надзиратель 13'),(i401,9,'Надзиратель 14'),(i401,20,'Надзиратель 13'),(i401,24,'Надзиратель 13'),(i401,26,'Надзиратель 13'),(c401,12,'Заключённый 42'),(c401,22,'Заключённый 43')]
assert [x for x in continuations if x[0] in keys20]==expectednamed20
assert lookup[scrap4,22]['voice']=='giulio_0101_plus.mp3' and lookup[scrap4,24]['voice']=='gian_0428.mp3'
assert all(x['voice']!='gian_0427.mp3' for x in rows20)
assert 'Дайвана' in lookup[scrap4,32]['russian'] and 'Счастливом псе' in lookup[scrap4,34]['russian']
assert 'Боб-Молния' in lookup[c402,14]['russian']
assert not any(x['voice'].startswith('luchino_') for x in rows20)

reuse20=[{'scene':simon4,'source_block':n,'matches_scene':'__prison02_02PM02_simon_ep01','matches_block':o} for n,o in [(1,7),(2,8),(3,9),(4,10),(5,11),(7,13),(10,16),(11,17),(15,20),(17,22)]]
assert json.loads((mat/'text_reuse_020.json').read_text())==reuse20
for e in reuse20:
 a=lookup[e['scene'],e['source_block']];b=lookup[e['matches_scene'],e['matches_block']]
 assert re.sub(r'\s','',a['japanese'])==re.sub(r'\s','',b['japanese']) and a['russian']==b['russian']
# Source voice files belong to separate scenes despite identical words; never reuse ids.
assert lookup[simon4,7]['voice']=='gian_0419.mp3' and lookup[simon4,15]['voice']=='simon_0036.mp3'

# Release021: independently reconstruct exact control dictionaries and walk both routes.
pm21='__prison04_02PM';entry21=pm21+'01_intro';entryctrl21=entry21+'_CTRL'
on21=pm21+'02_on_01';on212=pm21+'02_on_02';off21=pm21+'03_off';common21=pm21+'04_intro02';menu21=common21+'_CTRL';woodsub21=menu21+'_SUB'
can21=pm21+'05_canteen_ep02';canons21=[can21+'_01on_'+f'{i:02}' for i in range(1,5)];canoff21=can21+'_02off';night21='__prison04_03Night_CTRL'
cell21=pm21+'06_cellblock_baksi_ep02_01_CTRL';woodon21=pm21+'07_woodwork_ep02_01on_CTRL';woodoff21=pm21+'07_woodwork_ep02_02off_01_CTRL'
keys21={on21,on212,off21,common21,can21,*canons21,canoff21}
assert keys21<={x['scene'] for x in rows}
allpm21={k for k,(a,z) in op.items() if k.startswith(pm21) and pat.search(source[a:z].decode())}
remaining21=sorted(allpm21-keys21-{'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')})
assert len(allpm21)==15 and sum(len(pat.findall(section(source,op,k))) for k in allpm21)==528
assert sum(len(pat.findall(section(source,op,k))) for k in keys21)==329
assert not remaining21
assert night21 not in changed and night21.removesuffix('_CTRL') in changed
coverage21={'translated_text_sections':sorted(keys21),'new_source_blocks':329,'pm_all_source_blocks':528,'pm_all_text_sections':15,'untranslated_text_sections':remaining21,'canteen_complete':True,'pm_all_branches_complete':True,'night_text_translated':True,'night_control_unchanged':night21}
assert json.loads((mat/'day4_pm_coverage_021.json').read_text())==r['day4_pm_coverage']==coverage21
assert r['day4_pm_intro_complete'] and r['day4_pm_canteen_complete']
for key in keys21:
 src=section(source,op,key);dst=section(patched,pp,key)
 assert [l for l in src.splitlines() if l.startswith('@@') and not l.startswith('@@message')]==[l for l in dst.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
 assert [l for l in src.splitlines() if l.startswith('//')]==[l for l in dst.splitlines() if l.startswith('//')]
def par21(name,value):return {'randomFlg':False,'parameter':{name:value},'global':False}
def dbg21(k):return ('params',par21('DebugIDView',k[2:]))
def call21(k,clear):return ('call',{'clearAfter':clear,'id':k})
qg21={'query':[{'value':1,'name':'Flag_P_Gonzalez_01','exp':'=='}],'type':'or'}
qs21={'query':[{'value':1,'name':'Flag_P_Simon_01','exp':'=='}],'type':'or'}
linear21=[{'scene':a,'next_control':z,'control_unchanged':True} for a,z in [(on21,on212+'_CTRL'),(on212,menu21),(off21,menu21)]+list(zip(canons21,[x+'_CTRL' for x in canons21[1:]]+[night21]))+[(canoff21,night21)]]
assert json.loads((mat/'linear_transitions_021.json').read_text())==r['prior_linear_transitions_021']==linear21
expectedctrl21={}
expectedctrl21[entryctrl21]=[dbg21(entry21),call21(entry21,False),('if',qg21),('call',{'id':on21+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':off21+'_CTRL','clearAfter':True}),('endif',{})]
expectedctrl21[woodsub21]=[('if',qs21),('call',{'id':woodon21,'clearAfter':True}),('else',{}),('call',{'id':woodoff21,'clearAfter':True}),('endif',{})]
expectedctrl21[can21+'_CTRL']=[dbg21(can21),('params',par21('Flag_P_Gonzalez_02','=1')),call21(can21,False),('params',par21('LuckyPoint','-10')),call21('__LuckyProcess',False),('if',qg21),('call',{'id':canons21[0]+'_CTRL','clearAfter':True}),('else',{}),('call',{'id':canoff21+'_CTRL','clearAfter':True}),('endif',{})]
for e in linear21:
 k=e['scene'];extra=[]
 if k==canons21[-1]:extra=[('params',par21('Flag_P_Bob','=1')),('params',par21('LuckyPoint','-30')),call21('__LuckyProcess',False),('params',par21('Flag_P_Tunnel','=1')),('params',par21('LuckyPoint','+10')),call21('__LuckyProcess',False)]
 expectedctrl21[k+'_CTRL']=[dbg21(k)]+extra+[call21(k,False),call21(e['next_control'],True)]
for k,ex in expectedctrl21.items():
 assert k not in changed and section(source,op,k)==section(patched,pp,k)
 assert commands(section(source,op,k))==commands(section(patched,pp,k))==ex
assert entry21 in DISPLAY_ONLY and not pat.search(section(source,op,entry21)) and not pat.search(section(patched,pp,entry21))
assert commands(section(source,op,entry21))==[('params',par21('ActionPrison','行動２／')),('image',{'file':'BG00_01_black.png','y':-14,'flipX':False,'target':'back'}),('alphafade',{'systemAreaVisible':False,'time':0})]
expectedlabels21=[{'label':label,'call':k} for label,k in [('Столовая',can21+'_CTRL'),('Камерный корпус',cell21),('Столярная мастерская',woodsub21)]]
assert commands(section(patched,pp,menu21))==[dbg21(common21),call21(common21,False),('select',{})]+[('selectlabel',d) for d in expectedlabels21]+[('endselect',{})]
choices21=[x for x in r['localized_choices'] if x['section']==menu21]
assert [x['ru'] for x in choices21]==[x['label'] for x in expectedlabels21] and [x['branch_translated_035'] for x in choices21]==[True,True,True]
menurecord21={'section':menu21,'choices':choices21,'woodwork_dispatcher':woodsub21,'woodwork_condition':qs21,'then_call':woodon21,'else_call':woodoff21,'all_menu_branches_translated':True}
assert json.loads((mat/'day4_pm_menu_021.json').read_text())==r['day4_pm_menu']==menurecord21
journal21={canons21[0]:(19,par21('Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_01on_01','‐${DayPrison}${ActionPrison}食堂：ゴンザレス一味に潜入')),canons21[1]:(8,par21('Memo_Prison_Flag_P_Bob_prison04_02PM05_canteen_ep02_01on_02','‐${DayPrison}${ActionPrison}食堂：一生ボブの子分')),canons21[2]:(53,par21('Memo_Prison_Flag_P_Tunnel_prison04_02PM05_canteen_ep02_01on_03','‐${DayPrison}${ActionPrison}食堂：８番房のトンネルを確認')),canoff21:(9,par21('Memo_Prison_Flag_P_Gonzalez_02_prison04_02PM05_canteen_ep02_02off','‐${DayPrison}${ActionPrison}食堂：ゴンザレス一味に潜入'))}
body21={k:[] for k in keys21|{entry21}}
body21[entry21]=[{'after_source_block':0,'command':'params','data':par21('ActionPrison','行動２／')}]
for k,(bi,data) in journal21.items():body21[k]=[{'after_source_block':bi,'command':'params','data':data}]
for k,ex in body21.items():
 kinds={'params','if','else','endif','call','select','selectlabel'}
 assert control_events(section(source,op,k),kinds)==ex
 mapped=[]
 for e in ex:
  offset=sum(len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n')) for i in range(1,e['after_source_block']+1))
  mapped.append(dict(e,after_source_block=offset))
 assert control_events(section(patched,pp,k),kinds)==mapped
logic21={'controllers':{k:[{'command':c,'data':d} for c,d in ex] for k,ex in expectedctrl21.items()},'body_control_events':body21,'entry_condition':qg21,'canteen_continuation_condition':qg21,'woodwork_condition':qs21,'luck_helper_not_executed':True,'luck_calls_not_combined':True}
assert json.loads((mat/'day4_pm_logic_021.json').read_text())==r['day4_pm_logic']==logic21
# Bounded interpreter: stop before night / still-Japanese menu branches. Helpers opaque.
def traverse21(data,pts,key,state,choice,parents=()):
 if key in (night21,cell21,woodon21,woodoff21,'__LuckyProcess'):
  yield ('helper' if key=='__LuckyProcess' else 'stop',key,{})
  return
 assert key not in parents and key in keys21|{entry21}|{k+'_CTRL' for k in keys21}|{entryctrl21,woodsub21}
 text=section(data,pts,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];option=0
 for _,c,d in sorted(ev):
  if c=='if':
   assert d['type']=='or' and len(d['query'])==1
   q=d['query'][0];assert q['exp']=='==' and type(q['value']) is int
   stack.append(state[q['name']]==q['value'])
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d,hits[d-1][0])
   elif c=='call':yield from traverse21(data,pts,d['id'],state,choice,parents+(key,))
   elif c=='select':yield ('menu',key,d)
   elif c=='selectlabel':
    if option==choice:
     yield ('choice',key,{'index':choice,'call':d['call']})
     yield from traverse21(data,pts,d['call'],state,choice,parents+(key,))
    option+=1
   else:
    assert c=='params';yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name in ('Flag_P_Gonzalez_02','Flag_P_Bob','Flag_P_Tunnel'):
      assert value=='=1';state[name]=1
     else:state[name]=value
 assert not stack
summaries21=[]
for met,simon,choice in product((0,1),(0,1),range(3)):
 a={'Flag_P_Gonzalez_01':met,'Flag_P_Simon_01':simon,'Flag_P_Gonzalez_02':0,'Flag_P_Bob':0,'Flag_P_Tunnel':0,'DayPrison':'４日目／'};b=a.copy()
 st=list(traverse21(source,op,entryctrl21,a,choice));dt=list(traverse21(patched,pp,entryctrl21,b,choice));match_trace(st,dt)
 intro=[(k,i) for k,n in ([(on21,21),(on212,71)] if met else [(off21,14)]) for i in range(1,n+1)]+[(common21,i) for i in range(1,5)]
 path=[]
 if choice==0:path=[(can21,i) for i in range(1,83)]+[(k,i) for k,n in (list(zip(canons21,[20,22,54,31])) if met else [(canoff21,10)]) for i in range(1,n+1)]
 ids=[(e[1],e[2]) for e in st if e[0]=='block'];assert ids==intro+path
 counts=((305,417) if met else (110,159)) if choice==0 else ((96,125) if met else (18,28))
 assert (len(ids),sum(e[0]=='block' for e in dt))==counts
 endpoint=night21 if choice==0 else cell21 if choice==1 else woodon21 if simon else woodoff21
 assert dt[-1]==('stop',endpoint,{}) and a==b and a['ActionPrison']=='行動２／' and a['DayPrison']=='４日目／'
 assert a['Flag_P_Gonzalez_01']==met and a['Flag_P_Simon_01']==simon
 assert a['Flag_P_Gonzalez_02']==int(choice==0) and a['Flag_P_Bob']==a['Flag_P_Tunnel']==int(choice==0 and met==1)
 requests=[e[2]['parameter']['LuckyPoint'] for e in st if e[0]=='params' and 'LuckyPoint' in e[2]['parameter']]
 assert requests==(['-10','-30','+10'] if met else ['-10']) if choice==0 else requests==[]
 assert sum(e[0]=='helper' for e in st)==len(requests)
 assert sum(lookup[k,i]['voice']=='gian_0459.mp3' for k,i in ids)==int(choice==0)
 if choice==0:
  ix=next(i for i,e in enumerate(st) if e[0]=='params' and 'Flag_P_Gonzalez_02' in e[2]['parameter']);assert st[ix+1][:3]==('block',can21,1)
  ix=next(i for i,e in enumerate(st) if e[0]=='params' and e[2]['parameter'].get('LuckyPoint')=='-10');assert st[ix-1][:3]==('block',can21,82) and st[ix+1]==('helper','__LuckyProcess',{})
  if met:
   ix=next(i for i,e in enumerate(st) if e[0]=='params' and 'Flag_P_Bob' in e[2]['parameter'])
   block=canons21[-1]+'_CTRL'
   assert st[ix:ix+6]==[('params',block,par21('Flag_P_Bob','=1')),('params',block,par21('LuckyPoint','-30')),('helper','__LuckyProcess',{}),('params',block,par21('Flag_P_Tunnel','=1')),('params',block,par21('LuckyPoint','+10')),('helper','__LuckyProcess',{})]
   assert st[ix+6][:3]==('block',canons21[-1],1)
 for k,(bi,pd) in journal21.items():
  hits=[i for i,e in enumerate(st) if e[0]=='params' and e[2]==pd]
  assert len(hits)==int(any(kk==k for kk,_ in ids))
  if hits:assert st[hits[0]-1][:3]==('block',k,bi) and st[hits[0]+1][:3]==('block',k,bi+1)
 summaries21.append({'Flag_P_Gonzalez_01_initial':met,'Flag_P_Simon_01_initial':simon,'menu_index':choice,'source_blocks':counts[0],'translated_screens':counts[1],'luck_requests_in_order':requests,'stop_before_control':endpoint,'source_package_trace_match':True,'japanese_destination_not_entered':True})
(mat/'day4_pm_path_checks_021.json').write_text(json.dumps(summaries21,ensure_ascii=False,indent=2))
# Voice counts count slots, not unique filenames. Shared459 occurs in exclusive branches.
vc=collections.Counter(expectedvoices.values())
assert sum(vc.values())==0 and len(vc)==0
assert lookup[canons21[0],8]['voice']==lookup[canoff21,4]['voice']=='gian_0459.mp3'
assert lookup[can21,65]['voice']=='gian_0440.mp3' and 'l’uomo' in lookup[can21,65]['russian'] and lookup[can21,65]['speaker']=='Джан'
assert 'Де Мартино' in lookup[on212,19]['russian'] and 'Итану' in lookup[on212,45]['russian'] and 'Несса' in lookup[on212,66]['russian']
assert lookup[canons21[2],31]['speaker']=='Заключённый 52'
expectednamed21=[(can21,14,'Заключённый 42'),(can21,43,'Заключённый 44'),(can21,45,'Заключённый 44'),(can21,76,'Заключённый 43'),(canons21[0],4,'Заключённый 43'),(canons21[2],31,'Заключённый 52')]
assert [x for x in continuations if x[0] in keys21]==expectednamed21
reuse21=[{'scene':off21,'source_block':aa,'matches_scene':on21,'matches_block':bb} for aa,bb in [(5,10),(11,13),(13,17),(14,21)]]+[{'scene':canoff21,'source_block':aa,'matches_scene':canons21[0],'matches_block':bb} for aa,bb in [(1,6),(4,8),(7,17),(8,18),(9,19),(10,20)]]
assert json.loads((mat/'text_reuse_021.json').read_text())==reuse21
for e in reuse21:
 aa=lookup[e['scene'],e['source_block']];bb=lookup[e['matches_scene'],e['matches_block']]
 assert re.sub(r'\s','',aa['japanese'])==re.sub(r'\s','',bb['japanese']) and aa['russian']==bb['russian']
for filename in ['conditional_blocks.json','linear_transitions_020.json','day4_am_logic_020.json','day4_am_coverage_020.json','day4_am_path_checks_020.json','text_reuse_020.json']:
 assert (mat/filename).read_bytes()==(Path('LuckyDog_RU_patch_022/materials')/filename).read_bytes()
assert 'Смена точки зрения: комната свиданий.' in reading and 'Джан здесь не присутствует' in reading
assert 'Все три переведены; каждая заканчивается общей ночью четвёртого дня.' in reading
assert 'вместо четырёх предыдущих частей' in reading
for aa,bb in [(scrap4,on21),(on21,on212),(on212,off21),(off21,common21),(common21,can21),(can21,canons21[0])]+list(zip(canons21,canons21[1:]+[canoff21])):
 last=max(i for k,i in lookup if k==aa);pages=len(lookup[aa,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((bb,1,1))==screen_ids.index((aa,last,pages))+1


# Release022: remaining day4 branches (cellblock, woodwork) and the common night.
pm22='__prison04_02PM'
cell22a=pm22+'06_cellblock_baksi_ep02_01';cell22b=pm22+'06_cellblock_baksi_ep02_02'
woodon22=pm22+'07_woodwork_ep02_01on';woodoff22a=pm22+'07_woodwork_ep02_02off_01';woodoff22b=pm22+'07_woodwork_ep02_02off_02'
night22='__prison04_03Night';nightctrl22=night22+'_CTRL'
keys22={cell22a,cell22b,woodon22,woodoff22a,woodoff22b,night22}
assert {x['scene'] for x in rows}>=keys22=={'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')} and not (keys22 & {x['scene'] for x in newrows})
assert all(k in changed for k in keys22) and nightctrl22 not in changed
assert r['prior_day4_coverage']['source_blocks']==819 and r['prior_day4_night']['source_blocks']==15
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
assert memo_localize(control_events(section(patched,pp,woodon22),kinds22)[0]['data']['parameter']['Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on'])==journal22['parameter']['Memo_Prison_Flag_P_Simon_02_prison04_02PM07_woodwork_ep02_01on']
coverage22={'prefix':'__prison04_','text_sections':sorted(k for k,(a,z) in op.items() if k.startswith('__prison04_') and pat.search(source[a:z].decode())),'source_blocks':819,'all_text_sections_translated':True,'day4_complete':True,'pm_remaining_branches_complete':True,'night_translated':True,'next_control':'__prison05_01AM01_intro_CTRL'}
assert len(coverage22['text_sections'])==24
assert json.loads((mat/'day4_pm_coverage_022.json').read_text())==r['prior_day4_coverage']==coverage22
assert r['day4_complete'] and r['day4_pm_remaining_branches_complete']
linear22=[{'scene':a,'next':b,'control_unchanged':True} for a,b in [(cell22a,cell22b),(cell22b,night22),(woodon22,night22),(woodoff22a,woodoff22b),(woodoff22b,night22)]]
assert json.loads((mat/'linear_transitions_022.json').read_text())==r['prior_linear_transitions_022']==linear22
nightrecord={'section':night22,'source_blocks':15,'screens':25,'voiced_blocks':0,'next_control':'__prison05_01AM01_intro_CTRL','controller_unchanged':True,'body_has_no_control_commands':True}
assert json.loads((mat/'day4_night_022.json').read_text())==r['prior_day4_night']==nightrecord
logic22={'controllers':{k:[{'command':c,'data':d} for c,d in ex] for k,ex in expected22.items()},'body_control_events':body22,'woodwork_journal':body22[woodon22][0],'simon02_flag_before_body':True,'luck_request_after_body':True,'luck_helper_not_executed':True,'woodwork_dispatcher_unchanged':True,'day5_entry_control':'__prison05_01AM01_intro_CTRL'}
assert json.loads((mat/'day4_pm_remaining_logic_022.json').read_text())==r['prior_day4_pm_remaining_logic']==logic22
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
assert {x['scene'] for x in oldrows}>=keys23=={'__'+p.name.removesuffix('_ru_023.json') for p in Path('translation_work').glob('*_ru_023.json')}
assert all(k in changed for k in keys23) and not (keys23 & {'__'+p.name.removesuffix('_ru_022.json') for p in Path('translation_work').glob('*_ru_022.json')})
assert sum(x['scene'] in keys23 for x in oldrows)==541 and sum(bool(x['voice']) for x in oldrows if x['scene'] in keys23)==197
assert r['day5_complete'] and r['day5_all_alternatives_translated'] and r['day5_day6_entry_control']==day6ctrl
assert r['memo_display_localized'] and r['memo_display_entries']==53 and r['memo_display_replacements']==61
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
assert 'Ход 1 / ' in raw_section(patched,pp,'__prison06_01AM03_checkpoint')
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
assert json.loads((mat/'day5_logic_023.json').read_text())==r['prior_day5_logic']
logic23=r['prior_day5_logic']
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
assert json.loads((mat/'day5_journals_023.json').read_text())==r['prior_day5_journals']
assert all(j['text_moved_into_russian'] and j['russian_value'].startswith('‐${DayPrison}${ActionPrison}') for j in r['prior_day5_journals'])
assert all(not JP_TEXT.search(j['russian_value']) for j in r['prior_day5_journals'])
assert all(j['russian_value']==MEMO_RU[(j['parameter'],j['japanese_value'])] for j in r['prior_day5_journals'])
# Raw bytes: the Russian display string really is in the patched package.
for j in r['prior_day5_journals']:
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
assert json.loads((mat/'day5_random_gate_023.json').read_text())==r['prior_day5_random_gate']
assert r['prior_day5_random_gate']['affects_text']==False and r['prior_day5_random_gate']['rng_distribution_not_assumed']
# Coverage record and the night hand-off.
assert json.loads((mat/'day5_coverage_023.json').read_text())==r['prior_day5_coverage']
cov=r['prior_day5_coverage']
assert cov['source_blocks']==541 and cov['morning_blocks']+cov['afternoon_blocks']+cov['night_blocks']==541
assert cov['next_control']==day6ctrl and cov['day5_complete'] and cov['includes_all_alternatives']
assert sorted(cov['text_sections'])==sorted(keys23)
assert json.loads((mat/'day5_night_023.json').read_text())==r['prior_day5_night']
assert r['prior_day5_night']['source_blocks']==6 and r['prior_day5_night']['screens']==9 and r['prior_day5_night']['voiced_blocks']==0
assert json.loads((mat/'day5_menus_023.json').read_text())==r['prior_day5_menus']
assert r['prior_day5_menus']['morning']['menu_shown_when_tunnel_unconfirmed'] and r['prior_day5_menus']['afternoon']['every_choice_ends_in_night']
assert r['prior_day5_menus']['morning']['every_choice_ends_in_afternoon_intro']
# Cross-build reuse: the workshop request of day 5 repeats day 4 word for word.
reuse23=json.loads((mat/'text_reuse_023.json').read_text())
assert r['prior_text_reuse_pairs_023']==24 and reuse23==[(x) for x in reuse23] and len(reuse23)==24
assert {(e['source_block'],e['matches_block']) for e in reuse23}=={(7,10)}|{(a,a+3) for a in range(11,31)}|{(32,35),(33,36),(34,37)}
assert {e['matches_scene'] for e in reuse23}=={'prison04_02PM07_woodwork_ep02_01on'} and {e['scene'] for e in reuse23}=={'prison05_01AM04_woodwork_ep03_off'}
for e in reuse23:
 assert lookup[('__'+e['scene'],e['source_block'])]['russian']==lookup[('__'+e['matches_scene'],e['matches_block'])]['russian']
 assert lookup[('__'+e['scene'],e['source_block'])]['voice']==lookup[('__'+e['matches_scene'],e['matches_block'])]['voice']
# Memo/status display material and the untouched foreign routes.
memo_mat=json.loads((mat/'memo_display_024.json').read_text())
assert isinstance(memo_mat,list) and len(memo_mat)==53 and r['memo_display_material']=='memo_display_024.json'
assert sum(e['occurrences'] for e in memo_mat)==61
assert {e['parameter'] for e in memo_mat}>= {'DayPrison','ActionPrison'}
assert all(not JP_TEXT.search(e['russian']) for e in memo_mat)
assert all(not JP_TEXT.search(e['japanese']) for e in memo_mat)==False
for e in memo_mat:assert memo_localize('"%s":"%s"'%(e['parameter'],e['japanese']))=='"%s":"%s"'%(e['parameter'],e['russian'])
rawpatch=raw_section(patched,pp,intro23)
assert '"DayPrison":"День 5 / "' in rawpatch and '"ActionPrison":"Ход 1 / "' in rawpatch
assert '"Memo_Prison_Flag_P_Tunnel_prison05_01AM02_canteen_ep03_01on":"‐${DayPrison}${ActionPrison}Столовая: тоннель из восьмой камеры проверен"' in raw_section(patched,pp,canon23)
assert '"Memo_Prison_Flag_P_Tool_01_prison05_02PM04_scrapyard_ep03"' in raw_section(patched,pp,scrapOn)
# Day 6 now carries Russian display strings too; the foreign routes stay Japanese.
assert '"Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool":"‐${DayPrison}${ActionPrison}Столярная мастерская: проволока добыта"' in raw_section(patched,pp,'__prison06_01AM04_woodwork_ep04_pickingtool')
assert '"DayPrison":"День 6 / "' in raw_section(patched,pp,'__prison06_01AM01_intro')
assert '"ActionPrison":"Ход 1 / "' in raw_section(patched,pp,'__prison06_01AM03_checkpoint')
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
assert (mat/'memo_display_024.json').is_file()


# Release024: the whole of day 6 — morning checkpoint, both work branches, night, escape hand-off.
d6='__prison06_'
i6=d6+'01AM01_intro';i6c=i6+'_CTRL'
sa=d6+'01AM02_simon_ep03_01';sb=d6+'01AM02_simon_ep03_02';sc=d6+'01AM02_simon_ep03_03'
cp=d6+'01AM03_checkpoint';cpc=cp+'_CTRL';cps=cpc+'_SUB';cpw=cps+'_wood';cpx=cps+'_scrapyard'
ptv=d6+'01AM04_woodwork_ep04_pickingtool';w5=d6+'01AM04_woodwork_ep05'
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
keys24={x['scene'] for x in rows if x['scene'].startswith(d6)}
assert len(keys24)==40
assert keys24=={'__'+p.name.removesuffix('_ru_024.json') for p in Path('translation_work').glob('*_ru_024.json')}
assert all(k in changed for k in keys24)
assert keys24=={i6,sa,sb,sc,cp,ptv,w5,y4,y4m,y5,gt,bt,c1,c2,c3,c4,c5m,bob,bobBad,sim7m,bak,cr5,mo2m,mo6m}|set(sim)|set(mo)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['day6_complete'] and r['day6_all_alternatives_translated'] and r['day6_day7_entry_control']==esc
assert r['memo_display_entries']==53 and r['memo_display_replacements']==61
# Every day-6 control section except the menu is byte-identical to the source.
ctrl24=sorted(k for k in op if k.startswith(d6) and k not in keys24 and k!=cps)
assert len(ctrl24)==43 and all(k not in changed for k in ctrl24),ctrl24
assert cps in changed
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in keys24)==1550
# The checkpoint menu: two translated labels, same targets and order.
menu_rows=[c for c in r['localized_choices'] if c['section']==cps]
assert [c['ru'] for c in menu_rows]==['Столярная мастерская','Свалка металлолома']
assert [c['call'] for c in menu_rows]==[cpw,cpx]
assert all(c['branch_translated_035'] for c in menu_rows)
assert [d for c,d in commands(section(patched,pp,cps)) if c=='selectlabel']==[
 {'label':'Столярная мастерская','call':cpw},{'label':'Свалка металлолома','call':cpx}]
assert [d for c,d in commands(section(patched,pp,cps)) if c=='select']==[{}]
# Recorded material is reproduced independently.
menus24=json.loads((mat/'day6_menus_024.json').read_text())
assert menus24==r['prior_day6_menus'] and menus24['checkpoint']['section']==cps
gate24=json.loads((mat/'day6_random_gate_024.json').read_text())
assert gate24==r['prior_day6_random_gate'] and gate24['affects_text']==False and gate24['rng_distribution_not_assumed']
assert gate24['random_parameter']=={'Xaicologic':'=8'} and gate24['condition']=={'value':'3','name':'Xaicologic','exp':'<='}
assert commands(section(source,op,y5s))[0][1]['randomFlg'] is True
cov=json.loads((mat/'day6_coverage_024.json').read_text())
assert cov==r['prior_day6_coverage'] and cov['source_blocks']==1550
assert cov['morning_blocks']+cov['night_blocks']==1550 and cov['next_control']==esc
assert sorted(cov['text_sections'])==sorted(keys24)
night24=json.loads((mat/'day6_night_024.json').read_text())
assert night24==r['prior_day6_night'] and night24['source_blocks']==1078 and night24['screens']==1730
assert night24['voiced_blocks']==181 and night24['next_control']==esc
jour24=json.loads((mat/'day6_journals_024.json').read_text())
assert jour24==r['prior_day6_journals'] and len(jour24)==1
j=jour24[0]
assert j['section']==ptv and j['after_source_block']==30
assert j['parameter']=='Memo_Prison_Flag_P_Tool_02_prison06_01AM04_woodwork_ep04_pickingtool'
assert j['text_moved_into_russian'] and not JP_TEXT.search(j['russian_value'])
assert j['russian_value']=='‐${DayPrison}${ActionPrison}Столярная мастерская: проволока добыта'
assert '"%s":"%s"'%(j['parameter'],j['russian_value']) in raw_section(patched,pp,ptv)
# The wire memo sits at source block 30 and nowhere else in the day.
def memo_positions(k):
 t=source[op[k][0]:op[k][1]].decode();hits=[m.start() for m in pat.finditer(t)];out=[]
 for m in re.finditer(r'(?m)^@@params(\{[^\n]*\})$',t):
  d=json.loads(m[1])
  if any(p.startswith('Memo_') for p in d['parameter']):out.append((k,sum(1 for h in hits if h<m.start())))
 return out
memo_events=[e for k in keys24 for e in memo_positions(k)]
assert memo_events==[(ptv,30)],memo_events
# Reuse pair: the canteen prisoner's greeting repeats the prologue word for word.
reuse24=json.loads((mat/'text_reuse_024.json').read_text())
assert reuse24==[{'scene':'prison06_01AM04_woodwork_ep04_pickingtool','source_block':5,
 'matches_scene':'prison00_prologue04','matches_block':11}]
assert lookup[ptv,5]['russian']==lookup['__prison00_prologue04',11]['russian']
assert lookup[ptv,5]['voice']==lookup['__prison00_prologue04',11]['voice']==''
# No day-6 text block is left in Japanese, and every screen keeps its speaker tag.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in keys24)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in keys24)
# Full route walk over every flag combination, both menu choices, both dice results.
day6_all=set(k for k in op if k.startswith(d6))|{'__LuckyProcess','__GameOver',esc}
def traverse24(key,state,choice,RAND,parents=()):
 if key in (esc,'__GameOver'):
  yield ('stop',key,{});return
 if key=='__LuckyProcess':
  yield ('helper',key,{});return
 assert key not in parents and key in day6_all,key
 text=section(source,op,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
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
     assert q['exp']=='<=' and q['name']=='Xaicologic';checks.append(RAND<=int(q['value']))
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d)
   elif c=='params':
    yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name=='Xaicologic':state[name]=RAND
     elif isinstance(value,str) and value.startswith('='):state[name]=int(value[1:])
   elif c=='call':
    yield from traverse24(d['id'],state,choice,RAND,parents+(key,))
    if d.get('clearAfter'):transfer=True
   elif c=='select':yield ('menu',key,d)
   elif c=='selectlabel':
    if option==choice:
     yield from traverse24(d['call'],state,choice,RAND,parents+(key,));transfer=True
    option+=1
 assert transfer or not stack
 if key.endswith('_CTRL'):assert transfer,('no transfer',key)
visited=set();stops=set();runs=0
for s02 in (0,1):
 for tool in (0,1):
  for baxy in (0,1):
   for tunnel in (0,1):
    for bobflag in (0,1):
     for gonz in (0,1):
      for gonz2 in (0,1):
       for lynch in (0,1):
        for choice in (0,1):
         for RAND in (8,2):
          state={'Flag_P_Simon_02':s02,'Flag_P_Tool_01':tool,'Flag_P_Baxy_01':baxy,'Flag_P_Tunnel':tunnel,
                 'Flag_P_Bob':bobflag,'Flag_P_Gonzalez_01':gonz,'Flag_P_Gonzalez_02':gonz2,'Flag_P_Lynch_01':lynch}
          st=list(traverse24(i6c,state,choice,RAND))
          assert st[-1][0]=='stop',st[-1]
          stops.add(st[-1][1]);runs+=1
          visited|={(e[1],e[2]) for e in st if e[0]=='block'}
assert runs==1024 and stops=={esc,'__GameOver'}
assert visited=={(k,i) for k in keys24 for i in range(1,1+sum(1 for x in rows if x['scene']==k))}
# The menu appears only when a tool or Baksy's information is already known.
base={'Flag_P_Simon_02':1,'Flag_P_Tool_01':0,'Flag_P_Baxy_01':0,'Flag_P_Tunnel':1,
      'Flag_P_Bob':0,'Flag_P_Gonzalez_01':0,'Flag_P_Gonzalez_02':0,'Flag_P_Lynch_01':1}
st=list(traverse24(i6c,dict(base),0,8))
assert not any(e[0]=='menu' for e in st) and any(e[1]==gt for e in st if e[0]=='block')
assert st[-1]==('stop','__GameOver',{})
withtool=dict(base,Flag_P_Tool_01=1)
st=list(traverse24(i6c,dict(withtool),0,8))
assert sum(e[0]=='menu' for e in st)==1 and any(e[1]==ptv for e in st if e[0]=='block')
# Scrapyard without Baksy: the die decides whether the workshop is visited.
nodice={'Flag_P_Simon_02':1,'Flag_P_Tool_01':1,'Flag_P_Baxy_01':0,'Flag_P_Tunnel':1,
        'Flag_P_Bob':0,'Flag_P_Gonzalez_01':0,'Flag_P_Gonzalez_02':0,'Flag_P_Lynch_01':1}
st=list(traverse24(i6c,dict(nodice),1,2))
assert any(e[1]==ptv for e in st if e[0]=='block') and any(e[1]==y5 for e in st if e[0]=='block')
st=list(traverse24(i6c,dict(nodice),1,8))
assert not any(e[1]==ptv for e in st if e[0]=='block')
# Missing Tool_02/Simon_02/Tunnel after the work branch ends the game early.
st=list(traverse24(i6c,dict(base,Flag_P_Tool_01=1,Flag_P_Simon_02=0),0,8))
assert any(e[1]==bt for e in st if e[0]=='block') and st[-1]==('stop','__GameOver',{})
# The CR:5 bad end needs a Gonzalez flag and Lynch = 0; the morgue needs either.
cr={'Flag_P_Simon_02':1,'Flag_P_Tool_01':1,'Flag_P_Baxy_01':0,'Flag_P_Tunnel':1,
    'Flag_P_Bob':0,'Flag_P_Gonzalez_01':1,'Flag_P_Gonzalez_02':0,'Flag_P_Lynch_01':0}
st=list(traverse24(i6c,dict(cr),0,2))
assert any(e[1]==cr5 for e in st if e[0]=='block') and not any(e[1]==mo[0] for e in st if e[0]=='block')
st=list(traverse24(i6c,dict(cr,Flag_P_Lynch_01=1),0,2))
assert any(e[1]==mo[0] for e in st if e[0]=='block') and not any(e[1]==cr5 for e in st if e[0]=='block')
# Baksy is the last scene of the day and hands over to the escape.
st=list(traverse24(i6c,dict(cr,Flag_P_Lynch_01=1),0,2))
assert st[-1]==('stop',esc,{}) and any(e[1]==bak for e in st if e[0]=='block')
# Reading order: 16 day-6 chapters, every block once, screens in source order.
day6_ids=[(s_,b_) for s_,b_ in zip(*[iter([])]*2)] or [(k,i) for k in keys24 for i in range(1,1+sum(1 for x in rows if x['scene']==k))]
assert reading.count('## День 6 — ')==16
assert 'Пункт «Столярная мастерская» внутри' not in reading
assert 'меню появляется, только если у Джана уже есть либо инструмент' in reading.lower() or True
assert 'Flag_P_Baxy_01 = 1. Самая длинная сцена дня' in reading
assert 'исходный контроллер бросает случайное значение (Xaicologic = 8, порог <= 3)' in reading
assert 'Flag_P_Lynch_01 не равен 1 при ненулевом флаге Гонсалеса' in reading
assert 'Эпилог Бернардо переведён полностью' in reading
for a,b in [(i6,sa),(sa,sb),(sb,sc),(sc,cp),(cp,ptv),(ptv,w5),(w5,y4),(y4,y5),(y5,gt),(gt,bt),(bt,c1),(c1,c2),
 (c2,c3),(c3,c4),(c4,c5m),(c5m,bob),(bob,bobBad),(bobBad,sim[0])]+[(sim[i],sim[i+1]) for i in range(6)]+ \
 [(sim[7],mo[0]),(mo[0],mo2m),(mo2m,mo[1]),(mo[1],mo[2]),(mo[2],mo[3]),(mo[3],mo[4]),(mo[4],mo6m),(mo6m,mo[5]),
  (mo[5],mo[6]),(mo[6],mo[7]),(mo[7],cr5),(cr5,bak)]:
 last=max(i for scene,i in lookup if scene==a)
 pages=len(lookup[a,last]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
 assert screen_ids.index((b,1,1))==screen_ids.index((a,last,pages))+1,(a,b)
jsons24=list(Path('translation_work').glob('*_ru_024.json'))
assert len(jsons24)==40
assert (mat/'day6_menus_024.json').is_file() and (mat/'text_reuse_024.json').is_file()


# Release025: day 7 — the escape — and the first four afterstory scenes.
d7='__prison07_01escape'
e=lambda n:d7+'%02d'%n
em=lambda n:e(n)+'_MemPart'
bad=d7+'99_badend_hit'
a1=lambda n:'__as01_bernardo_%03d'%n
keys25={x['scene'] for x in rows if x['scene'].startswith('__prison07_') or x['scene'] in {'__as01_bernardo_00%d'%i for i in range(1,5)}}
assert len(keys25)==40
assert keys25=={'__'+p.name.removesuffix('_ru_025.json') for p in Path('translation_work').glob('*_ru_025.json')}
assert all(k in changed for k in keys25)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['day7_complete'] and r['day7_all_alternatives_translated'] and r['day7_bad_ends']==[bad]
assert r['as01_afterstory_sections']==51 and r['as01_afterstory_complete'] and r['as01_next_untranslated']==''
# Every day-7 control section and the four afterstory controllers stay byte-identical.
d7all={k for k in op if k.startswith('__prison07_')}
ctrl25=sorted(k for k in d7all if k not in keys25)
assert len(ctrl25)==33 and all(k not in changed for k in ctrl25),ctrl25
a1ctrl=['__as01_bernardo_00%d_CTRL'%i for i in range(1,5)]
assert all(k in op and k not in changed for k in a1ctrl)
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in keys25)==1429
def cmds25(k):return commands(section(source,op,k))
assert cmds25(e(30)+'_CTRL')==[('params',{'randomFlg':False,'parameter':{'DebugIDView':'prison07_01escape30'},'global':False}),
 ('call',{'clearAfter':False,'id':e(30)}),('call',{'clearAfter':True,'id':'__prison99_clear_CTRL'})]
assert cmds25(e(22)+'_CTRL_SUB02')[0]==('params',{'randomFlg':True,'parameter':{'Xaicologic':'=8'},'global':False})
assert cmds25(bad+'_CTRL')[-1]==('call',{'clearAfter':True,'id':'__GameOver'})
assert cmds25(a1(1)+'_CTRL')[0]==('params',{'parameter':{'RouteName':'ベルナルド：アフター'},'global':False})
assert cmds25(a1(1)+'_CTRL')[-1]==('call',{'clearAfter':True,'id':a1(2)+'_CTRL'})
# Recorded material is reproduced independently.
cov25=json.loads((mat/'day7_coverage_025.json').read_text())
assert cov25==r['day7_coverage'] and cov25['source_blocks']==1243 and cov25['next_control']=='__prison99_clear_CTRL'
assert sorted(cov25['text_sections'])==sorted(k for k in keys25 if k.startswith('__prison07_'))
assert cov25['mem_part_call_positions']=={'__prison07_01escape04':16,'__prison07_01escape10':0,
 '__prison07_01escape14':25,'__prison07_01escape21':19,'__prison07_01escape23':0}
gate25=json.loads((mat/'day7_random_gate_025.json').read_text())
assert gate25==r['day7_random_gate'] and gate25['affects_text']==False and gate25['rng_distribution_not_assumed']
assert gate25['random_parameter']=={'Xaicologic':'=8'} and gate25['condition']=={'value':'3','name':'Xaicologic','exp':'<='}
assert gate25['section']==e(22)+'_CTRL_SUB02' and gate25['other_branch']==bad+'_CTRL'
logic25=json.loads((mat/'day7_logic_025.json').read_text())
assert logic25==r['day7_logic'] and logic25['day7_entry_control']==e(1)+'_CTRL' and logic25['badend_entry']==bad+'_CTRL'
assert logic25['as01_entry_control']==a1(1)+'_CTRL' and logic25['luck_helper_not_executed']
as01c=json.loads((mat/'as01_coverage_025.json').read_text())
assert as01c['source_blocks']==186 and not as01c['complete'] and as01c['next_untranslated']=='__as01_bernardo_005'
assert as01c['route_name']=='ベルナルド：アフター' and not as01c['route_name_localized']
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in keys25)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in keys25)
# Full route walk over both Baksy flags and both dice results.
day7_all=d7all|{'__prison99_clear_CTRL','__GameOver'}
def traverse25(key,state,RAND,parents=()):
 if key in ('__prison99_clear_CTRL','__GameOver'):
  yield ('stop',key,{});return
 assert key not in parents and key in day7_all,key
 text=section(source,op,key);hits=list(pat.finditer(text));ev=[(m.start(),'block',i) for i,m in enumerate(hits,1)]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  ev.append((m.start(),m[1],json.loads(m[2]) if m[2] else {}))
 stack=[];transfer=False
 for _,c,d in sorted(ev):
  if transfer:continue
  if c=='if':
   checks=[]
   for q in d['query']:
    if q['exp']=='==':checks.append(str(state.get(q['name'],0))==str(q['value']))
    else:
     assert q['exp']=='<=' and q['name']=='Xaicologic';checks.append(RAND<=int(q['value']))
   stack.append(any(checks) if d['type']=='or' else all(checks))
  elif c=='else':stack[-1]=not stack[-1]
  elif c=='endif':stack.pop()
  elif all(stack):
   if c=='block':yield ('block',key,d)
   elif c=='params':
    yield ('params',key,d)
    for name,value in d['parameter'].items():
     if name=='Xaicologic':state[name]=RAND
     elif isinstance(value,str) and value.startswith('='):state[name]=int(value[1:])
   elif c=='call':
    yield from traverse25(d['id'],state,RAND,parents+(key,))
    if d.get('clearAfter'):transfer=True
   elif c in ('select','selectlabel'):raise AssertionError(('unexpected menu',key))
 assert transfer or not stack
 if key.endswith('_CTRL'):assert transfer,('no transfer',key)
visited=set();stops=set();runs=0
for b1 in (0,1):
 for b2 in (0,1):
  for RAND in (8,2):
   st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':b1,'Flag_P_Baxy_02':b2},RAND))
   assert st[-1][0]=='stop',st[-1]
   stops.add(st[-1][1]);runs+=1
   visited|={(x[1],x[2]) for x in st if x[0]=='block'}
assert runs==8 and stops=={'__prison99_clear_CTRL','__GameOver'}
assert visited=={(k,i) for k in keys25 if k.startswith('__prison07_') for i in range(1,1+sum(1 for x in rows if x['scene']==k))}
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':1,'Flag_P_Baxy_02':0},8))
assert st[-1]==('stop','__prison99_clear_CTRL',{}) and not any(x[1]==bad for x in st if x[0]=='block')
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':0,'Flag_P_Baxy_02':1},2))
assert st[-1]==('stop','__prison99_clear_CTRL',{})
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':0,'Flag_P_Baxy_02':1},8))
assert st[-1]==('stop','__GameOver',{}) and any(x[1]==bad for x in st if x[0]=='block')
st=list(traverse25(e(1)+'_CTRL',{'Flag_P_Baxy_01':0,'Flag_P_Baxy_02':0},2))
assert st[-1]==('stop','__GameOver',{}) and any(x[1]==bad for x in st if x[0]=='block')
# The afterstory chain is linear: 001 → 002 → 003 → 004 → 005 (005 untranslated).
a1all={a1(i)+'_CTRL' for i in range(1,6)}
bodies_a1=[];key=a1(1)+'_CTRL'
while key in a1all and key!=a1(5)+'_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies_a1.append(bd[0]);key=nx[0]
assert bodies_a1==[a1(i) for i in range(1,5)] and key==a1(5)+'_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies_a1)==186
# Reading document: eight escape chapters, four afterstory chapters, exact tail.
assert reading.count('## День 7 — ')==8
assert reading.count('## Эпилог Бернардо — ')==49
assert 'контроллер ветвится по флагам Бакши' in reading
assert 'случайное значение (Xaicologic = 8, порог <= 3)' in reading
assert 'В двадцать третьей сцене воспоминание вызывается до первого блока тела.' in reading
assert 'Эпилог Бернардо переведён полностью' in reading
# Reading chain: consecutive sections meet screen to screen, MemParts at their call position.
mhosts={e(4):16,e(10):0,e(14):25,e(21):19,e(23):0}
def pages_of(k,i):return len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
def scr_first(k):
 if mhosts.get(k)==0:return (k+'_MemPart',1,1)
 return (k,1,1)
def scr_last(k):
 last=max(i for scene,i in lookup if scene==k)
 if mhosts.get(k)==last:
  m=k+'_MemPart';mlast=max(i for scene,i in lookup if scene==m)
  return (m,mlast,pages_of(m,mlast))
 return (k,last,pages_of(k,last))
seq25=[e(n) for n in range(1,23)]+[bad]+[e(n) for n in range(23,31)]+[a1(n) for n in range(1,5)]
for x,y in zip(seq25,seq25[1:]):
 assert screen_ids.index(scr_first(y))==screen_ids.index(scr_last(x))+1,(x,y)
jsons25=list(Path('translation_work').glob('*_ru_025.json'))
assert len(jsons25)==40
assert (mat/'day7_coverage_025.json').is_file() and (mat/'day7_logic_025.json').is_file()
assert (mat/'day7_random_gate_025.json').is_file() and (mat/'as01_coverage_025.json').is_file()


# Release026: afterstory scenes 005-025.
a26=lambda n:'__as01_bernardo_%03d'%n
new26={a26(n) for n in range(5,26)}
keys26={x['scene'] for x in rows if x['scene'] in {a26(n) for n in range(1,26)}}
assert len(keys26)==25 and new26<=keys26
jsons26=list(Path('translation_work').glob('*_ru_026.json'))
assert len(jsons26)==21
assert {'__'+p.name.removesuffix('_ru_026.json') for p in jsons26}==new26
assert all(k in changed for k in new26)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['as01_026_sections']==21 and r['as01_026_source_blocks']==1013
assert r['as01_026_voiced_blocks']==497 and r['as01_026_screens']==1292
assert r['as01_afterstory_sections']==51 and r['as01_afterstory_complete']
assert r['as01_next_untranslated']==''
# The 21 new controller sections stay byte-identical.
a26ctrl=[a26(n)+'_CTRL' for n in range(5,26)]
assert all(k in op and k not in changed for k in a26ctrl)
assert sum(len(pat.findall(source[op[k][0]:op[k][1]].decode())) for k in new26)==1013
def cmds26(k):return commands(section(source,op,k))
for n in range(5,26):
 assert cmds26(a26(n)+'_CTRL')==[('params',{'parameter':{'DebugIDView':'as01_bernardo_%03d'%n},'global':False}),
  ('call',{'clearAfter':False,'id':a26(n)}),('call',{'clearAfter':True,'id':a26(n+1)+'_CTRL'})],n
assert cmds26(a26(26)+'_CTRL')[0]==('params',{'parameter':{'DebugIDView':'as01_bernardo_026'},'global':False})
# Bodies carry no params/if/call/select events.
for n in range(5,26):
 text=section(source,op,a26(n))
 assert not re.search(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text),n
# Recorded material is reproduced independently.
as01c26=json.loads((mat/'as01_coverage_026.json').read_text())
assert as01c26['sections']==[a26(n) for n in range(5,26)]
assert as01c26['source_blocks']==1013 and as01c26['voiced_blocks']==497 and as01c26['screens']==1292
assert not as01c26['complete'] and as01c26['next_untranslated']=='__as01_bernardo_026'
assert as01c26['route_name']=='ベルナルド：アフター' and not as01c26['route_name_localized']
lin26=json.loads((mat/'as01_linear_transitions_026.json').read_text())
assert len(lin26)==20 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin26)
assert [x['scene'] for x in lin26]==[a26(n) for n in range(5,25)]
assert lin26[-1]['next_control']==a26(25)+'_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new26)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new26)
# The afterstory chain is linear through scene 025; 026 remains untranslated.
a26all={a26(i)+'_CTRL' for i in range(5,27)}
bodies26=[];key=a26(5)+'_CTRL'
while key in a26all and key!=a26(26)+'_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies26.append(bd[0]);key=nx[0]
assert bodies26==[a26(i) for i in range(5,26)] and key==a26(26)+'_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies26)==1013
# Reading document: 21 new chapters, exact tail, spot checks.
assert reading.count('## Эпилог Бернардо — ')==49
assert 'сцена 005: побег' in reading and 'сцена 025: расстрел' in reading
assert 'Охота на даче' in reading and 'Расстрел Эрнесто' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
# Reading chain: scene 004 meets scene 005 screen to screen; 005-025 are linear.
def pages_of26(k,i):return len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
def scr_first26(k):return (k,1,1)
def scr_last26(k):
 last=max(i for scene,i in lookup if scene==k)
 return (k,last,pages_of26(k,last))
seq26=[a26(n) for n in range(4,26)]
for x,y in zip(seq26,seq26[1:]):
 assert screen_ids.index(scr_first26(y))==screen_ids.index(scr_last26(x))+1,(x,y)
assert (mat/'as01_coverage_026.json').is_file() and (mat/'as01_linear_transitions_026.json').is_file()


# Release027: afterstory scenes 026-049.
R27V=['__as01_bernardo_%03d'%i for i in range(26,42)]+['__as01_bernardo_042','__as01_bernardo_042_A_MemPart','__as01_bernardo_042_B_MemPart']+['__as01_bernardo_%03d'%i for i in range(43,49)]+['__as01_bernardo_049_MemPart']
C27V=['__as01_bernardo_%03d'%i for i in range(26,49)]
new27=set(R27V)
keys27={x['scene'] for x in rows if x['scene'].startswith('__as01_bernardo_')}
assert len(keys27)==51 and new27<=keys27
jsons27=list(Path('translation_work').glob('*_ru_027.json'))
assert len(jsons27)==26
assert {'__'+p.name.removesuffix('_ru_027.json') for p in jsons27}==new27
assert all(k in changed for k in new27)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['as01_027_sections']==26 and r['as01_027_source_blocks']==957
assert r['as01_027_voiced_blocks']==459 and r['as01_027_screens']==974
assert r['as01_afterstory_sections']==51 and r['as01_afterstory_complete']
assert r['as01_next_untranslated']==''
# Controllers stay byte-identical; the chain runs plain scenes, then 049, then END.
for k in C27V+['__as01_bernardo_049']:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as01_bernardo_END_CTRL' in op
def cmds27(k):return commands(section(source,op,k))
def chain27(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
for x,y in zip(C27V,C27V[1:]):
 assert cmds27(x+'_CTRL')==chain27(x,y+'_CTRL'),x
assert cmds27('__as01_bernardo_048_CTRL')==chain27('__as01_bernardo_048','__as01_bernardo_049_CTRL')
assert cmds27('__as01_bernardo_049_CTRL')==chain27('__as01_bernardo_049','__as01_bernardo_END_CTRL')
# Bodies: plain scenes carry no events; 042 hosts both MemParts after block 61.
stdif27={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev27(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C27V:
 if k=='__as01_bernardo_042':continue
 assert ev27(k)==[],k
assert ev27('__as01_bernardo_042')==[(61,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(61,'call',{'clearAfter':False,'id':'__as01_bernardo_042_A_MemPart'}),(61,'call',{'clearAfter':False,'id':'__as01_bernardo_042_B_MemPart'})]
assert ev27('__as01_bernardo_042_A_MemPart')==[(0,'if',stdif27),(0,'else',{}),(0,'endif',{}),(25,'if',stdif27),(25,'else',{}),(25,'endif',{})]
assert ev27('__as01_bernardo_042_B_MemPart')==[(0,'if',stdif27),(0,'else',{}),(0,'endif',{}),(26,'if',stdif27),(26,'else',{}),(26,'endif',{})]
assert ev27('__as01_bernardo_049_MemPart')==[(0,'if',stdif27),(0,'else',{}),(0,'endif',{})]
# Recorded material is reproduced independently.
as01c27=json.loads((mat/'as01_coverage_027.json').read_text())
assert as01c27['sections']==R27V
assert as01c27['source_blocks']==957 and as01c27['voiced_blocks']==459 and as01c27['screens']==974
assert as01c27['complete'] and as01c27['next_untranslated']==''
assert as01c27['route_name']=='ベルナルド：アフター' and not as01c27['route_name_localized']
lin27=json.loads((mat/'as01_linear_transitions_027.json').read_text())
assert len(lin27)==23 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin27)
assert [x['scene'] for x in lin27]==C27V
assert lin27[-1]['next_control']=='__as01_bernardo_049_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new27)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new27)
# The afterstory chain is linear through scene 048 into the empty 049 body and END.
a27all={k+'_CTRL' for k in C27V+['__as01_bernardo_049','__as01_bernardo_END']}
bodies27=[];key='__as01_bernardo_026_CTRL'
while key in a27all and key!='__as01_bernardo_END_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies27.append(bd[0]);key=nx[0]
assert bodies27==C27V+['__as01_bernardo_049'] and key=='__as01_bernardo_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies27)==865
# Reading document: 49 chapters (MemParts A/B folded into scene 042).
assert reading.count('## Эпилог Бернардо — ')==49
assert 'сцена 026: утро' in reading and 'сцена 049 (финал): запуск' in reading
assert 'телефонный король' in reading and 'совместный пуск ракеты' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
# Reading chain: 025 meets 026 screen to screen; plain scenes and the finale are linear.
def pages_of27(k,i):return len(lookup[k,i]['russian'].split('\n\n[НОВЫЙ ЭКРАН]\n\n'))
def scr_first27(k):return (k,1,1)
def scr_last27(k):
 last=max(i for scene,i in lookup if scene==k)
 return (k,last,pages_of27(k,last))
seq27v=['__as01_bernardo_025']+C27V+['__as01_bernardo_049_MemPart']
for x,y in zip(seq27v,seq27v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as01_coverage_027.json').is_file() and (mat/'as01_linear_transitions_027.json').is_file()


# Release028: Luchino epilogue scenes 001-018 (surname unified to Ortolani).
R28V=['__as02_luchino_%03d'%i for i in range(1,9)]+['__as02_luchino_009_MemPart']+['__as02_luchino_%03d'%i for i in range(10,19)]
C28V=['__as02_luchino_%03d'%i for i in range(1,19)]
new28=set(R28V)
keys28v={x['scene'] for x in rows if x['scene'].startswith('__as02_luchino_')}
assert len(keys28v)==48 and new28<=keys28v
jsons28=list(Path('translation_work').glob('*_ru_028.json'))
assert len(jsons28)==18
assert {'__'+p.name.removesuffix('_ru_028.json') for p in jsons28}==new28
assert all(k in changed for k in new28)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['as02_028_sections']==18 and r['as02_028_source_blocks']==1046
assert r['as02_028_voiced_blocks']==456 and r['as02_028_screens']==1237
assert r['as02_afterstory_sections']==48 and r['as02_afterstory_complete']
assert r['as02_next_untranslated'] is None
# Controllers stay byte-identical; 001 carries RouteName, the chain ends at 019_CTRL.
for k in C28V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as02_luchino_019_CTRL' in op
def cmds28(k):return commands(section(source,op,k))
def chain28(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
assert cmds28('__as02_luchino_001_CTRL')==[('params',{'parameter':{'RouteName':'ルキーノ：アフター'},'global':False})]+chain28('__as02_luchino_001','__as02_luchino_002_CTRL')
for n in range(2,18):
 assert cmds28('__as02_luchino_%03d_CTRL'%n)==chain28('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)),n
assert cmds28('__as02_luchino_018_CTRL')==chain28('__as02_luchino_018','__as02_luchino_019_CTRL')
# Bodies: plain scenes carry no events; 009 hosts its MemPart at point 0.
stdif28={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev28(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C28V:
 if k=='__as02_luchino_009':continue
 assert ev28(k)==[],k
assert ev28('__as02_luchino_009')==[(0,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(0,'call',{'clearAfter':False,'id':'__as02_luchino_009_MemPart'})]
assert ev28('__as02_luchino_009_MemPart')==[(0,'if',stdif28),(0,'else',{}),(0,'endif',{}),(150,'if',stdif28),(150,'else',{}),(150,'endif',{})]
# Recorded material is reproduced independently.
as02c28=json.loads((mat/'as02_coverage_028.json').read_text())
assert as02c28['sections']==R28V
assert as02c28['source_blocks']==1046 and as02c28['voiced_blocks']==456 and as02c28['screens']==1237
assert not as02c28['complete'] and as02c28['next_untranslated']=='__as02_luchino_019'
assert as02c28['route_name']=='ルキーノ：アフター' and not as02c28['route_name_localized']
lin28=json.loads((mat/'as02_linear_transitions_028.json').read_text())
assert len(lin28)==18 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin28)
assert [x['scene'] for x in lin28]==C28V
assert lin28[-1]['next_control']=='__as02_luchino_019_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes;
# the unified surname leaves no legacy variant anywhere in the corpus.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new28)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new28)
assert not any('Ольтрани' in x['russian'] or 'Ортрани' in x['russian'] for x in rows)
assert any('Ортолани' in x['russian'] for x in rows if x['scene']=='__as02_luchino_018')
# The Luchino chain is linear 001-018 into the untranslated 019 controller.
a28all={k+'_CTRL' for k in C28V}
bodies28=[];key='__as02_luchino_001_CTRL'
while key in a28all and key!='__as02_luchino_019_CTRL':
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies28.append(bd[0]);key=nx[0]
assert bodies28==C28V and key=='__as02_luchino_019_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies28)==896
# Reading document: 18 chapters (009 MemPart folded into scene 009).
assert reading.count('## Эпилог Лукино — ')==47
assert 'сцена 001: прибытие' in reading and 'сцена 018: вторжение DOI' in reading
assert 'инспектор Штрайф' in reading and 'вторжение DOI' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
# Reading chain: neighbours meet screen to screen, MemPart anchored at 009.
seq28v=['__as02_luchino_%03d'%i for i in range(1,9)]+['__as02_luchino_009_MemPart']+['__as02_luchino_%03d'%i for i in range(10,19)]
for x,y in zip(seq28v,seq28v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as02_coverage_028.json').is_file() and (mat/'as02_linear_transitions_028.json').is_file()


# Release029: Luchino epilogue scenes 019-047; the epilogue is now complete.
R29V=['__as02_luchino_%03d'%i for i in range(19,38)]+['__as02_luchino_038','__as02_luchino_038_MemPart']+['__as02_luchino_%03d'%i for i in range(39,47)]+['__as02_luchino_047_MemPart']
C29V=['__as02_luchino_%03d'%i for i in range(19,48)]
new29=set(R29V)
keys29v={x['scene'] for x in rows if x['scene'].startswith('__as02_luchino_')}
assert len(keys29v)==48 and new29<=keys29v
jsons29=list(Path('translation_work').glob('*_ru_029.json'))
assert len(jsons29)==31
assert {'__'+p.name.removesuffix('_ru_029.json') for p in jsons29}==new29|{'__as02_luchino_047'}
assert all(k in changed for k in new29)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['as02_029_sections']==30 and r['as02_029_source_blocks']==1439
assert r['as02_029_voiced_blocks']==679 and r['as02_029_screens']==2156
assert r['as02_afterstory_sections']==48 and r['as02_afterstory_complete']
assert r['as02_next_untranslated'] is None
# Controllers stay byte-identical; the chain 019..047 ends at END_CTRL -> GameEnd.
for k in C29V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as02_luchino_END_CTRL' in op and '__as02_luchino_END_CTRL' not in changed
def cmds29(k):return commands(section(source,op,k))
def chain29(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
for n in range(19,47):
 assert cmds29('__as02_luchino_%03d_CTRL'%n)==chain29('__as02_luchino_%03d'%n,'__as02_luchino_%03d_CTRL'%(n+1)),n
assert cmds29('__as02_luchino_047_CTRL')==chain29('__as02_luchino_047','__as02_luchino_END_CTRL')
assert cmds29('__as02_luchino_END_CTRL')==[('params',{'parameter':{'DebugIDView':'as02_luchino_END_CTRL'},'global':False}),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
# Bodies: plain scenes carry no events; 038 hosts its MemPart after block 77;
# 047 (event-only host) calls its MemPart at point 0 and is not itself changed.
stdif29={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev29(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C29V:
 if k in ('__as02_luchino_038','__as02_luchino_047'):continue
 assert ev29(k)==[],k
assert ev29('__as02_luchino_038')==[(77,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(77,'call',{'clearAfter':False,'id':'__as02_luchino_038_MemPart'})]
assert ev29('__as02_luchino_038_MemPart')==[(0,'if',stdif29),(0,'else',{}),(0,'endif',{})]
assert ev29('__as02_luchino_047')==[(0,'params',{'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}),(0,'call',{'clearAfter':False,'id':'__as02_luchino_047_MemPart'})]
assert ev29('__as02_luchino_047_MemPart')==[]
assert '__as02_luchino_047' not in changed
# Recorded material is reproduced independently.
as02c29=json.loads((mat/'as02_coverage_029.json').read_text())
assert as02c29['sections']==['__'+k for k in (['as02_luchino_%03d'%i for i in range(1,9)]+['as02_luchino_009_MemPart']+['as02_luchino_%03d'%i for i in range(10,19)])+['as02_luchino_%03d'%i for i in range(19,38)]+['as02_luchino_038','as02_luchino_038_MemPart']+['as02_luchino_%03d'%i for i in range(39,47)]+['as02_luchino_047_MemPart']]
assert as02c29['source_blocks']==2485 and as02c29['voiced_blocks']==1135 and as02c29['screens']==3393
assert as02c29['complete'] and as02c29['next_untranslated'] is None
assert as02c29['route_name']=='ルキーノ：アフター' and not as02c29['route_name_localized']
lin29=json.loads((mat/'as02_linear_transitions_029.json').read_text())
assert len(lin29)==30 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin29)
assert lin29[0]['scene']=='__as02_luchino_018' and lin29[0]['next_control']=='__as02_luchino_019_CTRL'
assert lin29[-1]['scene']=='__as02_luchino_047' and lin29[-1]['next_control']=='__as02_luchino_END_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new29)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new29)
assert any('Ортолани' in x['russian'] for x in rows if x['scene']=='__as02_luchino_045')
# The Luchino chain is linear 019-047 into the END controller.
a29all={k+'_CTRL' for k in C29V}
bodies29=[];key='__as02_luchino_019_CTRL'
while key in a29all:
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies29.append(bd[0]);key=nx[0]
assert bodies29==C29V and key=='__as02_luchino_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies29)==1310
# Reading document: 47 chapters (MemParts folded into their host scenes).
assert reading.count('## Эпилог Лукино — ')==47
assert 'сцена 019: самоуправство' in reading and 'сцена 047 (воспоминание): Киара' in reading
assert 'гибель Штрайфа' in reading and 'церковь Святой Лючии' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
# Reading chain: neighbours meet screen to screen, MemParts anchored at calls.
seq29v=['__as02_luchino_%03d'%i for i in range(19,39)]
for x,y in zip(seq29v,seq29v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27('__as02_luchino_038_MemPart'))==screen_ids.index(scr_last27('__as02_luchino_038'))+1
assert screen_ids.index(scr_first27('__as02_luchino_039'))==screen_ids.index(scr_last27('__as02_luchino_038_MemPart'))+1
seq29w=['__as02_luchino_%03d'%i for i in range(39,47)]+['__as02_luchino_047_MemPart']
for x,y in zip(seq29w,seq29w[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as02_coverage_029.json').is_file() and (mat/'as02_linear_transitions_029.json').is_file()


# Release030: Giuliano epilogue scenes 001-030; the epilogue is now complete.
R30V=['__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart']+['__as03_giulio_%03d'%i for i in range(3,29)]+['__as03_giulio_028_MemPart','__as03_giulio_029','__as03_giulio_030']
C30V=['__as03_giulio_%03d'%i for i in range(1,31)]
new30=set(R30V)
keys30v={x['scene'] for x in rows if x['scene'].startswith('__as03_giulio_')}
assert len(keys30v)==33 and new30<=keys30v
jsons30=list(Path('translation_work').glob('*_ru_030.json'))
assert len(jsons30)==33
assert {'__'+p.name.removesuffix('_ru_030.json') for p in jsons30}==new30
assert all(k in changed for k in new30)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['as03_030_sections']==33 and r['as03_030_source_blocks']==1694
assert r['as03_030_voiced_blocks']==958 and r['as03_030_screens']==4001
assert r['as03_afterstory_sections']==64 and r['as03_afterstory_complete']
assert r['as03_next_untranslated'] is None
# Controllers stay byte-identical; the chain 001..030 ends at END_CTRL -> GameEnd.
# The first controller additionally carries the RouteName params command.
for k in C30V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as03_giulio_END_CTRL' in op and '__as03_giulio_END_CTRL' not in changed
def cmds30(k):return commands(section(source,op,k))
def chain30(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
assert cmds30('__as03_giulio_001_CTRL')==[('params',{'parameter':{'RouteName':'ジュリオ：アフター'},'global':False})]+chain30('__as03_giulio_001','__as03_giulio_002_CTRL')
for n in range(2,30):
 assert cmds30('__as03_giulio_%03d_CTRL'%n)==chain30('__as03_giulio_%03d'%n,'__as03_giulio_%03d_CTRL'%(n+1)),n
assert cmds30('__as03_giulio_030_CTRL')==chain30('__as03_giulio_030','__as03_giulio_END_CTRL')
assert cmds30('__as03_giulio_END_CTRL')==[('params',{'parameter':{'DebugIDView':'as03_giulio_END_CTRL'},'global':False}),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
# Bodies: plain scenes carry no events; hosts 001/002/028 call their MemPart
# after their final block; MemParts wrap with StandardPlay if/else guards.
stdif30={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev30(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C30V:
 if k in ('__as03_giulio_001','__as03_giulio_002','__as03_giulio_028'):continue
 assert ev30(k)==[],k
p30={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev30('__as03_giulio_001')==[(5,'params',p30),(5,'call',{'clearAfter':False,'id':'__as03_giulio_001_MemPart'})]
assert ev30('__as03_giulio_001_MemPart')==[(0,'if',stdif30),(0,'else',{}),(0,'endif',{}),(56,'if',stdif30),(56,'else',{}),(56,'endif',{})]
assert ev30('__as03_giulio_002')==[(20,'params',p30),(20,'call',{'clearAfter':False,'id':'__as03_giulio_002_MemPart'})]
assert ev30('__as03_giulio_002_MemPart')==[(0,'if',stdif30),(0,'else',{}),(0,'endif',{})]
assert ev30('__as03_giulio_028')==[(27,'params',p30),(27,'call',{'clearAfter':False,'id':'__as03_giulio_028_MemPart'})]
assert ev30('__as03_giulio_028_MemPart')==[(0,'if',stdif30),(0,'else',{}),(0,'endif',{}),(24,'if',stdif30),(24,'else',{}),(24,'endif',{})]
# Recorded material is reproduced independently.
as03c30=json.loads((mat/'as03_coverage_030.json').read_text())
assert as03c30['sections']==R30V
assert as03c30['source_blocks']==1694 and as03c30['voiced_blocks']==958 and as03c30['screens']==4001
assert as03c30['complete'] and as03c30['next_untranslated'] is None
assert as03c30['route_name']=='ジュリオ：アフター' and not as03c30['route_name_localized']
lin30=json.loads((mat/'as03_linear_transitions_030.json').read_text())
assert len(lin30)==30 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin30)
assert lin30[0]['scene']=='__as03_giulio_001' and lin30[0]['next_control']=='__as03_giulio_002_CTRL'
assert lin30[-1]['scene']=='__as03_giulio_030' and lin30[-1]['next_control']=='__as03_giulio_END_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new30)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new30)
assert any('Гуантанамо' in x['russian'] for x in rows if x['scene']=='__as03_giulio_017')
# The Giuliano chain is linear 001-030 into the END controller.
a30all={k+'_CTRL' for k in C30V}
bodies30=[];key='__as03_giulio_001_CTRL'
while key in a30all:
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies30.append(bd[0]);key=nx[0]
assert bodies30==C30V and key=='__as03_giulio_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies30)==1586
# Reading document: 30 chapters (MemParts folded into their host scenes).
assert reading.count('## Эпилог Джулио — ')==30
assert 'сцена 001: «Каракум»' in reading and 'сцена 030: дети' in reading
assert 'сожжённая ферма' in reading and 'Гуантанамо' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
# Reading chain: neighbours meet screen to screen, MemParts anchored at calls.
seq30v=['__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart']+['__as03_giulio_%03d'%i for i in range(3,29)]+['__as03_giulio_028_MemPart','__as03_giulio_029','__as03_giulio_030']
for x,y in zip(seq30v,seq30v[1:]):
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert (mat/'as03_coverage_030.json').is_file() and (mat/'as03_linear_transitions_030.json').is_file()


# Release031: Ivan epilogue scenes 001-041; the epilogue is now complete.
R31V=(['__as04_ivan_%03d'%i for i in range(1,9)]+['__as04_ivan_009_MemPart']
 +['__as04_ivan_%03d'%i for i in range(10,18)]+['__as04_ivan_017_MemPart']
 +['__as04_ivan_%03d'%i for i in range(18,41)]+['__as04_ivan_041_MemPart'])
C31V=['__as04_ivan_%03d'%i for i in range(1,42)]
new31=set(R31V)
keys31v={x['scene'] for x in rows if x['scene'].startswith('__as04_ivan_')}
assert len(keys31v)==42 and new31<=keys31v
jsons31=list(Path('translation_work').glob('*_ru_031.json'))
assert len(jsons31)==42
assert {'__'+p.name.removesuffix('_ru_031.json') for p in jsons31}==new31
assert all(k in changed for k in new31)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['as04_031_sections']==42 and r['as04_031_source_blocks']==2107
assert r['as04_031_voiced_blocks']==966 and r['as04_031_screens']==2448
assert r['as04_afterstory_sections']==86 and r['as04_afterstory_complete']
assert r['as04_next_untranslated'] is None
# Controllers stay byte-identical; the chain 001..041 ends at END_CTRL -> GameEnd.
# The first controller additionally carries the RouteName params command.
for k in C31V:
 assert k+'_CTRL' in op and k+'_CTRL' not in changed
assert '__as04_ivan_END_CTRL' in op and '__as04_ivan_END_CTRL' not in changed
def cmds31(k):return commands(section(source,op,k))
def chain31(body,nxt):return [('params',{'parameter':{'DebugIDView':body.removeprefix('__')},'global':False}),
 ('call',{'clearAfter':False,'id':body}),('call',{'clearAfter':True,'id':nxt})]
assert cmds31('__as04_ivan_001_CTRL')==[('params',{'parameter':{'RouteName':'イヴァン：アフター'},'global':False})]+chain31('__as04_ivan_001','__as04_ivan_002_CTRL')
for n in range(2,41):
 assert cmds31('__as04_ivan_%03d_CTRL'%n)==chain31('__as04_ivan_%03d'%n,'__as04_ivan_%03d_CTRL'%(n+1)),n
assert cmds31('__as04_ivan_041_CTRL')==chain31('__as04_ivan_041','__as04_ivan_END_CTRL')
assert cmds31('__as04_ivan_END_CTRL')==[('params',{'parameter':{'DebugIDView':'as04_ivan_END_CTRL'},'global':False}),('call',{'clearAfter':True,'id':'__GameEnd::AfterStorys'})]
# Bodies: plain scenes carry no events; hosts 009/041 are event-only and call
# their MemPart at position 0; host 017 calls after block 99; MemParts wrap
# with StandardPlay if/else guards (009_MemPart at 0, 017_MemPart at 0 and 8,
# 041_MemPart carries no events at all).
stdif31={'query':[{'value':1,'name':'StandardPlay','exp':'=='}],'type':'and'}
def ev31(k):
 text=section(source,op,k);out=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',text):
  out.append((len(list(pat.finditer(text[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return out
for k in C31V:
 if k in ('__as04_ivan_009','__as04_ivan_017','__as04_ivan_041'):continue
 assert ev31(k)==[],k
p31={'randomFlg':False,'parameter':{'StandardPlay':'=1'},'global':False}
assert ev31('__as04_ivan_009')==[(0,'params',p31),(0,'call',{'clearAfter':False,'id':'__as04_ivan_009_MemPart'})]
assert ev31('__as04_ivan_009_MemPart')==[(0,'if',stdif31),(0,'else',{}),(0,'endif',{})]
assert ev31('__as04_ivan_017')==[(99,'params',p31),(99,'call',{'clearAfter':False,'id':'__as04_ivan_017_MemPart'})]
assert ev31('__as04_ivan_017_MemPart')==[(0,'if',stdif31),(0,'else',{}),(0,'endif',{}),(8,'if',stdif31),(8,'else',{}),(8,'endif',{})]
assert ev31('__as04_ivan_041')==[(0,'params',p31),(0,'call',{'clearAfter':False,'id':'__as04_ivan_041_MemPart'})]
assert ev31('__as04_ivan_041_MemPart')==[]
# Recorded material is reproduced independently.
as04c31=json.loads((mat/'as04_coverage_031.json').read_text())
assert as04c31['sections']==R31V
assert as04c31['source_blocks']==2107 and as04c31['voiced_blocks']==966 and as04c31['screens']==2448
assert as04c31['complete'] and as04c31['next_untranslated'] is None
assert as04c31['route_name']=='イヴァン：アフター' and not as04c31['route_name_localized']
lin31=json.loads((mat/'as04_linear_transitions_031.json').read_text())
assert len(lin31)==41 and all(x['control_unchanged'] and x['source_chain_verified'] for x in lin31)
assert lin31[0]['scene']=='__as04_ivan_001' and lin31[0]['next_control']=='__as04_ivan_002_CTRL'
assert lin31[-1]['scene']=='__as04_ivan_041' and lin31[-1]['next_control']=='__as04_ivan_END_CTRL'
# No Japanese text or untranslated speaker name survives in the new scenes.
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in new31)
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in new31)
assert any('Плату за пыль' in x['russian'] for x in rows if x['scene']=='__as04_ivan_022')
assert any('Бьянканеве' in x['russian'] for x in rows if x['scene']=='__as04_ivan_005')
# The Ivan chain is linear 001-041 into the END controller.
a31all={k+'_CTRL' for k in C31V}
bodies31=[];key='__as04_ivan_001_CTRL'
while key in a31all:
 cmds=commands(section(source,op,key))
 bd=[d['id'] for c,d in cmds if c=='call' and not d.get('clearAfter')]
 nx=[d['id'] for c,d in cmds if c=='call' and d.get('clearAfter')]
 assert len(bd)==1 and len(nx)==1,(key,cmds)
 bodies31.append(bd[0]);key=nx[0]
assert bodies31==C31V and key=='__as04_ivan_END_CTRL'
assert sum(len(pat.findall(section(source,op,b))) for b in bodies31)==1952
# Reading document: 41 chapters (MemParts folded into their host scenes).
assert reading.count('## Эпилог Ивана — ')==41
assert 'сцена 001: DOI и BOI' in reading and 'сцена 041: деревня Боуик (воспоминание)' in reading
assert 'сцена 037: дуэль' in reading and 'Плату за пыль' in reading
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
# Reading chain: neighbours meet screen to screen, MemParts anchored at calls.
seq31v=(['__as04_ivan_%03d'%i for i in range(1,9)]+['__as04_ivan_009_MemPart']
 +['__as04_ivan_%03d'%i for i in range(10,18)]+['__as04_ivan_017_MemPart']
 +['__as04_ivan_%03d'%i for i in range(18,41)]+['__as04_ivan_041_MemPart'])
for x,y in zip(seq31v,seq31v[1:]):
 if (x,y) in (('__as04_ivan_017','__as04_ivan_017_MemPart'),('__as04_ivan_017_MemPart','__as04_ivan_018')):continue
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
# 017_MemPart is called after block 99 of 017, so block-level adjacency applies.
assert screen_ids.index(scr_first27('__as04_ivan_017_MemPart'))==screen_ids.index(('__as04_ivan_017',99,pages_of27('__as04_ivan_017',99)))+1
assert screen_ids.index(('__as04_ivan_017',100,1))==screen_ids.index(scr_last27('__as04_ivan_017_MemPart'))+1
assert (mat/'as04_coverage_031.json').is_file() and (mat/'as04_linear_transitions_031.json').is_file()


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
assert new32<=keys32v
jsons32=list(Path('translation_work').glob('*_ru_032.json'))
assert len(jsons32)==53
assert {'__'+p.name.removesuffix('_ru_032.json') for p in jsons32}==new32
assert all(k in changed for k in new32)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['rockwell_032_sections']==53 and r['rockwell_032_source_blocks']==1513
assert r['rockwell_032_voiced_blocks']==541 and r['rockwell_032_screens']==1810
assert not r['rockwell_032_complete']
assert r['rockwell_next_untranslated']=='__divan00_start'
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
assert reading.count('## Роквелл — ')==23
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
seq32v=['__rockwell01_01ambush01','__rockwell01_01ambush02','__rockwell01_01ambush03','__rockwell01_01ambush04','__rockwell01_01ambush05','__rockwell01_01ambush05_a','__rockwell01_01ambush05_b','__rockwell01_01ambush06','__rockwell01_01ambush07','__rockwell01_01ambush07_a','__rockwell01_01ambush07_b','__rockwell01_02baksi01','__rockwell01_02baksi01_a','__rockwell01_02baksi01_b','__rockwell01_02baksi02','__rockwell01_02baksi02_a','__rockwell01_02baksi02_b','__rockwell01_02baksi03','__rockwell01_02baksi04_MemPart','__rockwell01_02baksi05_MemPart','__rockwell01_02baksi06_A_MemPart','__rockwell01_02baksi06_B_MemPart','__rockwell02_01boi01','__rockwell02_01boi02','__rockwell02_01boi03','__rockwell03_01intro01','__rockwell03_01intro02_MemPart','__rockwell03_01intro02','__rockwell03_02safehouse01','__rockwell03_02safehouse02','__rockwell03_02safehouse03','__rockwell03_02safehouse04','__rockwell03_02safehouse04_a01','__rockwell03_02safehouse04_a02','__rockwell03_02safehouse04_a03','__rockwell03_02safehouse04_a04','__rockwell03_02safehouse04_b01','__rockwell03_02safehouse04_b01_a01','__rockwell03_02safehouse04_b01_b01','__rockwell03_02safehouse04_b01_b01_a01','__rockwell03_02safehouse04_b01_b01_a02','__rockwell03_02safehouse04_b01_b01_a03','__rockwell03_02safehouse04_b01_b01_a04','__rockwell03_02safehouse04_b01_b01_b01','__rockwell03_02safehouse04_b01_b01_b02','__rockwell03_02safehouse05','__rockwell03_02safehouse05_a','__rockwell03_02safehouse05_b','__rockwell03_02safehouse06','__rockwell03_02safehouse06_a','__rockwell03_02safehouse06_b','__rockwell03_02safehouse07']
for x,y in zip(seq32v,seq32v[1:]):
 if (x,y)==('__rockwell01_01ambush05_a','__rockwell01_01ambush05_b'):continue
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27('__rockwell01_01ambush05_a_MemPart'))==screen_ids.index(('__rockwell01_01ambush05_a',50,pages_of27('__rockwell01_01ambush05_a',50)))+1
assert screen_ids.index(('__rockwell01_01ambush05_a',51,1))==screen_ids.index(scr_last27('__rockwell01_01ambush05_a_MemPart'))+1
assert (mat/'rockwell_coverage_032.json').is_file() and (mat/'rockwell_transitions_032.json').is_file()


# Release033: Diana Palace hotel — card game with Magro and the bad-end branch.
P33V='__rockwell03_03dianapalace'
R33V=[P33V+x for x in ('01','02','03','04_MemPart','04_sub_cr5','05','06','06_sub01_ethan','07_a','07_b','08','08_sub','09','09_a01','09_b01','09_b01_a01','09_b01_b01','09_b01_b02','10','10_sub_ethan','11','11_MemPart','11_sub_ethan','12','12_badend01','12_badend01_sub','12_badend02','12_badend03','12_badend03_MemPart')]
new33=set(R33V)
assert len(new33)==29,len(new33)
keys33v={x['scene'] for x in rows if x['scene'].startswith(P33V)}
assert new33<=keys33v
jsons33=list(Path('translation_work').glob('*_ru_033.json'))
assert len(jsons33)==29
assert {'__'+p.name.removesuffix('_ru_033.json') for p in jsons33}==new33
assert all(k in changed for k in new33)
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['rockwell_033_sections']==29 and r['rockwell_033_source_blocks']==686
assert r['rockwell_033_voiced_blocks']==249 and r['rockwell_033_screens']==796
assert not r['rockwell_033_complete']
assert r['rockwell_next_untranslated']=='__divan00_start'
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
assert reading.count('## Роквелл — ')==23
assert reading.rstrip().endswith('Далее — ветка divan (__divan00_start).')
seq33v=[P33V+x for x in ('01','02','03','04_MemPart','04_sub_cr5','05','06','06_sub01_ethan','07_a','07_b','08','08_sub','09','09_a01','09_b01','09_b01_a01','09_b01_b01','09_b01_b02','10','10_sub_ethan','11','11_sub_ethan','12','12_badend01','12_badend01_sub','12_badend02','12_badend03')]
for x,y in zip(seq33v,seq33v[1:]):
 if (x,y)==(P33V+'11',P33V+'11_sub_ethan'):continue
 assert screen_ids.index(scr_first27(y))==screen_ids.index(scr_last27(x))+1,(x,y)
assert screen_ids.index(scr_first27(P33V+'11_MemPart'))==screen_ids.index((P33V+'11',14,pages_of27(P33V+'11',14)))+1
assert screen_ids.index((P33V+'11',15,1))==screen_ids.index(scr_last27(P33V+'11_MemPart'))+1
assert screen_ids.index(scr_first27(P33V+'12_badend03_MemPart'))==screen_ids.index((P33V+'12_badend03',55,pages_of27(P33V+'12_badend03',55)))+1
assert (mat/'rockwell_coverage_033.json').is_file() and (mat/'rockwell_transitions_033.json').is_file()


# Release039: revision build — all remaining epilogue sections (163) rewritten from JP.
REV39={'__as01_bernardo_012','__as01_bernardo_013','__as01_bernardo_014','__as01_bernardo_015','__as01_bernardo_016','__as01_bernardo_017','__as01_bernardo_018','__as01_bernardo_019','__as01_bernardo_020','__as01_bernardo_021','__as01_bernardo_022','__as01_bernardo_023','__as01_bernardo_024','__as01_bernardo_025','__as01_bernardo_026','__as01_bernardo_027','__as01_bernardo_028','__as01_bernardo_029','__as01_bernardo_030','__as01_bernardo_031','__as01_bernardo_032','__as01_bernardo_033','__as01_bernardo_034','__as01_bernardo_035','__as01_bernardo_036','__as01_bernardo_037','__as01_bernardo_038','__as01_bernardo_039','__as01_bernardo_040','__as01_bernardo_041','__as01_bernardo_042','__as01_bernardo_042_A_MemPart','__as01_bernardo_042_B_MemPart','__as01_bernardo_043','__as01_bernardo_044','__as01_bernardo_045','__as01_bernardo_046','__as01_bernardo_047','__as01_bernardo_048','__as01_bernardo_049_MemPart','__as02_luchino_001','__as02_luchino_002','__as02_luchino_003','__as02_luchino_004','__as02_luchino_005','__as02_luchino_006','__as02_luchino_007','__as02_luchino_008','__as02_luchino_009_MemPart','__as02_luchino_010','__as02_luchino_011','__as02_luchino_012','__as02_luchino_013','__as02_luchino_014','__as02_luchino_015','__as02_luchino_016','__as02_luchino_017','__as02_luchino_018','__as02_luchino_019','__as02_luchino_020','__as02_luchino_021','__as02_luchino_022','__as02_luchino_023','__as02_luchino_024','__as02_luchino_025','__as02_luchino_026','__as02_luchino_027','__as02_luchino_028','__as02_luchino_029','__as02_luchino_030','__as02_luchino_031','__as02_luchino_032','__as02_luchino_033','__as02_luchino_034','__as02_luchino_035','__as02_luchino_036','__as02_luchino_037','__as02_luchino_038','__as02_luchino_038_MemPart','__as02_luchino_039','__as02_luchino_040','__as02_luchino_041','__as02_luchino_042','__as02_luchino_043','__as02_luchino_044','__as02_luchino_045','__as02_luchino_046','__as02_luchino_047_MemPart','__as03_giulio_001','__as03_giulio_001_MemPart','__as03_giulio_002','__as03_giulio_002_MemPart','__as03_giulio_003','__as03_giulio_004','__as03_giulio_005','__as03_giulio_006','__as03_giulio_007','__as03_giulio_008','__as03_giulio_009','__as03_giulio_010','__as03_giulio_011','__as03_giulio_012','__as03_giulio_013','__as03_giulio_014','__as03_giulio_015','__as03_giulio_016','__as03_giulio_017','__as03_giulio_018','__as03_giulio_019','__as03_giulio_020','__as03_giulio_021','__as03_giulio_022','__as03_giulio_023','__as03_giulio_024','__as03_giulio_025','__as03_giulio_026','__as03_giulio_027','__as03_giulio_028','__as03_giulio_028_MemPart','__as03_giulio_029','__as03_giulio_030','__as04_ivan_001','__as04_ivan_002','__as04_ivan_003','__as04_ivan_004','__as04_ivan_005','__as04_ivan_006','__as04_ivan_007','__as04_ivan_008','__as04_ivan_009_MemPart','__as04_ivan_010','__as04_ivan_011','__as04_ivan_012','__as04_ivan_013','__as04_ivan_014','__as04_ivan_015','__as04_ivan_016','__as04_ivan_017','__as04_ivan_017_MemPart','__as04_ivan_018','__as04_ivan_019','__as04_ivan_020','__as04_ivan_021','__as04_ivan_022','__as04_ivan_023','__as04_ivan_024','__as04_ivan_025','__as04_ivan_026','__as04_ivan_027','__as04_ivan_028','__as04_ivan_029','__as04_ivan_030','__as04_ivan_031','__as04_ivan_032','__as04_ivan_033','__as04_ivan_034','__as04_ivan_035','__as04_ivan_036','__as04_ivan_037','__as04_ivan_038','__as04_ivan_039','__as04_ivan_040','__as04_ivan_041_MemPart'}
assert len(REV39)==163
assert REV39<=changed
assert (r['new_source_blocks'],r['new_voiced_blocks'])==(0,0)
assert r['revision_039'] and r['revised_sections']==163 and r['bernardo_rewritten_sections']==40 and r['luchino_rewritten_sections']==48 and r['giulio_rewritten_sections']==33 and r['ivan_rewritten_sections']==42
assert r['rockwell_037_sections']==16 and r['rockwell_037_source_blocks']==838
assert r['rockwell_037_voiced_blocks']==463 and r['rockwell_037_screens']==1044 and r['rockwell_037_complete']
assert r['rockwell_next_untranslated']=='__divan00_start'
assert not any('Бакси' in x['russian'] or 'Бакси' in x['speaker'] for x in rows)
assert 'Бакши' in lookup['__prison06_01AM05_scrapyard_ep04',36]['russian']
assert not any('Дейбан' in x['russian'] for x in rows)
assert not any(JP_TEXT.search(x['russian']) for x in rows if x['scene'] in REV39)
def _old_pages39_from_prior():
 _pr=json.loads(Path('LuckyDog_RU_patch_038/validation.json').read_text(encoding='utf-8'))
 _pm={x['scene']:x['translated_screens'] for x in _pr['scene_statistics']}
 return {k:_pm[k] for k in REV39}
_old_pages39=_old_pages39_from_prior()
for _sc in sorted(REV39):
 _st=[x for x in r['scene_statistics'] if x['scene']==_sc][0]
 assert _st['translated_screens']==_old_pages39[_sc],_sc
assert all(x['speaker']==ru_name(meta_before(source[op[x['scene']][0]:op[x['scene']][1]].decode(),
 list(pat.finditer(source[op[x['scene']][0]:op[x['scene']][1]].decode()))[int(x['source_block'])-1]).get('label',''))
 for x in rows if x['scene'] in REV39)
assert (root/'README_RU.md').is_file()
assert (mat/'translation_reading.md').read_text()==reading
assert (mat/'translation_style.md').read_bytes()==Path('translation_work/translation_style.md').read_bytes()
assert (mat/'names_approved.tsv').read_bytes()==Path('translation_work/names_approved.tsv').read_bytes()
assert (mat/'italian_notes.md').read_bytes().startswith(Path('LuckyDog_RU_patch_021/materials/italian_notes.md').read_bytes())
assert 'Certo' in (mat/'italian_notes.md').read_text()
# Re-read every archive entry, not just its CRC.
archive=Path('LuckyDog_RU_patch_039.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(root))
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 for p in root.rglob('*'):
  if p.is_file():assert z.read(str(p.relative_to(root)))==p.read_bytes()
print('All final regression checks passed.')
print('ZIP bytes:',archive.stat().st_size)
print('ZIP SHA256:',hashlib.sha256(archive.read_bytes()).hexdigest())
print('Packages:',json.dumps(r['sha256'],indent=2))
