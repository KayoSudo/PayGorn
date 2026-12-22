from pathlib import Path
import json,re,sys
p=json.loads(Path('lucky_dog_extracted/scriptpoints_original.json').read_text());b=Path('lucky_dog_extracted/scriptdatas_original.txt').read_bytes()
keys=[n[2:] for n in sorted(p) if n.startswith('__as02_luchino')]
for k in keys:
    a,z=p['__'+k];s=b[a:z].decode()
    ms=list(re.finditer(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*',s))
    Path('translation_work/'+k+'_original.txt').write_text(s)
    if not ms:
        continue
    o=[]
    for i,m in enumerate(ms,1):
        prev=s[:m.start()].splitlines()[-1] if m.start() else ''
        d=json.loads(prev[9:]) if prev.startswith('@@message{') else {}
        o.append('%02d [%s] %s\n%s'%(i,d.get('label',''),d.get('voiceFile',''),m[0].replace('\t','')))
    Path('translation_work/'+k+'_blocks.txt').write_text('\n\n'.join(o))
    out=[];nb=0
    for line in s.splitlines():
        if line.startswith('\t'):
            nb+=1
        elif line.startswith('@@') and not line.startswith('@@message'):
            out.append('%d: %s'%(nb,line))
    Path('translation_work/'+k+'_cmds.txt').write_text('\n'.join(out))
    print('%-42s blocks=%3d cmds=%d'%(k,len(ms),len(out)))
