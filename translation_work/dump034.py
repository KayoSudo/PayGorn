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
P='__rockwell03_03dianapalace'
keys=sorted(k for k in points if k.startswith(P) and k[2:].split('dianapalace',1)[1][:2] in ('13','14','15','16','17','18','19','20','21','22'))
print('KEYS:',keys)
print('===== CONTROLLERS')
for k in keys:
 if k.endswith('_CTRL') or '_CTRL_SUB' in k:
  print(k,'=>',cmds(k))
print('===== TEXT SECTIONS (blocks, body)')
tot=0
for k in keys:
 if k.endswith('_CTRL') or '_CTRL_SUB' in k: continue
 nb=nblocks(k); tot+=nb
 print(k[2:], nb, body(k))
print('TOTAL BLOCKS 13-22',tot)
print('===== rockwell04 first keys')
for k in sorted(k for k in points if k.startswith('__rockwell04'))[:12]:
 print(k, nblocks(k) if "_CTRL" not in k else cmds(k))
