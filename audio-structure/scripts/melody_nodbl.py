# T386b: same melody counts against shuffles that keep the real number of equal neighbours (doublet-skip rule built into the null)
exec(open('/mnt/project-files/audio-structure/scripts/melody.py').read().split("for nm,parts in")[0])
def eqn(a): return int((a[1:]==a[:-1]).sum())
def shuf_keep(parts):
    out=[]
    for a in parts:
        target=eqn(a); b=rng.permutation(a)
        while eqn(b)>target:
            idx=np.where(b[1:]==b[:-1])[0]+1
            for i in idx:
                j=rng.integers(len(b)); b[i],b[j]=b[j],b[i]
        out.append(b)
    return out
for nm,parts in (('LP2 cipher',lp2),('LP1 cipher',lp1c),('LP1 plain',lp1p)):
    s=stats(parts); sh=[stats(shuf_keep(parts)) for _ in range(200)]
    print(f'== {nm} vs shuffles with at most the real equal-neighbour count')
    for k in ('consonant','unison','smooth','turns'):
        v=np.array([x[k] for x in sh]); print(f'  {k:9s} real {s[k]:5d}  shuffles median {int(np.median(v)):5d}  range {v.min()}-{v.max()}  >= real {int((v>=s[k]).sum())}/200  <= real {int((v<=s[k]).sum())}/200')
