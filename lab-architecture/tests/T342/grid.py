# T343: do long words in s1-s6 sit in one column of a 12-word grid (word index mod 12), and does the column hold across sections?
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
L=np.array([len(w) for w in W.values()])
st=[0,158,413,796,1233,1457,1783,2161,2830,len(L)]
for s in range(9):
    a,b=st[s],st[s+1]; idx=np.arange(a,b); lg=idx[L[a:b]>=8]
    h=np.bincount(lg%12,minlength=12); print(f's{s+1} 8+ words {len(lg):3d} by index mod 12: {h.tolist()} max col {int(h.argmax())}')
for a,b,name in ((0,1783,'s1-s6'),(1783,len(L),'s7-s9')):
    idx=np.arange(a,b); lg=idx[L[a:b]>=8]; h=np.bincount(lg%12,minlength=12)
    rng=np.random.default_rng(3); mx=[np.bincount(rng.choice(idx,len(lg),replace=False)%12,minlength=12).max() for _ in range(1000)]
    print(name,h.tolist(),'max',h.max(),'; 1000 random placements: max >= LP2 in',int((np.array(mx)>=h.max()).sum()))
# evenness of s7-s9 long words at other moduli: rank of LP2's max column among 1000 random placements (fraction >= LP2)
idx=np.arange(1783,len(L)); lg=idx[L[1783:]>=8]; rng=np.random.default_rng(4)
out=[]
for m in range(2,31):
    h=np.bincount(lg%m,minlength=m).max(); mx=np.array([np.bincount(rng.choice(idx,len(lg),replace=False)%m,minlength=m).max() for _ in range(300)])
    out.append((m,int(h),int((mx>=h).sum())))
print('s7-s9 modulus, max column, random placements (of 300) with max >= LP2:',out)
for a,b,name in ((0,1783,'s1-s6'),(1783,len(L),'s7-s9'),(0,len(L),'all')):
    idx=np.arange(a,b); lg=idx[L[a:b]>=8]; h=np.bincount(lg%29,minlength=29); print(name,'mod 29',h.tolist(),'argmax',int(h.argmax()))
c=int(np.bincount(lg%29,minlength=29).argmax())
for s in range(9):
    a,b=st[s],st[s+1]; idx=np.arange(a,b); lg2=idx[L[a:b]>=8]; print(f's{s+1} col {c}: {int((lg2%29==c).sum())}/{len(lg2)}',end='; ')
print()
idx=np.arange(1783,len(L)); lg=idx[L[1783:]>=8]; h=np.bincount(lg%29,minlength=29); c=int(h.argmax())
print('s7-s9 col',c,'words',[(int(i),int(L[i])) for i in lg if i%29==c])
