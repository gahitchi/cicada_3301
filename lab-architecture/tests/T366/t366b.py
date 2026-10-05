exec(open('T366/t366.py').read().split('real=pairs(lid)')[0])
def lagc(L,k,diff=0):
    c=collections.Counter()
    for w in words if k>=5 else allw:
        for j in w[:-k]:
            if len(w)<=k: continue
            x='x' if L[j]!=L[j+k] else 's'; c[x+'n']+=1; c[x+'e']+=int((v[j+k]-v[j])%29==diff)
    return c
allw=[w for w in W.values() if len(w)>=3]; words=allw
print('lag: cross eq/pairs (line-shift median, shifts >= real) | same eq/pairs')
for k in range(2,9):
    r=lagc(lid,k); sh=[lagc(np.roll(lid,s),k)['xe'] for s in [d for d in range(-12,13) if d]]
    print(k, r['xe'],'/',r['xn'],' (',np.median(sh),sum(x>=r['xe'] for x in sh),') |',r['se'],'/',r['sn'])
print('lag 5 by difference, crossing pairs real vs line-shift median:')
out=[]
for d in range(29):
    r=lagc(lid,5,d)['xe']; sh=[lagc(np.roll(lid,s),5,d)['xe'] for s in (-9,-6,-3,3,6,9)]
    out.append((d,r,np.median(sh)))
print([o for o in out if abs(o[1]-o[2])>=6])
# line-number base: all crossing lag-5 pairs by line number
B=collections.Counter(); E=collections.Counter()
for w in words:
    for j in w[:-5]:
        if len(w)>5 and lid[j]!=lid[j+5]: B[lnum[j]]+=1; E[lnum[j]]+=int(v[j]==v[j+5])
print('by line: echo/crossing',[(l,E[l],B[l]) for l in sorted(B)])
