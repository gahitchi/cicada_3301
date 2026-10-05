# T318: do rune centres form a lattice? advance (rune pitch), line pitch, line-to-line x offset of rune positions
import csv, numpy as np, collections
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['verify'] in ('ok','MISMATCH') and r['x']]
by=collections.defaultdict(list)
for r in R: by[(int(r['img']),int(r['line']))].append((int(float(r['x'])),int(float(r['y']))))
groups={'LP1 img1-16':range(1,17),'half A 17-44':range(17,45),'half B 45-72':range(45,73),'end 73-74':range(73,75)}
for g,imgs in groups.items():
    adv=[];lp=[];off=[];mod=[]
    for i in imgs:
        lines=sorted([k for k in by if k[0]==i],key=lambda k:k[1])
        for a,b in zip(lines,lines[1:]):
            xa=np.array(sorted(x for x,_ in by[a])); xb=np.array(sorted(x for x,_ in by[b]))
            ya=np.median([y for _,y in by[a]]); yb=np.median([y for _,y in by[b]])
            if b[1]==a[1]+1: lp.append(yb-ya)
            # offset of each rune on line b to nearest rune on line a, as fraction of local advance
            for x in xb:
                d=xa-x; j=np.argmin(np.abs(d)); off.append(d[j])
        for k in lines:
            xs=np.array(sorted(x for x,_ in by[k])); adv+=list(np.diff(xs))
    adv=np.array(adv); off=np.array(off); lp=np.array(lp)
    a=adv[(adv>20)&(adv<200)]
    print(f'{g}: rune advances n {len(a)} median {np.median(a):.0f} px, quartiles {np.percentile(a,25):.0f}-{np.percentile(a,75):.0f}, distinct values {len(set(a))}')
    print(f'   line pitch median {np.median(lp):.0f}, quartiles {np.percentile(lp,25):.0f}-{np.percentile(lp,75):.0f}')
    h=np.histogram(np.abs(off),bins=[0,5,10,20,30,40,50,60,80,200])[0]
    print(f'   |x offset to nearest rune on line above| px bins 0-5,5-10,10-20,20-30,30-40,40-50,50-60,60-80,80+: {list(h)}')
    print(f'   fraction-style raw: offsets <=5 px {int((np.abs(off)<=5).sum())} of {len(off)}; around half advance (|off| {np.median(a)/2-8:.0f}-{np.median(a)/2+8:.0f}) {int(((np.abs(off)>np.median(a)/2-8)&(np.abs(off)<np.median(a)/2+8)).sum())}')
# shuffled internal check: same lines, each line shifted by a random x
