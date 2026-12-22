# -*- coding: utf-8 -*-
"""Независимая проверка сборки 038: читает только готовый пакет, оригинал, 037 и *_ru_038.json."""
import json,re,sys,zipfile,csv,collections
from pathlib import Path
import UnityPy
from PIL import ImageFont
W=Path('translation_work');OUT=Path('LuckyDog_RU_patch_038')
def load(d):
    a=lambda n:next(o for o in UnityPy.load(str(Path(d)/n)).objects if o.type.name=='TextAsset').read().m_Script
    b=a('scriptdatas').encode();p=json.loads(a('scriptpoints'));return b,p,{k:b[x:y].decode('utf8') for k,(x,y) in p.items()}
ob,op,O=load('originals');_,bp,B=load('LuckyDog_RU_patch_037/package');nb,np_,N=load(OUT/'package')
assert list(op)==list(np_) or set(op)==set(np_)
# Секции в том же порядке стоят встык, файл покрыт целиком так же, как в оригинале.
assert sorted(op,key=lambda k:op[k])==sorted(np_,key=lambda k:np_[k])
gap=lambda b,p:[b[x[1]:y[0]] for x,y in zip(sorted(p.values()),sorted(p.values())[1:])]
assert gap(ob,op)==gap(nb,np_)
new={'__'+f.name[:-12]:json.loads(f.read_text()) for f in W.glob('*_ru_038.json')}
want={k for k in O if re.match(r'__as0[1-4]_',k) and re.search(r'(?m)^\t',O[k])}
assert set(new)==want,(want^set(new))
drop=lambda t:re.sub(r'"label":"[^"]*"','"label":""',t)
for k in N:
    if k not in new:assert drop(N[k])==drop(B[k]),k
    if '_CTRL' in k:assert N[k]==B[k],k
cmd=lambda t:[l for l in t.splitlines() if l.startswith('@@') and not l.startswith('@@message')]
voice=lambda t:re.findall(r'"voiceFile":"([^"]+)"',t)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
bad=[];blocks=screens=0
for k,tr in new.items():
    assert cmd(O[k])==cmd(N[k]),k
    assert voice(O[k])==voice(N[k]),k
    blocks+=len(tr)
    v=False
    for m in re.finditer(r'(?m)^(.*)\n((?:\t[^\n]*\n?)+)',N[k]):
        screens+=1;v=bool(re.search(r'"voiceFile":"[^"]',m[1]));ls=[x.strip() for x in m[2].splitlines()]
        lim=(900,900,700) if v else (570,570,570)
        if len(ls)>3 or any(font.getlength(x)>w+.5 for x,w in zip(ls,lim)):bad.append((k,ls))
        if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]|[─━]|\ufffd',m[2]):bad.append((k,ls))
assert not bad,bad[:5]
with zipfile.ZipFile('LuckyDog_RU_patch_038.zip') as z:
    assert z.testzip() is None
    for n in ('scriptdatas','scriptpoints'):assert z.read('package/'+n)==(OUT/'package'/n).read_bytes()
print('OK: секций',len(new),'блоков',blocks,'экранов',screens,'из',len(N),'секций пакета')
