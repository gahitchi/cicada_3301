# T328: in-word equal pairs at lags 4-6 by word length and half, real vs flat key + skip (English in LP2 slots, 60 runs)
import sys, numpy as np, collections
sys.path.insert(0,'/mnt/project-files/lab-architecture')
from bench.data import lp2
from bench import lm, gp, cipher
L=lp2(); rng=np.random.default_rng(328); wl=np.array(L.word_lens); st=np.array(L.word_start)
half=np.array([0 if s< L.c.size//2 else 1 for s in st])  # placeholder, replaced below
import csv
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if 17<=int(r['img'])<=72]
img=np.array([int(r['img']) for r in R])
half=np.array(['A' if img[s]<=44 else 'B' for s in st])
def tab(c):
    t=collections.Counter()
    for s,n,h in zip(st,wl,half):
        v=c[s:s+n]; nb=min(n,11)
        for lag in (4,5,6):
            if n>lag:
                e=int((v[lag:]==v[:-lag]).sum()); t[(lag,nb,h)]+=e
                for k in np.nonzero(v[lag:]==v[:-lag])[0]: t[('pos',lag,int(k),h)]+=1
    return t
real=tab(L.c)
pool=collections.defaultdict(list)
for name in ('1661.txt','pp.txt','2701.txt'):
    for w in lm.corpus_words(name):
        v=gp.letters(w)
        if v: pool[len(v)].append(v)
acc=collections.Counter(); N=60
for _ in range(N):
    p=np.concatenate([pool[n][rng.integers(len(pool[n]))] if pool[n] else rng.integers(0,29,n) for n in wl])
    c,_,_=cipher.encrypt(p,cipher.KeySource(keys=rng.integers(0,29,len(p)*2)),coin='independent',q=0.8,rng=rng)
    acc.update(tab(c))
print('word length | lag4 real/sim | lag5 real/sim | lag6 real/sim   (half A ; half B)')
for nb in range(5,12):
    row=[]
    for h in 'AB':
        row.append(' '.join(f"{real[(lag,nb,h)]}/{acc[(lag,nb,h)]/N:.1f}" for lag in (4,5,6)))
    print(f"{nb if nb<11 else '11+'}: A {row[0]}  ; B {row[1]}")
print('lag5 by start position (A real/sim ; B real/sim):',[(k,f"{real[('pos',5,k,'A')]}/{acc[('pos',5,k,'A')]/N:.1f}",f"{real[('pos',5,k,'B')]}/{acc[('pos',5,k,'B')]/N:.1f}") for k in range(6)])
print('lag6 by start position:',[(k,f"{real[('pos',6,k,'A')]}/{acc[('pos',6,k,'A')]/N:.1f}",f"{real[('pos',6,k,'B')]}/{acc[('pos',6,k,'B')]/N:.1f}") for k in range(5)])
