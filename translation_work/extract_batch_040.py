import json,re
from pathlib import Path
import UnityPy

def load_text(path):
    env=UnityPy.load(str(path))
    obj=next(o for o in env.objects if o.type.name=='TextAsset')
    return obj.read().m_Script

orig=load_text(Path('originals')/'scriptdatas').encode('utf8')
points=json.loads(load_text(Path('originals')/'scriptpoints'))
def section(key):
    a,z=points[key]; return orig[a:z].decode('utf8')

g=json.load(open('translation_work/divan_graph.json'))
reach=[s for s in g['bfs_order'] if s in points]
dtext=[s for s in reach if 'divan' in s and not s.endswith('_CTRL')]
dctrl=[s for s in reach if 'divan' in s and s.endswith('_CTRL')]
print('TEXT sections:',len(dtext),'CTRL:',len(dctrl))
pat=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
def meta_before(s,m):
    prev=s[:m.start()].splitlines()[-1] if m.start() else ''
    return json.loads(prev[9:]) if prev.startswith('@@message{') else {}

out=Path('translation_work'); total=0
for k in dtext:
    src=section(k)
    stem=k[2:] if k.startswith('__') else k
    (out/(stem+'_original.txt')).write_text(src,encoding='utf8')
    ms=list(pat.finditer(src))
    blocks=[]
    for i,m in enumerate(ms,1):
        meta=meta_before(src,m)
        t=m.group(0).strip('\n')
        lines=t.split('\n')
        # remove leading tabs
        lines=[l[1:] if l.startswith('\t') else l for l in lines]
        blocks.append({'n':i,'label':meta.get('label',''),'voice':meta.get('voiceFile',''),'text':'\n'.join(lines)})
    (out/(stem+'_blocks.json')).write_text(json.dumps(blocks,ensure_ascii=False,indent=1),encoding='utf8')
    # cmds: non-text lines
    cmds=[l for l in src.splitlines() if not l.startswith('\t')]
    (out/(stem+'_cmds.txt')).write_text('\n'.join(cmds),encoding='utf8')
    total+=len(ms)
print('total blocks extracted:',total)
for k in dctrl:
    stem=k[2:]
    (out/(stem+'_original.txt')).write_text(section(k),encoding='utf8')
# prison99_clear
for k in ['__prison99_clear','__prison99_clear_CTRL']:
    if k in points:
        stem=k[2:]
        (out/(stem+'_original.txt')).write_text(section(k),encoding='utf8')
        if not k.endswith('_CTRL'):
            src=section(k); ms=list(pat.finditer(src))
            blocks=[]
            for i,m in enumerate(ms,1):
                meta=meta_before(src,m)
                lines=[l[1:] if l.startswith('\t') else l for l in m.group(0).strip('\n').split('\n')]
                blocks.append({'n':i,'label':meta.get('label',''),'voice':meta.get('voiceFile',''),'text':'\n'.join(lines)})
            (out/(stem+'_blocks.json')).write_text(json.dumps(blocks,ensure_ascii=False,indent=1),encoding='utf8')
print('done')
