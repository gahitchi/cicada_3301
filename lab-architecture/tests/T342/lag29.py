# T344: long words 29 apart in s7-s9 — lag profile 1-60, 8+ pair counts, own-shuffle null
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
L=np.array([len(w) for w in W.values()])
for a,b,name in ((0,1783,'s1-s6'),(1783,len(L),'s7-s9')):
    x=L[a:b]; lg=(x>=8).astype(float); n=len(x)
    cnt={k:int((lg[:-k]*lg[k:]).sum()) for k in range(1,61)}; exp=lg.sum()**2/n**2
    top=sorted(cnt.items(),key=lambda t:-t[1])[:6]
    print(name,'8+ words',int(lg.sum()),'pairs at lag 12/29/58:',cnt[12],cnt[29],cnt[58],'expected per lag ~',round(exp*(n-29),1),'top lags',top)
    z=(x-x.mean())/x.std(); print('  mean z*z lag 12',round(float(np.mean(z[:-12]*z[12:])),3),'lag 29',round(float(np.mean(z[:-29]*z[29:])),3))
    rng=np.random.default_rng(5); mx=[]
    for t in range(500):
        s=rng.permutation(lg); mx.append(max((s[:-k]*s[k:]).sum() for k in range(1,61)))
    print('  500 own-shuffles: max 8+ pair count over lags 1-60, median',int(np.median(mx)),'>= LP2 top',int((np.array(mx)>=top[0][1]).sum()))
