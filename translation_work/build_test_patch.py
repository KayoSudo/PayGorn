"""Build test patch 001. Run from workspace root. Requires UnityPy 1.25.4."""
from pathlib import Path
import re,json,hashlib,csv,zipfile
import UnityPy
SRC=Path('repo');OUT=Path('LuckyDog_RU_test_001');MAT=OUT/'materials'
SCENE='__prison00_prologue01'
def read_script(path):
 e=UnityPy.load(str(path));o=next(o for o in e.objects if o.type.name=='TextAsset');return o.read().m_Script
original=read_script(SRC/'scriptdatas');original_b=original.encode('utf8');points=json.loads(read_script(SRC/'scriptpoints'))
a,z=points[SCENE];old=original_b[a:z].decode('utf8')
pattern=re.compile(r'(?m)^\t[^\n]*(?:\n\t[^\n]*)*')
blocks=list(pattern.finditer(old));translations=json.loads(Path('translation_work/prologue01_ru.json').read_text())
assert len(blocks)==len(translations)==25
for m,t in zip(blocks,translations):
 assert len(m[0].splitlines())==len(t.splitlines())
 assert not any(l.startswith(('@@','__')) for l in t.splitlines())
it=iter(translations)
new=pattern.sub(lambda m:'\n'.join('\t'+l for l in next(it).splitlines()),old)
assert [l for l in old.splitlines() if not l.startswith('\t')]==[l for l in new.splitlines() if not l.startswith('\t')]
assert len(new.splitlines())==len(old.splitlines())
new_b=original_b[:a]+new.encode('utf8')+original_b[z:]
new_points={}
for m in re.finditer(rb'^(__[^\r\n]+)\n',new_b,re.M):
 end=new_b.find(b'\n__\n',m.end());assert end>=0
 key=m[1].decode();assert key not in new_points
 new_points[key]=[m.end(),end]
assert set(new_points)==set(points)
for key,(sa,sz) in new_points.items():
 text=new_b[sa:sz].decode('utf8');oa,oz=points[key]
 if key!=SCENE:assert new_b[sa:sz]==original_b[oa:oz]
 else:assert text==new
# Preserve original JSON key order when serializing.
new_points={k:new_points[k] for k in points}
for name,text in [('scriptdatas',new_b.decode('utf8')),('scriptpoints',json.dumps(new_points,separators=(',',':'),ensure_ascii=False))]:
 env=UnityPy.load(str(SRC/name));before_containers=list(env.container)
 obj=next(o for o in env.objects if o.type.name=='TextAsset');d=obj.read();d.m_Script=text;d.save()
 path=OUT/'package'/name;path.write_bytes(env.file.save(packer='lz4'))
 check=UnityPy.load(str(path));assert list(check.container)==before_containers
 assert {o.path_id:o.type.name for o in env.objects}=={o.path_id:o.type.name for o in check.objects}
 assert read_script(path)==text
 # Non-TextAsset object content unchanged (AssetBundle metadata).
 old_objects={o.path_id:o for o in UnityPy.load(str(SRC/name)).objects}
 for o in check.objects:
  if o.type.name!='TextAsset':assert o.get_raw_data()==old_objects[o.path_id].get_raw_data()
(MAT/'prologue01_ru_script.txt').write_text(new,encoding='utf8',newline='')
(MAT/'prologue01_ja_script.txt').write_text(old,encoding='utf8',newline='')
with (MAT/'prologue01_translation.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['block','source_ja','translation_ru'])
 for i,(m,t) in enumerate(zip(blocks,translations),1):w.writerow([i,'\n'.join(l[1:] for l in m[0].splitlines()),t])
report={'patch':'001','scene':SCENE,'translated_blocks':25,'scene_count':len(points),'untouched_scenes_verified':len(points)-1,'scene_commands_unchanged':True,'scene_line_count_unchanged':True,'all_utf8_byte_ranges_verified':True,'bundle_roundtrip_verified':True,'non_text_objects_unchanged':True,'game_runtime_tested':False,'original_payload_bytes':len(original_b),'patched_payload_bytes':len(new_b),'sha256':{}}
for name in ['scriptdatas','scriptpoints']:
 report['sha256'][name]={'original':hashlib.sha256((SRC/name).read_bytes()).hexdigest(),'patched':hashlib.sha256((OUT/'package'/name).read_bytes()).hexdigest()}
(OUT/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,indent=2))
# Reading edition without script commands.
md='# Lucky Dog + bad egg\n## Пролог — сцена 1\n\nРабочий перевод с японского. Тестовая редакция 001.\n\n'
for t in translations:md+=t.replace('\n',' ')+'\n\n'
Path('LuckyDog_Prologue_01_RU.md').write_text(md,encoding='utf8')
