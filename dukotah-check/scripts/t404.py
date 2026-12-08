import csv, numpy as np
from collections import Counter
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
v=np.array([int(r['value']) for r in R]); img=np.array([int(r['img']) for r in R]); N=len(v)
ws=[];cur=None
for k,r in enumerate(R):
    if r['word_gid']!=cur: ws.append(k); cur=r['word_gid']
wl=np.diff(ws+[N])
def cells(shift, lo, hi):
    # word starts shifted by 'shift', same lengths in order (wrap stream)
    out={'value':Counter(),'pos':Counter(),'page':Counter(),'wlen':Counter()}; tot=0
    for s,n in zip(ws,wl):
        s2=(s+shift)%N
        if not(lo<=img[s]<=hi) or n<7: continue
        idx=(s2+np.arange(n))%N; w=v[idx]
        for j in range(n-6):
            if w[j]==w[j+6]:
                tot+=1; out['value'][int(w[j])]+=1; out['pos'][min(j,3)]+=1; out['page'][int(img[s])]+=1; out['wlen'][min(n,11)]+=1
    return tot,out
shifts=[d for d in range(-40,41) if d]
for half,(lo,hi) in {'A':(17,44),'B':(45,72)}.items():
    rt,ro=cells(0,lo,hi); S=[cells(d,lo,hi) for d in shifts]
    print(f"half {half}: real {rt}, shift median {np.median([s[0] for s in S])}")
    for b in ['value','pos','page','wlen']:
        keys=sorted(set(ro[b])|set(k for s in S for k in s[1][b]))
        med={kk:float(np.median([s[1][b][kk] for s in S])) for kk in keys}
        def top(o,med=med,keys=keys):
            defs={kk:med[kk]-o.get(kk,0) for kk in keys}; kb=max(defs,key=defs.get); tot=sum(max(x,0) for x in defs.values()); return kb,defs[kb],(defs[kb]/tot if tot>0 else 0)
        k,D,sh=top(ro[b]); nul=[top(s[1][b])[1] for s in S]
        verdict='CONCENTRATED' if (sum(x<D for x in nul)>=76 and sh>=0.5) else 'SPREAD'
        print(f"  {b}: top cell {k} deficit {D:.1f} (share {sh:.2f}); shifts below it {sum(x<D for x in nul)}/80 -> {verdict}")
        if b in ('pos','wlen'): print('     real',dict(sorted(ro[b].items())),'expected',{k:med[k] for k in keys})
