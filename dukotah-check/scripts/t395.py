import csv, json, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
C=[r for r in csv.DictReader(open('/mnt/project-files/atomic/chars.csv')) if r['part']=='LP2']
words=[];cur=None;wpos=[]
for k,r in enumerate(R):
    if r['word_gid']!=cur: words.append([]); cur=r['word_gid']
    words[-1].append(int(r['value'])); wpos.append(len(words)-1)
n=1783
F1=np.array([any(w[j]==w[j+5] for j in range(len(w)-5)) for w in words[:n]])
D=json.load(open('/mnt/project-files/lab-architecture/tests/T356/doublets.json'))
F2=np.zeros(n,bool)
for d in D:
    for k in (d['i']-1,d['i']):
        if 0<=k<len(wpos) and wpos[k]<n: F2[wpos[k]]=True
# sentence-final: next word in a different clause
cl=[];cur=None
for r in R:
    if r['word_gid']!=cur: cl.append(r['clause_gid']); cur=r['word_gid']
F3=np.array([cl[i]!=cl[i+1] for i in range(n)])
starts=[158,413,796,1233,1457]
sec=np.searchsorted(starts,np.arange(n),side='right')
pairs=np.arange(n-12); cross=sec[pairs]!=sec[pairs+12]; later=sec[pairs+12]
inside=pairs[~cross]; c46=pairs[cross&np.isin(later,[3,4,5])]
rng=np.random.default_rng(395)
for nm,F in [('F1 echo',F1),('F2 doublet',F2),('F3 sentence-final',F3)]:
    real=int((F[inside]&F[inside+12]).sum())
    sh=np.array([(lambda G:(G[inside]&G[inside+12]).sum())(rng.permutation(F)) for _ in range(10000)])
    exp46=len(c46)*F.mean()**2
    A=inside[sec[inside]<=2]; B=inside[sec[inside]>=3]
    print(f"{nm}: words with it {int(F.sum())}/{n}; inside pairs both {real} (shuffle median {int(np.median(sh))}, reach {(sh>=real).sum()}/10000); expected on 36 s4-s6 cross pairs {exp46:.2f}; repeat s1-s3 {int((F[A]&F[A+12]).sum())} vs exp {len(A)*F.mean()**2:.1f}, s4-s6 {int((F[B]&F[B+12]).sum())} vs exp {len(B)*F.mean()**2:.1f}; cross s4-s6 both {int((F[c46]&F[c46+12]).sum())}")
