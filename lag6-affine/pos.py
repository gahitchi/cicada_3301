import csv,numpy as np,collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if 15<=int(r['page'])<=70]
W=[];key=None
for r in R:
    k=(r['word_gid'],r['page'])
    if k!=key: W.append([]);key=k
    W[-1].append(int(r['value']))
W=[np.array(w) for w in W]
f=lambda ws: collections.Counter(i for w in ws for i in range(len(w)-6) if w[i+6]==(27*w[i]+24)%29)
real=f(W); rng=np.random.default_rng(9)
S=[f([rng.permutation(w) for w in W]) for _ in range(500)]
n=collections.Counter(i for w in W for i in range(len(w)-6))
for i in range(6): print(i,'pairs',n[i],'real',real[i],'shuffle mean',round(np.mean([s[i] for s in S]),1))
