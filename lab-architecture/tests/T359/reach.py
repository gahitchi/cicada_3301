# T359: reach of the word scramble. For each unit type: (a) adjacent word-length product inside units vs across unit edges, (b) spread of unit mean word length; null = 2,000 book-wide shuffles of word lengths (frames fixed)
import csv, collections, json, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); N=len(ws); L=np.array([len(w) for w in ws],float)
img=np.array([int(w[0]['img']) for w in ws]); half=img<=44
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
lab={}
lab['sentence']=np.array([int(w[0]['clause_gid']) for w in ws])
lab['paragraph']=np.array([int(w[0]['paragraph']) for w in ws])
lab['section']=np.array([sec(i) for i in img])
red=np.array([any(float(r['red'] or 0)>0.5 for r in w) for w in ws])
t=np.cumsum(np.r_[1,np.diff(red.astype(int))!=0]); lab['red title']=np.where(red,t,-1)
mk=json.load(open('/mnt/project-files/lab-architecture/tests/T359/marks.json'))
q=[x[3] for x in mk['quotes']]; spans=[(q[i],q[i+1]) for i in range(0,len(q),2)]
qu=np.full(N,-1)
for j,(a,b) in enumerate(spans): qu[a:b]=j
lab['quote span']=qu
cm=np.zeros(N,int)
for w in mk['commas']:
    if w is not None: cm[w:]+=1
lab['comma piece']=np.where(np.isin(lab['sentence'],[lab['sentence'][w] for w in mk['commas'] if w is not None]),lab['sentence']*10+cm,-1)
li=np.where((img>=53)&(img<=55),lab['sentence'],-1); lab['list item']=li
print('quote spans (words):',[(a,b,b-a) for a,b in spans])
def stats(x,lb):
    z=(x-x.mean())/x.std(); p=z[:-1]*z[1:]
    same=(lb[:-1]==lb[1:])&(lb[:-1]>=0); edge=(lb[:-1]!=lb[1:])&((lb[:-1]>=0)|(lb[1:]>=0))
    ins=p[same].mean() if same.any() else np.nan; acr=p[edge].mean() if edge.any() else np.nan
    us=[u for u in np.unique(lb) if u>=0]; means=np.array([x[lb==u].mean() for u in us]); sizes=np.array([(lb==u).sum() for u in us])
    spread=float(((means-x.mean())**2*sizes).sum()/len(us))
    return ins,acr,spread,int(same.sum()),int(edge.sum()),len(us)
rng=np.random.default_rng(9)
for name,lb in lab.items():
    for hn,hm in (('all',np.ones(N,bool)),('A',half),('B',~half)):
        lbh=np.where(hm,lb,-1)
        if (lbh>=0).sum()<4: continue
        ri,ra,rs,ns,ne,nu=stats(L,lbh)
        S=[stats(rng.permutation(L),lbh) for _ in range(2000)]
        di=np.array([s[0]-s[1] for s in S]); sp=np.array([s[2] for s in S])
        print(f'{name:12s} {hn}: units {nu}, inside pairs {ns}, edge pairs {ne}; inside {ri:+.3f} edge {ra:+.3f} diff {ri-ra:+.3f} (shuffles >= {int((di>=ri-ra).sum())}, <= {int((di<=ri-ra).sum())}); unit-mean spread {rs:.3f} (shuffles >= {int((sp>=rs).sum())})')
