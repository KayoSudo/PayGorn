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
P='__rockwell03_03dianapalace'
ctrls=['01','02','03','04','04_sub_cr5','05','06','06_sub01_ethan','07','07_a','07_b','08','08_sub','09','09_a01','09_b01','09_b01_a01','09_b01_b01','09_b01_b02','10','10_sub_ethan','11','11_sub_ethan','12','12_CTRL_SUB','12_CTRL_SUB02','12_dice','12_dice_sub','12_badend01','12_badend01_sub','12_badend02','12_badend03']
print('===== CONTROLLERS: keys present:', [c for c in ctrls if P+c+'_CTRL' in points])
for c in ctrls:
 k=P+c+'_CTRL'
 if k in points: print(c+'_CTRL =>', cmds(k))
print('===== keys with dianapalace in points:')
print(sorted(k for k in points if 'dianapalace' in k))
print('===== BODY EVENTS text sections')
text=['01','02','03','04','04_MemPart','04_sub_cr5','05','06','06_sub01_ethan','07_a','07_b','08','08_sub','09','09_a01','09_b01','09_b01_a01','09_b01_b01','09_b01_b02','10','10_sub_ethan','11','11_MemPart','11_sub_ethan','12','12_badend01','12_badend01_sub','12_badend02','12_badend03','12_badend03_MemPart']
for c in text:
 print(c, body(P+c))
