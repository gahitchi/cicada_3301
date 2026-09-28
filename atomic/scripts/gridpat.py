import json,numpy as np,collections
C=json.load(open('comps.json')); M=json.load(open('marks.json'))
def pattern(m):
    L=C[str(m['img'])]
    ds=[c for c in L if 8<=c[2]-c[0]<=11 and 8<=c[3]-c[1]<=11 and c[0]>=m['x0'] and c[2]<=m['x1'] and c[1]>=m['y0'] and c[3]<=m['y1']]
    xs=[(c[0]+c[2])/2 for c in ds]; ys=[(c[1]+c[3])/2 for c in ds]
    step=min([abs(a-b) for a in xs for b in xs if abs(a-b)>4]+[99])
    stepy=min([abs(a-b) for a in ys for b in ys if abs(a-b)>4]+[99])
    X0,Y0=min(xs),min(ys)
    W=int(round((max(xs)-X0)/step))+1; H=int(round((max(ys)-Y0)/stepy))+1
    g=[['.']*W for _ in range(H)]
    for x,y in zip(xs,ys): g[int(round((y-Y0)/stepy))][int(round((x-X0)/step))]='o'
    return '/'.join(''.join(r) for r in g),round(step,1),round(stepy,1)
pats=collections.defaultdict(list)
for m in M:
    if m['kind'] in('grid','pair') or m['kind'].startswith('cluster'):
        pt,sx,sy=pattern(m); m['pattern']=pt; m['step']=(sx,sy)
        pats[(pt,m['red']>0.3)].append((m['img'],m['x0'],m['y0']))
for (pt,red),v in sorted(pats.items(),key=lambda t:-len(t[1])):
    print(len(v),'red' if red else 'black',pt,v[:8])
json.dump(M,open('marks.json','w'))
