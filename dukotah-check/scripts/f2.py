import numpy as np
from PIL import Image
from scipy import ndimage
D='/tmp/c14/scream314/assets/2014/liber-primus-complete/'
def load(p): return np.asarray(Image.open(D+f'{p}.jpg').convert('L')).astype(int)
a=load(60)
for name,box in [('L',(330,1440,480,1600)),('R',(1920,1440,2080,1600))]:
    x0,y0,x1,y1=box; w=a[y0:y1,x0:x1]
    lab,n=ndimage.label(w<240)
    for i in range(1,n+1):
        m=lab==i; s=m.sum()
        if s<30: continue
        ys,xs=np.nonzero(m)
        print(name,x0+int(xs.mean()),y0+int(ys.mean()),'px',s,'filled',ndimage.binary_fill_holes(m).sum(),'min',w[m].min(),'mean',int(w[m].mean()),'bbox',xs.max()-xs.min()+1,ys.max()-ys.min()+1)
# crop identity across pages
ref=a[1300:1700,250:550]; refR=a[1300:1700,1850:2150]
for p in range(57,73):
    b=load(p); print(p,'Ldiff',np.abs(b[1300:1700,250:550]-ref).max(),'Rdiff',np.abs(b[1300:1700,1850:2150]-refR).max())
