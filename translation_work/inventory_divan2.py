import json,re
from pathlib import Path
import UnityPy
def load_text(path):
    env=UnityPy.load(str(path)); obj=next(o for o in env.objects if o.type.name=='TextAsset'); return obj.read().m_Script
orig=load_text(Path('originals')/'scriptdatas').encode('utf8')
points=json.loads(load_text(Path('originals')/'scriptpoints'))
def section(key):
    a,z=points[key]; return orig[a:z].decode('utf8')
callpat=re.compile(r'@@call\{"clearAfter":(true|false),"id":"([^"]+)"\}')
# unified edges for divan/prison99 keys
edges={}
for k in sorted(points):
    if 'divan' not in k and 'prison99' not in k: continue
    edges[k]=[t for ca,t in callpat.findall(section(k))]
def walk(start):
    seen=set(); stack=[start]; order=[]
    while stack:
        k=stack.pop()
        if k in seen: continue
        seen.add(k); order.append(k)
        for t in edges.get(k,[]):
            if t not in seen: stack.append(t)
    return seen,order
seen,order=walk('__divan00_start_CTRL')
dtext={k for k in edges if 'divan' in k and not k.endswith('_CTRL')}
print('reachable from divan00_start (unified):',len(seen))
print('divan TEXT reachable:',len(seen&dtext),'of',len(dtext))
print('unreachable divan TEXT:',len(dtext-seen), sorted(dtext-seen)[:10])
seen99,_=walk('__prison99_clear_CTRL')
print('prison99_clear walk:',sorted(seen99))
inv=json.load(open('translation_work/divan_inventory.json'))
stats=inv['stats']
tb=sum(stats[k]['blocks'] for k in seen&dtext if k in stats)
vb=sum(stats[k]['voiced'] for k in seen&dtext if k in stats)
print('reachable divan blocks:',tb,'voiced:',vb)
# BFS order from start following edges in order (queue) for a sane linear-ish order
from collections import deque
dq=deque(['__divan00_start_CTRL']); bseen=['__divan00_start_CTRL']; sset={'__divan00_start_CTRL'}
while dq:
    k=dq.popleft()
    for t in edges.get(k,[]):
        if t not in sset:
            sset.add(t); bseen.append(t); dq.append(t)
btext=[k for k in bseen if k in dtext]
print('BFS text order first 40:')
cum=0
for i,k in enumerate(btext[:40]):
    cum+=stats[k]['blocks']
    print(i+1,k[2:],stats[k]['blocks'],'cum',cum)
json.dump({'edges':edges,'bfs_order':bseen,'reachable':sorted(seen)},open('translation_work/divan_graph.json','w'),ensure_ascii=False,indent=1)
print('written divan_graph.json; BFS text total',len(btext),'blocks',sum(stats[k]['blocks'] for k in btext))
