import csv, numpy as np
from collections import defaultdict
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
v=[int(r['value']) for r in R]; img=[int(r['img']) for r in R]
words=[];cur=None
for k,r in enumerate(R):
    if r['word_gid']!=cur: words.append(k); cur=r['word_gid']
bounds=words+[len(R)]
W=[]  # per word: start, len, E offsets, A offsets, half
for i in range(len(words)):
    s,e=bounds[i],bounds[i+1]; w=v[s:e]; n=e-s
    E=[j for j in range(n-5) if w[j]==w[j+5]]
    A=[j for j in range(n-6) if w[j+6]==(24-2*w[j])%29]
    W.append((s,n,E,A,'A' if img[s]<=44 else 'B'))
print('E pairs',sum(len(x[2]) for x in W),'A pairs',sum(len(x[3]) for x in W))
def share(E,A):
    c=0
    for a in A:
        for e in E:
            if {a,a+6}&{e,e+5}: c+=1
    return c
def stats(Alist,sel):
    w=sum(1 for i in sel if W[i][2] and Alist[i]); s=sum(share(W[i][2],Alist[i]) for i in sel if W[i][2] and Alist[i]); return w,s
real=[x[3] for x in W]
groups=defaultdict(list)
for i,x in enumerate(W): groups[x[1]].append(i)
sets={'all':range(len(W)),'A':[i for i in range(len(W)) if W[i][4]=='A'],'B':[i for i in range(len(W)) if W[i][4]=='B']}
R0={k:stats(real,s) for k,s in sets.items()}
rng=np.random.default_rng(400); null={k:[] for k in sets}
for _ in range(10000):
    Al=[None]*len(W)
    for L,idx in groups.items():
        p=rng.permutation(idx)
        for a,b in zip(idx,p): Al[a]=W[b][3]
    for k,s in sets.items(): null[k].append(stats(Al,s))
for k in sets:
    nk=np.array(null[k]); w,s=R0[k]
    print(f"{k}: W={w} (null median {np.median(nk[:,0]):.0f}, reach {(nk[:,0]>=w).sum()}/10000)  S={s} (null median {np.median(nk[:,1]):.0f}, reach {(nk[:,1]>=s).sum()}/10000)")
# examples
ex=[(img[x[0]],x[1],x[2],x[3]) for x in W if x[2] and x[3]][:8]; print('examples (img,len,E offs,A offs):',ex)
