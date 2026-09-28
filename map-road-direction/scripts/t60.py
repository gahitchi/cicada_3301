# T60: LP1 key rule -> every printed plaintext word as the LP2 key (see PREREG)
import sys,os,json,csv,numpy as np
LIB=sys.argv[1]; sys.argv=[sys.argv[0],'none',LIB]
exec(open('t54.py').read().split("if __name__=='__main__'")[0])
seq=json.load(open('../results/solved_seq.json'))
W=[];w=[]
for x in seq:
    if isinstance(x,int): w.append(x)
    else:
        if w: W.append(tuple(w)); w=[]
uniq=sorted({x for x in W if len(x)>=3},key=lambda t:(len(t),t))
LATW={t:''.join(LAT[i] for i in t) for t in uniq}
KEYS={}
def addk(name,k):
    k=np.array(k)
    for tf,kk in (('k',k),('28-k',(28-k)%29)):
        for dr in ('fwd','rev'): KEYS[(name,tf,dr)]=kk if dr=='fwd' else kk[::-1]
for t in uniq:
    nm=LATW[t]; addk(nm+'|gp',t)
    if 5 in t: addk(nm+'|cf',[0 if x==5 else x for x in t])
    let=trL(nm.replace('UI','VI')) if False else trL(nm)
    if list(let)!=list(t): addk(nm+'|let',let)
addk('VITRIOL|let',trL('VITRIOL')); addk('VITRIOL|gp',trGP('VITRIOL'))
# windows: page starts + red heading starts
c,page,word=load_lp2()
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if int(r['page'])>=15 and r['solved'] not in ('True','true','1')]
gid=np.array([int(r['rune_gid']) for r in R]); drop=np.array([r['dropcap']=='True' for r in R])
starts=sorted(set(list(np.r_[0,np.nonzero(np.diff(page))[0]+1])+list(np.nonzero(drop)[0])))
starts=[s for s in starts if s+56<=len(c)]
def scanS(x,keys):
    best=[]
    for name,k in keys.items():
        K=periodic(k); top=(-9,)
        for s in starts:
            sc=padscan(K,x[s:s+56]); i=np.unravel_index(np.argmax(sc),sc.shape)
            if sc[i]>top[0]: top=(float(sc[i]),int(page[s]),int(s),int(i[0]),int(i[1]))
        best.append((top[0],'|'.join(name),top[1:]))
    best.sort(reverse=True); return best
what=os.environ.get('WHAT','real'); out={'n_keys':len(KEYS),'n_words':len(uniq),'n_windows':len(starts)}
if what=='control':
    ew=english_words(4000,start=350000); rng=np.random.default_rng(13)
    for nm in [('DIUINITY|cf','28-k','fwd'),('CIRCUMFERENCE|cf','k','fwd'),('INSTAR|gp','k','fwd')]:
        cand=[k for k in KEYS if k[0].startswith(nm[0].split('|')[0]) and k[1]==nm[1] and k[2]=='fwd']
        k=KEYS[cand[0]]; K=np.resize(k,20000); off=int(rng.integers(len(k)))
        x,_=encrypt(ew,lambda j:K[j+off],f_literal=False)
        out[str(cand[0])]=(float(padscan(periodic(k),x[:56]).max()),float(padscan(periodic(k),x[1500:1556]).max())); print(cand[0],out[str(cand[0])])
elif what=='real':
    b=scanS(c,KEYS); out['top25']=b[:25]; print(len(KEYS),len(starts),b[:6])
else:
    for s in range(3):
        x=null_stream(len(c),seed=1700+s); b=scanS(x,KEYS); out[f'null{s}']=b[:3]; print(s,b[:2],flush=True)
json.dump(out,open(f'../results/t60_{what}.json','w'),indent=1)
