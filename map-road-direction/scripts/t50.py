# T50: prime-clause checksum strength in solved LP plaintext (see ../PREREG_T50-T53.md)
import json,numpy as np,sys
from gp import *
from primes import isprime
rng=np.random.default_rng(3301)
seq=json.load(open('../results/solved_seq.json'))
PAGES=list(range(15))+[71,72]
APH={0,1,2,3,7,11,14,71,72};KOAN={4,5,6,12,13};DIV={8,9,10}
# parse into pages -> clauses -> words, with paragraph/segment markers
pages=[];cl=[];w=[];pg=[]
units={'word':[],'clause':[],'para':[],'seg':[],'page':[]}
para=[];seg=[];pagebuf=[]
pi=0
for x in seq:
    if isinstance(x,int): w.append(x); continue
    if w: cl.append(w); units['word'].append((PAGES[pi],w)); w=[]
    if x in '.&$%' and cl:
        pg.append(cl); units['clause'].append((PAGES[pi],sum(cl,[]))); para+=sum(cl,[]); cl=[]
    if x in '&$%' and para: units['para'].append((PAGES[pi],para)); seg+=para; para=[]
    if x in '$%' and seg: units['seg'].append((PAGES[pi],seg)); pagebuf+=seg; seg=[]
    if x=='%':
        units['page'].append((PAGES[pi],pagebuf)); pagebuf=[]; pages.append((PAGES[pi],pg)); pg=[]; pi+=1
PRA=np.array(PR)
S=lambda r: int(PRA[r].sum()) if len(r) else 0
res={}
# T50a: word shuffle within page across clauses, aphoristic clauses
aph=[(p,c) for p,c in pages if p in APH]
def count(pl): return sum(isprime(sum(S(wd) for wd in c)) for p,cs in pl for c in cs)
obs=count(aph); nclauses=sum(len(cs) for p,cs in aph)
null=[]
for t in range(5000):
    sh=[]
    for p,cs in aph:
        ws=[wd for c in cs for wd in c]; perm=rng.permutation(len(ws)); ws=[ws[i] for i in perm]
        out=[];k=0
        for c in cs: out.append(ws[k:k+len(c)]); k+=len(c)
        sh.append((p,out))
    null.append(count(sh))
null=np.array(null)
res['T50a']=dict(obs=obs,n=nclauses,null_mean=float(null.mean()),null_sd=float(null.std()),P=float((1+(null>=obs).sum())/(1+len(null))))
# same for koans and divinity (descriptive)
for name,G in (('koan',KOAN),('div',DIV)):
    pl=[(p,c) for p,c in pages if p in G]; o=count(pl); nl=[]
    for t in range(2000):
        sh=[]
        for p,cs in pl:
            ws=[wd for c in cs for wd in c]; perm=rng.permutation(len(ws)); ws=[ws[i] for i in perm]
            out=[];k=0
            for c in cs: out.append(ws[k:k+len(c)]); k+=len(c)
            sh.append((p,out))
        nl.append(count(sh))
    nl=np.array(nl); res['T50a_'+name]=dict(obs=o,n=sum(len(cs) for p,cs in pl),null_mean=float(nl.mean()),P=float((1+(nl>=o).sum())/(1+len(nl))))
# T50b: per level, rune shuffle within page (keeps unit lengths)
bypage={}
for p,r in units['page']: bypage[p]=r
for lev in ['word','clause','para','seg','page']:
    for gname,G in (('aph',APH),('koan',KOAN),('div',DIV)):
        U=[(p,r) for p,r in units[lev] if p in G]
        if not U: continue
        o=sum(isprime(S(r)) for p,r in U)
        # rune shuffle within page: pool page runes, reassign keeping lengths in page order
        nl=[]
        for t in range(1000 if lev!='word' else 300):
            c=0
            pools={p:list(rng.permutation(bypage[p])) for p in G}
            ptr={p:0 for p in G}
            for p,r in U:
                seg_=pools[p][ptr[p]:ptr[p]+len(r)]; ptr[p]+=len(r)
                c+=isprime(int(PRA[seg_].sum()))
            nl.append(c)
        nl=np.array(nl)
        res[f'T50b_{lev}_{gname}']=dict(obs=int(o),n=len(U),rate=round(o/len(U),3),null_rate=round(float(nl.mean())/len(U),3),P=float((1+(nl>=o).sum())/(1+len(nl))))
# per page clause prime rate
res['per_page']={p:f"{sum(isprime(sum(S(w) for w in c)) for c in cs)}/{len(cs)}" for p,cs in pages}
# T50c respelling letter level
DIG={'TH':'TH','EO':'EO','NG':'NG','OE':'OE','AE':'AE','IA':'IO','EA':'EA'}
L2I={l:i for i,l in enumerate(LAT)}
def respell(word):
    out=[]
    for j,x in enumerate(word):
        l=LAT[x]
        if l in DIG:
            s=DIG[l]
            if l=='NG' and (j==0 or LAT[word[j-1]]!='I'): s='ING'
            out+= [L2I[ch] for ch in s]
        else: out.append(x)
    return out
o=0;n=0;lens=[]
aphr=[]
for p,cs in aph:
    cc=[[respell(w) for w in c] for c in cs]; aphr.append((p,cc))
o=count(aphr)
nl=[]
for t in range(2000):
    sh=[]
    for p,cs in aphr:
        ws=[wd for c in cs for wd in c]; perm=rng.permutation(len(ws)); ws=[ws[i] for i in perm]
        out=[];k=0
        for c in cs: out.append(ws[k:k+len(c)]); k+=len(c)
        sh.append((p,out))
    nl.append(count(sh))
nl=np.array(nl)
res['T50c_letter_level']=dict(obs=o,n=nclauses,null_mean=float(nl.mean()),P=float((1+(nl>=o).sum())/(1+len(nl))))
json.dump(res,open('../results/t50.json','w'),indent=1); print(json.dumps(res,indent=1))
