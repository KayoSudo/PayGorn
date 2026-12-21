from pathlib import Path
import json,re
p=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text())
b=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
keys=[n[2:] for n in sorted(p) if n.startswith('__prison05')]
for k in keys:
    a,z=p['__'+k];s=b[a:z].decode()
    lines=s.splitlines();nb=0;out=[];prev=''
    for line in lines:
        if line.startswith('\t'):
            if not prev.startswith('\t'): nb+=1
        elif line.startswith('@@') and not line.startswith('@@message'):
            out.append((nb,line[:120]))
        elif line.startswith('//') and ('→' in line or '選択肢' in line or '条件分岐' in line):
            out.append((nb,'CMT '+line[:90]))
        prev=line
    print('='*8,k,'blocks=%d'%nb)
    for nb2,l in out: print('   %3d %s'%(nb2,l))
