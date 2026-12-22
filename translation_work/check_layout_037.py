from pathlib import Path
import json,sys
from PIL import ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
FILES=sorted(list(Path('translation_work').glob('prison07_*_ru_025.json'))+list(Path('translation_work').glob('as01_bernardo_*_ru_025.json'))+list(Path('translation_work').glob('as01_bernardo_*_ru_026.json'))+list(Path('translation_work').glob('as01_bernardo_*_ru_027.json')))+list(Path('translation_work').glob('as02_luchino_*_ru_028.json'))+list(Path('translation_work').glob('as02_luchino_*_ru_029.json'))+list(Path('translation_work').glob('as03_giulio_*_ru_030.json'))+list(Path('translation_work').glob('as04_ivan_*_ru_031.json'))+list(Path('translation_work').glob('rockwell*_ru_035.json'))+list(Path('translation_work').glob('rockwell*_ru_036.json'))+list(Path('translation_work').glob('rockwell*_ru_037.json'))+list(Path('translation_work').glob('prison06_*_ru_024.json'))
tot_issues=0
for p in FILES:
    stem=p.name.replace('_ru_025.json','').replace('_ru_026.json','').replace('_ru_027.json','').replace('_ru_028.json','').replace('_ru_029.json','').replace('_ru_030.json','').replace('_ru_031.json','').replace('_ru_024.json','').replace('_ru_035.json','').replace('_ru_036.json','').replace('_ru_037.json','')
    trans=json.loads(p.read_text())
    bp=Path('translation_work')/(stem+'_blocks.txt')
    blocks=bp.read_text().split('\n\n') if bp.exists() else []
    if blocks==['']: blocks=[]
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
    tot_issues+=bad
print('total issues',tot_issues)
