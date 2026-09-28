# From lines where image tokens == transcription tokens, fit ink-left spacing model and build glyph templates
import json,numpy as np
from PIL import Image
from lp import *
from ocr import C,bands,tokens,xrange_
P=pages()
exact=[]  # (img, yc, chars, toks)
for p in range(73):
    im=img_of(p); comps=C[str(im)]; B=bands(comps); T=tlines(P[p]); xr=xrange_(comps)
    for y,l in zip(B,T):
        tk=tokens(comps,y,xr)
        if ''.join(t['k'] for t in tk)==''.join('R' if ch in IDX else ch for ch in l) and all(ch in IDX or ch in '-.' for ch in l):
            exact.append((im,float(y),l,tk))
print('exact lines',len(exact))
syms=sorted(set(''.join(e[2] for e in exact)))
ix={c:i for i,c in enumerate(syms)}; n=len(syms)
rows=[];rhs=[]
for im,y,l,tk in exact:
    for i in range(1,len(l)):
        r=np.zeros(2*n); r[ix[l[i-1]]]+=1; r[n+ix[l[i]]]+=1; r[n+ix[l[i-1]]]-=1
        rows.append(r); rhs.append(tk[i]['x0']-tk[i-1]['x0'])
A=np.array(rows); b=np.array(rhs)
A=np.vstack([A,np.r_[np.zeros(n),np.ones(n)]]); b=np.r_[b,0]  # sum lsb=0
sol=np.linalg.lstsq(A,b,rcond=None)[0]; e=A@sol-b
print('pair-distance rms px %.2f  p99 %.1f max %.1f'%(np.sqrt((e[:-1]**2).mean()),np.percentile(abs(e[:-1]),99),abs(e[:-1]).max()))
adv={c:float(sol[ix[c]]) for c in syms}; lsb={c:float(sol[n+ix[c]]) for c in syms}
# templates: crop anchored at ink-left, 100 wide, yc-64..yc+64
tpl={};cnt={}
imgs={}
for im,y,l,tk in exact:
    if im not in imgs: imgs[im]=1-np.asarray(Image.open(f'img/{im:02d}.jpg').convert('L')).astype(np.float32)/255
    a=imgs[im]; yc=int(round(y))
    for ch,t in zip(l,tk):
        crop=a[yc-64:yc+64,t['x0']-6:t['x0']+100]
        if crop.shape!=(128,106): continue
        tpl.setdefault(ch,np.zeros((128,106),np.float32)); tpl[ch]+=crop; cnt[ch]=cnt.get(ch,0)+1
for ch in tpl: tpl[ch]/=cnt[ch]
np.savez('templates.npz',**{f'u{ord(c):04x}':tpl[c] for c in tpl})
json.dump(dict(adv=adv,lsb=lsb,count=cnt),open('metrics.json','w'),ensure_ascii=False)
for c in sorted(syms,key=lambda c:adv[c]): print(c,'adv %.1f lsb %.1f n %d'%(adv[c],lsb[c],cnt.get(c,0)))
