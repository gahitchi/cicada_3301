# T55: numbers of the solved words / book number squares as keys (see ../PREREG_T50-T53.md)
import sys,json,numpy as np
sys.argv=[sys.argv[0],'none']+sys.argv[1:]
src=open('t54.py').read().split("if __name__=='__main__'")[0]
LIB=sys.argv[2]; sys.argv=[sys.argv[0],'none',LIB]; exec(src)
what=sys.argv_what if False else None
seq=json.load(open('../results/solved_seq.json'))
runes=np.array([x for x in seq if isinstance(x,int)])
words=[];clauses=[];w=[];c=[]
for x in seq:
    if isinstance(x,int): w.append(x); continue
    if w: words.append(w); c+=w; w=[]
    if x in '.&$%' and c: clauses.append(c); c=[]
wsum=np.array([int(PR[np.array(x)].sum()) for x in words]); csum=np.array([int(PR[np.array(x)].sum()) for x in clauses])
K={'R2':PR[runes]%29,'R3':(PR[runes]-1)%29,'R5':np.cumsum(PR[runes])%29,'W1':wsum%29,
   'W2':np.concatenate([[s%29]*len(x) for s,x in zip(wsum,words)]),'C1':csum%29}
KEYS2={}
for n,k in K.items():
    KEYS2[(n,'fwd')]=k; KEYS2[(n,'rev')]=k[::-1]
SQ3=np.array([272,138,341,131,151,366,199,130,320,18,226,245,91,245,226,18,320,130,199,366,151,131,341,138,272]).reshape(5,5)
SQ14=np.array([434,1311,312,278,966,204,812,934,280,1071,626,620,809,620,626,1071,280,934,812,204,966,278,312,1311,434]).reshape(5,5)
G30=np.array([3258,3222,3152,3038,3278,3299,3298,2838,3288,3294,3296,2472,4516,1206,708,1820]).reshape(4,4)
PER={}
for nm,S in (('SQ3',SQ3),('SQ14',SQ14),('G30',G30)):
    for rd,a in (('rows',S.ravel()),('cols',S.T.ravel())):
        PER[(nm,rd,'mod29')]=a%29
        PER[(nm,rd,'digits')]=np.array([int(d) for x in a for d in str(x)])
        PER[(nm,rd,'mod29rev')]=(a%29)[::-1]
def longkey(k): return np.concatenate([k,k[:KLEN+20]])  # all offsets, wrap
def scan2(c,page,keys,per):
    starts=np.r_[0,np.nonzero(np.diff(page))[0]+1]; starts=[s for s in starts if s+56<=len(c)]
    best=[]
    for name,k in list(keys.items())+list(per.items()):
        KK=longkey(k) if name in keys else periodic(k); top=(-9,)
        for s in starts:
            sc=padscan(KK,c[s:s+56]); i=np.unravel_index(np.argmax(sc),sc.shape)
            if sc[i]>top[0]: top=(float(sc[i]),int(page[s]),int(i[0]),int(i[1]))
        best.append((top[0],'|'.join(name),top[1:]))
    best.sort(reverse=True); return best
mode=sys.argv_mode if False else None
import os
what=os.environ.get('WHAT','real'); c,page,_=load_lp2(); out={}
if what=='control':
    ew=english_words(4000,start=300000); rng=np.random.default_rng(9)
    for n in ('R2','W2','W1'):
        k=K[n]; off=int(rng.integers(len(k)-5000)) if len(k)>6000 else int(rng.integers(len(k)))
        KK=np.resize(np.roll(k,-off),20000); x,_=encrypt(ew,lambda j:KK[j],f_literal=False)
        out[n]=(float(padscan(longkey(k),x[:56]).max()),float(padscan(longkey(k),x[1500:1556]).max())); print(n,out[n],flush=True)
elif what=='real':
    b=scan2(c,page,KEYS2,PER); out={'n_keys':len(KEYS2)+len(PER),'top20':b[:20]}; print(b[:8])
else:
    for s in range(3):
        x=null_stream(len(c),seed=950+s); b=scan2(x,page,KEYS2,PER); out[f'null{s}']=b[:5]; print(s,b[:3],flush=True)
json.dump(out,open(f'../results/t55_{what}.json','w'),indent=1)
