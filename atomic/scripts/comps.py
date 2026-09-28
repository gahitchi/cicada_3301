# connected components of every page -> comps.json
import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
out={}
for i in range(75):
    a=np.asarray(Image.open(f'img/{i:02d}.jpg').convert('RGB')).astype(int)
    g=a.mean(2); red=(a[:,:,0]-a[:,:,1]>80)&(a[:,:,0]>120)
    ink=(g<140)|red
    lab,n=nd.label(ink,structure=np.ones((3,3)))
    sl=nd.find_objects(lab)
    area=nd.sum(ink,lab,range(1,n+1))
    redn=nd.sum(red,lab,range(1,n+1))
    L=[]
    for k,s in enumerate(sl):
        y0,y1,x0,x1=s[0].start,s[0].stop,s[1].start,s[1].stop
        L.append([x0,y0,x1,y1,int(area[k]),int(redn[k])])
    out[i]=L
    print(i,n,end='; ',flush=True)
json.dump(out,open('comps.json','w'))
