from PIL import Image
import numpy as np
from scipy import ndimage
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
def get(i,box):
    a=np.asarray(Image.open(D+i+'.jpg').convert('L'))<128
    x0,y0,x1,y1=box; s=a[y0:y1,x0:x1]
    ys,xs=np.nonzero(s); return s[ys.min():ys.max()+1, xs.min():xs.max()+1], (x0+xs.min(),y0+ys.min(),x0+xs.max(),y0+ys.max())
C={'05':(900,1550,1500,1800),'09':(800,1900,1560,2200),'13':(800,1050,1560,1330),'16':(850,1440,1600,1700),'15a':(880,1950,1150,2650),'15b':(1250,1950,1520,2650),'72':(650,2700,1900,3200),'01a':(350,1450,600,2200),'01b':(1800,1450,2050,2200)}
M={}
for k,b in C.items():
    s,bb=get(k[:2],b); M[k]=s; print(k,'bbox',bb,'size',s.shape[::-1],'ink',int(s.sum()))
def iou(a,b):
    h=max(a.shape[0],b.shape[0]); w=max(a.shape[1],b.shape[1])
    A=np.zeros((h+20,w+20),bool); A[:a.shape[0],:a.shape[1]]=a
    best=0
    for dy in range(-6,7):
      for dx in range(-6,7):
        B=np.zeros_like(A); 
        y=max(0,dy); x=max(0,dx)
        bb=b[max(0,-dy):,max(0,-dx):]
        B[y:y+bb.shape[0],x:x+bb.shape[1]]=bb[:A.shape[0]-y,:A.shape[1]-x]
        best=max(best,(A&B).sum()/(A|B).sum())
    return best
print('09 vs 13 mirrored', iou(M['09'],M['13'][:,::-1]))
print('09 vs 16', iou(M['09'],M['16']))
print('13 vs 16 mirrored', iou(M['13'][:,::-1],M['16']))
print('15a vs 15b mirrored', iou(M['15a'],M['15b'][:,::-1]))
print('01a vs 01b mirrored', iou(M['01a'],M['01b'][:,::-1]))
print('15a vs 01a', iou(M['15a'],M['01a']) if abs(M['15a'].shape[0]-M['01a'].shape[0])<50 else 'size differs')
print('05 vs 72 sizes', M['05'].shape, M['72'].shape)
for k in range(4):
    r=np.rot90(M['09'],k)
    for fl in [False,True]:
        rr=r[:,::-1] if fl else r
        if rr.shape==M['15a'].shape: print('15a vs rot90^%d(09) flip=%s'%(k,fl), round(iou(M['15a'],rr),4))
# 01a: compare with rotated 09 scaled?
print('01a shape',M['01a'].shape)
def iou2(a,b):
    h=max(a.shape[0],b.shape[0])+16; w=max(a.shape[1],b.shape[1])+16
    A=np.zeros((h,w),bool); A[8:8+a.shape[0],8:8+a.shape[1]]=a
    best=0
    for dy in range(0,17):
      for dx in range(0,17):
        B=np.zeros((h,w),bool); B[dy:dy+b.shape[0],dx:dx+b.shape[1]]=b
        best=max(best,(A&B).sum()/(A|B).sum())
    return best
for k in (1,3):
  for fl in (0,1):
    r=np.rot90(M['09'],k); r=r[:,::-1] if fl else r
    print('rot',k,'flip',fl, round(iou2(M['15a'],r),3), round(iou2(M['15b'],r),3))
