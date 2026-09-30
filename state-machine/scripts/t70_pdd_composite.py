"""T70: is the PDTH composite (READ|x -> a, WORD=X|Y -> d,c, P^d(a)=c; GAP mirror closure) special among all 29^3 keys?
Frozen family (written before the run): operator = reverse word, key-cipher mod 29, key restarts per word (the PDD rule).
Dictionary = wordfreq top-20k English, all rune spellings, >=3 runes.
C1 = exists word A with a dictionary prefix (>=3 runes) and non-empty remainder R, a=h(GP(R)); and a different word B that is
     wholly a dictionary word, split X|Y (both non-empty), d=h(GP(X)), c=h(GP(Y)), with P^d(a)==c.
C2 = exists node x with out[M(x)] wholly a dictionary word and P(P(M(x)))==x   (the GAP closure shape).
C3 = number of whole-word dictionary hits.
Also run the same with the PDTH key over every 153-word stretch of LP2 starting at a section (paragraph) start."""
import json, itertools, sys
from smlib import *
D=dictionary(); PRE={s[:L] for s in D for L in range(3,len(s)+1)} ; DS=set(D)
MIR={i:mirror(i) for i in range(1,154)}
def analyse(key, words):
    out=[op(key,w) for w in words]; n=len(out)
    P={i+1:h(gp(t)) for i,t in enumerate(out)}
    whole=[i+1 for i,t in enumerate(out) if t in DS]
    A=[]
    for i,t in enumerate(out):
        for L in range(3,len(t)):
            if t[:L] in DS: A.append((i+1,h(gp(t[L:]))))
    c1=[]
    for b in whole:
        t=out[b-1]
        for k in range(1,len(t)):
            d=h(gp(t[:k])); c=h(gp(t[k:]))
            for (wa,a) in A:
                if wa==b or a==c: continue
                x=a
                for _ in range(d): x=P.get(x,x) if x<=n else x
                if x==c: c1.append((wa,b,k,a,d,c))
    c2=[x for x in range(1,n+1) if MIR[x]<=n and MIR[x] in whole and P.get(P[MIR[x]],-1)==x]
    return len(whole),c1,c2
if __name__=='__main__':
    K=(13,23,2)
    w,c1,c2=analyse(K,PDD)
    real=dict(whole=w,c1=len(c1),c2=len(c2),c1_list=c1,c2_list=c2)
    print('PDTH',real)
    res=[]
    for key in itertools.product(range(29),repeat=3):
        w,c1,c2=analyse(key,PDD); res.append((key,w,len(c1),len(c2)))
    N=len(res)
    f=lambda cond: sum(1 for r in res if cond(r))/N
    summ=dict(n_keys=N,
      P_whole_ge=f(lambda r:r[1]>=real['whole']),
      P_c1_ge1=f(lambda r:r[2]>=1), P_c1_ge=f(lambda r:r[2]>=real['c1']),
      P_c2_ge1=f(lambda r:r[3]>=1), P_both=f(lambda r:r[2]>=1 and r[3]>=1),
      P_all3=f(lambda r:r[2]>=1 and r[3]>=1 and r[1]>=real['whole']))
    print(summ)
    json.dump(dict(real=real,summary=summ,per_key=[list(r[0])+list(r[1:]) for r in res]),open('../results/t70_keys.json','w'))
