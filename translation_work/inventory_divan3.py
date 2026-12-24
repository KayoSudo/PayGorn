import json,re
from pathlib import Path
import UnityPy
def load_text(path):
    env=UnityPy.load(str(path)); obj=next(o for o in env.objects if o.type.name=='TextAsset'); return obj.read().m_Script
orig=load_text(Path('originals')/'scriptdatas').encode('utf8')
points=json.loads(load_text(Path('originals')/'scriptpoints'))
def section(key):
    a,z=points[key]; return orig[a:z].decode('utf8')
def parse_cmds(src):
    out=[]
    for l in src.splitlines():
        l=l.strip()
        if l.startswith('@@'):
            m=re.match(r'@@(\w+)\{(.*)\}$',l)
            if not m: continue
            try:
                out.append((m.group(1),json.loads('{'+m.group(2)+'}')))
            except Exception:
                out.append((m.group(1),{}))
    return out
edges={}
for k in sorted(points):
    if 'divan' not in k and 'prison99' not in k: continue
    es=[]
    for cmd,p in parse_cmds(section(k)):
        if cmd=='call': es.append(('call:'+str(p.get('clearAfter')).lower(),p.get('id','')))
        elif cmd=='selectlabel': es.append(('sel:'+str(p.get('label','')),p.get('call','')))
        elif cmd=='if': es.append(('if:'+str(p.get('cond','')),p.get('call','') or p.get('id','')))
    edges[k]=es
from collections import deque
def walk(start):
    dq=deque([start]); seen={start}; order=[start]
    while dq:
        k=dq.popleft()
        for ty,t in edges.get(k,[]):
            if t and t not in seen:
                seen.add(t); order.append(t); dq.append(t)
    return seen,order
seen,order=walk('__divan00_start_CTRL')
dtext={k for k in edges if 'divan' in k and not k.endswith('_CTRL')}
inv=json.load(open('translation_work/divan_inventory.json')); stats=inv['stats']
print('reachable total:',len(seen),'divan TEXT reachable:',len(seen&dtext),'of',len(dtext))
print('unreachable divan TEXT:',len(dtext-seen),sorted(dtext-seen)[:15])
tb=sum(stats[k]['blocks'] for k in seen&dtext if k in stats); vb=sum(stats[k]['voiced'] for k in seen&dtext if k in stats)
print('reachable blocks:',tb,'voiced:',vb)
leaks=[(k,t) for k in seen for ty,t in edges.get(k,[]) if 'divan' not in t and not k.endswith('_CTRL')==False]
print('edges to non-divan from reachable CTRLs:',sorted({t for k in seen if k.endswith('_CTRL') for ty,t in edges.get(k,[]) if 'divan' not in t}))
btext=[k for k in order if k in dtext]
print('BFS text:',len(btext),'blocks:',sum(stats[k]['blocks'] for k in btext))
cum=0
for i in list(range(0,len(btext),25)):
    for j,k in enumerate(btext[i:i+25], start=i+1):
        cum+=stats[k]['blocks']
    print(f' milestone {i+25 if i+25<len(btext) else len(btext)}: {btext[min(i+24,len(btext)-1)][2:]} cum={cum}')
json.dump({'edges':{k:[list(e) for e in v] for k,v in edges.items()},'bfs_order':order,'reachable':sorted(seen)},open('translation_work/divan_graph.json','w'),ensure_ascii=False,indent=1)
print('written divan_graph.json')
