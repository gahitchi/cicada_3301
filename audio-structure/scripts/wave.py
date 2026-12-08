# T385: does LP2 word/clause structure behave like a wave (harmonics, beats, envelope, phase)? LP2 vs own shuffles vs LP1 solved plaintext.
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'; rng=np.random.default_rng(11)
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune']
L2=[r for r in R if 17<=int(r['img'])<=72]
SEC=[729,1145,1729,1903,1021,1433,1680,3008,308]; cut=np.cumsum(SEC)
assert len(L2)==cut[-1], len(L2)
W=collections.OrderedDict(); sec={}; cl={}
for i,r in enumerate(L2):
    g=r['word_gid']; W[g]=W.get(g,0)+1
    if g not in sec: sec[g]=int(np.searchsorted(cut,i,side='right'))+1; cl[g]=r['clause_gid']
x2=np.array(list(W.values()),float); s2=np.array([sec[g] for g in W]); c2=[cl[g] for g in W]
L1=[r for r in R if (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
W1=collections.OrderedDict()
for r in L1: k=(r['segment'],r['word_gid']); W1[k]=W1.get(k,0)+1
x1=np.array(list(W1.values()),float)
def prof(x,M=60):
    z=(x-x.mean())/x.std(); return np.array([np.mean(z[:-L]*z[L:]) for L in range(1,M+1)])
A6=x2[s2<=6]
print('words: LP2 s1-s6',len(A6),'LP2 s7-s9',(s2>6).sum(),'LP1 plain',len(x1))
# 1 HARMONICS: fundamental 12 -> overtones at 24,36,48; subharmonics 6,4,3 (12 being a harmonic of a lower step)
H=[3,4,6,12,24,36,48]
for nm,x in (('LP2 s1-s6',A6),('LP1 plain',x1)):
    p=prof(x); sh=np.array([prof(rng.permutation(x)) for _ in range(300)])
    row=[f"lag{h}:{p[h-1]:+.3f}(shuf>= {int((sh[:,h-1]>=p[h-1]).sum())}/300)" for h in H]
    ov=p[[23,35,47]].sum(); shov=sh[:,[23,35,47]].sum(1)
    print(nm,' '.join(row)); print('   overtone sum 24+36+48',round(ov,3),'shuffles >=',int((shov>=ov).sum()),'/300; top lag 1-60',int(p.argmax())+1)
# 2 BEATS: does the lag-12 strength swell and fade along s1-s6? windowed lag-12 (window 144 words, step 12) variance vs stationary null = permute whole 12-word blocks
def wl12(x,win=144,step=12):
    z=(x-x.mean())/x.std(); pr=z[:-12]*z[12:]
    return np.array([pr[i:i+win].mean() for i in range(0,len(pr)-win,step)])
def blockperm(x):
    nb=len(x)//12; b=x[:nb*12].reshape(nb,12); return np.concatenate([b[rng.permutation(nb)].ravel(),x[nb*12:]])
for nm,x in (('LP2 s1-s6',A6),('LP1 plain',x1)):
    w=wl12(x); v=w.var(); nv=np.array([wl12(blockperm(x)).var() for _ in range(300)])
    # slow modulation: lag-1 autocorr of the windowed series beyond overlap is trivial; use non-overlapping windows of 144
    wn=wl12(x,144,144); 
    print(nm,'beats: windowed lag-12 range',round(w.min(),3),'..',round(w.max(),3),'variance',round(v,4),'block-shuffle variance >= real',int((nv>=v).sum()),'/300; non-overlap windows',np.round(wn,2).tolist())
# 3 ENVELOPE: slow drift of word length (mean in 60-word windows) vs word shuffles; clause length lag-1 and drift
def drift(x,win=60):
    nb=len(x)//win; return x[:nb*win].reshape(nb,win).mean(1).var()
for nm,x in (('LP2 s1-s6',A6),('LP2 s7-s9',x2[s2>6]),('LP1 plain',x1)):
    d=drift(x); nd=np.array([drift(rng.permutation(x)) for _ in range(500)])
    print(nm,'envelope: 60-word window mean variance',round(d,4),'shuffles >=',int((nd>=d).sum()),'/500')
# clause lengths in words (LP2 by clause_gid order; LP1 from clauses.csv solved)
C=[r for r in csv.DictReader(open(A+'clauses.csv'))]
c2n=np.array([int(r['n_words']) for r in C if r['solved']=='False'],float); c1n=np.array([int(r['n_words']) for r in C if r['solved']=='True'],float)
for nm,x in (('LP2 clauses',c2n),('LP1 clauses',c1n)):
    p=prof(x,8); sh=np.array([prof(rng.permutation(x),8) for _ in range(500)])
    print(nm,len(x),'lag1..4',np.round(p[:4],3).tolist(),'shuffles >= lag1',int((sh[:,0]>=p[0]).sum()),'/500, <= lag1',int((sh[:,0]<=p[0]).sum()),'/500; drift(win 8)',round(drift(x,8),2),'shuf>=',int((np.array([drift(rng.permutation(x),8) for _ in range(500)])>=drift(x,8)).sum()),'/500')
# lines: runes per line LP2, lag 1..3 (page width bounds this; weak)
LN=[r for r in csv.DictReader(open(A+'lines.csv')) if 17<=int(r['img'])<=72]
ln=np.array([int(r['n_runes']) for r in LN],float); p=prof(ln,3); sh=np.array([prof(rng.permutation(ln),3) for _ in range(500)])
print('LP2 lines',len(ln),'runes/line lag1..3',np.round(p,3).tolist(),'shuffles >= lag1',int((sh[:,0]>=p[0]).sum()),'/500')
# section sizes as a 9-point envelope: count of direction changes (up/down) vs all 9! orders
S=np.array(SEC); ch=lambda a:int((np.diff(np.sign(np.diff(a)))!=0).sum())
import itertools; allc=[ch(np.array(o)) for o in itertools.permutations(SEC)]
print('section sizes direction changes',ch(S),'of 7 possible; orders with >= that',sum(c>=ch(S) for c in allc),'of',len(allc))
# 4 PHASE: 12-periodic profile per section s1-s6 (mean z word length by index mod 12, index from book start of LP2); best circular shift aligning each pair
z=(A6-A6.mean())/A6.std(); idx=np.arange(len(A6)); ss=s2[s2<=6]
prof12={k:np.array([z[(ss==k)&(idx%12==c)].mean() for c in range(12)]) for k in range(1,7)}
for k in range(1,7): print(' s%d peak phase (word index mod 12 from LP2 start)'%k,int(prof12[k].argmax()),'profile',np.round(prof12[k],2).tolist())
zero=0; tot=0
for a in range(1,7):
    for b in range(a+1,7):
        cs=[np.dot(prof12[a],np.roll(prof12[b],s)) for s in range(12)]; tot+=1; zero+=int(np.argmax(cs)==0)
print('section pairs whose best alignment is shift 0 (phase kept across sections):',zero,'of',tot,'(1 in 12 expected per pair if phase is free)')
