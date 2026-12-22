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
TEXT32=['rockwell01_01ambush01','rockwell01_01ambush02','rockwell01_01ambush03','rockwell01_01ambush04','rockwell01_01ambush05','rockwell01_01ambush05_a','rockwell01_01ambush05_a_MemPart','rockwell01_01ambush05_b','rockwell01_01ambush06','rockwell01_01ambush07','rockwell01_01ambush07_a','rockwell01_01ambush07_b','rockwell01_02baksi01','rockwell01_02baksi01_a','rockwell01_02baksi01_b','rockwell01_02baksi02','rockwell01_02baksi02_a','rockwell01_02baksi02_b','rockwell01_02baksi03','rockwell01_02baksi04_MemPart','rockwell01_02baksi05_MemPart','rockwell01_02baksi06_A_MemPart','rockwell01_02baksi06_B_MemPart','rockwell02_01boi01','rockwell02_01boi02','rockwell02_01boi03','rockwell03_01intro01','rockwell03_01intro02','rockwell03_01intro02_MemPart','rockwell03_02safehouse01','rockwell03_02safehouse02','rockwell03_02safehouse03','rockwell03_02safehouse04','rockwell03_02safehouse04_a01','rockwell03_02safehouse04_a02','rockwell03_02safehouse04_a03','rockwell03_02safehouse04_a04','rockwell03_02safehouse04_b01','rockwell03_02safehouse04_b01_a01','rockwell03_02safehouse04_b01_b01','rockwell03_02safehouse04_b01_b01_a01','rockwell03_02safehouse04_b01_b01_a02','rockwell03_02safehouse04_b01_b01_a03','rockwell03_02safehouse04_b01_b01_a04','rockwell03_02safehouse04_b01_b01_b01','rockwell03_02safehouse04_b01_b01_b02','rockwell03_02safehouse05','rockwell03_02safehouse05_a','rockwell03_02safehouse05_b','rockwell03_02safehouse06','rockwell03_02safehouse06_a','rockwell03_02safehouse06_b','rockwell03_02safehouse07']
total=0
for stem in TEXT32:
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
for stem in ['rockwell01_02baksi04','rockwell01_02baksi05','rockwell01_02baksi06']:
    Path(f'translation_work/{stem}_original.txt').write_text(section('__'+stem),encoding='utf-8')
print('done')
