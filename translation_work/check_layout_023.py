from pathlib import Path
import json,sys
from PIL import ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
SCENES=['prison05_01AM01_intro','prison05_01AM02_canteen_ep03_01on','prison05_01AM02_canteen_ep03_02off','prison05_01AM03_cellblock_baksi_ep03','prison05_01AM03_cellblock_baksi_ep03_MemPart','prison05_01AM04_woodwork_ep03_off','prison05_01AM04_woodwork_ep03_on','prison05_02PM01_intro','prison05_02PM02_canteen_ep04_01','prison05_02PM02_canteen_ep04_02','prison05_02PM02_canteen_ep04_03','prison05_02PM03_woodwork_baksi_ep04_01','prison05_02PM03_woodwork_baksi_ep04_02','prison05_02PM04_scrapyard_ep03','prison05_03Night']
for stem in SCENES:
    p=Path('translation_work')/(stem+'_ru_023.json')
    if not p.exists(): print('-- missing',stem); continue
    trans=json.loads(p.read_text())
    blocks=(Path('translation_work')/(stem+'_blocks.txt')).read_text().split('\n\n')
    bad=0
    print('==',stem,'blocks',len(trans),'source',len(blocks))
    if len(trans)!=len(blocks):print('   !! BLOCK COUNT MISMATCH');bad+=1
    for bi,pages in enumerate(trans,1):
        voiced='.mp3' in blocks[bi-1].splitlines()[0]
        if voiced and len(pages)!=1:print(f'   !! VOICE SPLIT b{bi}');bad+=1
        for pi,page in enumerate(pages,1):
            lines=page.splitlines()
            if len(lines)>3:print(f'   !! b{bi} p{pi} {len(lines)} lines');bad+=1
            for li,line in enumerate(lines,1):
                w=font.getlength(line)
                lim=(700 if li==3 else 900) if voiced else 570
                if w>lim:print(f'   WIDTH b{bi} p{pi} l{li} {w:.0f}>{lim} :: {line}');bad+=1
                if not voiced and len(line)>41:print(f'   CHARS b{bi} p{pi} l{li} {len(line)}>41 :: {line}');bad+=1
    print('   issues',bad)
print('done')
