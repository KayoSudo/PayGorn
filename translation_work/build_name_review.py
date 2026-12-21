from pathlib import Path
import csv,json,re,collections,subprocess
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table,TableStyleInfo
from openpyxl.utils import get_column_letter
src=Path('translation_work/names_proposals.tsv')
rows=list(csv.DictReader(src.open(encoding='utf8'),delimiter='\t'))
groups=[('Имена','N','Персонажи'),('Упомянутые имена','M','Упоминания'),('Варианты и прозвища','V','Варианты'),('Исторические и культурные','C','Культурные имена')]
for group,prefix,sheet in groups:
 for i,r in enumerate([r for r in rows if r['group']==group],1):r['id']=f'{prefix}{i:03}'
labels=json.loads(Path('translation_work/name_labels.json').read_text())['counts']
import hashlib
commit='scriptdatas SHA-256: '+hashlib.sha256(Path('repo/scriptdatas').read_bytes()).hexdigest()
wb=Workbook();info=wb.active;info.title='Начать здесь'
intro=[['LUCKY DOG + BAD EGG','Имена для согласования'],['Статус','Все варианты предварительные. Ничего ещё не утверждено.'],['Как отвечать','Заполните «Твой вариант» и «Решение» либо пришлите в чат ID и поправки. Например: N001 — короткое имя Жан.'],['Объём','196 позиций: 79 основных записей, 45 дополнительных упоминаний, 33 группы вариантов/прозвищ, 39 культурных записей. Это НЕ 196 разных персонажей.'],['Оригинал','Японские варианты внутри одной записи разделены точкой с запятой. Полные имена выписаны из текста, не придуманы по названиям файлов.'],['Спойлеры','Список раскрывает имена из поздних сцен. Сюжетные события и связи намеренно не пересказываются. Даже полное имя иногда может быть спойлером.'],['Спорные формы','Альтернативы и комментарии — для выбора, а не перечень обязательных написаний. Технические названия озвучки не приравниваются к официальной латинице.'],['Сокращения','Имена и прозвища могут иметь разные речевые формы. Не все варианты нужно сводить к одному написанию; намеренные оговорки требуют сохранения.'],['Не имена','Надзиратели, заключённые, радиоприёмник и подписи массовки отделены от личных имён. Все 568 непустых подписей доступны на листе «Все подписи».'],['Полнота','Просмотрены подписи во всём извлечённом сценарии, составные имена и кандидаты внутри реплик. Все явно именные катаканные подписи охвачены. Редкие упоминания, написанные иначе, могут потребовать дополнения по мере контекстной вычитки; это не гарантия нахождения каждого имени в игре.'],['Границы','Названия городов, организаций, заведений, марки и отдельные имена в графике в основной список не включены. Культурные упоминания вынесены отдельно.'],['Источник','https://github.com/KayoSudo/Age-of-Translation'],['Контроль источника',commit],['Правило','Заполненная колонка «Предлагаю» не означает утверждения пользователем. До согласования сохраняем текущий перевод отдельно.']]
for r in intro:info.append(r)
info.column_dimensions['A'].width=24;info.column_dimensions['B'].width=115
for i in range(1,len(intro)+1):
 info.cell(i,1).font=Font(name='Calibri',bold=True,color='123F48');info.cell(i,2).font=Font(name='Calibri',size=11)
 for c in info[i]:c.alignment=Alignment(vertical='top',wrap_text=True)
 info.row_dimensions[i].height=45 if i>1 else 32
for c in info[1]:c.fill=PatternFill('solid',fgColor='123F48');c.font=Font(color='FFFFFF',bold=True,size=14)
info.freeze_panes='B2'
headers=['ID','Японский оригинал / варианты','Предлагаю по-русски','Другие варианты','Твой вариант','Решение','Комментарий']
for group,prefix,name in groups:
 ws=wb.create_sheet(name);ws.append(headers)
 for r in rows:
  if r['group']==group:ws.append([r['id'],r['jp'].replace(';','; '),r['ru'],r['alternatives'],'','Не рассмотрено',r['note']])
 widths=[9,47,44,44,40,20,77]
 for i,w in enumerate(widths,1):ws.column_dimensions[get_column_letter(i)].width=w
 for cell in ws[1]:cell.fill=PatternFill('solid',fgColor='123F48');cell.font=Font(name='Calibri',bold=True,color='FFFFFF');cell.alignment=Alignment(wrap_text=True,vertical='center')
 ws.row_dimensions[1].height=34
 for cells in ws.iter_rows(min_row=2):
  for c in cells:c.font=Font(name='Calibri',size=11);c.alignment=Alignment(wrap_text=True,vertical='top')
  cells[4].fill=PatternFill('solid',fgColor='E0F2E8')
  cells[5].fill=PatternFill('solid',fgColor='E0F2E8')
  if cells[3].value:cells[3].fill=PatternFill('solid',fgColor='FFF0CF')
  ws.row_dimensions[cells[0].row].height=76
 ws.freeze_panes='C2'
 tab=Table(displayName='Names'+prefix,ref=f'A1:G{ws.max_row}');tab.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True);ws.add_table(tab)
 dv=DataValidation(type='list',formula1='"Не рассмотрено,Утверждено,Изменить,Уточнить"');dv.errorTitle='Выберите решение';dv.error='Выберите значение из списка.';dv.showErrorMessage=True;ws.add_data_validation(dv);dv.add(f'F2:F{ws.max_row}')
 ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.page_setup.orientation='landscape';ws.page_setup.paperSize=ws.PAPERSIZE_A3;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.print_title_rows='1:1'
# Completeness appendix; do not infer the identities behind anonymous labels.
mapping={k:r['id'] for r in rows for k in r['jp'].split(';')}
ws=wb.create_sheet('Все подписи');ws.append(['№','Подпись в оригинале','Число команд','Запись в списке','Примечание'])
for i,(k,v) in enumerate(((k,v) for k,v in labels.items() if k),1):
 matches=[n for n in mapping if n in k]
 related=[mapping[k]] if k in mapping else ([mapping[max(matches,key=len)]] if matches else [])
 ws.append([i,k,v,', '.join(related),'Точное совпадение имени' if k in mapping else 'Роль / составная подпись / массовка; не отождествлять с именем без контекста'])
for i,w in enumerate([9,40,18,32,88],1):ws.column_dimensions[get_column_letter(i)].width=w
for c in ws[1]:c.fill=PatternFill('solid',fgColor='123F48');c.font=Font(color='FFFFFF',bold=True)
for row in ws.iter_rows(min_row=2):
 for c in row:c.alignment=Alignment(vertical='top',wrap_text=True)
 ws.row_dimensions[row[0].row].height=32
ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions
wb.save('LuckyDog_Names_Approval.xlsx')
# Standalone list, readable without spreadsheet software.
md=['# Lucky Dog + bad egg — имена для утверждения','', '**Все русские формы ниже — предложения, а не утверждённый перевод.**', '', 'Список содержит имена из поздних сцен, но не пересказывает сюжет. Всего 196 позиций; одна позиция может включать полную и короткую формы, поэтому это не число персонажей.', '', 'Можно ответить по ID: **«N001 — короткое имя Жан; N002 — Бакши; остальные N001–N020 утверждаю»**. Более удобная редактируемая версия — `LuckyDog_Names_Approval.xlsx`.', '', 'Охват: именные таблички по всему сценарию, полные имена, редкие упоминания, варианты и культурные отсылки. Не включены названия мест и организаций. Это сводный список обнаруженных имён, не обещание абсолютной полноты: редкие контекстные формы могут добавиться при дальнейшей вычитке.', '']
def escape(v):return v.replace('|','\\|').replace('\n',' ')
for group,prefix,name in groups:
 rs=[r for r in rows if r['group']==group]
 md += [f'## {group} — {len(rs)} позиций','', '| ID | Оригинал | Предлагаю | Альтернативы / примечание |','|---|---|---|---|']
 for r in rs:
  comment=' '.join(x for x in [('Альтернатива: '+r['alternatives']+'.') if r['alternatives'] else '',r['note']] if x)
  md.append('| '+' | '.join(escape(v) for v in [r['id'],r['jp'].replace(';',' / '),r['ru'],comment])+' |')
 md += ['']
md += ['## Техническая сверка', '', 'Извлечены 568 непустых подписей говорящих. Они сохранены в отдельном листе Excel, включая массовку, чтобы можно было проверить охват. Неизвестные говорящие не раскрываются по именам файлов озвучки.', '', 'Фамилии с неопределённой латиницей отмечены как предварительные. Намеренно искажённые имена не исправляются молча. Перевод сцен пока не менялся по этой таблице.']
Path('LuckyDog_Names_Approval.md').write_text('\n'.join(md),encoding='utf8')
Path('name_review/names_review.json').write_text(json.dumps({'source_fingerprint':commit,'entries':rows,'all_speaker_labels':labels,'all_unapproved':True},ensure_ascii=False,indent=2))
with Path('name_review/names_review.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['ID','Группа','Оригинал','Предлагаю','Альтернативы','Комментарий','Твой вариант','Решение'])
 for r in rows:w.writerow([r['id'],r['group'],r['jp'],r['ru'],r['alternatives'],r['note'],'','Не рассмотрено'])
check=load_workbook('LuckyDog_Names_Approval.xlsx');assert check['Все подписи'].max_row==569
assert sum(check[n].max_row-1 for _,_,n in groups)==196
assert len({r['id'] for r in rows})==196
print('Saved',len(rows),'entries;',len(labels)-1,'labels')
print([(r['id'],r['ru']) for r in rows[:24]])
