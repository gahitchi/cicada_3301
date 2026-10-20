# TG16: every dot ornament (11, 13, 10, 23) cut from the page; dot centres; are all ornaments of one kind the same bitmap?
# and how do the kinds relate (LP1 10-dot vs LP2 10-dot; 11 vs 13 sides)?
import sys, csv, numpy as np, collections
from PIL import Image
from scipy import ndimage as nd
D=sys.argv[1]
M=[r for r in csv.DictReader(open('/mnt/project-files/atomic/marks.csv')) if r['kind']=='grid']
pages={}; rows=[]
for r in M:
    i=int(r['img']); x0,y0,x1,y1=[int(r[k]) for k in ('x0','y0','x1','y1')]
    if i not in pages: pages[i]=np.asarray(Image.open(D+'%02d.jpg'%i).convert('RGB')).astype(int)
    a=pages[i][y0-3:y1+4,x0-3:x1+4]; ink=(a.min(2)<128)|((a[...,0]>120)&(a[...,1]<90))
    lab,n=nd.label(ink)
    if n!=int(r['n']): rows.append((i,int(r['n']),None,r['red'])); continue
    c=np.array(nd.center_of_mass(ink,lab,range(1,n+1)))[:,::-1]; c-=c.mean(0)
    c=c[np.lexsort((c[:,1],np.round(c[:,0]/5)))]
    rows.append((i,int(r['n']),c,float(r['red'] or 0)))
by=collections.defaultdict(list)
for i,n,c,red in rows: by[n].append((i,c,red))
for n,L in sorted(by.items()):
    good=[x for x in L if x[1] is not None]; ref=good[0][1]
    res=[]
    for i,c,red in good:
        d=np.hypot(*(c[:,None,:]-ref[None]).transpose(2,0,1)).min(1); res.append((i,round(d.mean(),2),round(d.max(),2),'red' if red>0.5 else 'black'))
    imgs=sorted(set(x[0] for x in L))
    print(f'{n}-dot: {len(L)} ornaments on img {imgs}; separated cleanly {len(good)}; against the first (img {good[0][0]}): mean offset range {min(r[1] for r in res)}-{max(r[1] for r in res)} px, max {max(r[2] for r in res)} px')
    lp1=[r for r in res if r[0]<17]; lp2=[r for r in res if r[0]>=17]
    if lp1 and lp2: print(f'   LP1 {len(lp1)} (max {max(r[2] for r in lp1)}), LP2/end {len(lp2)} (max {max(r[2] for r in lp2)})')
    print('   colours:',collections.Counter(r[3] for r in res))
