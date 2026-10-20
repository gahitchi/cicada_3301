# Overnight batch 8 check: centre of left/right margin pairs by bounding box and by ink centroid, against the page's own text-block centre.
import numpy as np, csv, statistics as st
from PIL import Image
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
L=[r for r in csv.DictReader(open('/mnt/project-files/atomic/lines.csv')) if r['located']=='True']
def textc(f):
    q=[r for r in L if int(r['img'])==f and r['dropcap']!='True']
    xs=st.median(int(r['x_start']) for r in q); xe=max(int(r['x_end_img']) for r in q if r['x_end_img'])
    return (xs+xe)/2, xs, xe
def side(f,left):
    a=np.asarray(Image.open(D+'%02d.jpg'%f).convert('RGB')).astype(int); m=a.min(2)<128
    W=m.shape[1]; sub=m[:, :560] if left else m[:, W-560:]; off=0 if left else W-560
    ys,xs=np.where(sub); xs=xs+off
    return xs.min(), xs.max(), xs.mean()
for name,fl,fr_ in (('crosses 17 (turn)',17,17),('trees 25|26 (copy)',25,26),('insects 41 (copy)',41,41),('insects 42 (copy)',42,42),('insects 43 (copy)',43,43),('vines 58 (mirror)',58,58),('vines 63 (mirror)',63,63)):
    l=side(fl,True); r=side(fr_,False); tc=[textc(fl)[0],textc(fr_)[0]]
    box=(l[0]+r[1])/2; cen=(l[2]+r[2])/2
    print(name,'box centre %.1f'%box,'ink-centroid centre %.1f'%cen,'text centre %.1f'%np.mean(tc),'box-text %.1f'%(box-np.mean(tc)),'centroid-text %.1f'%(cen-np.mean(tc)),'left/right centroid offset from own box: %.1f %.1f'%(l[2]-(l[0]+l[1])/2, r[2]-(r[0]+r[1])/2))
