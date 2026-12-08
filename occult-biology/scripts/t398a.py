import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and r['part']!='LP1' and 17<=int(r['img'])<=72]
R.sort(key=lambda r:int(r['rune_gid']))
print('LP2 runes',len(R))
cuts=np.cumsum([729,1145,1729,1903,1021,1433,1680,3008,308])
W=collections.OrderedDict()
for i,r in enumerate(R):
    s=int(np.searchsorted(cuts,i,side='right'))+1
    if r['word_gid'] not in W: W[r['word_gid']]=[s,0,int(r['img'])]
    W[r['word_gid']][1]+=1
sec=np.array([v[0] for v in W.values()]); x=np.array([v[1] for v in W.values()],float); img=np.array([v[2] for v in W.values()])
print('words',len(x),'per section',[int((sec==s).sum()) for s in range(1,10)])
def prof(x):
    z=(x-x.mean())/x.std(); return np.array([np.mean(z[:-L]*z[L:]) for L in range(1,41)])
rng=np.random.default_rng(398)
def judge(name,y,N=2000):
    p=prof(y); sh=np.array([prof(rng.permutation(y)) for _ in range(N)])
    thr=np.quantile(sh.max(1),0.95); L=int(p.argmax())+1; t=p[L-1]
    single=t>thr and all(not(k*L<=40 and p[k*L-1]>t/2) for k in (2,3))
    r13=(sh[:,12]>=p[12]).sum(); r17=(sh[:,16]>=p[16]).sum()
    top3=np.argsort(-p)[:3]+1
    print(f"{name:14s} n={len(y):4d} top lags {list(top3)} r={t:.3f} thr95(max)={thr:.3f} single={single} | r13={p[12]:.3f} ({r13}/{N} shuffles >=) r17={p[16]:.3f} ({r17}/{N}) r12={p[11]:.3f}")
    return p
judge('s1-s6 (ctrl)',x[sec<=6])
for s in (5,7,8,9): judge(f's{s}',x[sec==s])
y=x[sec==8]; h=len(y)//2
judge('s8 first half',y[:h]); judge('s8 second half',y[h:])
judge('s7-s9',x[sec>=7])
# planted control: lag-13 echo in shuffled s8
hits=0
for k in range(20):
    z=rng.permutation(y).copy()
    for i in range(len(z)-13):
        if rng.random()<0.2: z[i+13]=z[i]
    p=prof(z); hits+= int(p.argmax())+1==13
print('planted lag-13 (20% copies) top lag = 13 in',hits,'of 20')
