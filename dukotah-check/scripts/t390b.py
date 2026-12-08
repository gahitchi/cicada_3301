import json, numpy as np, csv
D=json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json'))
pos=np.array(sorted(d['i'] for d in D)); N=12955; n=86
rng=np.random.default_rng(29)
def sparse(p,L=1650):
    return min(((p>=s)&(p<s+L)).sum() for s in range(0,N-L+1,5))
def max3(p):
    g=np.diff(np.concatenate([[0],p,[N]])); return max(g[k:k+3].sum() for k in range(len(g)-2))
sr=sparse(pos); m3=max3(pos)
ns=np.array([sparse(np.sort(rng.choice(N,n,replace=False))) for _ in range(2000)])
n3=np.array([max3(np.sort(rng.choice(N,n,replace=False))) for _ in range(20000)])
print('sparsest 1650 window real',sr,'shuffles as sparse',(ns<=sr).sum(),'of 2000 median',np.median(ns))
print('longest 3 consecutive gaps real',m3,'shuffles reach',(n3>=m3).sum(),'of 20000')
# rate per quarter of LP2 stream
q=np.array_split(np.arange(N),8); print('per eighth', [int(((pos>=a[0])&(pos<=a[-1])).sum()) for a in q])
# map stream positions to img
img={}
lp2=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune']
print(len(lp2))
for k in (1037,1590,1980,2739,3139,3851,4388):
    r=lp2[k]; print(k,'img',r['img'],'line',r['line'])
