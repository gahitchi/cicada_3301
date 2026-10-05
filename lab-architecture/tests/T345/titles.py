# T345: step 12 with and without the red title words — were titles counted in the step or set in afterwards?
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values()); red=np.array([any(float(r['red'] or 0)>0.5 for r in w) for w in ws]); L=np.array([len(w) for w in ws],float)
img=np.array([int(w[0]['img']) for w in ws])
print('red title words',int(red.sum()),'at word indices',np.where(red)[0].tolist())
def prof(x,lags=range(9,16)):
    z=(x-x.mean())/x.std(); return {k:round(float(np.mean(z[:-k]*z[k:])),3) for k in lags}
g1=img<=49
print('s1-s6 with titles   ',prof(L[g1]))
print('s1-s6 without titles',prof(L[g1&~red]))
print('s7-s9 with titles   ',prof(L[~g1]))
print('s7-s9 without titles',prof(L[~g1&~red]))
# boundary-crossing pairs only (pairs whose span contains a title), with vs without titles
def cross(x,mask_title,lag=12):
    z=(x-x.mean())/x.std(); t=np.cumsum(mask_title); out=[]
    for i in range(len(x)-lag):
        if t[i+lag]-t[i]>0: out.append(z[i]*z[i+lag])
    return len(out),round(float(np.mean(out)),3)
x=L[g1]; m=red[g1]
print('s1-s6 pairs spanning a title, titles kept: n, mean',cross(x,m))
keep=~m; x2=x[keep]; m2=np.zeros(len(x2),bool)
# mark positions in x2 just after removed titles
pos=np.cumsum(keep)-1; after=set(pos[i] for i in np.where(m)[0]); m2[[min(p+1,len(x2)-1) for p in after]]=True
print('s1-s6 pairs spanning a removed title, titles dropped: n, mean',cross(x2,m2))
z=(x-x.mean())/x.std(); t=np.cumsum(m); A_=[];B_=[];C_=[]
for i in range(len(x)-12):
    j=i+12
    if m[i] or m[j]: A_.append(z[i]*z[j])
    elif t[j]-t[i]>0: B_.append(z[i]*z[j])
    else: C_.append(z[i]*z[j])
for nme,v in (('an end is a title word',A_),('strictly spans a title',B_),('no title between',C_)): print('s1-s6 lag 12,',nme,': n',len(v),'mean',round(float(np.mean(v)),3),'sum',round(float(np.sum(v)),1))
print('title word lengths',L[red].astype(int).tolist())
# null: put the same title blocks (same sizes) at random places in s1-s6; mean of lag-12 pairs that strictly span a block
blocks=[];i=0;idx=np.where(m)[0]
runs=np.split(idx,np.where(np.diff(idx)>1)[0]+1); sizes=[len(r) for r in runs]; print('title blocks in s1-s6',sizes)
rng=np.random.default_rng(7); vals=[]
for t in range(2000):
    mm=np.zeros(len(x),bool)
    for s_ in sizes:
        p0=rng.integers(0,len(x)-s_); mm[p0:p0+s_]=True
    tt=np.cumsum(mm); v=[z[i]*z[i+12] for i in range(len(x)-12) if not mm[i] and not mm[i+12] and tt[i+12]-tt[i]>0]
    vals.append(np.mean(v))
vals=np.array(vals); print('random blocks: mean of spanning pairs, median',round(float(np.median(vals)),3),'95th',round(float(np.percentile(vals,95)),3),'>= 0.442:',int((vals>=0.442).sum()),'of 2000')
for r_ in runs:
    a,b=r_[0],r_[-1]; v=[z[i]*z[i+12] for i in range(len(x)-12) if not m[i] and not m[i+12] and i<a and i+12>b]
    print(f'title words {a}-{b} img {img[a]}: spanning pairs {len(v)}, sum {sum(v):.1f}, mean {np.mean(v) if v else float("nan"):.3f}')
