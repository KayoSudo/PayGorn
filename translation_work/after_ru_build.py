# -*- coding: utf-8 -*-
"""after_ru/*.txt -> <сцена>_ru_038.json + проверки качества.
Запуск: python translation_work/after_ru_build.py [--check] [--missing]"""
import json,re,sys,csv
from pathlib import Path
HERE=Path(__file__).parent;sys.path.insert(0,str(HERE))
from quality_wrap import render
from quality_gate import check_block
def source(stem):
    """[(говорящий, озвучен, текст)] из чистого японского оригинала."""
    if not hasattr(source,'c'):
        orig=(HERE.parent/'lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
        pts=json.loads((HERE.parent/'lucky_dog_extracted/scriptpoints_original.json').read_text())
        source.c=(orig,pts)
    orig,pts=source.c
    k='__'+stem;p=pts[k] if isinstance(pts,dict) else None
    a,z=p if isinstance(p,(list,tuple)) else (p['start'],p['end'])
    raw=orig[a:z].decode();out=[]
    for m in re.finditer(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',raw):
        prev=raw[:m.start()].splitlines()[-1] if m.start() else ''
        d=json.loads(prev[prev.index('{'):]) if prev.startswith('@@message{') else {}
        out.append((d.get('label') or '',bool(d.get('voiceFile')),m[0]))
    return out
def load():
    S={}
    for f in sorted((HERE/'after_ru').glob('as*.txt')):
        pre=re.match(r'(as\d+_[a-z]+)',f.name)[1];cur=None
        for n,l in enumerate(f.read_text(encoding='utf-8').splitlines(),1):
            if not l.strip():continue
            if l[0]=='#':
                stem=pre+'_'+l[1:].strip();assert stem not in S,(f,n,stem);cur=S[stem]=[];continue
            m=re.match(r'(\d+) (.+)$',l);assert m,(f.name,n,l)
            assert int(m[1])==len(cur)+1,(f.name,n,'ожидался блок',len(cur)+1,l)
            cur.append(m[2])
    return S
if __name__=='__main__':
    S=load();bad=0;tot=0
    for stem,ru in S.items():
        src=source(stem)
        if len(src)!=len(ru):print('ЧИСЛО БЛОКОВ',stem,len(ru),'!=',len(src));bad+=1;continue
        out=[]
        for i,(t,(sp,v,ja)) in enumerate(zip(ru,src),1):
            try:pages=render(t,sp,v)
            except ValueError as e:print(stem,i,e);bad+=1;continue
            for w in check_block(ja,pages,sp,v):print(stem,i,w,'|',t[:90]);bad+=1
            out.append(pages)
        tot+=len(out)
        if '--check' not in sys.argv and len(out)==len(src):
            (HERE/f'{stem}_ru_038.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf-8')
    print('сцен',len(S),'блоков',tot,'замечаний',bad)
    sys.exit(1 if bad else 0)
