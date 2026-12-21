from pathlib import Path
import json
from PIL import ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
SCENES={'prison04_02PM06_cellblock_baksi_ep02_01':False,'prison04_02PM06_cellblock_baksi_ep02_02':False,'prison04_02PM07_woodwork_ep02_01on':False,'prison04_02PM07_woodwork_ep02_02off_01':False,'prison04_02PM07_woodwork_ep02_02off_02':False,'prison04_03Night':False}
for stem in SCENES:
    p=Path('translation_work')/(stem+'_ru_022.json')
    trans=json.loads(p.read_text())
    blocks=(Path('translation_work')/(stem+'_blocks.txt')).read_text().split('\n\n')
    print('==',stem,'blocks',len(trans),'source',len(blocks))
    if len(trans)!=len(blocks):print('   !! BLOCK COUNT MISMATCH')
    for bi,pages in enumerate(trans,1):
        voiced='.mp3' in blocks[bi-1].splitlines()[0]
        if voiced and len(pages)!=1:print(f'   !! VOICE SPLIT b{bi}')
        for pi,page in enumerate(pages,1):
            lines=page.splitlines()
            if len(lines)>3:print(f'   !! b{bi} p{pi} {len(lines)} lines')
            for li,line in enumerate(lines,1):
                w=font.getlength(line)
                lim=(700 if li==3 else 900) if voiced else 570
                if w>lim:print(f'   WIDTH b{bi} p{pi} l{li} {w:.0f}>{lim} :: {line}')
                if not voiced and len(line)>41:print(f'   CHARS b{bi} p{pi} l{li} {len(line)}>41 :: {line}')
print('done')
