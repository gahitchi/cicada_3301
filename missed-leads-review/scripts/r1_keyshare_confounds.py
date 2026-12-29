# Review check R1: is T417's "nearby even words share key" (+7.2 permille) a word-key effect,
# or a general local-proximity effect? Controls: misaligned positions, cross-parity pairs,
# stream offset mod 5, exact repeated words. LP2 unsolved runes from atomic/runes.csv.
import csv, collections, numpy as np
R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']=='False' and r['kind']=='rune']
byw = collections.OrderedDict()
for r in R: byw.setdefault(int(r['word_gid']), []).append(int(r['value']))
ws = list(byw.values()); N = len(ws); par = [sum(w)%2 for w in ws]
start = np.cumsum([0]+[len(w) for w in ws])[:-1]
def count(c1, c2, near=(1,5), far=(6,20), mode='aligned', offs=None, sl=None):
    res = {}
    rng_ = range(N) if sl is None else range(*sl)
    for nm,(lo,hi) in (('near',near),('far',far)):
        h=t=0
        for a in rng_:
            if par[a]!=c1: continue
            for b in range(a+lo, min(N, a+hi+1) if sl is None else min(sl[1], a+hi+1)):
                if par[b]!=c2: continue
                if offs is not None and ((start[b]-start[a])%5==0)!=offs: continue
                w1,w2=ws[a],ws[b]; L=min(5,len(w1),len(w2))
                if mode=='aligned':
                    for j in range(L): t+=1; h+= w1[j]==w2[j]
                else:
                    for i in range(L):
                        for j in range(L):
                            if i!=j: t+=1; h+= w1[i]==w2[j]
        res[nm]=(h,t)
    (h1,t1),(h2,t2)=res['near'],res['far']
    return '%d/%d vs %d/%d  near-far %+.1f permille' % (h1,t1,h2,t2,1000*(h1/t1-h2/t2))
H=N//2
print('E-E aligned (T417 repro)       ', count(0,0))
print('E-E aligned half A             ', count(0,0,sl=(0,H)))
print('E-E aligned half B             ', count(0,0,sl=(H,N)))
print('E-E MISALIGNED (i!=j)          ', count(0,0,mode='mis'))
print('O-O aligned                    ', count(1,1))
print('E->O aligned (cross parity)    ', count(0,1))
print('O->E aligned (cross parity)    ', count(1,0))
print('E-E aligned, start offset %5==0', count(0,0,offs=True))
print('E-E aligned, start offset %5!=0', count(0,0,offs=False))
for lo,hi in ((1,1),(2,2),(3,3),(4,5)):
    print('E-E aligned word gap %d-%d       ' % (lo,hi), count(0,0,near=(lo,hi)))
# exact repeated cipher words near each other (shared key + same plaintext word would give these)
rep = collections.Counter()
for a in range(N):
    for b in range(a+1,min(N,a+21)):
        if ws[a]==ws[b] and len(ws[a])>=2: rep[('near' if b-a<=5 else 'far', par[a])]+=1
print('identical words (len>=2) by gap and parity', dict(rep))
