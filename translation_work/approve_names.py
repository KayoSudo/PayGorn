from pathlib import Path
import json,csv,copy
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.table import Table,TableStyleInfo
from openpyxl.utils import get_column_letter
source=json.loads(Path('name_review/names_review.json').read_text())
changes={
'N007':'Вальтер Нойрат','N008':'Ландольфо Мейсфилд','N011':'Тешикага',
'N016':'Алессандро Дель Сальто','N017':'Козимо ди Бондоне','N020':'Джошуа Хэмилтон',
'N022':'Саймон','N025':'Штрайф','N026':'Хонас О’Салливан','N030':'Маргро','N032':'Хомер',
'N044':'Бонавита','N048':'Беретто','N054':'Насташа','N062':'Бенджамин','N063':'Нойрат',
'N064':'Элизе Штрайф; госпожа Штрайф','N073':'Николо','N077':'Госпожа Нойрат',
'M007':'Аличе; Алиса Штрайф','M011':'О’Нигл','M037':'Мак-Кой'}
assert len(changes)==22
derived={'V002':'Ландольф; Ландольфо — по ситуации'}
entries=[];log=[]
for r in source['entries']:
 n={'id':r['id'],'group':r['group'],'jp':r['jp'],'ru':changes.get(r['id'],derived.get(r['id'],r['ru'])),'status':'Утверждено','approval_basis':'Правка пользователя' if r['id'] in changes else 'Согласованная производная форма' if r['id'] in derived else 'Пользователь утвердил столбец «Предлагаю по-русски»','initial_proposal':r['ru'],'usage_note':''}
 if n['ru']!=r['ru']:log.append([r['id'],r['ru'],n['ru'],n['approval_basis']])
 notes={
 'M007':'Полное имя: Алиса Штрайф. Отдельная итальянская форма Аличе сохранена из утверждённого столбца: пользователь её отдельно не отменял. Не добавлять её вместо имени в произвольных репликах.',
 'V002':'Согласовано с Ландольфо Мейсфилдом. Намеренные искажения в репликах сохраняются по контексту.',
 'V001':'Рэнди оставлено как утверждённое сокращение; не заменять автоматически на Лэнди.',
 'N017':'Полное имя — Козимо ди Бондоне. Короткая подпись Бондоне остаётся фамилией; не разворачивать её в полное имя и не заменять ею имя Джулио.',
 'N016':'В полном имени частица Дель пишется с прописной буквы по решению пользователя.',
 'N064':'Элизе Штрайф; в обращении — госпожа Штрайф. Форму имени не менять на Элиза.',
 'N077':'Госпожа Нойрат — подпись. Внутри предложения регистр слова «госпожа» определяется обычными правилами русского языка.',
 'N013':'Написание принято пользователем для перевода; это не новая проверка официального латинского написания.',
 'N023':'Написание принято пользователем для перевода. Исходные варианты произнесения фамилии не заменять автоматически без контекста.'}
 n['usage_note']=notes.get(r['id'],'')
 if r['group']=='Варианты и прозвища' and not n['usage_note']:
  n['usage_note']='Утверждённая речевая форма. Использовать там, где она есть в оригинале; не заменять ею все упоминания основного имени.'
 entries.append(n)
assert len(entries)==196
assert all(e['ru']==r['ru'] for e,r in zip(entries,source['entries']) if e['id'] not in changes and e['id'] not in derived)
record={'version':'names-approved-001','status':'Утверждено пользователем','source_fingerprint':source['source_fingerprint'],'rule':'Все исходные предложения приняты, кроме 22 перечисленных пользователем замен. Производные формы согласуются с основным именем.','explicit_override_count':22,'derived_alignment_count':1,'entries':entries,'changes':log,'runtime_patch_modified':False}
Path('translation_work/names_approved.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
Path('name_review/names_approved.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
headers=['ID','Оригинал / формы','Утверждено по-русски','Основание','Примечание к использованию']
with Path('translation_work/names_approved.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['ID','Группа']+headers[1:])
 for e in entries:w.writerow([e['id'],e['group'],e['jp'],e['ru'],e['approval_basis'],e['usage_note']])
wb=Workbook();ws=wb.active;ws.title='Утверждено'
intro=[['LUCKY DOG + BAD EGG','Утверждённый глоссарий имён — 001'],['Решение пользователя','Все варианты из столбца «Предлагаю по-русски» утверждены с 22 указанными заменами.'],['Объём','196 записей, включая сокращения, прозвища и культурные имена. Это не число разных персонажей.'],['Главный источник','Для последующей работы: translation_work/names_approved.json. Предыдущая таблица предложений остаётся историей обсуждения.'],['Регистр и знаки','Алессандро Дель Сальто — именно с прописной Д. О’Салливан и О’Нигл — с апострофом; Мак-Кой — с дефисом.'],['Связанные формы','Фамилия Нойрат согласована во всех указанных строках; Стрейф заменено на Штрайф. Варианты Ландольф/Ландольфо согласованы с полным именем; Рэнди сохраняется.'],['Алиса / Аличе','Полное имя заменено на Алиса Штрайф. Аличе оставлено как отдельная итальянская форма из утверждённого столбца — это не прежний вариант «Элис».'],['Применение','Это терминологическое решение, а не инструкция слепо заменять текст. Сохраняются краткость подписей, обращения, падежи и намеренные оговорки.'],['Спойлеры','В списке есть имена из поздних сцен. Сюжетный контекст не приводится.'],['Патч','Игровые пакеты в этом обновлении не менялись. Глоссарий будет использоваться при дальнейшей подготовке перевода.']]
for row in intro:ws.append(row)
ws.column_dimensions['A'].width=26;ws.column_dimensions['B'].width=110
for i,row in enumerate(ws,1):
 for c in row:c.alignment=Alignment(wrap_text=True,vertical='top');c.font=Font(name='Calibri',size=11)
 ws.row_dimensions[i].height=48
 for c in row[:1]:c.font=Font(name='Calibri',bold=True,color='16494A')
for c in ws[1]:c.fill=PatternFill('solid',fgColor='16494A');c.font=Font(name='Calibri',size=14,bold=True,color='FFFFFF')
ws.freeze_panes='B2'
def format_sheet(ws,widths,table_name):
 for i,w in enumerate(widths,1):ws.column_dimensions[get_column_letter(i)].width=w
 for c in ws[1]:c.fill=PatternFill('solid',fgColor='16494A');c.font=Font(name='Calibri',bold=True,color='FFFFFF');c.alignment=Alignment(wrap_text=True)
 ws.row_dimensions[1].height=32
 for row in ws.iter_rows(min_row=2):
  for c in row:c.font=Font(name='Calibri',size=11);c.alignment=Alignment(wrap_text=True,vertical='top')
  ws.row_dimensions[row[0].row].height=65
  row[2].fill=PatternFill('solid',fgColor='E3F2E8')
 ws.freeze_panes='C2';tab=Table(displayName=table_name,ref=ws.dimensions);tab.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True);ws.add_table(tab)
 ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.page_setup.orientation='landscape';ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.print_title_rows='1:1'
groups=[('Имена','Имена'),('Упомянутые имена','Упоминания'),('Варианты и прозвища','Варианты'),('Исторические и культурные','Культурные имена')]
for i,(g,title) in enumerate(groups,1):
 ws=wb.create_sheet(title);ws.append(headers)
 for e in entries:
  if e['group']==g:ws.append([e['id'],e['jp'].replace(';','; '),e['ru'],e['approval_basis'],e['usage_note']])
 format_sheet(ws,[10,49,49,41,95],f'Approved{i}')
ws=wb.create_sheet('Изменения');ws.append(['ID','Было предложено','Утверждено','Основание'])
for row in log:ws.append(row)
format_sheet(ws,[10,60,60,52],'ChangeLog')
wb.save('LuckyDog_Names_Approved.xlsx')
md=['# Lucky Dog + bad egg — утверждённые имена','','Все предложения из предыдущей таблицы приняты с перечисленными ниже заменами. Игровые файлы этим обновлением не изменены.','','## Изменения','','| ID | Было | Утверждено |','|---|---|---|']
for i,old,new,basis in log:md.append(f'| {i} | {old} | {new} |')
md+=['','**Связанные формы:** Рэнди сохраняется; полное имя — Ландольфо Мейсфилд. Полное имя Алисы — Алиса Штрайф; Аличе сохранено как отдельная итальянская форма из принятого столбца. Короткую фамилию Бондоне не разворачиваем каждый раз в полное имя.','']
for group,title in groups:
 md += [f'## {group}','','| ID | Оригинал | Утверждено |','|---|---|---|']
 for e in entries:
  if e['group']==group:md.append(f"| {e['id']} | {e['jp'].replace(';',' / ')} | {e['ru']} |")
 md+=['']
Path('LuckyDog_Names_Approved.md').write_text('\n'.join(md))
check=load_workbook('LuckyDog_Names_Approved.xlsx');assert sum(check[t].max_row-1 for _,t in groups)==196
for r in entries:
 if r['id'] in changes:assert r['ru']==changes[r['id']]
print('Approved 196 entries; explicit changes',len(changes),'derived',len(derived))
