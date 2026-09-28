# T67: the KNOW THIS squares read along their circumference / spiral, as repeating keys (see PREREG)
import sys,os,json,numpy as np
LIB=sys.argv[1]; sys.argv=[sys.argv[0],'none',LIB]
exec(open('t54.py').read().split("if __name__=='__main__'")[0])
SQ3=np.array([[272,138,341,131,151],[366,199,130,320,18],[226,245,91,245,226],[18,320,130,199,366],[151,131,341,138,272]])
SQ14=np.array([[434,1311,312,278,966],[204,812,934,280,1071],[626,620,809,620,626],[1071,280,934,812,204],[966,278,312,1311,434]])
def ring(a,k):  # clockwise ring k from top-left of ring
    n=len(a); r=[]
    r+= [a[k][j] for j in range(k,n-k)]
    r+= [a[i][n-1-k] for i in range(k+1,n-k)]
    r+= [a[n-1-k][j] for j in range(n-2-k,k-1,-1)]
    r+= [a[i][k] for i in range(n-2-k,k,-1)]
    return r if n-2*k>1 else [a[k][k]]
KB={}
for nm,a in (('SQ3',SQ3),('SQ14',SQ14)):
    spin=ring(a,0)+ring(a,1)+ring(a,2); assert len(spin)==25
    orders={'spiral_in':spin,'spiral_out':spin[::-1],'ring_cw':ring(a,0),'ring_ccw':[ring(a,0)[0]]+ring(a,0)[:0:-1]}
    for on,v in orders.items():
        v=np.array(v)
        for tf,w in (('mod29',v%29),('minus1',(v-1)%29)): KB[(nm,on,tf)]=w
c,page,_=load_lp2(); what=os.environ.get('WHAT','real'); out={'n_keys':len(KB)}
if what=='control':
    ew=english_words(4000,start=410000); rng=np.random.default_rng(3)
    for n in [('SQ3','spiral_in','mod29'),('SQ14','ring_cw','minus1')]:
        k=KB[n]; K=np.resize(k,20000); off=int(rng.integers(len(k))); x,_=encrypt(ew,lambda j:K[j+off],f_literal=False)
        out[str(n)]=(float(padscan(periodic(k),x[:56]).max()),float(padscan(periodic(k),x[1500:1556]).max())); print(n,out[str(n)])
elif what=='real':
    b=scan(c,page,KB); out['top10']=b[:10]; print(b[:4])
else:
    for s in range(3):
        x=null_stream(len(c),seed=1900+s); b=scan(x,page,KB); out[f'null{s}']=b[:3]; print(s,b[:1],flush=True)
json.dump(out,open(f'../results/t67_{what}.json','w'),indent=1)
