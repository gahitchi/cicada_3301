# T339: text measures by drawing group (G1 s1-s5, s6, G2 s7-s9) and change points along the word stream
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); img=np.array([int(w[0]['img']) for w in ws])
grp=np.where(img<=43,'G1',np.where(img<=49,'s6','G2'))
L=np.array([len(w) for w in ws])
V=[[int(r['value']) for r in w] for w in ws]
def stats(m):
    idx=np.where(m)[0]; l=L[idx]
    ws5=sum(v[0]==v[5] for i in idx for v in [V[i]] if len(v)>=6); n6=sum(len(V[i])>=6 for i in idx)
    l5=sum(sum(v[k]==v[k+5] for k in range(len(v)-5)) for i in idx for v in [V[i]]); s5=sum(max(len(V[i])-5,0) for i in idx)
    db=sum(sum(v[k]==v[k+1] for k in range(len(v)-1)) for i in idx for v in [V[i]]); sd=sum(max(len(V[i])-1,0) for i in idx)
    return f"words {len(idx)} mean len {l.mean():.2f} 1-rune {int((l==1).sum())} 2-rune {int((l==2).sum())} 3-rune {int((l==3).sum())} 9+ {int((l>=9).sum())} | in-word lag5 {l5}/{s5} word-start lag5 {ws5}/{n6} doublets {db}/{sd}"
for g in ('G1','s6','G2'): print(g,stats(grp==g))
z=(L-L.mean())/L.std()
for name,x in (('word length',z),('2-rune flag',(L==2)-np.mean(L==2)),('long 9+ flag',(L>=9)-np.mean(L>=9))):
    c=np.cumsum(x-x.mean()); k=int(np.argmax(np.abs(c))); print(f'{name}: change point word {k} img {img[k]}')
