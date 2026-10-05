# T314: per drawing raw counts (components, dots, grey levels, ink bbox and ratio)
import glob,re,numpy as np
from PIL import Image
from scipy import ndimage as nd
for f in sorted(glob.glob('/mnt/project-files/image-key/crops/*.png')):
    nm=f.split('/')[-1][:-4]
    a=np.asarray(Image.open(f).convert('RGB')).astype(int); g=a.mean(2)
    m=g<128; lab,n=nd.label(m); sz=nd.sum(m,lab,np.arange(1,n+1)) if n else np.array([])
    ys,xs=np.nonzero(m)
    if not len(ys): print(nm,'empty'); continue
    h=np.ptp(ys)+1; w=np.ptp(xs)+1
    big=int((sz>=30).sum()); dots=int(((sz>=30)&(sz<2000)).sum())
    # grey levels: histogram of ink-ish pixels (g<200) rounded to 8, peaks
    hist=np.bincount((g[g<230]//8).astype(int),minlength=32)
    pk=[i*8 for i in range(1,31) if hist[i]>hist[i-1] and hist[i]>=hist[i+1] and hist[i]>0.02*hist.sum()]
    red=int(((a[...,0]>110)&(a[...,0]-a[...,1]>60)&(a[...,0]-a[...,2]>60)).sum())
    print(f'{nm} ink h{h} w{w} h/w {h/w:.3f} comps>=30px {big} dot-sized {dots} ink px {int(m.sum())} grey peaks {pk} red px {red}')
