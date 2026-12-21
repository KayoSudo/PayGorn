from pathlib import Path
import json,re
p=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text());b=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
keys=['prison04_02PM06_cellblock_baksi_ep02_01', 'prison04_02PM06_cellblock_baksi_ep02_02', 'prison04_02PM07_woodwork_ep02_01on', 'prison04_02PM07_woodwork_ep02_02off_01', 'prison04_02PM07_woodwork_ep02_02off_02', 'prison04_03Night']
for k in keys:
 a,z=p['__'+k];s=b[a:z].decode();Path('translation_work/'+k+'_original.txt').write_text(s);o=[]
 for i,m in enumerate(re.finditer(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',s),1):
  prev=s[:m.start()].splitlines()[-1];d=json.loads(prev[9:]) if prev.startswith('@@message{') else {};o.append(f'{i:02} [{d.get("label","")}] {d.get("voiceFile","")}\n'+m[0].replace('\t',''))
 Path('translation_work/'+k+'_blocks.txt').write_text('\n\n'.join(o));print(k,len(o))
 for suffix in ['_CTRL']:
  ck='__'+k+suffix
  if ck in p:
   a,z=p[ck];cs=b[a:z].decode();Path('translation_work/'+k+suffix+'_original.txt').write_text(cs)
