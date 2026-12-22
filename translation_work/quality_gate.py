# -*- coding: utf-8 -*-
"""Барьер качества русского текста. Ловит то, что сломало сборки 027-037:
пословный подстрочник через «──», разрядку «б у к в а м и», обрывки по слову на экран,
телеграфное сокращение реплик, непереведённый японский и отступления от глоссария."""
import re
DASH=re.compile(r'[─―]')
SPACED=re.compile(r'(?:(?<![А-Яа-яЁё])[А-Яа-яЁё] ){4,}')
JA=re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uff01-\uff9f]')
MOJI=re.compile(r'[А-Яа-яЁё][A-Za-z]|[A-Za-z][А-Яа-яЁё]')
WRONG={ # форма -> утверждённая пользователем
 r'Лакки[ -]Дог':'Счастливый пёс',r'Дэйван|Дэ́йван|Дейбан':'Дайван',r'\b[Яя]кудз':'мафиози/бандит',
 r'Дзанни':'Занелли',r'Настась':'Насташа',r'Алвин':'Ал',r'Бонго\b':'Бонг',r'дель Сарто|Дель Сарто|Дельсарто':'Дель Сальто',
 r'Греголетти':'Грегоретти',r'Ортрани|Ольтрани':'Ортолани',r'Рокуэлл':'Роквелл',r'-сан\b':'без -сан',
 r'[Хх]ани\b':'дорогуша/милый',r'[Дд]арлин':'милый',r'Хампти':'Шалтай-Болтай',r'Капо ?Дельмонте|Дельмонте':'дель Монте',
 r'Колледа':'Коррида Нера'}
def check_block(ja,pages,speaker,voiced):
    out=[];t=' '.join(p.replace('\n',' ') for p in pages);j=re.sub(r'\s','',ja)
    if DASH.search(t):out.append('ЯПОНСКОЕ ТИРЕ')
    if SPACED.search(t):out.append('РАЗРЯДКА')
    if JA.search(t):out.append('ЯПОНСКИЕ ЗНАКИ')
    if MOJI.search(t):out.append('СМЕСЬ КИРИЛЛИЦЫ И ЛАТИНИЦЫ')
    if '……' in t or '....' in t:out.append('ДВОЙНОЕ МНОГОТОЧИЕ')
    if re.search(r' [,.!?;:»]|[,;:][А-Яа-яЁё]| {2}',t):out.append('ПРОБЕЛЫ У ЗНАКОВ')
    if t.count(' — ')>4:out.append('МНОГО ТИРЕ')
    for a,b in WRONG.items():
        if re.search(a,t):out.append('ГЛОССАРИЙ: '+b)
    if speaker and not(t.startswith('«') and re.search(r'»\.?$',t)):out.append('КАВЫЧКИ РЕПЛИКИ')
    core=re.sub(r'[\W_ーっッぁぃぅぇぉァィゥェォ～]','',j)
    n=len(re.sub(r'\W','',t))
    if len(core)>=25 and n<len(core)*1.05:out.append('ПОТЕРЯ СОДЕРЖАНИЯ? %.2f'%(n/len(core)))
    if len(pages)>1 and len(t)/len(pages)<24:out.append('ОБРЫВКИ ПО ЭКРАНАМ')
    if voiced and len(pages)!=1:out.append('ОЗВУЧКА РАЗДЕЛЕНА')
    if any(len(p.splitlines())>3 for p in pages):out.append('БОЛЬШЕ 3 СТРОК')
    if re.search(r'\b(\w{3,}) \1\b',t) and not re.search(r'(.{2,6})\1',j):out.append('ПОВТОР СЛОВА')
    return out
