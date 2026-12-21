"""Usage: python extract_scenario.py SOURCE_DIRECTORY OUTPUT_DIRECTORY
Requires: pip install UnityPy
Extracts original scripts and a draft translation table; does not modify game files.
"""
import sys,json,re,csv,hashlib
from pathlib import Path
from collections import Counter
import UnityPy
src=Path(sys.argv[1]); dst=Path(sys.argv[2]);dst.mkdir(parents=True,exist_ok=True)
def extract(name):
 env=UnityPy.load(str(src/name))
 texts=[o for o in env.objects if o.type.name=='TextAsset']
 assert len(texts)==1
 # Read the serialized string payload as bytes, avoiding newline changes.
 raw=texts[0].get_raw_data()
 import struct
 n=struct.unpack_from('<I',raw,0)[0];off=(4+n+3)&~3
 size=struct.unpack_from('<I',raw,off)[0]
 return raw[off+4:off+4+size]
b=extract('scriptdatas');praw=extract('scriptpoints');s=b.decode('utf8');p=json.loads(praw)
(dst/'scriptdatas_original.txt').write_bytes(b)
(dst/'scriptpoints_original.json').write_bytes(praw)
headers=list(re.finditer(rb'^(__[^\r\n]+)\n',b,re.M));assert len(headers)==len(p)
rows=[];scene_rows=[];messages=0;choices=0;names=Counter();command_errors=[]
for h in headers:
 key=h[1].decode();start,end=p[key]
 assert start==h.end()
 assert end==b.find(b'\n__\n',start)
 scene=b[start:end].decode('utf8');lines=scene.splitlines();first_line=b[:start].count(b'\n')+1
 scene_rows.append([key,start,end,len(scene)])
 if key=='__prison00_prologue01':(dst/'prologue_original.txt').write_text(scene,encoding='utf8',newline='')
 i=0;pending={}
 while i<len(lines):
  l=lines[i]
  if l.startswith('@@message'):
   try:pending=json.loads(l[l.index('{'):])
   except Exception:pending={};command_errors.append([key,i+1])
   if pending.get('label'):names[pending['label']]+=1
  elif l.startswith('@@selectlabel'):
   d=json.loads(l[l.index('{'):]);choices+=1
   rows.append([f'{key}:L{i+1}:choice',key,i+1,first_line+i,'choice','','',d.get('label',''),'',l]);pending={}
  elif l.startswith('\t'):
   first=i;block=[]
   while i<len(lines) and lines[i].startswith('\t'):
    block.append(lines[i][1:]);i+=1
   messages+=1
   rows.append([f'{key}:L{first+1}:text',key,first+1,first_line+first,'text',pending.get('label',''),pending.get('voiceFile',''),'\n'.join(block),'',''])
   pending={};continue
  else:pending={}
  i+=1
with (dst/'translation_draft.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['id','scene','scene_line','source_line','kind','speaker_ja','voice','source_ja','translation_ru','source_command']);w.writerows(rows)
with (dst/'scene_index.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['scene','byte_start','byte_end','characters']);w.writerows(scene_rows)
stats={'scene_entries':len(p),'utf8_bytes':len(b),'characters_with_commands':len(s),'source_lines':len(s.splitlines()),'text_lines':sum(l.startswith('\t') for l in s.splitlines()),'contiguous_text_blocks':messages,'choice_labels':choices,'translation_rows':len(rows),'dialogue_characters_including_linebreaks':sum(len(r[7]) for r in rows if r[4]=='text'),'message_commands':s.count('@@message{'),'command_parse_errors':command_errors,'source_sha256':hashlib.sha256(b).hexdigest(),'all_scene_boundaries_verified':True}
(dst/'statistics.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2));print(json.dumps(stats,ensure_ascii=False,indent=2));print('SPEAKERS',names.most_common(20))
