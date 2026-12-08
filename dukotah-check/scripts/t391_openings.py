import csv, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
W=[];cur=None
for r in R:
    if r['word_gid']!=cur: W.append(dict(n=0,red=0,img=r['img'],line=r['line'],cl=r['clause_gid'],lat='')); cur=r['word_gid']
    W[-1]['n']+=1; W[-1]['red']+=float(r['red'])>0.5; W[-1]['lat']+=r['latin']
print(len(W))
L=np.array([w['n'] for w in W]); red=np.array([w['red']>=w['n']/2 for w in W])
# titles = maximal runs of red words
T=[];i=0
while i<len(W):
    if red[i]:
        j=i
        while j<len(W) and red[j]: j+=1
        T.append((i,j)); i=j
    else: i+=1
for a,b in T: print(a, W[a]['img'],'l'+W[a]['line'], list(L[a:b]), ' '.join(W[k]['lat'] for k in range(a,b)))
pat=lambda a,b: a<=3 and b>=5
base=np.mean([pat(L[i],L[i+1]) for i in range(len(L)-1)])
print('base rate short->long pair', round(base,3), 'count',sum(pat(L[i],L[i+1]) for i in range(len(L)-1)),'of',len(L)-1)
# sentence starts (clause change), non-red
ss=[i for i in range(1,len(W)-1) if W[i]['cl']!=W[i-1]['cl'] and not red[i]]
print('sentence starts',len(ss),'short->long',sum(pat(L[i],L[i+1]) for i in ss))
# all sentence starts incl red
ss2=[i for i in range(1,len(W)-1) if W[i]['cl']!=W[i-1]['cl']]
print('all clause starts',len(ss2), sum(pat(L[i],L[i+1]) for i in ss2))
opens={'s1':0,'s2':158,'s3':408,'s4':796,'s5':1233,'s6':1457,'s7':1783,'s8':2161,'s9':2830}
print({k:(int(L[i]),int(L[i+1]),W[i]['lat']) for k,i in opens.items()})
hit=sum(pat(L[i],L[i+1]) for i in opens.values()); print('section openings hit',hit,'of 9')
rng=np.random.default_rng(1)
P=np.array([pat(L[i],L[i+1]) for i in range(len(L)-1)])
sim=np.array([P[rng.choice(len(P),9,replace=False)].sum() for _ in range(100000)])
print('random 9 positions reach',(sim>=hit).sum(),'of 100000')
# first-word lengths
fw=[int(L[i]) for i in opens.values()]; print('first word lens',fw,'mean',np.mean(fw),'book mean',L.mean())
sim2=np.array([L[rng.choice(len(L),9,replace=False)].mean() for _ in range(100000)]); print('random 9 words mean <=',np.mean(fw),':',(sim2<=np.mean(fw)).sum(),'of 100000')
# halves of openings: A = s1-s5 (img<=44 incl s6 img44), B = s7-s9
for nm,ks in [('A s1-s6',['s1','s2','s3','s4','s5','s6']),('B s7-s9',['s7','s8','s9'])]:
    print(nm, sum(pat(L[opens[k]],L[opens[k]+1]) for k in ks),'of',len(ks))
d=np.array([L[i+1]-L[i] for i in range(len(L)-1)],float)
od=[d[i] for i in opens.values()]; print('opening diffs',od,'mean',np.mean(od))
sim3=np.array([d[rng.choice(len(d),9,replace=False)].mean() for _ in range(100000)])
print('threshold-free: random 9 pairs mean diff >=',np.mean(od),':',(sim3>=np.mean(od)).sum(),'of 100000')
print('sentence starts (non-red) mean diff', round(np.mean([d[i] for i in ss]),2), 'all pairs', round(d.mean(),3))
others={'20l6':180,'23l4':334,'50l5':1806,'56l6':2132,'70l5':2818}
print({k:(int(L[i]),int(L[i+1])) for k,i in others.items()})
# words right after each opening title: is pattern also inside titles (title body)
# controls: first word of every page that is not a section opening; first word of every line
pg=[i for i in range(1,len(W)-1) if W[i]['img']!=W[i-1]['img'] and i not in opens.values()]
ln=[i for i in range(1,len(W)-1) if (W[i]['line']!=W[i-1]['line'] or W[i]['img']!=W[i-1]['img']) and i not in opens.values()]
print('page starts',len(pg),'mean diff',round(np.mean([d[i] for i in pg]),2),' line starts',len(ln),'mean diff',round(np.mean([d[i] for i in ln]),2))
# title sentences: words up to first sentence mark -> use clause id
for k,i in opens.items():
    j=i
    while j<len(W) and W[j]['cl']==W[i]['cl']: j+=1
    print(k,'first clause words',j-i, list(map(int,L[i:min(j,i+8)])))
for nm,ks in [('A',['s1','s2','s3','s4','s5','s6']),('B',['s7','s8','s9'])]:
    m=np.mean([d[opens[k]] for k in ks]); s=np.array([d[rng.choice(len(d),len(ks),replace=False)].mean() for _ in range(100000)])
    print(nm,round(m,2),(s>=m).sum(),'of 100000')
alt=dict(opens); alt['s8']=2132
m=np.mean([d[i] for i in alt.values()]); print('s8 via IACS heading: mean',round(m,2),(sim3>=m).sum(),'of 100000')
print('sd of pair diff',round(d.std(),2))
