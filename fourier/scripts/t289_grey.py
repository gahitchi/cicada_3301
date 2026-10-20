"""Scan LP2 pages img 17-72 for ink components printed in grey (neutral colour, core clearly lighter than black)."""
import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
out=[]
for img in range(17,73):
    a=np.asarray(Image.open(D+'%02d.jpg'%img).convert('RGB')).astype(int)
    L=a.mean(2); chroma=a.max(2)-a.min(2)
    ink=(L<170)&(chroma<40)
    lab,n=nd.label(ink)
    idx=np.arange(1,n+1)
    size=nd.sum(ink,lab,idx)
    core=nd.labeled_comprehension(L,lab,idx,lambda v: np.percentile(v,20),float,255)
    sl=nd.find_objects(lab)
    for i in np.where((size>=150)&(core>35))[0]:
        s=sl[i]; out.append(dict(img=img,y=int(s[0].start),x=int(s[1].start),h=int(s[0].stop-s[0].start),w=int(s[1].stop-s[1].start),size=int(size[i]),core=round(float(core[i]),1)))
    print(img,n,'grey comps',int(((size>=150)&(core>35)).sum()),flush=True)
json.dump(out,open('/mnt/project-files/fourier/t289/grey_components.json','w'),indent=0)
