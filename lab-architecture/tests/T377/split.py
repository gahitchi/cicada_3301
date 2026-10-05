# T377: T359's statistics (inside-minus-edge adjacent word-length product; spread of unit means) for sentences and paragraphs, per group, shuffles within the group.
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R:
    if r['word_gid'] not in W: W[r['word_gid']]=[0,int(r['img']),r['clause_gid'],r['paragraph']]
    W[r['word_gid']][0]+=1
wl=list(W.values()); rng=np.random.default_rng(9)
def stats(x,u):
    z=(x-x.mean())/x.std(); p=z[:-1]*z[1:]; ins=u[:-1]==u[1:]
    d=p[ins].mean()-p[~ins].mean()
    means=[x[u==k].mean() for k in np.unique(u)]
    return d,np.std(means)
for nm,lo,hi in (('s1-s6',17,49),('s7-s9',50,72)):
    g=[w for w in wl if lo<=w[1]<=hi]; x=np.array([w[0] for w in g],float)
    for un,ix in (('sentence',2),('paragraph',3)):
        u=np.array([hash(w[ix]) for w in g]); d,s=stats(x,u)
        sh=[stats(rng.permutation(x),u) for _ in range(2000)]
        print(f"{nm} {un:9s} units {len(set(u)):3d}: inside-edge {d:+.3f} (shuffles >= {sum(a>=d for a,b in sh)}, <= {sum(a<=d for a,b in sh)}), spread {s:.3f} (shuffles >= {sum(b>=s for a,b in sh)}) /2000")
    z=(x-x.mean())/x.std(); print(f"  {nm} lag1 {np.mean(z[:-1]*z[1:]):+.3f}")
