import csv, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
sec=[729,1145,1729,1903,1021,1433,1680,3008,308]; ed=np.cumsum([0]+sec)
W=[];cur=None
for k,r in enumerate(R):
    if r['word_gid']!=cur: W.append(dict(n=0,red=0,s=int(np.searchsorted(ed,k,side='right')-1))); cur=r['word_gid']
    W[-1]['n']+=1; W[-1]['red']+=float(r['red'])>0.5
L=np.array([w['n'] for w in W]); S=np.array([w['s'] for w in W]); red=np.array([w['red']>=w['n']/2 for w in W])
opens=[0,158,408,796,1233,1457,1783,2161,2830]
print('title sections',[int(S[i]) for i in opens])
pools=[np.array([i for i in range(len(L)-1) if S[i]==k and S[i+1]==k and not red[i] and not red[i+1]]) for k in range(9)]
rng=np.random.default_rng(392); N=100000
def run(op, ks, tag):
    f1=lambda a,b: a<=2; f2=lambda a,b: a<=3 and b>=5; f3=lambda a,b: b-a
    real=[sum(f(L[i],L[i+1]) for i in op) for f in (f1,f2)]+[np.mean([L[i+1]-L[i] for i in op])]
    draws=np.stack([rng.choice(pools[k],N) for k in ks],1)
    a=L[draws]; b=L[draws+1]
    sims=[(a<=2).sum(1),((a<=3)&(b>=5)).sum(1),(b-a).mean(1)]
    print(tag,'P1 word1<=2:',real[0],'reach',int((sims[0]>=real[0]).sum()),'| P2 short->long:',real[1],'reach',int((sims[1]>=real[1]).sum()),'| P3 mean diff',round(real[2],2),'reach',int((sims[2]>=real[2]-1e-9).sum()),'of',N)
ks=[int(S[i]) for i in opens]
run(opens,ks,'all 9')
run(opens[:6],ks[:6],'half A s1-s6')
run(opens[6:],ks[6:],'half B s7-s9')
alt=opens[:7]+[2132]+opens[8:]; print('s8 alt section',S[2132])
run(alt,[int(S[i]) for i in alt],'all 9, s8 via img56 heading')
print('base word1<=2 share per section',[round(float((L[p]<=2).mean()),3) for p in pools])
