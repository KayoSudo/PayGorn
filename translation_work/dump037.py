import re,json
import UnityPy
from pathlib import Path
def load_text(p):
 env=UnityPy.load(str(p));o=next(x for x in env.objects if x.type.name=='TextAsset');return o.read().m_Script
orig=load_text(Path('originals/scriptdatas')).encode('utf8');points=json.loads(load_text(Path('originals/scriptpoints')))
pattern=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def get_commands(text):
 r=[]
 for line in text.splitlines():
  if not line.startswith('@@'):continue
  if '{' not in line:r.append((line[2:],{}));continue
  i=line.index('{');r.append((line[2:i],json.loads(line[i:])))
 return r
def body(k):
 a,z=points[k];t=orig[a:z].decode();ev=[]
 for m in re.finditer(r'(?m)^@@(params|if|else|endif|call|select|selectlabel)(\{[^\n]*\})?$',t):
  ev.append((len(list(pattern.finditer(t[:m.start()]))),m[1],json.loads(m[2]) if m[2] else {}))
 return ev
def cmds(k):
 a,z=points[k];return get_commands(orig[a:z].decode())
def nblocks(k):
 a,z=points[k];return len(pattern.findall(orig[a:z].decode()))
def nvoices(k):
 a,z=points[k];return len(re.findall(r'"voiceFile":"[^"]+\.mp3"',orig[a:z].decode()))
for pref in ('__rockwell06','__rockwell07','__rockwell08'):
 keys=sorted(k for k in points if k.startswith(pref))
 print(pref,'keys:',len(keys))
 for k in keys: print(' ',k)
 print('===== TEXT',pref)
 tot=tv=0
 for k in keys:
  if '_CTRL' in k: continue
  nb=nblocks(k);nv=nvoices(k);tot+=nb;tv+=nv
  print(k[2:],nb,'voiced',nv,'body',body(k))
 print(pref,'TOTAL blocks',tot,'voiced',tv)
 print('===== CONTROLLERS',pref)
 for k in keys:
  if '_CTRL' in k:
   print(k,'=>',cmds(k))
print('===== search divan/sofa/couch')
for k in sorted(points):
 if re.search(r'divan|sofa|couch',k,re.I): print(k)
print('===== all prefixes rockwell')
from collections import Counter
c=Counter()
for k in points:
 m=re.match(r'__(rockwell\d+)',k)
 if m: c[m.group(1)]+=1
print(dict(c))
