# T371: are img 71-72's vine side frames the same stamp as s8's (57-70), and with what operation? Source: 2014.tar via tools/extract.sh (scratchpad copy).
import numpy as np,sys
from PIL import Image
D=sys.argv[1]
L=lambda i:np.asarray(Image.open(f'{D}/{i}.jpg').convert('L'),dtype=np.int16)
im={i:L(i) for i in range(57,73)}
print('sizes',{i:im[i].shape for i in (57,70,71,72)})
a=im[57]; ink=(a<128).sum(0); W=a.shape[1]
# frame columns: margins outside text (text x ~788-1800)
cols=[x for x in range(W) if ink[x]>20]
print('inked columns left of 760:',min(cols),max(c for c in cols if c<760),' right of 1820:',min(c for c in cols if c>1820),max(cols))
for i in (57,64,71,72):
    ink=(im[i]<128).sum(0); print(i,[int(ink[x:x+50].sum()//50) for x in range(0,2400,50)])
Lx=slice(0,580); Rx=slice(1820,2400)
def cmp(x,y): d=np.abs(x-y); return round(float(d.mean()),2),int(d.max()),int((d>40).sum())
print('left strip vs img 57 (mean, max, px>40):')
for i in range(57,73): print(' ',i,'L',cmp(im[i][:,Lx],im[57][:,Lx]),'R',cmp(im[i][:,Rx],im[57][:,Rx]),'R vs flipped L same page',cmp(im[i][:,Rx],im[i][:,Lx][:,::-1]))
# identical pairs anywhere in 57-72 (left strips)
ids=[(i,j) for i in range(57,73) for j in range(i+1,73) if cmp(im[i][:,Lx],im[j][:,Lx])[2]==0]
print('left-strip pairs with no pixel off by >40:',len(ids),'of',16*15//2)
d=np.abs(im[72][:,Rx]-im[57][:,Rx]); ys,xs=np.nonzero(d>40); print('img 72 right-strip diffs: y',ys.min(),ys.max(),'x',xs.min()+1820,xs.max()+1820)
print('rows/cols where whole pages differ, 71 vs 57 (all x):', [(int(y)) for y in np.nonzero((np.abs(im[71]-im[57])>40).any(1))[0][[0,-1]]])
best=None
for s in range(-6,7):
    F=np.roll(im[57][:,::-1],s,axis=1); dd=np.abs(F[:,Rx]-im[57][:,Rx]); c=int((dd>40).sum())
    if best is None or c<best[1]: best=(s,c)
    print(' flip shift',s,c,end=';')
print('\nbest mirror shift',best)
dd=np.abs(im[57][:,::-1][:,Rx]-im[57][:,Rx])>40; ys,xs=np.nonzero(dd)
print('mirror diffs: n',len(ys),'y range',ys.min(),ys.max(),'x range',xs.min()+1820,xs.max()+1820,'rows hist (300px bins)',np.histogram(ys,bins=range(0,3601,300))[0].tolist())
