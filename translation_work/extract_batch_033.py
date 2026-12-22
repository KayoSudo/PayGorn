import json, re
from pathlib import Path
import UnityPy
def load_text(path):
    env=UnityPy.load(str(path)); obj=next(o for o in env.objects if o.type.name=='TextAsset'); return obj.read().m_Script
orig=load_text(Path('originals')/'scriptdatas').encode('utf8')
points=json.loads(load_text(Path('originals')/'scriptpoints'))
pattern=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def meta_before(s,m):
    prev=s[:m.start()].splitlines()[-1] if m.start() else ''
    return json.loads(prev[9:]) if prev.startswith('@@message{') else {}
def section(key):
    a,z=points[key]; return orig[a:z].decode('utf8')
TEXT33=['rockwell03_03dianapalace01','rockwell03_03dianapalace02','rockwell03_03dianapalace03','rockwell03_03dianapalace04_MemPart','rockwell03_03dianapalace04_sub_cr5','rockwell03_03dianapalace05','rockwell03_03dianapalace06','rockwell03_03dianapalace06_sub01_ethan','rockwell03_03dianapalace07_a','rockwell03_03dianapalace07_b','rockwell03_03dianapalace08','rockwell03_03dianapalace08_sub','rockwell03_03dianapalace09','rockwell03_03dianapalace09_a01','rockwell03_03dianapalace09_b01','rockwell03_03dianapalace09_b01_a01','rockwell03_03dianapalace09_b01_b01','rockwell03_03dianapalace09_b01_b02','rockwell03_03dianapalace10','rockwell03_03dianapalace10_sub_ethan','rockwell03_03dianapalace11','rockwell03_03dianapalace11_MemPart','rockwell03_03dianapalace11_sub_ethan','rockwell03_03dianapalace12','rockwell03_03dianapalace12_badend01','rockwell03_03dianapalace12_badend01_sub','rockwell03_03dianapalace12_badend02','rockwell03_03dianapalace12_badend03','rockwell03_03dianapalace12_badend03_MemPart']
total=0
for stem in TEXT33:
    key='__'+stem
    src=section(key)
    Path(f'translation_work/{stem}_original.txt').write_text(src,encoding='utf-8')
    out=[]
    for i,m in enumerate(pattern.finditer(src),1):
        meta=meta_before(src,m)
        label=meta.get('label',''); voice=meta.get('voiceFile','')
        lines=[l[1:] if l.startswith('\t') else l for l in m.group(0).splitlines()]
        out.append(f"{i:02d} [{label}] {voice}\n"+'\n'.join(lines))
    Path(f'translation_work/{stem}_blocks.txt').write_text('\n\n'.join(out)+'\n',encoding='utf-8')
    Path(f'translation_work/{stem}_cmds.txt').write_text('\n'.join(l for l in src.splitlines() if not l.startswith('\t')),encoding='utf-8')
    total+=len(out)
    print(stem,len(out))
print('TOTAL BLOCKS',total)
# controllers
ctrls=sorted(k for k in points if 'rockwell' in k and k.endswith('_CTRL'))
for k in ctrls:
    Path(f"translation_work/{k[2:]}_original.txt").write_text(section(k),encoding='utf-8')
print('CTRLS',len(ctrls))
# host scenes (0-block) originals too
for stem in ['rockwell03_03dianapalace04','rockwell03_03dianapalace11','rockwell03_03dianapalace12_badend03']:
    Path(f'translation_work/{stem}_original.txt').write_text(section('__'+stem),encoding='utf-8')
print('done')
