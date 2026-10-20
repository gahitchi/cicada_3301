import sys; sys.path.insert(0,'/mnt/project-files/fourier/scripts')
from routes import *
HALF={'A':[p for p in PAGES if p<=42],'B':[p for p in PAGES if p>=43]}
out={}
# ---- Part A: rune identity along routes (rune-only grid), coincidence count at lags 1..400
L=400
rg={p:page_grid(p,True) for p in PAGES}
def coinc(seq,L):
    v=np.array(seq); n=len(v)
    return np.array([(v[:-k]==v[k:]).sum() for k in range(1,L+1)]), np.array([n-k for k in range(1,L+1)])
A={}
for R in ROUTES:
    for h,pp in [('all',PAGES)]+list(HALF.items()):
        seq=[x[1] for p in pp for x in route(rg[p],R)]
        cnt,pairs=coinc(seq,L)
        f=np.bincount(seq,minlength=29)/len(seq); e=pairs*(f**2).sum()
        z=(cnt-e)/np.sqrt(e)
        A[(R,h)]=(cnt,e,z)
# within-page only lags (no page-joins): per page sequences
print('PART A rune identity, lags with |z|>3.5 on all and same sign on both halves')
for R in ROUTES:
    cnt,e,z=A[(R,'all')]; zA=A[(R,'A')][2]; zB=A[(R,'B')][2]
    hits=[(k+1,int(cnt[k]),round(e[k],1)) for k in range(L) if abs(z[k])>3.5]
    both=[(k+1) for k in range(L) if abs(z[k])>3.5 and abs(zA[k])>2 and abs(zB[k])>2 and np.sign(zA[k])==np.sign(zB[k])==np.sign(z[k])]
    print(R,'standouts',hits[:12],'both halves',both)
# ---- 2D offsets on rune-only grid
print('PART A2 2D offset coincidences (dy 0..8, dx -12..12), |z|>3.5')
res2=[]
for dy in range(0,9):
    for dx in range(-12,13):
        if dy==0 and dx<=0: continue
        tot={};
        for h,pp in [('all',PAGES)]+list(HALF.items()):
            m=n=0
            for p in pp:
                rows=rg[p]
                for i in range(len(rows)-dy):
                    a=rows[i]; b=rows[i+dy]
                    for j in range(len(a)):
                        if 0<=j+dx<len(b): n+=1; m+= a[j][1]==b[j+dx][1]
            tot[h]=(m,n)
        z={h:(m-n/29)/np.sqrt(n/29) for h,(m,n) in tot.items()}
        res2.append((dy,dx,tot['all'][0],tot['all'][1],round(z['all'],1),round(z['A'],1),round(z['B'],1)))
for r in res2:
    if abs(r[4])>3.5 or (abs(r[5])>2.5 and abs(r[6])>2.5): print(r)
json.dump({'2d':res2},open('/mnt/project-files/fourier/t287_2d_runes.json','w'))
