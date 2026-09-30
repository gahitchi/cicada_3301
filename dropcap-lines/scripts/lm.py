import re,glob,numpy as np
G="F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA".split(); V={g:i for i,g in enumerate(G)}
V.update(K=5,V=1,Z=15,Q=5)
DG=['TH','EO','NG','OE','AE','IA','IO','EA']
def runes(t,digraph):
    t=re.sub('[^A-Z]','',t.upper()); out=[];i=0
    while i<len(t):
        if digraph:
            m=[d for d in DG if t.startswith(d,i)]
            if m: out.append(V['IA' if m[0]=='IO' else m[0]]); i+=2; continue
        out.append(V[t[i]]); i+=1
    return np.array(out,dtype=np.int64)
def train(dg):
    T=np.full((29,29,29),0.1); 
    for f in glob.glob('gutenberg/*.txt'):
        if 'thursday' in f: continue
        r=runes(open(f,errors='ignore').read(),dg)
        np.add.at(T,(r[:-2],r[1:-1],r[2:]),1)
    L3=np.log(T/T.sum(2,keepdims=True))
    B=T.sum(0); L2=np.log(B/B.sum(1,keepdims=True)); U=np.log(B.sum(0)/B.sum())
    return L3,L2,U
def make(dg):
    L3,L2,U=train(dg)
    def score(P):  # P: (n,L) array of plaintext rune rows -> mean logprob per rune
        P=np.asarray(P); s=U[P[:,0]]+L2[P[:,0],P[:,1]]+L3[P[:,:-2],P[:,1:-1],P[:,2:]].sum(1)
        return s/P.shape[1]
    return score
if __name__=='__main__':
    import random
    held=open('gutenberg/chesterton-thursday.txt').read()[20000:60000]
    for dg in (False,True):
        sc=make(dg); r=runes(held,dg)
        w=np.array([r[a:a+22] for a in range(0,len(r)-22,22)])
        rnd=np.random.default_rng(1).integers(0,29,(500,22))
        print('digraph' if dg else 'letter','held-out English 22-rune %.2f, random %.2f'%(sc(w).mean(),sc(rnd).mean()))
