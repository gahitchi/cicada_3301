# TG1: cut every page (img 0-74) into drawing pieces: ink that is not text, not red, not small marks.
# Output: pieces.npz (masks) + pieces.json (img, box, area, level). level 'whole' = components after 15 px closing; 'part' = raw 8-connected components inside.
import sys, json, csv, numpy as np
from PIL import Image
from scipy import ndimage as nd
D, OUT = sys.argv[1], sys.argv[2]
L=[r for r in csv.DictReader(open('/mnt/project-files/atomic/lines.csv')) if r['y']]
M=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv'))]
NUM={32:[(760,1450,560,1840)],53:[],66:[(1180,3450,560,1840)],67:[(480,3450,560,1840)],68:[(480,2260,560,1840)],73:[(1200,1720,560,1720)]}
meta=[]; masks={}
for img in range(75):
    a=np.asarray(Image.open(D+'%02d.jpg'%img).convert('RGB')).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2]
    red=(r-np.minimum(g,b)>60)
    ink=(a.min(2)<200)&~red
    keep=np.ones(ink.shape,bool)
    for l in L:
        if int(l['img'])!=img: continue
        y=int(float(l['y'])); x0=int(float(l['x_start'] or 560)); x1=int(float(l['x_end_img'] or l['x_end_pred'] or 1840))
        keep[max(0,y-75):y+70, max(0,x0-40):x1+40]=False
    for m in M:
        if int(m['img'])!=img or m['kind'] in ('big_dot',): continue
        x0,y0,x1,y1=[int(float(m[k])) for k in ('x0','y0','x1','y1')]
        keep[max(0,y0-4):y1+5,max(0,x0-4):x1+5]=False
    for (y0,y1,x0,x1) in NUM.get(img,[]): keep[y0:y1,x0:x1]=False
    ink&=keep
    ink=nd.binary_opening(ink,np.ones((2,2)))
    lab,n=nd.label(nd.binary_closing(ink,np.ones((15,15))))
    for k,sl in enumerate(nd.find_objects(lab),1):
        m=(lab[sl]==k)&ink[sl]; area=int(m.sum())
        if area<400: continue
        key=f'{img}_w{len(meta)}'; masks[key]=np.packbits(m); meta.append(dict(key=key,img=img,level='whole',y0=sl[0].start,x0=sl[1].start,h=m.shape[0],w=m.shape[1],area=area))
        l2,n2=nd.label(m,np.ones((3,3)))
        if n2>1:
            for j,s2 in enumerate(nd.find_objects(l2),1):
                p=(l2[s2]==j); ar=int(p.sum())
                if ar<300: continue
                key=f'{img}_p{len(meta)}'; masks[key]=np.packbits(p); meta.append(dict(key=key,img=img,level='part',parent=meta[-1]['key'] if meta[-1]['level']=='whole' else None,y0=sl[0].start+s2[0].start,x0=sl[1].start+s2[1].start,h=p.shape[0],w=p.shape[1],area=ar))
    print(img,sum(1 for x in meta if x['img']==img and x['level']=='whole'),sum(1 for x in meta if x['img']==img and x['level']=='part'),flush=True)
# fix parents
cur=None
for x in meta:
    if x['level']=='whole': cur=x['key']
    else: x['parent']=cur
np.savez_compressed(OUT+'/pieces.npz',**masks); json.dump(meta,open(OUT+'/pieces.json','w'))
print('total whole',sum(x['level']=='whole' for x in meta),'parts',sum(x['level']=='part' for x in meta))
