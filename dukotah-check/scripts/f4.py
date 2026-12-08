import numpy as np
from PIL import Image
from scipy import ndimage
D='/tmp/c14/scream314/assets/2014/liber-primus-complete/'
a=np.asarray(Image.open(D+'60.jpg').convert('L')).astype(int)
s=2399
L=a[700:3000,100:560]; R=a[700:3000, s-559:s-99][:, ::-1]
d=(L-R)
for nm,m in [('left darker',d<-100),('right darker',d>100)]:
    lab,n=ndimage.label(m)
    for i in range(1,n+1):
        mm=lab==i
        if mm.sum()<40: continue
        ys,xs=np.nonzero(mm); print(nm, 'x',100+int(xs.mean()),'y',700+int(ys.mean()),'px',mm.sum())
# faint outline values at ghost spots
for (x,y) in [(397,1477),(380,1540)]:
    w=a[y-20:y+20,x-20:x+20]; print('ghost',x,y,'min',w.min(),'count<250',(w<250).sum())
    w2=a[y-20:y+20,2399-x-20:2399-x+20]; print(' right mirror min',w2.min())
