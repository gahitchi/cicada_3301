# T373: which word-dealing procedures leave a single word-length peak at one lag with no multiples? LP1 plaintext as stand-in (assumption).
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
W=collections.OrderedDict()
for r in R: W.setdefault((r['segment'],r['word_gid']),0); W[(r['segment'],r['word_gid'])]+=1
x0=np.array(list(W.values()),float); n=len(x0)
def prof(x):
    z=(x-x.mean())/x.std(); return np.array([np.mean(z[:-L]*z[L:]) for L in range(1,41)])
rng=np.random.default_rng(3)
shmax=np.array([prof(rng.permutation(x0)).max() for _ in range(200)])
thr=np.quantile(shmax,0.95)
p0=prof(x0); print('LP1 plaintext words',n,'lags 1-3',p0[:3].round(3),'own-shuffle max: median',round(np.median(shmax),3),'95th',round(thr,3))
def pile(x,k): return np.concatenate([x[i::k] for i in range(k)])
def riffle(x,k):
    b=np.array_split(x,k); m=max(map(len,b)); out=[]
    for j in range(m):
        for c in b:
            if j<len(c): out.append(c[j])
    return np.array(out)
def blockrev(x,b): return np.concatenate([x[i:i+b][::-1] for i in range(0,len(x),b)])
def decim(x,k):
    import math
    return x[(np.arange(len(x))*k)%len(x)] if math.gcd(k,len(x))==1 else None
procs={'pile':pile,'riffle':riffle,'blockrev':blockrev,'everykth':decim}
print('proc k: top lag, r, r at 2x, 3x lag; single = top above shuffle 95th and 2x,3x below half of top')
summary=collections.Counter()
for nm,f in procs.items():
    hits=[]
    for k in range(2,31):
        y=f(x0,k)
        if y is None: continue
        p=prof(y); L=int(p.argmax())+1; t=p[L-1]
        m2=p[2*L-1] if 2*L<=40 else np.nan; m3=p[3*L-1] if 3*L<=40 else np.nan
        single= t>thr and not (m2>t/2) and not (m3>t/2)
        if single: hits.append((k,L,round(t,3),None if np.isnan(m2) else round(m2,3)))
        summary[nm,'tested']+=1; summary[nm,'single']+=single
    print(nm,'tested',summary[nm,'tested'],'single peaks',summary[nm,'single'],hits[:12])
# LP2 reference
R2=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=49 and r['kind']=='rune']
W2=collections.OrderedDict()
for r in R2: W2[r['word_gid']]=W2.get(r['word_gid'],0)+1
p2=prof(np.array(list(W2.values()),float)); print('LP2 s1-s6 lag1',round(p2[0],3),'lag12',round(p2[11],3),'lag24',round(p2[23],3),'lag36',round(p2[35],3))
