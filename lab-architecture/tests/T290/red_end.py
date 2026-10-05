"""T290: map every red-ink element on LP2 pages img 17-72 (RGB)."""
import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
out=[]
for img in range(73,75):
    a=np.asarray(Image.open(D+'%02d.jpg'%img).convert('RGB')).astype(int)
    R,G,B=a[...,0],a[...,1],a[...,2]
    red=(R>110)&(R-G>60)&(R-B>60)
    red=nd.binary_opening(red,iterations=1)
    lab,n=nd.label(red); idx=np.arange(1,n+1)
    size=nd.sum(red,lab,idx); sl=nd.find_objects(lab)
    keep=[i for i in range(n) if size[i]>=40]
    # group components into elements: dilate
    m=np.zeros_like(red)
    for i in keep: m|=(lab==i+1)
    g,k=nd.label(nd.binary_dilation(m,iterations=12))
    for j,s in enumerate(nd.find_objects(g)):
        part=m[s]&(g[s]==j+1); px=int(part.sum())
        if px<40: continue
        sub=a[s][part]
        comps=int(nd.label(part)[1])
        out.append(dict(img=img,y=s[0].start,x=s[1].start,h=s[0].stop-s[0].start,w=s[1].stop-s[1].start,px=px,comps=comps,rgb=[int(v) for v in sub.mean(0)],H=a.shape[0],W=a.shape[1]))
    print(img,sum(1 for o in out if o['img']==img),flush=True)
json.dump(out,open('red_elements_end.json','w'),indent=0)
