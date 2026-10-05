# T340: word-length lag profile 1-40 in G1 (s1-s6, words 0-1782) vs G2 (s7-s9); peaks at 12 and its multiples?
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
L=np.array([len(w) for w in W.values()],float)
for name,x in (('s1-s6',L[:1783]),('s7-s9',L[1783:])):
    z=(x-x.mean())/x.std()
    prof=[(k,round(float(np.mean(z[:-k]*z[k:])),3)) for k in range(1,41)]
    top=sorted(prof,key=lambda t:-t[1])[:6]
    print(name,'words',len(x),'top lags',top)
    print('  lags 12,24,36:',[p for p in prof if p[0] in (12,24,36)],' 11,13,23,25:',[p for p in prof if p[0] in (11,13,23,25)])
    rng=np.random.default_rng(2); mx=[max(np.mean(s[:-k]*s[k:]) for k in range(1,41)) for s in (rng.permutation(z) for _ in range(200))]
    print('  200 own-shuffles: max over lags 1-40, median',round(float(np.median(mx)),3),'shuffles >= LP2 top',int((np.array(mx)>=top[0][1]).sum()))
