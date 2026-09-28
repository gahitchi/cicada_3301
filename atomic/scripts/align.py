# Forced alignment of every transcribed character against the page images, plus residual (untranscribed) marks.
import json,numpy as np
from PIL import Image
from lp import *
from ocr import C,bands,tokens,xrange_
M=json.load(open('metrics.json')); ADV=M['adv']
Z=np.load('templates.npz'); TPL={chr(int(k[1:],16)):Z[k] for k in Z.files}
CAND=[c for c in TPL if c in IDX or c in '-.']
def tw(c): return int(round(ADV.get(c,45)))
def mad(A,B):
    if A.shape!=B.shape or A.size==0: return 9
    return float(np.abs(A-B).mean())
def score(a,yc,x,c,nxt):
    w=tw(c)
    if c=='.':
        return mad(a[yc-64:yc+64,x-6:x+47],TPL['.'][:,:53])
    if c=='-' and nxt is None:
        t=np.zeros((128,53),np.float32); t[:,:22]=TPL['-'][:,:22]
        return mad(a[yc-64:yc+64,x-6:x+47],t)
    s=mad(a[yc-64:yc+64,x-6:x+w],TPL[c][:,:6+w] if w<=100 else TPL[c])
    if nxt in TPL:
        x2=x+w; s2=mad(a[yc-64:yc+64,x2:x2+18],TPL[nxt][:,6:24]); s=(s*(w+6)+s2*18)/(w+24)
    return s
def align_bands(Bn,Tn):
    nb,nt=len(Bn),len(Tn); INF=1e9
    D=np.full((nb+1,nt+1),INF); D[0,:]=np.arange(nt+1)*60; D[:,0]=np.arange(nb+1)*3
    bk={}
    for i in range(1,nb+1):
        for j in range(1,nt+1):
            opts=[(D[i-1,j-1]+2*abs(Bn[i-1]-Tn[j-1]),'m'),(D[i-1,j]+3,'b'),(D[i,j-1]+60,'t')]
            D[i,j],bk[i,j]=min(opts)
    i,j=nb,nt; pairs=[]
    while i>0 and j>0:
        m=bk[i,j]
        if m=='m': pairs.append((i-1,j-1)); i-=1;j-=1
        elif m=='b': i-=1
        else: j-=1
    return pairs[::-1]
def run_line(a,yc,chars,start,x,meta):
    out=[]
    for k in range(start,len(chars)):
        ch=chars[k]; nxt=chars[k+1] if k+1<len(chars) else None
        if ch not in TPL:
            out.append(dict(meta,col=k,ch=ch,x=x,status='unverified',best=None,d=None,margin=None,shift=0)); x+=tw(ch); continue
        best=min((score(a,yc,x+dx,ch,nxt),dx) for dx in range(-6,7)); shift=0
        if best[0]>0.12:
            best=min([best]+[(score(a,yc,x+dx,ch,nxt),dx) for dx in range(-70,71)]); shift=best[1]
        x+=best[1]
        alts=sorted((score(a,yc,x,c,nxt),c) for c in CAND)
        second=[s for s,c in alts if c!=ch][0]
        out.append(dict(meta,col=k,ch=ch,x=x,status='ok' if alts[0][1]==ch else 'MISMATCH',best=alts[0][1],d=round(best[0],4),margin=round(second-best[0],4),shift=shift))
        x+=tw(ch)
    return out,x
rows=[]; lines=[]; extras=[]
P=pages()
for p in range(73):
    im=img_of(p); comps=C[str(im)]; B=bands(comps); T=tlines(P[p]); xr=xrange_(comps)
    a=1-np.asarray(Image.open(f'img/{im:02d}.jpg').convert('L')).astype(np.float32)/255
    rgb=np.asarray(Image.open(f'img/{im:02d}.jpg').convert('RGB')).astype(int)
    TK=[tokens(comps,y,xr) for y in B]
    Bn=[sum(t['k']=='R' for t in tk) for tk in TK]; Tn=[sum(ch in IDX for ch in l) for l in T]
    pairs=dict((j,i) for i,j in align_bands(Bn,Tn))
    reds=[c for c in comps if c[5]>0.3*c[4] and c[3]-c[1]>150]; used=set()
    for j,l in enumerate(T):
        rec=dict(page=p,img=im,line=j,text=l,band=None)
        if j not in pairs or not TK[pairs[j]]:
            lines.append(rec); continue
        bi=pairs[j]; yc=int(round(B[bi])); tk=TK[bi]; rec['band']=bi; rec['y']=yc
        meta=dict(page=p,img=im,line=j,y=yc)
        dc=[r for r in reds if r[1]-20<yc-57 and yc+57<=r[3]+20 and r[0]<700 and tuple(r) not in used]
        chars=list(l); start=0; xmin=0; pre=[]
        if dc and chars and chars[0] in IDX:
            used.add(tuple(dc[0]))
            pre=[dict(meta,col=0,ch=chars[0],x=dc[0][0],status='dropcap',best=chars[0],d=None,margin=None,shift=0,box=dc[0][:4])]
            start=1; xmin=dc[0][2]
        first=chars[start] if start<len(chars) else 'x'
        want='R' if first in IDX else first
        st=[t['x0'] for t in tk if t['x0']>=xmin and t['k']==want][:3]+[t['x0'] for t in tk if t['x0']>=xmin][:6]
        best=None
        for x0 in dict.fromkeys(st):
            out,xe=run_line(a,yc,chars,start,x0,meta)
            ok=sum(r['status']=='ok' for r in out)
            if best is None or ok>best[0]: best=(ok,out,xe,x0)
            if ok==len(out): break
        _,out,xe,x0=best
        rows+=pre+out
        rec.update(x0=x0,x_end_pred=xe,x_end_img=tk[-1]['x1'],seq_img=''.join(t['k'] for t in tk),dropcap=bool(pre),
                   n_ok=sum(r['status']=='ok' for r in out),n=len(out))
        # residual marks: image tokens not covered by any aligned glyph
        cov=[(r['x']-3,r['x']+tw(r['ch'])+3) for r in out]
        for t in tk:
            cx=(t['x0']+t['x1'])/2
            if any(a0<=cx<=a1 for a0,a1 in cov): continue
            if dc and t['x1']<=xmin+5: continue
            sub=rgb[t['y0']:t['y1'],t['x0']:t['x1']]
            redfrac=float(((sub[:,:,0]-sub[:,:,1]>80)).mean())
            pos='before' if t['x1']<x0 else ('after' if t['x0']>=xe-3 else 'inside')
            extras.append(dict(page=p,img=im,line=j,y=yc,kind=t['k'],x0=t['x0'],x1=t['x1'],y0=t['y0'],y1=t['y1'],parts=t['n'],red=round(redfrac,3),pos=pos))
        lines.append(rec)
    print(p,end=' ',flush=True)
json.dump(rows,open('align_rows.json','w'),ensure_ascii=False)
json.dump(lines,open('align_lines.json','w'),ensure_ascii=False)
json.dump(extras,open('extras.json','w'),ensure_ascii=False)
