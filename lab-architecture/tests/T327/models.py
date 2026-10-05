# T327b: in-word equal-pair counts at lags 2-10, real LP2 vs operations applied to English in LP2's word-length slots
import sys, numpy as np, collections
sys.path.insert(0,'/mnt/project-files/lab-architecture')
from bench.data import lp2
from bench import lm, gp, cipher
L=lp2(); rng=np.random.default_rng(327); wl=L.word_lens; st=L.word_start
def prof(c):
    out=[]
    for lag in range(2,11):
        e=0
        for s,n in zip(st,wl):
            if n>lag: v=c[s:s+n]; e+=int((v[lag:]==v[:-lag]).sum())
        out.append(e)
    return out
print('real LP2 in-word equal pairs lag 2-10:',prof(L.c))
pool=collections.defaultdict(list)
for name in ('1661.txt','pp.txt','2701.txt'):
    for w in lm.corpus_words(name):
        v=gp.letters(w)
        if v: pool[len(v)].append(v)
def plain():
    return np.concatenate([pool[n][rng.integers(len(pool[n]))] if pool[n] else rng.integers(0,29,n) for n in wl])
def skipenc(p,k):
    c,_,_=cipher.encrypt(p,cipher.KeySource(keys=k),coin='independent',q=0.8,rng=rng); return c
pos=np.concatenate([np.arange(n) for n in wl])
models={
 'flat key + skip':lambda p: skipenc(p,rng.integers(0,29,len(p)*2)),
 'plaintext itself (no key)':lambda p: p,
 'key restarts each word (same 20-value key) + skip':lambda p: (lambda K:(p+K[np.minimum(pos,19)])%29)(rng.integers(0,29,20)),
 'key from the previous rune (autokey-like c=p+p_prev)':lambda p: (p+np.r_[0,p[:-1]])%29,
}
for nm,f in models.items():
    acc=np.zeros(9)
    for _ in range(40): acc+=prof(f(plain()))
    print(f'{nm}: mean over 40 runs',np.round(acc/40,1).tolist())
