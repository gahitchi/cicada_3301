# Review check R2: is the lag-5 echo split specific to integer sum parity (= bit 0 of the XOR of a
# word's indices), or does any bit of the word XOR split it too (as a bitwise / XOR cipher would allow)?
# Family: 5 bits + sum mod 4 classes (descriptive). Null: shuffle labels among same-length words.
import csv, collections, numpy as np, math
from functools import reduce
rng = np.random.default_rng(29)
R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw = collections.OrderedDict()
for r in R: byw.setdefault(int(r['word_gid']), []).append(int(r['value']))
ws = list(byw.values()); N=len(ws); H=N//2
def echo(w): return sum(w[i]==w[i+5] for i in range(len(w)-5)), max(0,len(w)-5)
E = [echo(w) for w in ws]
def z(lab, idx=range(N)):
    a=[0,0,0,0]
    for i in idx:
        h,t=E[i]; a[2*lab[i]]+=h; a[2*lab[i]+1]+=t
    p=(a[0]+a[2])/(a[1]+a[3]); return (a[0]/a[1]-a[2]/a[3])/math.sqrt(p*(1-p)*(1/a[1]+1/a[3])), a
bylen=collections.defaultdict(list)
for i,w in enumerate(ws): bylen[len(w)].append(i)
def shuf(lab):
    l=list(lab)
    for L,ix in bylen.items():
        p=rng.permutation(ix)
        for i,j in zip(ix,p): l[i]=lab[j]
    return l
X=[reduce(lambda a,b:a^b,w) for w in ws]
labs={'sum parity (bit0)':[(sum(w)%2) for w in ws]}
for b in range(1,5): labs['xor bit%d'%b]=[(x>>b)&1 for x in X]
labs['sum mod 4 in {0,1}']=[int(sum(w)%4<2) for w in ws]
labs['sum mod 4 in {0,3}']=[int(sum(w)%4 in (0,3)) for w in ws]
for nm,lab in labs.items():
    zz,a=z(lab); za,_=z(lab,range(H)); zb,_=z(lab,range(H,N))
    null=[abs(z(shuf(lab))[0]) for _ in range(2000)]
    print('%-22s label0 %d/%d label1 %d/%d  z %+.2f (A %+.2f B %+.2f)  |z| null reach %d/2000' % (nm,a[0],a[1],a[2],a[3],zz,za,zb,sum(n>=abs(zz) for n in null)))
