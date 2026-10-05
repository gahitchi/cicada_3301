# T360-T365: six ranked traces (decision ledger s12). Raw counts; controls named per test.
import csv, collections, json, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v)
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
W=collections.OrderedDict()
for k,r in enumerate(R): W.setdefault(r['word_gid'],[]).append(k)
st=np.array([w[0] for w in W.values()]); ln=np.array([len(w) for w in W.values()])
shifts=list(range(-40,0))+list(range(1,41))
print('=== T360 distance-5 difference 0 (extra) and difference 19 (missing): which words and sections')
def k5(d):
    s0=collections.Counter(); s19=collections.Counter(); w0=set(); w19=set()
    for j,(s,L) in enumerate(zip(st,ln)):
        a=s+d
        if a<0 or a+L>n or L<6: continue
        w=v[a:a+L]; df=(w[5:]-w[:-5])%29; S=sec(int(R[s]['img']))
        c0=int((df==0).sum()); c19=int((df==19).sum())
        s0[S]+=c0; s19[S]+=c19
        if c0: w0.add(j)
        if c19: w19.add(j)
    return s0,s19,w0,w19
r0,r19,W0,W19=k5(0); SH=[k5(d) for d in shifts]
print('section: d0 real/shift-median, d19 real/shift-median')
for S in range(1,10): print(f'  s{S}: d0 {r0[S]}/{int(np.median([x[0][S] for x in SH]))}  d19 {r19[S]}/{int(np.median([x[1][S] for x in SH]))}')
for h,secs in (('A',range(1,6)),('B',range(6,10))):
    print(f' half {h} (sections {list(secs)}; s6 counted with B here): d0 {sum(r0[s] for s in secs)}/{int(np.median([sum(x[0][s] for s in secs) for x in SH]))}, d19 {sum(r19[s] for s in secs)}/{int(np.median([sum(x[1][s] for s in secs) for x in SH]))}')
six=sum(ln>=6); both=len(W0&W19)
exp=len(W0)*len(W19)/six
print(f'words with a d0 pair {len(W0)}, with a d19 pair {len(W19)}, both {both}; expected if independent {exp:.1f} (of {six} words of 6+ runes)')
