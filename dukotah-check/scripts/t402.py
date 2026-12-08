import csv, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
wimg=[];cur=None
for r in R:
    if r['word_gid']!=cur: wimg.append(int(r['img'])); cur=r['word_gid']
wimg=np.array(wimg)
sec_of=lambda i: 1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9
marked={2,3,4,7,8}
wm=np.array([sec_of(i) in marked for i in wimg])
units={'quote spans':[23,39,57,57,59,59,70],'commas':[22,28,37,55,63],'apostrophes':[21,38,52,58]}
rng=np.random.default_rng(402); N=100000
for half,(lo,hi) in {'all':(17,72),'A':(17,44),'B':(45,72)}.items():
    m=(wimg>=lo)&(wimg<=hi); share=wm[m].mean()
    new=[i for k in ('quote spans','commas') for i in units[k] if lo<=i<=hi]
    k=sum(sec_of(i) in marked for i in new); n=len(new)
    sim=(rng.random((N,n))<share).sum(1)
    det={kk:(sum(sec_of(i) in marked for i in v if lo<=i<=hi),sum(lo<=i<=hi for i in v)) for kk,v in units.items()}
    print(f"{half}: marked word share {wm[m].sum()}/{m.sum()}; per class (marked/total) {det}; quote+comma {k}/{n}, reached by {(sim>=k).sum()}/{N}")
