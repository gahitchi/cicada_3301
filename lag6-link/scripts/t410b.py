# T410b: in-word equality at lags 2-9 vs synthetic soft-resample streams (LP2 word breaks); affine by word length per half
import csv,numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind']=='rune' and r['part']=='LP2' and 17<=int(r['img'])<=72]
v=np.array([int(r['value']) for r in R]); w=np.array([int(r['word_gid']) for r in R]); img=np.array([int(r['img']) for r in R])
A=img<=44
def eq(x,l): m=(x[l:]==x[:-l])&(w[l:]==w[:-l]); return int(m.sum()),int((m&A[:-l]).sum()),int((m&~A[:-l]).sum())
def soft(rng,n,s=0.8363):
    x=rng.integers(0,29,n); r=rng.integers(0,29,n); u=rng.random(n)
    for i in range(1,n):
        if x[i]==x[i-1] and u[i]<s: x[i]=r[i]
    return x
rng=np.random.default_rng(4102); sims=[soft(rng,len(v)) for _ in range(300)]
print('lag  real(all,A,B)  synthetic mean(all,A,B)  synth<=real all')
for l in range(2,10):
    o=eq(v,l); s=np.array([eq(x,l) for x in sims])
    print(l,o,tuple(np.round(s.mean(0),1)),int((s[:,0]<=o[0]).sum()))
# affine hits by word length and half (post-hoc look)
L={};
for g in np.unique(w): L[g]=(w==g).sum()
wl=np.array([L[g] for g in w])
m=(w[6:]==w[:-6]); hit=m&(v[6:]==(24-2*v[:-6])%29)
for lo,hi in ((7,7),(8,8),(9,9),(10,10),(11,99)):
    k=(wl[:-6]>=lo)&(wl[:-6]<=hi)
    print('len',lo,hi,'pairs A/B',int((m&k&A[:-6]).sum()),int((m&k&~A[:-6]).sum()),'hits A/B',int((hit&k&A[:-6]).sum()),int((hit&k&~A[:-6]).sum()))
