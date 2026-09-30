import csv,collections,numpy as np
from lm import make,runes
SC={'letter':make(False),'digraph':make(True)}
exec(open('t41.py').read().split("KEYS=")[0].split("SC={")[0])
def primes(n):
    s=[];k=2
    while len(s)<n:
        if all(k%p for p in s if p*p<=k): s.append(k)
        k+=1
    return s
PR=primes(400)
DC=[4,1,17,7,7,2,15,24,24,24,25,13]; DCP=[PR[v]%29 for v in DC]
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['solved']!='True']
PG=collections.OrderedDict()
for r in sorted(R,key=lambda r:int(r['rune_gid'])): PG.setdefault(int(r['page']),[]).append(int(r['value']))
N=150
pages=[np.array(v[:N]) for v in PG.values() if len(v)>=N]
def keystream(c,K,frule):
    if not frule: return np.array(K)[np.arange(len(c))%len(K)], np.zeros(len(c),bool)
    ks=[];j=0;bare=[]
    for x in c:
        if x==0: ks.append(0); bare.append(True)
        else: ks.append(K[j%len(K)]); j+=1; bare.append(False)
    return np.array(ks),np.array(bare)
def decs(keys):
    rows=[]
    for K in keys:
        for fr in (False,True):
            for c in pages:
                k,b=keystream(c,K,fr)
                for m in range(3):
                    p=[(c-k)%29,(c+k)%29,(k-c)%29][m]; p=np.where(b,0,p); rows.append(p)
    return np.array(rows)
def stat(keys):
    D=decs(keys); return {d:float(f(D).max()) for d,f in SC.items()}
real=stat([DC,DCP]); print('real best page score',real)
rng=np.random.default_rng(4141); null={d:[] for d in SC}
for t in range(2000):
    s=stat([list(rng.integers(0,29,12)),list(rng.integers(0,29,12))])
    for d in SC: null[d].append(s[d])
for d in SC:
    n=np.array(null[d]); print(f'E {d}: real {real[d]:.3f} null {n.mean():.3f}±{n.std():.3f} P {(1+(n>=real[d]).sum())/2001:.4f}')
# control: page 0 replaced by English under the drop-cap key
eng=runes(open('gutenberg/chesterton-thursday.txt').read()[80000:90000],False)[:N]
pages[0]=(eng+np.array(DC)[np.arange(N)%12])%29
c=stat([DC,DCP]); print('control (English page keyed with drop caps):',c)
