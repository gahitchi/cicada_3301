import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=49 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W[r['word_gid']]=W.get(r['word_gid'],0)+1
x=np.array(list(W.values()),float); z=(x-x.mean())/x.std(); n=len(z)
pr=z[:-12]*z[12:]; ph=np.arange(n-12)%12
real=[pr[ph==c].mean() for c in range(12)]
print('s1-s6 words',n,'lag-12 mean product by phase (word index mod 12):',np.round(real,3).tolist(),'positive phases',sum(v>0 for v in real))
rng=np.random.default_rng(5); pos=[]
for _ in range(500):
    y=rng.permutation(z); q=y[:-12]*y[12:]; pos.append(sum(q[ph==c].mean()>0 for c in range(12)))
pos=np.array(pos); print('shuffles: positive phases median',np.median(pos),'>= real',(pos>=sum(v>0 for v in real)).sum(),'/500')
# halves of the phase set: top 3 phases share of total
s=np.sort(real)[::-1]; print('top-3 phase share of the sum',round(s[:3].sum()/sum(real),2))
