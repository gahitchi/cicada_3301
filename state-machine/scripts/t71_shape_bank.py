"""T71: look-elsewhere control for T70. The shapes in T70 were written after seeing PDTH's output, so a key null on those
exact shapes over-rewards PDTH. Here every shape of the same kind and size is scored symmetrically, and we ask whether
PDTH satisfies more shapes than other keys do.
S1: f in all compositions of P and M of length 1..4 (no MM); two predicates each: exists dictionary position w with
    f(w)==w ('return'), or f(w) = another dictionary position ('link').   (GAP shape = M.P.P return)
S2: packet route P^d(a)=c with a from {prefix remainder, whole-word handled value}, split order {XY, YX},
    step map {P, P.M, M.P}: 12 variants.  (READ/WAY shape = remainder, XY, P)"""
import itertools, json
from smlib import *
D=dictionary(); DS=set(D); MIR={i:mirror(i) for i in range(1,154)}
FS=[f for L in range(1,5) for f in itertools.product('PM',repeat=L) if 'MM' not in ''.join(f)]
def score(key):
    out=[op(key,w) for w in PDD]
    P={i+1:h(gp(t)) for i,t in enumerate(out)}
    Pm=lambda x:P.get(x,x); Mm=lambda x:MIR.get(x,x) if MIR.get(x,999)<=153 else x
    whole=[i+1 for i,t in enumerate(out) if t in DS]; W=set(whole)
    hits=[]
    for f in FS:
        ret=lnk=False
        for w in whole:
            x=w
            for g in reversed(f): x=Pm(x) if g=='P' else Mm(x)   # f applied right-to-left
            if x==w: ret=True
            elif x in W: lnk=True
        hits+= [('S1ret',''.join(f)) ] if ret else []
        hits+= [('S1lnk',''.join(f)) ] if lnk else []
    Arem=[(i+1,h(gp(t[L:]))) for i,t in enumerate(out) for L in range(3,len(t)) if t[:L] in DS]
    Awh=[(w,P[w]) for w in whole]
    steps={'P':Pm,'PM':lambda x:Pm(Mm(x)),'MP':lambda x:Mm(Pm(x))}
    for an,A in (('rem',Arem),('whole',Awh)):
        for order in ('XY','YX'):
            for sn,st in steps.items():
                ok=False
                for b in whole:
                    t=out[b-1]
                    for k in range(1,len(t)):
                        X,Y=h(gp(t[:k])),h(gp(t[k:]))
                        d,c=(X,Y) if order=='XY' else (Y,X)
                        for wa,a in A:
                            if wa==b or a==c: continue
                            x=a
                            for _ in range(d): x=st(x)
                            if x==c: ok=True;break
                        if ok:break
                    if ok:break
                if ok: hits.append(('S2',an,order,sn))
    return hits
real=score((13,23,2)); print(len(real), real)
cnt=[]
for key in itertools.product(range(29),repeat=3): cnt.append(len(score(key)))
import numpy as np; cnt=np.array(cnt)
print('n shapes', 2*len(FS)+12, 'keys mean', cnt.mean(), 'sd', cnt.std(), 'P(>=real)', (cnt>=len(real)).mean(), 'rank', (cnt>len(real)).sum()+1)
json.dump(dict(real=real,n_shapes=2*len(FS)+12,counts=cnt.tolist(),P=float((cnt>=len(real)).mean())),open('../results/t71_shape_bank.json','w'))
