# T357: doublet leak condition sweep. Leak slots (86) vs all 12,955 neighbour slots; residues mod 2-40 in 5 frames (book, sentence, section, line, page), rune value, column/line on page, primes, gaps. Null: LP2's own shuffles of the 86 leak positions over the slots (family-wise max).
import csv, json, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
n=len(R); v=np.array([int(r['value']) for r in R])
D=json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json')); L=np.array([d['i'] for d in D])
def index_in(key):
    out=np.zeros(n,int); c=collections.Counter()
    for k,r in enumerate(R): out[k]=c[key(r)]; c[key(r)]+=1
    return out
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
F={'book':np.arange(n),'sentence':index_in(lambda r:r['clause_gid']),'section':index_in(lambda r:sec(int(r['img']))),'line':index_in(lambda r:(r['img'],r['line'])),'page':index_in(lambda r:r['img'])}
slots=np.arange(n-1)
def stat(pos):
    best=(0,None)
    for f,x in F.items():
        xs=x[pos]
        for m in range(2,41):
            h=np.bincount(xs%m,minlength=m); e=len(pos)/m  # approx even share
            # compare with slot distribution
            base=np.bincount(x[slots]%m,minlength=m)/len(slots)*len(pos)
            z=((h-base)**2/np.maximum(base,1e-9)).sum()-(m-1)   # chi2 minus df
            z/=np.sqrt(2*(m-1))
            if z>best[0]: best=(z,(f,m,h.tolist()))
    return best
real=stat(L); print('best residue condition (book/sentence/section/line/page x mod 2-40):',round(real[0],2),real[1][:2],real[1][2])
rng=np.random.default_rng(5); null=[stat(rng.choice(slots,len(L),replace=False))[0] for _ in range(200)]
print('200 shuffles of leak positions: best-condition score median',round(float(np.median(null)),2),'max',round(max(null),2),'>= real',sum(x>=real[0] for x in null))
for m in (5,):
    for f,x in F.items():
        h=np.bincount(x[L]%m,minlength=5); base=np.bincount(x[slots]%5,minlength=5)/len(slots)*len(L)
        print(f'mod 5 in {f}: leaks {h.tolist()} expected {np.round(base,1).tolist()}')
vals=collections.Counter(int(v[i]) for i in L); fr=np.bincount(v,minlength=29)
print('rune value: leaks per value',[vals[k] for k in range(29)]); print('  max',max(vals.values()),'value',max(vals,key=vals.get),'; expected per value (by frequency) range',round(fr.min()/n*86,1),'-',round(fr.max()/n*86,1))
nv=[max(collections.Counter(v[rng.choice(slots,86,replace=False)]).values()) for _ in range(2000)]; print('  shuffles: max per value median',int(np.median(nv)),'>= real',sum(x>=max(vals.values()) for x in nv),'of 2000')
col=F['line'][L]; print('column on line (0-based, bins of 5):',np.bincount(np.minimum(col//5,5)).tolist(),'slots',np.bincount(np.minimum(F['line'][slots]//5,5)).tolist())
ln=np.array([int(R[i]['line']) for i in L]); print('line on page 0-11:',np.bincount(ln,minlength=12).tolist())
isp=lambda k:k>1 and all(k%p for p in range(2,int(k**.5)+1))
pr=sum(isp(i) for i in L); prs=sum(isp(i) for i in slots); print('prime book positions:',pr,'of 86; expected',round(prs/len(slots)*86,1))
g=np.diff(np.sort(L)); print('gaps: mean',round(g.mean(),1),'median',int(np.median(g)),'min',g.min(),'max',g.max(),'; gap mod 5',np.bincount(g%5,minlength=5).tolist())
A_=sum(int(R[i]['img'])<=44 for i in L); print('halves A/B',A_,86-A_,'; slots A',sum(int(R[i]['img'])<=44 for i in slots))
