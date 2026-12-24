import json,re
from pathlib import Path
import UnityPy
def load_text(path):
    env=UnityPy.load(str(path)); obj=next(o for o in env.objects if o.type.name=='TextAsset'); return obj.read().m_Script
orig=load_text(Path('originals')/'scriptdatas').encode('utf8')
points=json.loads(load_text(Path('originals')/'scriptpoints'))
def section(key):
    a,z=points[key]; return orig[a:z].decode('utf8')
pat=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
callpat=re.compile(r'@@call\{"clearAfter":(true|false),"id":"([^"]+)"\}')
def meta_before(s,m):
    prev=s[:m.start()].splitlines()[-1] if m.start() else ''
    return json.loads(prev[9:]) if prev.startswith('@@message{') else {}
# per-text-section stats
stats={}
for k in sorted(points):
    if 'divan' not in k and 'prison99' not in k: continue
    if k.endswith('_CTRL'): continue
    src=section(k)
    ms=list(pat.finditer(src))
    voiced=0
    for m in ms:
        if meta_before(src,m).get('voiceFile'): voiced+=1
    stats[k]={'blocks':len(ms),'voiced':voiced}
# controller edges
edges={}  # ctrl -> list of (clearAfter, target)
for k in sorted(points):
    if not k.endswith('_CTRL'): continue
    if 'divan' not in k and 'prison99' not in k: continue
    src=section(k)
    edges[k]=[(c=='true',t) for c,t in callpat.findall(src)]
# walk reachable from divan00_start_CTRL following all edges
seen=set(); stack=['__divan00_start_CTRL']
reach_ctrl=[]
while stack:
    k=stack.pop()
    if k in seen: continue
    seen.add(k); reach_ctrl.append(k)
    for ca,t in edges.get(k,[]):
        if t not in seen: stack.append(t)
reach_text={t for k in reach_ctrl for ca,t in edges.get(k,[]) if not t.endswith('_CTRL')}
# also MemParts called from text sections within reachable set (iterate)
changed=True
while changed:
    changed=False
    for t in list(reach_text):
        if t not in points: continue
        for ca,tg in callpat.findall(section(t)):
            if tg not in reach_text and tg in points and not tg.endswith('_CTRL'):
                reach_text.add(tg); changed=True
all_divan_text={k for k in stats if 'divan' in k}
print('reachable CTRLs:',len([k for k in reach_ctrl if k in edges]))
print('reachable TEXT:',len(reach_text & all_divan_text))
print('unreachable divan TEXT:',sorted(all_divan_text-reach_text)[:20],'... total',len(all_divan_text-reach_text))
tb=sum(stats[k]['blocks'] for k in reach_text if k in stats)
vb=sum(stats[k]['voiced'] for k in reach_text if k in stats)
print('reachable blocks:',tb,'voiced:',vb)
print('prison99_clear blocks:',stats.get('__prison99_clear'))
# primary linear order: follow first clearAfter:true edge
order=[]; cur='__divan00_start_CTRL'; guard=0; vis=set()
while cur and cur in edges and cur not in vis and guard<2000:
    vis.add(cur); guard+=1
    es=edges[cur]
    scenes=[t for ca,t in es if not ca and not t.endswith('_CTRL')]
    if scenes and scenes[0] in stats: order.append(scenes[0])
    nxt=[t for ca,t in es if ca]
    if not nxt: break
    cur=nxt[0]
    if cur.endswith('_CTRL'): continue
    if cur in stats and cur not in order: order.append(cur)
    cand=cur+'_CTRL'
    cur=cand if cand in edges else None
print('primary path text sections:',len(order),'blocks:',sum(stats[k]['blocks'] for k in order))
cum=0
for i,k in enumerate(order[:30]):
    cum+=stats[k]['blocks']
    print(i+1,k,stats[k]['blocks'],'cum',cum)
json.dump({'stats':stats,'edges':{k:[list(e) for e in v] for k,v in edges.items()},'reachable_text':sorted(reach_text),'primary_order':order},open('translation_work/divan_inventory.json','w'),ensure_ascii=False,indent=1)
print('written divan_inventory.json')
