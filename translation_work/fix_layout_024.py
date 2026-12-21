from pathlib import Path
import json
from PIL import ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)

NOSTART=set(',.;:!?»')
NOEND=set('«(-')

def join_lines(lines):
    out=''
    for l in lines:
        l=l.strip()
        if not l: continue
        if not out: out=l
        elif out[-1] in NOEND or l[0] in NOSTART: out+=l
        else: out+=' '+l
    return out

def wrap(text,widths):
    words=text.split(' ')
    lines=[];cur=''
    for w in words:
        cand=(cur+' '+w) if cur else w
        lim=widths[min(len(lines),len(widths)-1)]
        if cur and font.getlength(cand)>lim:
            lines.append(cur);cur=w
        else:
            cur=cand
    if cur: lines.append(cur)
    return lines

VOICE_W=[880,880,680]
report=[]
for p in sorted(Path('translation_work').glob('prison06_*_ru_024.json')):
    stem=p.name.replace('_ru_024.json','')
    trans=json.loads(p.read_text())
    blocks=(Path('translation_work')/(stem+'_blocks.txt')).read_text().split('\n\n')
    new=[]
    for bi,pages in enumerate(trans,1):
        voiced='.mp3' in blocks[bi-1].splitlines()[0]
        if voiced:
            text=join_lines([l for page in pages for l in page.split('\n')])
            lines=wrap(text,VOICE_W)
            if len(lines)>3:
                report.append((stem,bi,len(lines),text))
                # keep as is for now (flagged for manual fix)
                new.append(pages);continue
            new.append(['\n'.join(lines)])
        else:
            lines=[l for page in pages for l in page.split('\n')]
            chunks=[lines[i:i+3] for i in range(0,len(lines),3)]
            new.append(['\n'.join(c) for c in chunks])
    out=json.dumps(new,ensure_ascii=False,indent=1)+'\n'
    import re
    out=re.sub(r'—(?=[А-Яа-яЁёA-Za-z«])','— ',out)
    out=re.sub(r'(?<=[^\s\n—«])—',' —',out)
    p.write_text(out)
print('manual fixes needed:',len(report))
for r in report: print(r[0],r[1],'lines',r[2],'::',r[3])
