# Overnight: are the two 10-dot variants (marks.csv pattern X / Y) one stamp and its top-bottom flip? Dot centres, 1-px scale.
import numpy as np, csv
from PIL import Image
from scipy import ndimage as nd
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
def ink(a): return (a.min(2)<128)|((a[:,:,0]>120)&(a[:,:,1]<90))
def dots(f,x0,y0,x1,y1):
    a=np.asarray(Image.open(D+'%02d.jpg'%f).convert('RGB')).astype(int)[y0-3:y1+4,x0-3:x1+4]
    m=ink(a); lab,n=nd.label(m)
    c=np.array(nd.center_of_mass(m,lab,range(1,n+1)))[:,::-1]; c=c-c.mean(0)
    return c[np.lexsort((c[:,1],np.round(c[:,0]/7)))]
def match(a,b):  # mean nearest distance
    return np.mean([np.min(np.hypot(*(b-p).T)) for p in a])
def flipy(a): b=a.copy(); b[:,1]*=-1; return b[np.lexsort((b[:,1],np.round(b[:,0]/7)))]
def flipx(a): b=a.copy(); b[:,0]*=-1; return b
import sys
n=sys.argv[1] if len(sys.argv)>1 else '10'
M=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['kind']=='grid' and r['n']==n]
G=[(r['img'],r['line'] or '-',dots(int(r['img']),int(r['x0']),int(r['y0']),int(r['x1']),int(r['y1']))) for r in M]
ref=G[0][2]
print('reference',G[0][0],G[0][1])
for img,ln,d in G:
    if len(d)!=len(ref): print(img,ln,'dots',len(d)); continue
    print(img,ln,'same %.2f  top-bottom flip %.2f  left-right flip %.2f'%(match(d,ref),match(d,flipy(ref)),match(d,flipx(ref))))
