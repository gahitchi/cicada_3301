from PIL import Image
import numpy as np, sys
from scipy import ndimage
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
S='/tmp/claude-0/-home-claude/7c7f1365-b450-5a94-af8c-f66eaaaf8273/scratchpad/c/'
i=sys.argv[1]; x1=int(sys.argv[2]); ytop=int(sys.argv[3]); ybot=int(sys.argv[4])
g=np.asarray(Image.open(D+i+'.jpg').convert('L')).astype(float)
a=g<128
L=a[ytop:ybot,0:x1]; 
best=None
for dx in range(-12,13):
  for dy in range(-12,13):
    R=np.roll(np.roll(a[:, ::-1],dx,1),dy,0)[ytop:ybot,0:x1]
    I=(L&R).sum();U=(L|R).sum()
    if best is None or I/U>best[0]: best=(I/U,dx,dy)
print(i,'full-res IoU %.4f dx %d dy %d'%best)
_,dx,dy=best
R=np.roll(np.roll(a[:, ::-1],dx,1),dy,0)[ytop:ybot,0:x1]
d=L^R
d=ndimage.binary_opening(d,iterations=2)
lab,n=ndimage.label(d)
sz=ndimage.sum(d,lab,range(1,n+1))
objs=ndimage.find_objects(lab)
big=[(int(s),o) for s,o in zip(sz,objs) if s>150]
big.sort(key=lambda t:-t[0])
print('diff blobs >150px:',len(big))
for s,o in big[:25]:
    y,x=o; side='left-only' if L[o].sum()>R[o].sum() else 'right-only'
    print(s,'x %d-%d y %d-%d'%(x.start,x.stop,y.start+ytop,y.stop+ytop),side)
# save diff visual
vis=np.stack([255-(L*255),255-(L*255),255-(L*255)],-1).astype(np.uint8)
vis[L&~R]=[200,0,0]; vis[R&~L]=[0,0,200]
Image.fromarray(vis).resize((x1//3,(ybot-ytop)//3)).save(S+'mir_'+i+'.png')
