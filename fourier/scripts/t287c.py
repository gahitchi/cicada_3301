import sys; sys.path.insert(0,'/mnt/project-files/fourier/scripts')
import routes
from routes import *
# rebuild grid: cell=(is_sep, value, red, kind)
def page_grid2(p):
    d=c[c.page==p]; rows=[]
    for ln,g in d.groupby('line'):
        g=g.sort_values('col')
        rows.append(list(zip(g.kind.isin(['word_sep','clause_sep']), g.value.fillna(-1).astype(int), g.red.fillna(0)>0.5, g.kind)))
    return rows
cg={p:page_grid2(p) for p in PAGES}
def shuffled(rows):
    stream=[x for r in rows for x in r]; lens=[len(r) for r in rows]
    toks=[];cur=[]
    for x in stream:
        cur.append(x)
        if x[0]: toks.append(cur);cur=[]
    if cur: toks.append(cur)
    idx=rng.permutation(len(toks)); s=[x for k in idx for x in toks[k]]
    out=[];o=0
    for l in lens: out.append(s[o:o+l]); o+=l
    return out
NS=200
null=[{p:shuffled(cg[p]) for p in PAGES} for _ in range(NS)]
HALF={'all':PAGES,'A':[p for p in PAGES if p<=42],'B':[p for p in PAGES if p>=43]}
LAGS=60
def acf(grids,R,pp):
    s=np.array([1.0 if x[0] else 0.0 for p in pp for x in route(grids[p],R)])
    return np.array([(s[:-k]*s[k:]).sum() for k in range(1,LAGS+1)])
def bands(grids,R,pp):
    s=np.array([1.0 if x[0] else 0.0 for p in pp for x in route(grids[p],R)]); s-=s.mean()
    P=np.abs(np.fft.rfft(s))**2; f=np.fft.rfftfreq(len(s))
    per=np.where(f>0,1/np.where(f>0,f,1),np.inf)
    edges=[2,3,4,5,6,8,10,12,15,20,30,50,100,200,500,2000]
    return np.array([P[(per>=a)&(per<b)].sum() for a,b in zip(edges[:-1],edges[1:])]),edges
report={}
for R in ROUTES:
    rr={}
    for h,pp in HALF.items():
        real=acf(cg,R,pp); nl=np.array([acf(g,R,pp) for g in null])
        hi=(nl>=real).sum(0); lo=(nl<=real).sum(0)
        rb,edges=bands(cg,R,pp); nb=np.array([bands(g,R,pp)[0] for g in null])
        bh=(nb>=rb).sum(0); bl=(nb<=rb).sum(0)
        rr[h]=dict(acf_real=real.tolist(),acf_null_mean=nl.mean(0).round(1).tolist(),acf_hi=hi.tolist(),acf_lo=lo.tolist(),
                  band_real=rb.round(0).tolist(),band_null_mean=nb.mean(0).round(0).tolist(),band_hi=bh.tolist(),band_lo=bl.tolist(),edges=edges)
    report[R]=rr
    # standouts: lag where real is outside all 200 shuffles on all and outside 195 on both halves
    st=[]
    for k in range(LAGS):
        for key in ['acf_hi','acf_lo']:
            if rr['all'][key][k]==0 and rr['A'][key][k]<=5 and rr['B'][key][k]<=5:
                st.append((k+1,'high' if key=='acf_hi' else 'low',int(rr['all']['acf_real'][k]),rr['all']['acf_null_mean'][k]))
    bst=[]
    for b in range(len(edges)-1):
        for key in ['band_hi','band_lo']:
            if rr['all'][key][b]==0 and rr['A'][key][b]<=5 and rr['B'][key][b]<=5:
                bst.append((f'{edges[b]}-{edges[b+1]}','high' if key=='band_hi' else 'low'))
    print(R,'lag standouts (both halves):',st,' band standouts:',bst)
json.dump(report,open('/mnt/project-files/fourier/t287_separators.json','w'))
