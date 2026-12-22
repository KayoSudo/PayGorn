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
TEXT36=['rockwell05_01casablanca01', 'rockwell05_01casablanca02', 'rockwell05_01casablanca03', 'rockwell05_01casablanca04', 'rockwell05_02baksi01', 'rockwell05_02baksi02', 'rockwell05_02baksi02_MemPart', 'rockwell05_02baksi03', 'rockwell05_02baksi04', 'rockwell05_02baksi05', 'rockwell05_03gdhq01', 'rockwell05_03gdhq02', 'rockwell05_03gdhq03', 'rockwell05_03gdhq04', 'rockwell05_03gdhq05', 'rockwell05_03gdhq06', 'rockwell05_03gdhq07', 'rockwell05_03gdhq08', 'rockwell05_03gdhq08_MemPart', 'rockwell05_03gdhq09', 'rockwell05_04canal01', 'rockwell05_04canal01_A_MemPart', 'rockwell05_04canal01_B_MemPart', 'rockwell05_04canal02', 'rockwell05_04canal03', 'rockwell05_04canal04', 'rockwell05_04canal04_normalend', 'rockwell05_04canal04_normalend_MemPart']
total=0
for stem in TEXT36:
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
for stem in ['rockwell05_01casablanca01']:
    Path(f'translation_work/{stem}_original.txt').write_text(section('__'+stem),encoding='utf-8')
print('done')
