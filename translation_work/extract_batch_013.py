from pathlib import Path
import json,re
p=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text());b=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
keys=['prison02_01AM03_luchino_ep03', 'prison02_01AM04_giulio_ep03', 'prison02_01AM04_giulio_epxx', 'prison02_01AM05_ivan_ep03', 'prison02_01AM06_guard_ep03', 'prison02_01AM06_guard_ep03_MemPart']
for k in keys:
 a,z=p['__'+k];s=b[a:z].decode();Path('translation_work/'+k+'_original.txt').write_text(s);o=[]
 for i,m in enumerate(re.finditer(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',s),1):
  prev=s[:m.start()].splitlines()[-1];d=json.loads(prev[9:]) if prev.startswith('@@message{') else {};o.append(f'{i:02} [{d.get("label","")}] {d.get("voiceFile","")}\n'+m[0].replace('\t',''))
 Path('translation_work/'+k+'_blocks.txt').write_text('\n\n'.join(o));print(k,len(o))
 for suffix in ['_CTRL']:
  ck='__'+k+suffix
  if ck in p:
   a,z=p[ck];cs=b[a:z].decode();Path('translation_work/'+k+suffix+'_original.txt').write_text(cs)
