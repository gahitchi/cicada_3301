# Every non-rune mark on every page: dots (clustered into word dots, clause marks, grids), ticks (quotes), big round dots.
import json,numpy as np,collections
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import cdist
C=json.load(open('comps.json'))
marks=[]
for p in range(75):
    L=C[str(p)]
    dots=[c for c in L if 8<=c[2]-c[0]<=11 and 8<=c[3]-c[1]<=11]
    ticks=[c for c in L if 36<=c[3]-c[1]<=44 and 9<=c[2]-c[0]<=14]
    bigdots=[c for c in L if 18<=c[2]-c[0]<=30 and 18<=c[3]-c[1]<=30 and c[4]>0.6*(c[2]-c[0])*(c[3]-c[1])]
    if dots:
        P=np.array([[(c[0]+c[2])/2,(c[1]+c[3])/2] for c in dots])
        A=cdist(P,P)<=24
        n,lab=connected_components(A,directed=False)
        for k in range(n):
            idx=np.where(lab==k)[0]; cs=[dots[i] for i in idx]; pts=P[idx]
            xs=sorted(set(np.round(pts[:,0]/5)*5)); ys=sorted(set(np.round(pts[:,1]/5)*5))
            # column / row counts by clustering coordinates within 6 px
            def groups(v):
                v=sorted(v); g=[[v[0]]]
                for t in v[1:]:
                    (g[-1].append(t) if t-g[-1][-1]<=6 else g.append([t]))
                return g
            cols=groups(pts[:,0]); rows=groups(pts[:,1])
            red=sum(c[5] for c in cs)/max(1,sum(c[4] for c in cs))
            N=len(cs)
            kind='word_dot' if N==1 else ('clause_mark' if N==4 and len(cols)==3 and len(rows)==3 else ('pair' if N==2 else ('grid' if N>=5 else f'cluster{N}')))
            marks.append(dict(img=p,kind=kind,n=N,ncols=len(cols),nrows=len(rows),col_sizes=[len(g) for g in cols],row_sizes=[len(g) for g in rows],
                x0=int(min(c[0] for c in cs)),y0=int(min(c[1] for c in cs)),x1=int(max(c[2] for c in cs)),y1=int(max(c[3] for c in cs)),red=round(red,3)))
    for c in ticks:
        marks.append(dict(img=p,kind='tick',n=1,x0=c[0],y0=c[1],x1=c[2],y1=c[3],red=round(c[5]/c[4],3)))
    for c in bigdots:
        marks.append(dict(img=p,kind='big_dot',n=1,x0=c[0],y0=c[1],x1=c[2],y1=c[3],red=round(c[5]/c[4],3)))
json.dump(marks,open('marks.json','w'))
print(collections.Counter(m['kind'] for m in marks))
g=[m for m in marks if m['kind'] in('grid',) or m['kind'].startswith('cluster')]
print(collections.Counter((m['kind'],m['n'],m['ncols'],m['nrows'],m['red']>0.3) for m in g).most_common(40))
