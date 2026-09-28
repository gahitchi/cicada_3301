import sys,json,numpy as np; sys.path.insert(0,'/tmp/claude-0')
from lines import analyze
from tl import tlines,pages
from PIL import Image
rows=[];keys=[]
for img in [33,34,35,36,37,45,46,47,48]:
    T=tlines(pages[img-2]); im=Image.open('lp/%02d.jpg'%img).convert('L'); px=im.load()
    L=[x for x in analyze('lp/%02d.jpg'%img) if 100<=x[1]-x[0]<=130]
    for li,((s,e),(a,b,l,r,n,g)) in enumerate(zip(T,L)):
        cols=[any(px[x,y]<128 for y in range(a,b)) for x in range(560,1850)]
        segs=[];inc=False
        for x,c in enumerate(cols):
            if c and not inc: st=x;inc=True
            if not c and inc: inc=False; segs.append((st+560,x+560))
        if len(segs)!=len(s): continue
        keys.append((img,li))
        for j,(c,(x0,x1)) in enumerate(zip(s,segs)): rows.append((len(keys)-1,s[:j],c,x0,x1))
syms=sorted(set(r[2] for r in rows)|set(''.join(r[1] for r in rows))); ix={c:i for i,c in enumerate(syms)}
nL=len(keys); nS=len(syms)
X=np.zeros((len(rows),nL+2*nS)); y=np.zeros(len(rows))
for k,(li,pre,c,x0,x1) in enumerate(rows):
    X[k,li]=1
    for p in pre: X[k,nL+ix[p]]+=1     # advances
    X[k,nL+nS+ix[c]]=1                 # left bearing of this glyph
    y[k]=x0
# fix gauge: lsb of first symbol=0
X=np.delete(X,nL+nS,axis=1)
a=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@a
print('lines used',nL,'glyphs',len(rows),'rms %.3f px'%np.sqrt((e**2).mean()),'max %.2f'%abs(e).max())
h=np.histogram(e,bins=np.arange(-2,2.01,0.25))
print(list(zip(np.round(h[1][:-1],2),h[0])))
adv=a[nL:nL+nS]; print('advances px:',{c:round(v,3) for c,v in zip(syms,adv)})
json.dump({'resid':e.tolist(),'rows':[(keys[r[0]],len(r[1]),r[2]) for r in rows]},open('micro_resid.json','w'),ensure_ascii=False)
