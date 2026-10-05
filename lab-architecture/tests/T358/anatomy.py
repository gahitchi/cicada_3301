# T358: full in-word difference table (c[i+k]-c[i] mod 29), k=1..9, real words vs 80 boundary shifts (T354 control); outlier cells, with a shift-vs-shift null for how many outliers to expect; alignment of the lag-5 surplus
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
v=np.array([int(r['value']) for r in R]); n=len(v)
W=collections.OrderedDict()
for k,r in enumerate(R): W.setdefault(r['word_gid'],[]).append(k)
st=np.array([w[0] for w in W.values()]); ln=np.array([len(w) for w in W.values()]); hf=np.array([int(R[w[0]]['img'])<=44 for w in W.values()])
def table(d,m=None):
    T=np.zeros((10,29),int)
    for s,L,h in zip(st,ln,hf):
        if m is not None and h!=m: continue
        a=s+d
        if a<0 or a+L>n: continue
        w=v[a:a+L]
        for k in range(1,10):
            if L>k: T[k]+=np.bincount((w[k:]-w[:-k])%29,minlength=29)
    return T
shifts=list(range(-40,0))+list(range(1,41))
for nm,m in (('all',None),('A',True),('B',False)):
    real=table(0,m); S=np.array([table(d,m) for d in shifts])
    hi=(S>=real).sum(0); lo=(S<=real).sum(0)
    out=[(k,dd,int(real[k,dd]),int(np.median(S[:,k,dd])), 'high' if hi[k,dd]==0 else 'low') for k in range(1,10) for dd in range(29) if hi[k,dd]==0 or lo[k,dd]==0]
    # null: treat each shift as 'real' against the other 79, count extreme cells (0 of 79)
    nulls=[]
    for j in range(len(shifts)):
        o=np.delete(S,j,0); x=S[j]; nulls.append(int((((o>=x).sum(0)==0)|((o<=x).sum(0)==0))[1:].sum()))
    print(f'{nm}: cells (k=1..9 x diff 0..28) outside all 80 shifts: {len(out)}; shift-vs-shift null: median {int(np.median(nulls))}, max {max(nulls)}')
    print('   ',out)
    print('    diff 0 by k: real',[int(real[k,0]) for k in range(1,10)],'shift median',[int(np.median(S[:,k,0])) for k in range(1,10)])
# alignment of lag-5 equal pairs (all halves): word-start index, sentence index mod 5, absolute index mod 5
sidx=np.zeros(n,int); c=collections.Counter()
for k,r in enumerate(R): sidx[k]=c[r['clause_gid']]; c[r['clause_gid']]+=1
def align(d):
    a1=collections.Counter(); a2=collections.Counter(); a3=collections.Counter()
    for s,L in zip(st,ln):
        a=s+d
        if a<0 or a+L>n or L<6: continue
        for k in range(L-5):
            if v[a+k]==v[a+k+5]: a1[min(k,3)]+=1; a2[sidx[a+k]%5]+=1; a3[(a+k)%5]+=1
    return a1,a2,a3
r=align(0); S=[align(d) for d in shifts]
for j,nm in enumerate(('index from word start (0,1,2,3+)','sentence index mod 5','absolute index mod 5')):
    keys=range(4) if j==0 else range(5)
    print(nm,': real',[r[j][k] for k in keys],'shift median',[int(np.median([s[j][k] for s in S])) for k in keys])
