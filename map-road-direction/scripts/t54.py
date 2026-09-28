# T54: 2016 message as a repeating key, skip-aware (see ../PREREG_T50-T53.md)
import numpy as np, ctypes, json, re, sys
from crlib import load_lp2, english_words, encrypt, null_stream, CORPUS, tr as trL
LAT=["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
L2I={l:i for i,l in enumerate(LAT)}; DI=['TH','EO','NG','OE','AE','IA','IO','EA']
def trGP(w):  # LP1 GP spelling (same as t51.tr)
    w=w.upper().replace('QU','CW').replace('K','C').replace('Q','C').replace('V','U').replace('Z','S').replace('ING','NG')
    out=[];i=0
    while i<len(w):
        if w[i:i+2] in DI: out.append(L2I['IA' if w[i:i+2]=='IO' else w[i:i+2]]); i+=2
        elif w[i] in L2I: out.append(L2I[w[i]]); i+=1
        else: i+=1
    return out
PR=np.array([2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109])
L=ctypes.CDLL(sys.argv[2] if len(sys.argv)>2 else 'libvit2.so')
txt=open(CORPUS,encoding='utf-8',errors='ignore').read()
tr_=np.concatenate([np.array(trL(w)) for w in re.findall(r"[A-Za-z]+",txt) if trL(w)])
T=np.full((29,29,29),0.1); np.add.at(T,(tr_[:-2],tr_[1:-1],tr_[2:]),1)
LT3=np.log(T/T.sum(2,keepdims=True)).astype(np.float32)
L.set_lm(LT3.ravel().ctypes.data_as(ctypes.c_void_p)); KLEN=L.klen()
def padscan(key,ct):
    k8=np.ascontiguousarray(key,dtype=np.int8); c8=np.ascontiguousarray(ct[:56],dtype=np.int8)
    n=len(k8); m=n-KLEN+1; out=np.empty(3*m,np.float32)
    L.padscan(k8.ctypes.data_as(ctypes.c_void_p),ctypes.c_int64(n),c8.ctypes.data_as(ctypes.c_void_p),out.ctypes.data_as(ctypes.c_void_p))
    return out.reshape(-1,3)
MSG=open('/mnt/project-files/external/primary/signed-messages/messages/2016-01-liber-primus.asc').read()
body=MSG.split('Hash: SHA1',1)[1].split('-----BEGIN PGP SIGNATURE')[0]
def words(s): return [re.sub('[^A-Za-z]','',w) for w in s.split() if not re.search(r'\d',w) and re.sub('[^A-Za-z]','',w)]
TEXTS={'FULL':words(body),'CORE':words('Liber Primus is the way. Its words are the map, their meaning is the road, and their numbers are the direction.')}
for i,s in enumerate([x for x in re.split(r'[.;]',body.replace('\n',' ')) if len(words(x))>=1]):
    TEXTS[f'S{i}']=words(s)
def derive(ws,sp,d):
    f=trGP if sp=='GP' else trL
    rw=[f(w) for w in ws]; r=np.array(sum(rw,[]))
    if d=='D1': return r
    if d=='D2': return PR[r]%29
    if d=='D3': return (PR[r]-1)%29
    if d=='D4': return np.array([int(PR[x].sum())%29 for x in map(np.array,rw)])
    if d=='D5': return np.cumsum(PR[r])%29
KEYS={}
for t,ws in TEXTS.items():
    for sp in ('GP','LET'):
        for d in ('D1','D2','D3','D4','D5'):
            k=derive(ws,sp,d)
            if len(k)<2: continue
            for dr in ('fwd','rev'):
                KEYS[(t,sp,d,dr)]=k if dr=='fwd' else k[::-1]
def periodic(k): return np.resize(k,len(k)+KLEN+20)
def scan(c,page,keys):
    starts=np.r_[0,np.nonzero(np.diff(page))[0]+1]; starts=[s for s in starts if s+56<=len(c)]
    best=[]
    for name,k in keys.items():
        K=periodic(k); top=(-9,)
        for s in starts:
            sc=padscan(K,c[s:s+56]); i=np.unravel_index(np.argmax(sc),sc.shape)
            if sc[i]>top[0]: top=(float(sc[i]),int(page[s]),int(i[0]),int(i[1]))
        best.append((top[0],'|'.join(name),top[1:]))
    best.sort(reverse=True); return best
if __name__=='__main__':
    what=sys.argv[1]; c,page,_=load_lp2(); out={}
    if what=='control':
        ew=english_words(4000,start=200000); rng=np.random.default_rng(5)
        for d in ('D1','D2','D3','D4','D5'):
            k=KEYS[('CORE','LET',d,'fwd')]; K=np.resize(k,20000); off=int(rng.integers(len(k)))
            x,_=encrypt(ew,lambda j:K[j+off],f_literal=False)
            r1=padscan(periodic(k),x[:56]).max(); r2=padscan(periodic(k),x[1500:1556]).max()
            out[d]=(float(r1),float(r2)); print(d,r1,r2,flush=True)
    elif what=='real':
        b=scan(c,page,KEYS); out={'n_keys':len(KEYS),'top20':b[:20]}; print(b[:10])
    elif what=='null':
        for s in range(3):
            x=null_stream(len(c),seed=900+s); b=scan(x,page,KEYS); out[f'null{s}']=b[:5]; print(s,b[:3],flush=True)
        rng=np.random.default_rng(7); sh={}
        for i,(n,k) in enumerate(KEYS.items()):
            if i%2==0: sh[n]=rng.permutation(k)
        b=scan(c,page,sh); out['shuffled_keys_real']=b[:5]; print('shuf',b[:3])
    json.dump(out,open(f'../results/t54_{what}.json','w'),indent=1)
