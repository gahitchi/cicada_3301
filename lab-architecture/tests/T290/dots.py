import numpy as np
from PIL import Image
from scipy import ndimage as nd
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
for i in range(0,75):
    try: a=np.asarray(Image.open(D+'%02d.jpg'%i).convert('L'))
    except Exception: continue
    m=a<100; lab,n=nd.label(m); idx=np.arange(1,n+1)
    if n==0: continue
    sz=nd.sum(m,lab,idx); sl=nd.find_objects(lab)
    out=[]
    for k in np.where((sz>1500)&(sz<8000))[0]:
        s=sl[k]; h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if 0.8<h/w<1.25 and sz[k]>0.7*h*w*0.785:  # round & solid
            out.append((int(s[1].start+w/2),int(s[0].start+h/2),w))
    if out: print(i,len(out),out)
