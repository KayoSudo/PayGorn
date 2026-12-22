# -*- coding: utf-8 -*-
"""Накопительная сборка 038: ретрансляция эпилогов поверх проверенной сборки 037.

Берёт пакет 037, заменяет текст ТОЛЬКО тех сцен, для которых есть *_ru_038.json
(их пишет after_ru_build.py), правит плашки по утверждённому глоссарию и заново
считает смещения. Скрипт можно перезапускать по мере готовности новых сцен.
"""
import csv,hashlib,io,json,re,shutil,sys,zipfile,collections
from pathlib import Path
import UnityPy
from PIL import ImageFont
sys.path.insert(0,'translation_work')
from quality_gate import check_block
W=Path('translation_work');BASE=Path('LuckyDog_RU_patch_037');OUT=Path('LuckyDog_RU_patch_038');MAT=OUT/'materials'
SEP='\n\n[НОВЫЙ ЭКРАН]\n\n'
LABEL_FIX={'Дзанни':'Занелли','Настасья':'Насташа','Алвин':'Ал','Глянцевый дед':'Лоснящийся дед','Гробовой дед':'Дед-гроб',
 'Голем-дед':'Дед-голем','Окно консультации':'Сотрудник консультации',
 'Частник Бондоне':'Наёмник Бондоне','Частник 1':'Наёмник правления 1','Частник 2':'Наёмник правления 2',
 **{'Пискля '+c:'Шпана '+c for c in 'ABCD'}}
PAT=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def asset(p):
    return next(o for o in UnityPy.load(str(p)).objects if o.type.name=='TextAsset').read().m_Script
def cut(blob,pts):return {k:blob[a:z].decode('utf8') for k,(a,z) in pts.items()}
def dump(d):return json.dumps(d,ensure_ascii=False,separators=(',',':'))
def meta(text,m):
    prev=text[:m.start()].splitlines()[-1] if m.start() else ''
    return json.loads(prev[9:]) if prev.startswith('@@message{') else {}
def relabel(text,f):
    def sub(m):
        d=json.loads(m[1])
        if 'label' not in d or f.get(d['label'],d['label'])==d['label']:return m[0]
        d['label']=f[d['label']];return '@@message'+dump(d)
    return re.sub(r'(?m)^@@message(\{[^\n]*\})',sub,text)
ob=asset('originals/scriptdatas').encode();op=json.loads(asset('originals/scriptpoints'))
bb=asset(BASE/'package/scriptdatas').encode();bp=json.loads(asset(BASE/'package/scriptpoints'))
assert set(op)==set(bp);O=cut(ob,op);B=cut(bb,bp)
rows=list(csv.DictReader((BASE/'materials/translation_ja_ru.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
# Словарь плашек восстанавливается сравнением оригинала с 037, а не копией таблицы.
by=collections.defaultdict(list)
for r in rows:by[r['scene']].append(r)
LAB={}
for s,rs in by.items():
    for m,r in zip(PAT.finditer(O[s]),rs):
        l=meta(O[s],m).get('label')
        if l:assert LAB.setdefault(l,r['speaker'])==r['speaker'],(l,r['speaker'])
NEWLAB={k:LABEL_FIX.get(v,v) for k,v in LAB.items()}
inv=collections.defaultdict(set)
for k,v in NEWLAB.items():inv[v].add(k)
dup={v:k for v,k in inv.items() if len(k)>1};assert not dup,dup
UNLAB={v:k for k,v in NEWLAB.items()}
NEW={'__'+p.name[:-len('_ru_038.json')]:json.loads(p.read_text()) for p in sorted(W.glob('*_ru_038.json'))}
assert NEW and set(NEW)<=set(by)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
def build(s):
    src=O[s];ms=list(PAT.finditer(src));tr=NEW[s];assert len(ms)==len(tr),s
    out=[];cur=0
    for i,(m,pages) in enumerate(zip(ms,tr),1):
        md=meta(src,m);voice=md.get('voiceFile');assert pages and (not voice or len(pages)==1),(s,i)
        cont=md.copy() if md.get('label') and not voice else {'target':'message'}
        for p in pages:
            ls=p.split('\n');assert 1<=len(ls)<=3,(s,i)
            for n,l in enumerate(ls,1):
                lim=(700 if n==3 else 900) if voice else 570
                assert l.strip()==l and l and l[:2] not in('@@','__') and font.getlength(l)<=lim and (voice or len(l)<=41),(s,i,l)
        issues=check_block(m[0],pages,md.get('label'),bool(voice));assert not issues,(s,i,issues)
        out+=[src[cur:m.start()],('\n\n@@message'+dump(cont)+'\n').join('\n'.join('\t'+l for l in p.split('\n')) for p in pages)];cur=m.end()
    return relabel(''.join(out)+src[cur:],NEWLAB)
def restore(s,new):
    """Обратная сборка японского исходника: доказывает, что команды не сдвинуты."""
    src=O[s];ms=list(PAT.finditer(src));hits=list(PAT.finditer(new));cur=0;res=[];pos=0
    for m,pages in zip(ms,NEW[s]):
        g=hits[cur:cur+len(pages)];cur+=len(pages)
        for h in g[1:]:
            d=meta(new,h);assert not d.get('voiceFile')
        res+=[new[pos:g[0].start()],m[0]];pos=g[-1].end()
    assert cur==len(hits);return relabel(''.join(res)+new[pos:],UNLAB)
N={}
for s in O:
    if s in NEW:
        N[s]=build(s);assert restore(s,N[s])==O[s],s
    else:
        N[s]=relabel(B[s],LABEL_FIX) if s in by else B[s]
        assert relabel(N[s],{v:k for k,v in LABEL_FIX.items()})==B[s],s
# Сборка блоба: всё между секциями берётся из 037 без изменений.
parts=[];cur=0;delta=0;NP={}
for s,(a,z) in sorted(bp.items(),key=lambda x:x[1]):
    e=N[s].encode();parts+=[bb[cur:a],e];NP[s]=[a+delta,a+delta+len(e)];delta+=len(e)-(z-a);cur=z
blob=b''.join(parts)+bb[cur:];NP={s:NP[s] for s in bp}
scan={}
for m in re.finditer(rb'^(__[^\r\n]+)\n',blob,re.M):
    end=blob.find(b'\n__\n',m.end());assert end>=0;scan[m[1].decode()]=[m.end(),end]
assert scan==NP
shutil.rmtree(OUT,ignore_errors=True);(OUT/'package').mkdir(parents=True);MAT.mkdir()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();S={}
for name,text in [('scriptdatas',blob.decode()),('scriptpoints',dump(NP))]:
    env=UnityPy.load('originals/'+name);o=next(x for x in env.objects if x.type.name=='TextAsset')
    d=o.read();d.m_Script=text;d.save();(OUT/'package'/name).write_bytes(env.file.save(packer='lz4'))
    assert asset(OUT/'package'/name)==text
    S[name]={'original':sha('originals/'+name),'patch037':sha(BASE/'package'/name),'patch038':sha(OUT/'package'/name)}
# Таблица, чтение, аудит ширины
audit=[]
for r in rows:
    r['speaker']=LABEL_FIX.get(r['speaker'],r['speaker'])
    if r['scene'] in NEW:
        pages=NEW[r['scene']][int(r['source_block'])-1];r['russian']=SEP.join(pages)
        for pi,p in enumerate(pages,1):
            for li,l in enumerate(p.split('\n'),1):audit.append([r['scene'],r['source_block'],pi,li,r['speaker'],l,len(l),round(font.getlength(l),1),r['voice']])
look={(r['scene'],r['source_block']):r for r in rows};assert len(look)==len(rows)==21721
with (MAT/'translation_ja_ru.tsv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
with (MAT/'layout_audit_038.tsv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter='\t');w.writerow('scene source_block screen line speaker text chars width_px voice'.split());w.writerows(audit)
# Порядок чтения берётся из экранной версии 037
reading=[];seen=set()
for l in (BASE/'materials/translation_screens.md').read_text().split('## Сцена 01',1)[1].splitlines():
    m=re.match(r'### (__\S+) · блок (\d+), экран (\d+)',l)
    if m:
        k=(m[1],m[2])
        if k not in seen:
            seen.add(k);r=look[k]
            if r['speaker']:reading.append('**'+r['speaker']+'**')
            reading+=[' '.join(r['russian'].replace(SEP,' ').split()),'']
    elif re.match(r'## |> ',l):reading+=[l,'']
assert seen==set(look)
n=sum(len(v) for v in NEW.values())
g=collections.Counter(re.match(r'__(as\d+_[a-z]+)',s)[1] for s in NEW);tot=collections.Counter(m[1] for s in by if (m:=re.match(r'__(as\d+_[a-z]+)',s)))
head='# Lucky Dog + bad egg — русский перевод, сборка 038\n\nЗаново переведены сцены эпилогов: '+', '.join(f'{k} {v} из {tot[k]}' for k,v in g.items())+'. Остальной текст — из сборки 037.\n\n## Сцена 01\n\n'
rd=head+'\n'.join(reading)
Path('LuckyDog_RU_038_reading.md').write_text(rd)
for f in ('names_approved.tsv','translation_style.md'):shutil.copy(W/f,MAT/f)
shutil.copy(BASE/'materials/italian_notes.md',MAT/'italian_notes.md')
for s in NEW:(MAT/(s[2:]+'_ru_script.txt')).write_text(N[s],newline='')
screens=lambda t:sum(r['russian'].count(SEP)+1 for r in rows if t(r['scene']))
rep={'build':'038','base':'037','retranslated_scenes':len(NEW),'retranslated_blocks':n,'retranslated_screens':screens(lambda s:s in NEW),
 'retranslated_voiced_blocks':sum(bool(r['voice']) for r in rows if r['scene'] in NEW),
 'retranslated_by_route':{k:{'scenes':v,'of':tot[k],'blocks':sum(len(NEW[s]) for s in NEW if k in s)} for k,v in g.items()},
 'total_source_blocks':len(rows),'total_screens':screens(lambda s:True),'total_voiced_blocks':sum(bool(r['voice']) for r in rows),
 'voiced_blocks_split':0,'quality_gate_issues':0,'source_structure_exactly_reconstructed':True,
 'other_sections_identical_to_037_except_labels':True,'label_fixes':{k:v for k,v in LABEL_FIX.items() if k in LAB.values()},
 'runtime_tested_038':False,'sha256':S,'scenes':sorted(s[2:] for s in NEW)}
(OUT/'validation.json').write_text(json.dumps(rep,ensure_ascii=False,indent=1))
t=W/'README_RU_038_template.md'
if t.exists():
    route=lambda k:rep['retranslated_by_route'].get(k,{'scenes':0,'of':tot[k],'blocks':0})
    txt=t.read_text()
    for k,v in {'SCENES':len(NEW),'BLOCKS':n,'SCREENS':rep['retranslated_screens'],'VOICED':rep['retranslated_voiced_blocks'],'TOTAL_SCREENS':rep['total_screens']}.items():txt=txt.replace('{%s}'%k,str(v))
    names={'as01_bernardo':'Бернардо','as02_luchino':'Лукино','as03_giulio':'Джулио','as04_ivan':'Иван'}
    txt=txt.replace('{TABLE}','\n'.join('| %s | %d из %d | %d |'%(names[k],route(k)['scenes'],tot[k],route(k)['blocks']) for k in names))
    (OUT/'README_RU.md').write_text(txt)
z=Path('LuckyDog_RU_patch_038.zip')
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as f:
    for p in sorted(OUT.rglob('*')):
        if p.is_file():f.write(p,p.relative_to(OUT))
with zipfile.ZipFile(z) as f:assert f.testzip() is None and f.read('package/scriptdatas')==(OUT/'package/scriptdatas').read_bytes()
print({k:v for k,v in rep.items() if k not in('scenes','sha256')})
