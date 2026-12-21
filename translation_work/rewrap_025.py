# Re-wraps unvoiced blocks that fail check_layout_025 limits (570 px / 41 chars, 3 lines per screen).
# Voiced blocks are never touched; only failing unvoiced blocks are re-flowed word by word.
import json,sys
from pathlib import Path
from PIL import ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
def ok(line): return len(line)<=41 and font.getlength(line)<=570
def wrap(text):
    lines=[];cur=''
    for w in text.replace('\n',' ').split(' '):
        if not w: continue
        cand=(cur+' '+w) if cur else w
        if ok(cand): cur=cand
        else:
            if cur: lines.append(cur)
            assert ok(w),w
            cur=w
    if cur: lines.append(cur)
    pages=[lines[i:i+3] for i in range(0,len(lines),3)]
    return ['\n'.join(p) for p in pages]
def fixed(stem):
    p=Path('translation_work')/(stem+'_ru_025.json')
    T=json.loads(p.read_text())
    blocks=(Path('translation_work')/(stem+'_blocks.txt')).read_text().split('\n\n')
    changed=0
    for bi,pages in enumerate(T,1):
        voiced='.mp3' in blocks[bi-1].splitlines()[0]
        if voiced: continue
        if all(ok(l) for pg in pages for l in pg.splitlines()) and all(len(pg.splitlines())<=3 for pg in pages): continue
        T[bi-1]=wrap(' '.join(pages))
        changed+=1
    p.write_text(json.dumps(T,ensure_ascii=False,indent=2))
    return changed
for stem in sys.argv[1:]:
    print(stem,'rewrapped',fixed(stem))
