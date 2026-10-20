# SG2c: base-60 block token positions (img 66-68): are the 8 columns aligned row to row (square grid) or offset?
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
for i,(y0,y1) in {66:(1180,3450),67:(560,3450),68:(560,2240)}.items():
    a=np.asarray(Image.open(D+'%d.jpg'%i).convert('RGB')).astype(int)[y0:y1,560:1840]
    k=(a.min(2)<128); lab,n=nd.label(k); sl=nd.find_objects(lab)
    comps=[(s[1].start,s[1].stop,(s[0].start+s[0].stop)/2) for s in sl if s[0].stop-s[0].start>20]
    ys=np.array([c[2] for c in comps]); order=np.argsort(ys); rows=[];cur=[]
    for j in order:
        if cur and ys[j]-ys[cur[-1]]>60: rows.append(cur);cur=[]
        cur.append(j)
    rows.append(cur); tab=[]
    for r in rows:
        cs=sorted(comps[j] for j in r); toks=[[cs[0][0],cs[0][1]]]
        for x0,x1,_ in cs[1:]:
            if x0-toks[-1][1]>16: toks.append([x0,x1])
            else: toks[-1][1]=max(toks[-1][1],x1)
        tab.append(([ (t[0]+t[1])/2+560 for t in toks], np.mean([comps[j][2] for j in r])+y0))
    print(i,[len(t[0]) for t in tab]); print(np.round(tab[3][0]).astype(int).tolist() if len(tab)>3 else '')
    good=[t for t in tab if len(t[0])==8]
    if not good: continue
    X=np.array([t[0] for t in good]); Y=[t[1] for t in good]
    print(f'img {i}: rows {len(tab)}, rows with 8 tokens {len(good)}; row pitch median {np.median(np.diff(Y)):.0f}; column x median',np.round(np.median(X,0)).astype(int).tolist(),'column x spread (sd px)',np.round(X.std(0),1).tolist(),'token gap median',np.round(np.median(np.diff(X,axis=1),0)).astype(int).tolist())
