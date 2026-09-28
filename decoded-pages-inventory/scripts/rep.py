from PIL import Image
import numpy as np
from scipy import ndimage
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
def G(i): return np.asarray(Image.open(D+i+'.jpg').convert('L')).astype(int)
def cmp(i,j,mask):
    a=G(i);b=G(j)
    d=np.abs(a-b)
    m=mask
    dd=(d>60)&m
    lab,n=ndimage.label(ndimage.binary_opening(dd))
    sz=ndimage.sum(dd,lab,range(1,n+1)) if n else []
    objs=ndimage.find_objects(lab)
    big=sorted([(int(s),o) for s,o in zip(sz,objs) if s>80],key=lambda t:-t[0])
    print(i,j,'mean|d| in art %.2f'%d[m].mean(),'max',d[m].max(),'pix>60:',int(dd.sum()),'blobs',len(big),[ (s,'x%d-%d y%d-%d'%(o[1].start,o[1].stop,o[0].start,o[0].stop)) for s,o in big[:6]])
H,W=3600,2400
def outside(x0,y0,x1,y1):
    m=np.ones((H,W),bool); m[y0:y1,x0:x1]=False; return m
m1=outside(560,600,1840,3000)
cmp('03','04',outside(580,620,1830,3000))
for a,b in [('06','07'),('06','08'),('06','09')]: cmp(a,b,outside(580,640,1820,3100))
for a,b in [('10','11'),('10','12'),('10','13')]: cmp(a,b,outside(590,580,1820,3040))
art=np.zeros((H,W),bool); art[3100:3600,:]=True
for a,b in [('14','15'),('14','16')]: cmp(a,b,art)
