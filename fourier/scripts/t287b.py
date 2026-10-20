import sys; sys.path.insert(0,'/mnt/project-files/fourier/scripts')
from routes import *
# Key-free: separator indicator (1 = word/clause separator) on the char grid, routes per page.
# Null: words shuffled within each page, stream cut back into the page's own line lengths (character wrap).
cg={p:page_grid(p,False) for p in PAGES}
def shuffled(rows):
    stream=[x for r in rows for x in r]; lens=[len(r) for r in rows]
    toks=[];cur=[]
    for x in stream:
        cur.append(x)
        if not x[0]: toks.append(cur);cur=[]
    if cur: toks.append(cur)
    idx=rng.permutation(len(toks)); s=[x for k in idx for x in toks[k]]
    out=[];o=0
    for l in lens: out.append(s[o:o+l]); o+=l
    return out
NS=200
def spectrum(grids,R,pp):
    seq=np.array([0.0 if x[0] else 1.0 for p in pp for x in route(grids[p],R)])
    seq-=seq.mean(); return np.abs(np.fft.rfft(seq))**2
null_grids=[{p:shuffled(cg[p]) for p in PAGES} for _ in range(NS)]
HALF={'A':[p for p in PAGES if p<=42],'B':[p for p in PAGES if p>=43]}
res={}
for R in ROUTES:
    line=[]
    for h,pp in [('all',PAGES)]+list(HALF.items()):
        real=spectrum(cg,R,pp); nul=np.array([spectrum(g,R,pp) for g in null_grids])
        above=(nul>=real).sum(0)   # how many shuffles reach the real power at each frequency
        below=(nul<=real).sum(0)
        res[(R,h)]=(real,above,below,len(real))
    real,ab,bl,n=res[(R,'all')]
    hi=np.where(ab==0)[0]; lo=np.where(bl==0)[0]
    # period of a bin = Nseq/k
    N=2*(n-1)
    def both(ks,key):
        out=[]
        for k in ks:
            per=N/k if k else 0
            ok=True
            for h in 'AB':
                r2,a2,b2,n2=res[(R,h)]; N2=2*(n2-1); k2=int(round(N2/per)) if per else 0
                if k2>=n2: ok=False;break
                arr=a2 if key=='hi' else b2
                if arr[max(k2-1,0):k2+2].min()>2: ok=False
            out.append((k,round(per,2),ok))
        return out
    print(R,'bins above all 200 shuffles:',[x for x in both(hi,'hi')],' below all:',[x for x in both(lo,'lo')][:10], 'bins',n)
