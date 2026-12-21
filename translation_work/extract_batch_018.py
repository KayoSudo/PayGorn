from pathlib import Path
import json,re
p=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text());b=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
keys=['prison03_02PM01_intro11', 'prison03_02PM01_intro12', 'prison03_02PM01_intro12_MemPart', 'prison03_02PM02_cellblock_hallman_ep01_01', 'prison03_02PM02_cellblock_hallman_ep01_02', 'prison03_02PM03_woodwork_ep01']
for k in keys:
 a,z=p['__'+k];s=b[a:z].decode();Path('translation_work/'+k+'_original.txt').write_text(s);o=[]
 for i,m in enumerate(re.finditer(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',s),1):
  prev=s[:m.start()].splitlines()[-1];d=json.loads(prev[9:]) if prev.startswith('@@message{') else {};o.append(f'{i:02} [{d.get("label","")}] {d.get("voiceFile","")}\n'+m[0].replace('\t',''))
 Path('translation_work/'+k+'_blocks.txt').write_text('\n\n'.join(o));print(k,len(o))
 for suffix in ['_CTRL']:
  ck='__'+k+suffix
  if ck in p:
   a,z=p[ck];cs=b[a:z].decode();Path('translation_work/'+k+suffix+'_original.txt').write_text(cs)
