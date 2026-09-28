from PIL import Image
import numpy as np
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
def B(i): return np.asarray(Image.open(D+i+'.jpg').convert('L'))<128
def best(a,b,r=60,st=2):
    bb=None
    for dy in range(-r,r+1,st):
        for dx in range(-r,r+1,st):
            f=np.roll(np.roll(b,dy,0),dx,1); I=(a&f).sum(); U=(a|f).sum()
            if U and (bb is None or I/U>bb[0]): bb=(I/U,dx,dy)
    return bb
import sys
jobs={'01':[(0,3600,0,560)],'03':[(0,3600,0,560)],'10':[(0,3600,0,560)],'06':[(0,3600,0,560)],'14':[(3100,3600,0,1100)]}
for i,js in jobs.items():
    a=B(i)
    for y0,y1,x0,x1 in js:
        L=a[y0:y1,x0:x1][::4,::4]; R=a[y0:y1,2400-x1:2400-x0][:, ::-1][::4,::4]
        print(i,'left strip vs mirrored right strip IoU %.3f dx %d dy %d'%best(L,R,20,1))
# top vs bottom ornament of 01
a=B('01')
T=a[150:700,700:1700][::2,::2]; Bo=a[2900:3450,700:1700][::-1,:][::2,::2]
print('01 top vs flipped bottom',best(T,Bo,40,1))
