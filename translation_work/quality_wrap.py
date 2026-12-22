# -*- coding: utf-8 -*-
"""Литературный исходник эпилогов (translation_work/after_ru/*.txt) -> JSON сборки.

Формат исходника: '#<сцена>' открывает сцену, далее строка на блок: '<номер> <текст>'.
Кавычки «» вокруг реплик ставит конвертер (по плашке говорящего в исходнике),
внутренние кавычки пишутся как "…": в реплике станут „…“, в повествовании «…».
Озвученная реплика никогда не делится; если она не помещается в 3 строки - ошибка,
а не молчаливое сокращение. Неозвученный текст делится на экраны по предложениям."""
import re
from functools import lru_cache
from PIL import ImageFont
FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',24)
@lru_cache(None)
def px(s):return FONT.getlength(s)
SHORT=re.compile(r'^[«„(—]*(?:[А-Яа-яЁёA-Za-z]{1,2}|без|для|под|над|при|про|изо|обо|или|что|как|где)$',re.I)
def quotes(t,o,c):
    if t.count('"')%2:raise ValueError('непарная кавычка: '+t)
    n=[0]
    def f(m):n[0]+=1;return o if n[0]%2 else c
    return re.sub('"',f,t)
def finish(text,speech):
    t=re.sub(r'\s+',' ',text.strip()).replace('...','…')
    t=quotes(t,'„','“') if speech else quotes(t,'«','»')
    if speech:
        if t.endswith('.') and not t.endswith('..'):t='«'+t[:-1]+'».'
        else:t='«'+t+'»'
    return t
def words(t):
    w=t.split(' ');out=[]
    for x in w:
        if x in('—','–') and out:out[-1]+=' '+x      # тире не начинает строку
        else:out.append(x)
    return out
def cost_break(w):
    a=w.split(' ')[-1]
    if SHORT.match(a):return 25000
    if re.search(r'[.!?…]["»“)]*$',w):return -4500
    if re.search(r'[,;:—]["»“)]*$',w):return -1500
    return 0
def lines(ws,widths,chars=None):
    """Разбивка на len(widths) строк или меньше с минимальной рваностью."""
    n=len(ws)
    for k in range(1,len(widths)+1):
        total=px(' '.join(ws));goal=total/k
        if goal>max(widths[:k]):continue
        best={(0,0):(0,None)}
        for l in range(k):
            for i in range(n):
                if (l,i) not in best:continue
                c0=best[(l,i)][0]
                for j in range(i+1,n+1):
                    s=' '.join(ws[i:j]);w=px(s)
                    if w>widths[l] or (chars and len(s)>chars):break
                    if l==k-1 and j<n:continue
                    c=c0+(w-goal)**2/4+(cost_break(ws[j-1]) if j<n else 0)
                    if j-i==1 and k>1 and len(s)<4:c+=15000
                    if (l+1,j) not in best or c<best[(l+1,j)][0]:best[(l+1,j)]=(c,i)
        if (k,n) in best:
            r=[];j=n
            for l in range(k,0,-1):
                i=best[(l,j)][1];r.append(' '.join(ws[i:j]));j=i
            return r[::-1]
    return None
def voiced(t):
    ws=words(t)
    for prof in((560,),(640,640),(700,700,660),(780,780,690),(900,900,700)):
        r=lines(ws,list(prof))
        if r:return ['\n'.join(r)]
    raise ValueError('озвученная реплика не помещается (%d px): %s'%(px(t),t))
def narrow(t):
    """Экраны по 1-3 строки, <=560 px и <=41 знака; границы экранов - у концов предложений."""
    ws=words(t);n=len(ws)
    one=lines(ws,[560]*3,41)
    if one:return ['\n'.join(one)]
    ends=[i for i in range(1,n) if re.search(r'[.!?…]["»“)]*$',ws[i-1])]
    soft=[i for i in range(1,n) if re.search(r'[,;:—]["»“)]*$',ws[i-1])]
    cache={}
    def fit(i,j):
        if (i,j) not in cache:cache[(i,j)]=lines(ws[i:j],[560]*3,41) if px(' '.join(ws[i:j]))<=1680 else None
        return cache[(i,j)]
    def cut(cands,pen):
        pts=[0]+cands+[n];best={0:(0,None)}
        for a in range(len(pts)):
            if pts[a] not in best:continue
            for b in range(a+1,len(pts)):
                f=fit(pts[a],pts[b])
                if not f:break
                c=best[pts[a]][0]+100+pen(pts[b])+(35 if px(' '.join(ws[pts[a]:pts[b]]))<330 else 0)
                if pts[b] not in best or c<best[pts[b]][0]:best[pts[b]]=(c,pts[a])
        if n not in best:return None
        r=[];j=n
        while j:
            i=best[j][1];r.append('\n'.join(fit(i,j)));j=i
        return r[::-1]
    E=set(ends);S=set(soft)
    pen=lambda j:0 if j==n or j in E else 45 if j in S else 160 if cost_break(ws[j-1])==0 else 400
    return cut(sorted(E|S),pen) or cut(list(range(1,n)),pen)
def render(text,speaker,is_voiced):
    t=finish(text,bool(speaker))
    return voiced(t) if is_voiced else narrow(t)
