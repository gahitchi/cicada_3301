# T316: left/right pairs: mirror axis x and whether the right copy is the left one flipped
import numpy as np
from PIL import Image
C='/mnt/project-files/image-key/crops/'
def ld(n): return np.asarray(Image.open(C+n+'.png').convert('L'))<128
def ink_bbox(m):
    ys,xs=np.nonzero(m); return xs.min(),xs.max(),ys.min(),ys.max()
def match(a,b):
    h=min(a.shape[0],b.shape[0]); w=min(a.shape[1],b.shape[1]); best=0
    A=a[:h,:w]
    for dy in range(-6,7,2):
        for dx in range(-30,31,2):
            B=np.roll(np.roll(b[:h,:w],dy,0),dx,1); best=max(best,(A&B).sum()/max(1,(A|B).sum()))
    return best
pairs=[('i17_y1678_x0051','i17_y0634_x1847','crosses img 17'),('i25_y0676_x0157','i26_y0676_x1942','tree tops 25/26'),('i25_y0807_x0037','i28_y0806_x1834','trees 25/28'),('i41_y1276_x0222','i41_y1276_x1950','insect frames 41'),('i42_y1275_x0255','i42_y1275_x1984','insect frames 42'),('i41_y1928_x0271','i41_y1919_x2001','lower insects 41'),('i57_y0794_x0022','i58_y0794_x1851','vines 57/58'),('i58_y0794_x0022','i58_y0794_x1851','vines 58 L/R'),('i25_y1428_x0328','i26_y1429_x2111','small figures 25/26')]
for l,r,lab in pairs:
    a,b=ld(l),ld(r); xl=int(l.split('_x')[1]); xr=int(r.split('_x')[1]); yl=int(l.split('_y')[1][:4]); yr=int(r.split('_y')[1][:4])
    al=ink_bbox(a); br=ink_bbox(b)
    cl=xl+(al[0]+al[1])/2; cr=xr+(br[0]+br[1])/2
    s_same=match(a,b); s_flip=match(a,b[:,::-1])
    print(f'{lab}: centres x {cl:.0f} / {cr:.0f} -> axis x {(cl+cr)/2:.1f}; top y {yl+al[2]} / {yr+br[2]} ; overlap same-orientation {s_same:.3f}, mirrored {s_flip:.3f}')
