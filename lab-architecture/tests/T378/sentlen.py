# T378: words per sentence (clause), LP2 s1-s6 and s7-s9 vs LP1 plaintext as is and after a fixed 12-block reorder with end marks travelling with their words (LP1 stand-in assumption).
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
def lens(ends,n):
    e=sorted(set(ends)); prev=-1; out=[]
    for i in e: out.append(i-prev); prev=i
    return np.array(out)
def desc(l): return f"n {len(l):3d} mean {l.mean():5.1f} sd {l.std():5.1f} quartiles {np.percentile(l,[25,50,75]).tolist()} max {l.max():3d}  1-3 words {int((l<=3).sum()):3d}"
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],(int(r['img']),r['clause_gid']))
wl=list(W.values())
for nm,lo,hi in (('LP2 s1-s6',17,49),('LP2 s7-s9',50,72)):
    g=[w for w in wl if lo<=w[0]<=hi]; e=[i for i in range(len(g)) if i==len(g)-1 or g[i+1][1]!=g[i][1]]
    print(f"{nm:22s}",desc(lens(e,len(g))))
L=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
V=collections.OrderedDict()
for r in L: V.setdefault((r['segment'],r['word_gid']),r['clause_gid'])
cl=list(V.values()); n=len(cl); e0=[i for i in range(n) if i==n-1 or cl[i+1]!=cl[i]]
print(f"{'LP1 plaintext as is':22s}",desc(lens(e0,n)))
rng=np.random.default_rng(4); agg=collections.defaultdict(list)
for t in range(200):
    perm=rng.permutation(12); pos=np.arange(n)
    newpos=pos.copy()
    for b in range(0,n-n%12,12): newpos[b:b+12]=b+perm   # word at block offset c goes to offset perm[c]
    l=lens([int(newpos[i]) for i in e0],n)
    agg['mean'].append(l.mean()); agg['sd'].append(l.std()); agg['short'].append(int((l<=3).sum())); agg['n'].append(len(l)); agg['med'].append(np.median(l))
print(f"{'LP1 fixed 12-reorder':22s} (medians of 200) n {np.median(agg['n'])} mean {np.median(agg['mean']):.1f} sd {np.median(agg['sd']):.1f} median {np.median(agg['med'])}  1-3 words {np.median(agg['short'])} (range {min(agg['short'])}-{max(agg['short'])})")
