# T380 (b): step profile on Cicada's own signed plain-English messages (2012-2014), pooled; pairs never cross a message. (c) clause starts 12 words apart in LP1.
import sys,os,re,collections,numpy as np,csv
root=sys.argv[1]; skip=('fifth-onion','troll','rsa-emails','Nj8gDqFG')
msgs={}
for dp,dn,fn in os.walk(root,followlinks=True):
    for f in fn:
        p=os.path.join(dp,f)
        if any(s in p for s in skip): continue
        try: t=open(p,errors='ignore').read()
        except: continue
        for m in re.finditer(r'-----BEGIN PGP SIGNED MESSAGE-----\s*\n(?:Hash:[^\n]*\n)?\s*\n(.*?)-----BEGIN PGP SIGNATURE',t,re.S):
            w=[x for x in re.findall(r"[A-Za-z']+",m.group(1)) if len(x)<=16]
            if len(w)>=20: msgs.setdefault(' '.join(w[:12]).lower(),(p.replace(root,''),w))
M=sorted(msgs.values()); print(len(M),'messages,',sum(len(w) for _,w in M),'words')
x=np.concatenate([[len(a.replace("'",'')) for a in w] for _,w in M]).astype(float)
mid=np.concatenate([[i]*len(w) for i,(_,w) in enumerate(M)])
z=(x-x.mean())/x.std()
def prof(z):
    return np.array([np.mean((z[:-L]*z[L:])[mid[:-L]==mid[L:]]) for L in range(1,41)])
p=prof(z); rng=np.random.default_rng(8)
sh=[]
for _ in range(300):
    zz=z.copy()
    for i in range(len(M)):
        k=mid==i; zz[k]=rng.permutation(zz[k])
    sh.append(prof(zz))
sh=np.array(sh); mx=sh.max(1)
print('Cicada messages: lag1 %.3f lag12 %.3f (rank %d of 40); top lag %d %.3f; lag 24 %.3f 36 %.3f'%(p[0],p[11],int((p>p[11]).sum())+1,p.argmax()+1,p.max(),p[23],p[35]))
print('  shuffles within messages: max over lags median %.3f 95th %.3f; at lag 12, shuffles >= real: %d/300'%(np.median(mx),np.quantile(mx,.95),(sh[:,11]>=p[11]).sum()))
print('  lags above the 95th of shuffle maxima:',[L+1 for L in range(40) if p[L]>np.quantile(mx,.95)])
# (c) LP1: clause starts 12 words apart
A='/mnt/project-files/atomic/'
L=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
V=collections.OrderedDict()
for r in L: V.setdefault((r['segment'],r['word_gid']),r['clause_gid'])
cl=list(V.values()); n=len(cl); st=np.array([i==0 or cl[i]!=cl[i-1] for i in range(n)])
print('LP1 clause starts',st.sum(),'of',n,'words; pairs of starts d words apart, d=8..16:',[int((st[:-d]&st[d:]).sum()) for d in range(8,17)])
xs=[int((rng.permutation(st)[:-12]&rng.permutation(st)[12:]).sum()) for _ in range(1)]
exp=st.sum()*(st.sum()-1)/n*(n-12)/n; print('  expected per d if starts placed at random: about %.1f'%exp)
