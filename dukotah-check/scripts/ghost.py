import numpy as np, os
from PIL import Image
from scipy import ndimage
D='/tmp/c14/scream314/assets/2014/liber-primus-complete/'
for f in sorted(os.listdir(D), key=lambda s:int(s.split('.')[0])):
    a=np.asarray(Image.open(D+f).convert('L')).astype(int)
    m=ndimage.binary_closing(a<250, iterations=2)
    lab,n=ndimage.label(m)
    hits=[]
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if not(20<=h<=45 and 20<=w<=45): continue
        sub=a[sl]
        if sub.min()<170: continue
        mm=lab[sl]==i
        if ndimage.binary_fill_holes(mm).sum()>1.5*mm.sum():
            hits.append((sl[1].start+w//2, sl[0].start+h//2, w, h, int(sub.min())))
    print(f, len(hits), hits[:8])
