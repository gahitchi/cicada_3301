import json,numpy as np,sys
from lp import *
C=json.load(open('comps.json'))
def bands(comps):
    tall=[c for c in comps if 95<=c[3]-c[1]<=125 and c[2]-c[0]<100]
    ys=sorted((c[1]+c[3])/2 for c in tall)
    B=[]
    for y in ys:
        if B and y-B[-1][-1]<30: B[-1].append(y)
        else: B.append([y])
    return [float(np.median(b)) for b in B if len(b)>=3]
def xrange_(comps):
    xs=sorted(c[0] for c in comps if 95<=c[3]-c[1]<=125 and c[2]-c[0]<100)
    xe=sorted(c[2] for c in comps if 95<=c[3]-c[1]<=125 and c[2]-c[0]<100)
    if len(xs)<5: return (0,99999)
    return xs[max(0,len(xs)//200)]-60, xe[-1-len(xe)//200]+60
def tokens(comps,yc,xr=(0,99999)):
    S=[c for c in comps if c[1]>=yc-75 and c[3]<=yc+75 and c[4]>=15 and c[0]>=xr[0] and c[2]<=xr[1]]
    S.sort(key=lambda c:c[0])
    tall=[c for c in S if c[3]-c[1]>=80]
    rest=[c for c in S if c[3]-c[1]<80]
    G=[dict(x0=c[0],x1=c[2],y0=c[1],y1=c[3],parts=[c],small=False) for c in tall]
    loose=[]
    for c in rest:
        h=c[3]-c[1]
        host=None
        if h>=40:
            best=0
            for g in G:
                ov=min(g['x1'],c[2])-max(g['x0'],c[0])
                if ov>best: best=ov;host=g
        if host is not None:
            host['parts'].append(c); host['x0']=min(host['x0'],c[0]); host['x1']=max(host['x1'],c[2]); host['y0']=min(host['y0'],c[1]); host['y1']=max(host['y1'],c[3])
        else: loose.append(c)
    L=[]
    for c in loose:
        if L and L[-1]['small'] and c[3]-c[1]<40 and c[0]-L[-1]['x1']<22:
            g=L[-1]; g['x1']=max(g['x1'],c[2]); g['y0']=min(g['y0'],c[1]); g['y1']=max(g['y1'],c[3]); g['parts'].append(c); continue
        L.append(dict(x0=c[0],x1=c[2],y0=c[1],y1=c[3],parts=[c],small=c[3]-c[1]<40))
    G=sorted(G+L,key=lambda g:g['x0'])
    out=[]
    for g in G:
        h=g['y1']-g['y0']; n=len(g['parts'])
        if h>=80: k='R'
        elif g['small']:
            cy=(g['y0']+g['y1'])/2
            if n==1: k='-' if abs(cy-yc)<25 else ("'" if cy<yc else ',')
            elif n>=3: k='.'
            else: k='"' if cy<yc else ':'
        else: k='?'
        out.append(dict(k=k,x0=g['x0'],x1=g['x1'],y0=g['y0'],y1=g['y1'],n=n,parts=g['parts']))
    return out
if __name__=='__main__':
    P=pages()
    tot=okl=0
    for p in range(73):
        im=img_of(p); comps=C[str(im)]
        B=bands(comps); T=tlines(P[p])
        xr=xrange_(comps); seqI=[''.join(t['k'] for t in tokens(comps,y,xr)) for y in B]
        seqT=[''.join('R' if ch in IDX else ch for ch in l) for l in T]
        m=sum(1 for a,b in zip(seqI,seqT) if a==b)
        tot+=len(T); okl+=m
        print(p,im,'bands',len(B),'tlines',len(T),'exact',m)
        if '-v' in sys.argv:
            for a,b in zip(seqI,seqT):
                if a!=b: print('   I',a,'\n   T',b)
    print(okl,tot)
