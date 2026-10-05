# T351: hotspot overlay of tonight's special pages, img 17-72; overlaps vs LP2's own page-label shuffles (free, and role-kept: opening / last / inner)
import itertools, collections, numpy as np
P=list(range(17,73))
OPEN={17,20,25,32,40,44,50,57,71}; LAST={19,24,31,39,43,49,56,70,72}
sets={'exceptions':{17,31,40,43,56,71},'grey':{31,39,43,49,72},'edge pairs':{19,70,39,49},'lag5 cases':{26,43,44,53,56,68,72},
      'middle':{43},'composite':{72},'commas':{22,28,37,55,63},'numbers':{32,53,54,55,66,67,68}}
role=lambda i:'open' if i in OPEN else 'last' if i in LAST else 'inner'
cnt=collections.Counter(i for s in sets.values() for i in s)
print('pages in 3+ sets:',[(i,cnt[i],[k for k,s in sets.items() if i in s],role(i)) for i in P if cnt[i]>=3])
print('pages in 2 sets:',[(i,[k for k,s in sets.items() if i in s]) for i in P if cnt[i]==2])
A=[i for i in P if i<=44]; print('memberships half A',sum(cnt[i] for i in A),'half B',sum(cnt[i] for i in P if i>44),'; by role: open',sum(cnt[i] for i in OPEN),'last',sum(cnt[i] for i in LAST),'inner',sum(cnt[i] for i in P if role(i)=='inner'))
print('set sizes by role:',{k:dict(collections.Counter(role(i) for i in s)) for k,s in sets.items()})
names=list(sets); real={(a,b):len(sets[a]&sets[b]) for a,b in itertools.combinations(names,2)}
rng=np.random.default_rng(11); N=5000
groups={'open':sorted(OPEN),'last':sorted(LAST),'inner':[i for i in P if role(i)=='inner']}
def shuffle(mode):
    out={}
    for k,s in sets.items():
        if mode=='free': out[k]=set(rng.choice(P,len(s),replace=False).tolist())
        else:
            ns=set()
            for r,g in groups.items():
                m=sum(role(i)==r for i in s)
                if m: ns|=set(rng.choice(g,m,replace=False).tolist())
            out[k]=ns
    return out
for mode in ('free','role-kept'):
    ge=collections.Counter(); mx=[]
    for t in range(N):
        sh=shuffle(mode)
        for (a,b),v in real.items():
            if len(sh[a]&sh[b])>=v: ge[(a,b)]+=1
        c=collections.Counter(i for s in sh.values() for i in s); mx.append(max(c.values()))
    print(f'\n{mode} shuffles ({N}): max memberships on one page: LP2 {max(cnt.values())}; shuffles reaching it {sum(m>=max(cnt.values()) for m in mx)}')
    for (a,b),v in real.items():
        if v>0: print(f'  {a} & {b}: LP2 {v} {sorted(sets[a]&sets[b])}; shuffles >= {ge[(a,b)]}')
