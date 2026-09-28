# T63: AN END's method run backwards: T34b integer sequences reversed, skip-aware, every offset, every LP2 page start (see PREREG)
import sys,os,json,numpy as np
sys.path.insert(0,'.')
LIB=sys.argv[1]; sys.argv=[sys.argv[0],'none',LIB]
exec(open('t54.py').read().split("if __name__=='__main__'")[0])
sys.path.append('/mnt/project-files/community-retry/scripts'); import t34
KB={}
for nm in list(t34.VAL)+list(t34.MODS):   # 41 sequences (the PREREG's "42" was a miscount of this same list)
    R=t34.seqmod(nm,29)[::-1].copy()        # index decreasing as the text advances
    KB[(nm,'S')]=R; KB[(nm,'-S')]=(-R)%29
def one(item):
    (name,K),x,starts,page=item
    top=(-9,)
    for s in starts:
        sc=padscan(K,x[s:s+56]); i=np.unravel_index(np.argmax(sc),sc.shape)
        if sc[i]>top[0]: top=(float(sc[i]),int(page[s]),int(i[0]),int(i[1]))
    return (top[0],'|'.join(name),top[1:])
def scanP(x,page):
    from multiprocessing import Pool
    starts=np.r_[0,np.nonzero(np.diff(page))[0]+1]; starts=[s for s in starts if s+56<=len(x)]
    with Pool(4) as P: b=P.map(one,[(kv,x,starts,page) for kv in KB.items()])
    b.sort(reverse=True); return b
if __name__=='__main__':
    c,page,_=load_lp2(); what=os.environ.get('WHAT','real'); out={'n_keys':len(KB),'n_seq':len(KB)//2}
    if what=='control':
        ew=english_words(4000,start=520000); rng=np.random.default_rng(63)
        for n in [('prime-1','S'),('phi','-S'),('fibonacci','S')]:
            K=KB[n]; off=int(rng.integers(0,len(K)-6000))
            x,_=encrypt(ew,lambda j:K[j+off],f_literal=False)
            r=[]
            for a in (0,1500):
                sc=padscan(K,x[a:a+56]); i=np.unravel_index(np.argmax(sc),sc.shape); r.append((float(sc[i]),int(i[0]),int(i[1])))
            out[str(n)]={'true_off':off,'win0':r[0],'win1500':r[1]}; print(n,out[str(n)],flush=True)
    elif what=='real':
        b=scanP(c,page); out['top10']=b[:10]; print(b[:5])
    else:
        for s in range(2):
            x=null_stream(len(c),seed=6300+s); b=scanP(x,page); out[f'null{s}']=b[:5]; print(s,b[:2],flush=True)
    json.dump(out,open(f'../results/t63_{what}.json','w'),indent=1)
