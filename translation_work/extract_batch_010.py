from pathlib import Path
import re,json
p=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text());b=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
keys=['prison00_prologue19','prison00_prologue19_MemPart','prison00_prologue20','prison00_prologue20_MemPart','prison00_prologue20_movie_MemPart']+[f'prison01_01AM01_intro{i:02}' for i in range(1,4)]+['prison01_01AM01_intro03_CTRL','prison01_01AM02_bernardo_ep01','prison01_01AM03_luchino_ep01']
for k in keys:
 a,z=p['__'+k];s=b[a:z].decode();Path('translation_work/'+k+'_original.txt').write_text(s);o=[]
 for i,m in enumerate(re.finditer(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',s),1):
  prev=s[:m.start()].splitlines()[-1];d=json.loads(prev[9:]) if prev.startswith('@@message{') else {};o.append(f'{i:02} [{d.get("label","")}] {d.get("voiceFile","")}\n'+m[0].replace('\t',''))
 Path('translation_work/'+k+'_blocks.txt').write_text('\n\n'.join(o))
 print(k,len(o),len(re.findall(r'"voiceFile":"[^"]+"',s)))
 for m in re.finditer(r'@@call[^\n]*',s):print(' CALL after',len(re.findall(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',s[:m.start()])),m[0])
