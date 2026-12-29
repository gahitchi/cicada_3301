# R5 (frozen before running, 30 Dec 2026 ~02:40 local):
# MEASURE: for even-even word pairs, aligned positions j<5, histogram of d=(c1-c2) mod 29 for d=1..28
#   (d=0 excluded: that is T417), near (1-5 words) minus far (6-20) rate per d; Pearson r with the
#   stand-in profile P_plain(d)-mean over d=1..28 (LP1 solved plaintext, same-position letters of random word pairs,
#   d symmetrised since word order is random). Second observable: XOR c1^c2 vs plaintext p1^p2 profile.
# NULL: within-parity-class word shuffle (as T417), 1000. CONTROL: odd-odd pairs (no sharing expected).
# HALVES: report r for half A / half B. COUNTS AS SIGNAL: even r above 975th null value, odd not.
# ASSUMPTION: LP1 plaintext letter mix stands in for LP2's.
import csv, collections, numpy as np
rng=np.random.default_rng(418)
rows=list(csv.DictReader(open('/mnt/project-files/atomic/runes.csv')))
R=[r for r in rows if r['solved']=='False' and r['kind']=='rune']
byw=collections.OrderedDict()
for r in R: byw.setdefault(int(r['word_gid']),[]).append(int(r['value']))
ws=list(byw.values()); N=len(ws); par=[sum(w)%2 for w in ws]
pw=collections.OrderedDict()
for r in rows:
    if r['solved']=='True' and r['kind']=='rune' and r['plain_value'] not in ('',None):
        try: pw.setdefault(int(r['word_gid']),[]).append(int(float(r['plain_value'])))
        except ValueError: pass
P=[w for w in pw.values() if len(w)>=1]
# stand-in profiles from 200k random same-position pairs
add=np.zeros(29); xr=np.zeros(32)
for _ in range(200000):
    a,b=rng.integers(len(P),size=2); L=min(5,len(P[a]),len(P[b]))
    j=rng.integers(L); add[(P[a][j]-P[b][j])%29]+=1; xr[P[a][j]^P[b][j]]+=1
add=(add+add[(-np.arange(29))%29])/2; add/=add.sum(); xr/=xr.sum()
prof_add=add[1:]-add[1:].mean()
def hists(ws,par,cls,lo,hi,idx=None):
    ha=np.zeros(29); hx=np.zeros(32); t=0
    rngx=range(N) if idx is None else idx
    for x in rngx:
        if par[x]!=cls: continue
        for y in range(x+lo,min(N if idx is None else idx.stop,x+hi+1)):
            if par[y]!=cls: continue
            for j in range(min(5,len(ws[x]),len(ws[y]))):
                t+=1; ha[(ws[x][j]-ws[y][j])%29]+=1; hx[ws[x][j]^ws[y][j]]+=1
    return ha/t, hx/t
def stat(ws,par,cls,idx=None):
    na,nx=hists(ws,par,cls,1,5,idx); fa,fx=hists(ws,par,cls,6,20,idx)
    ea=(na-fa)[1:]; ex=(nx-fx)
    xm=np.array([k for k in range(1,32)])  # xor values 1..31, keep those with plaintext mass
    ra=np.corrcoef(ea,prof_add)[0,1]
    px=xr[1:]-xr[1:].mean(); rx=np.corrcoef(ex[1:],px)[0,1]
    return ra,rx
obs={c:stat(ws,par,c) for c in (0,1)}
H=N//2
print('LP2 even r_add %.3f r_xor %.3f | odd r_add %.3f r_xor %.3f' % (*obs[0],*obs[1]))
print('half A even', ['%.3f'%v for v in stat(ws,par,0,range(0,H))], ' half B even', ['%.3f'%v for v in stat(ws,par,0,range(H,N))])
null={0:[],1:[]}
for _ in range(int(__import__('sys').argv[1])):
    w2=list(ws)
    for cls in (0,1):
        idx=[i for i in range(N) if par[i]==cls]
        for i,j in zip(idx,rng.permutation(idx)): w2[i]=ws[j]
    for c in (0,1): null[c].append(stat(w2,par,c))
for c in (0,1) if null[0] else ():
    a=np.array(null[c])
    print('%s null r_add 975th %.3f reach %d/%d ; r_xor 975th %.3f reach %d/%d' % ('even' if c==0 else 'odd',np.percentile(a[:,0],97.5),(a[:,0]>=obs[c][0]).sum(),len(a),np.percentile(a[:,1],97.5),(a[:,1]>=obs[c][1]).sum(),len(a)))
print('stand-in profile add d=1..28 (x1000 minus mean):', np.round(prof_add*1000,1).tolist())
na,_=hists(ws,par,0,1,5); fa,_=hists(ws,par,0,6,20)
print('LP2 even near-far x1000 d=0..28:', np.round((na-fa)*1000,1).tolist())
