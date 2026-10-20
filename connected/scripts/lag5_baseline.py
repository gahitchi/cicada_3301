"""Lag-5 bigram echo: (1) baseline on synthetic LP2s (shuffled English words in LP2's own length slots, flat key + skip rule q 0.8),
(2) positive control on a solved section with a known repeating key, (3) how much key repetition 9 echoes would need."""
import sys,numpy as np,collections,json
sys.path.insert(0,'/mnt/project-files/lab-architecture')
from bench.data import lp2, solved
from bench import lm, gp, cipher
L=lp2(); rng=np.random.default_rng(3301)
wl=L.word_lens
def echoes(c,starts,lens,lag=5):
    o=0
    for s,n in zip(starts,lens):
        if n<lag+2: continue
        v=c[s:s+n]; m=v[lag:]==v[:-lag]; o+=int((m[1:]&m[:-1]).sum())
    return o
real=echoes(L.c,L.word_start,wl)
# English words by rune length (letters spelling), held-out + training corpora
pool=collections.defaultdict(list)
for name in ('1661.txt','pp.txt','2701.txt'):
    for w in lm.corpus_words(name):
        v=gp.letters(w)
        if v: pool[len(v)].append(v)
def synth():
    words=[pool[n][rng.integers(len(pool[n]))] if pool[n] else list(rng.integers(0,29,n)) for n in wl]
    p=np.concatenate(words)
    k=cipher.KeySource(keys=rng.integers(0,29,len(p)*2))
    c,_,_=cipher.encrypt(p,k,coin='independent',q=0.8,rng=rng)
    return c, p
N=300; syn=[];plain_echo=[]
for _ in range(N):
    c,p=synth(); syn.append(echoes(c,L.word_start,wl)); plain_echo.append(echoes(p,L.word_start,wl))
syn=np.array(syn); out=dict(real=real,synthetic_mean=float(syn.mean()),synthetic_max=int(syn.max()),P=float((np.sum(syn>=real)+1)/(N+1)),
    plaintext_echoes_mean=float(np.mean(plain_echo)))
print('real',real,'| synthetic LP2s (flat key+skip): mean %.2f max %d P %.4f'%(syn.mean(),syn.max(),out['P']),'| echoes in the English plaintext itself: %.1f'%np.mean(plain_echo))
# (2) positive control: Vigenere DIVINITY section (period 8) and FIRFUMFERENFE (period 13): echo counts by lag over the whole section stream
S=solved()
for lab,pages in (('DIVINITY p1-2',(1,2)),('FIRFUMFERENFE p12-13',(12,13))):
    m=np.isin(S['page'],pages); c=S['c'][m]
    row={lag:int(((c[lag:]==c[:-lag])[1:]&(c[lag:]==c[:-lag])[:-1]).sum()) for lag in range(2,16)}
    print(lab,'n',m.sum(),'bigram echoes by lag',row, 'expected per lag %.2f'%((m.sum())/841))
    out[lab]=row
# (3) needed key-repeat share. With a fraction f of in-word positions having k[i]=k[i+5] AND k[i+1]=k[i+6],
# echo rate = f*r + (1-f)/841, r = English in-word bigram echo rate at lag 5 (letters spelling).
pos=sum(max(n-6,0) for n in wl); r=np.mean(plain_echo)/pos
f=(real-pos/841)/(pos*(r-1/841))
out.update(positions=pos,r_english=float(r),f_needed=float(f))
print('positions',pos,'English in-word lag-5 bigram rate r=%.4f'%r,'-> needed share of positions with a 2-rune key repeat 5 later f=%.3f'%f)
json.dump(out,open('/mnt/project-files/connected/results_lag5_baseline.json','w'),indent=1,default=int)
