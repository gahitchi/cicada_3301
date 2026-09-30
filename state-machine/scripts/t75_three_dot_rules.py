"""T75: the 7:8 three-dot figures as selectors. See ../PREREG_T75_three_dot_rules.md."""
import csv, json, math, itertools, collections, random
from smlib import *
from sympy import prime, totient
D=dictionary(); DS=set(D)
S={'S33':words(2502,2826),'S39':IACS_BODY}; KEY={'S33':(21,2,12),'S39':(27,5,15)}
PAGE={'S33':'48','S39':'54'}
res={}
# English bigram model (within word, letter-by-letter preferred: choose the spelling with fewest digraph runes except TH/ING kept as letters)
from wordfreq import top_n_list, word_frequency
big=collections.Counter(); uni=collections.Counter()
def ltr(w):
    sp=[s for s in spell(w) if 2 not in s]  # no TH rune (E3)
    return min(sp,key=len,default=None) if sp else None
for w in top_n_list('en',20000):
    if not w.isalpha(): continue
    s=ltr(w)
    if not s: continue
    f=word_frequency(w,'en')
    for a,b in zip(s,s[1:]): big[(a,b)]+=f
    for a in s: uni[a]+=f
tot={a:sum(big[(a,b)] for b in range(29)) for a in range(29)}
LP={(a,b):math.log((big[(a,b)]+1e-7)/(tot[a]+29e-7)) for a in range(29) for b in range(29)}
def score(wordlist):
    s=n=0
    for w in wordlist:
        for a,b in zip(w,w[1:]): s+=LP[(a,b)]; n+=1
    return s/max(n,1)
rnd=random.Random(1)
eng=[ltr(w) for w in rnd.sample([x for x in top_n_list('en',5000) if x.isalpha() and len(x)>3],600)]
eng=[e for e in eng if e]
ran=[tuple(rnd.randrange(29) for _ in e) for e in eng]
cal=dict(english=score(eng),random=score(ran)); cal['pass_threshold']=(cal['english']+cal['random'])/2
res['calibration']=cal
# A
A={}
for u,body in S.items():
    outs=[op(KEY[u],w) for w in body]; offs=list(itertools.accumulate([0]+[len(w) for w in body]))
    slots={'w7':6,'w8':7,'w15':14,'w56':55}
    if 56 in offs: slots['off56']=offs.index(56)
    A[u]={k:(lat(outs[i]),outs[i] in DS) if i<len(outs) else ('(no such word)',False) for k,i in slots.items()}
res['A']=A; res['A_pass']=[k for k in ('w7','w8','w15','w56','off56') if all(A[u].get(k,('',False))[1] for u in S)]
# B
def ioc(x):
    c=collections.Counter(x); n=len(x); return sum(v*(v-1) for v in c.values())/(n*(n-1)) if n>1 else 0
B={}
for u,body in S.items():
    flat=[r for w in body for r in w]
    def per(p): return sum(ioc(flat[i::p])*len(flat[i::p]) for i in range(p))/len(flat)
    allp={p:per(p) for p in range(2,61)}
    mu=sum(allp.values())/len(allp); sd=(sum((v-mu)**2 for v in allp.values())/len(allp))**.5
    B[u]={p:round((allp[p]-mu)/sd,2) for p in (7,8,15,56)}
res['B_z']=B; res['B_pass']=[p for p in (7,8,15,56) if all(B[u][p]>3 for u in S)]
# C, D
def dec(body,keystream,sign,skipF=False):
    out=[];i=0
    for w in body:
        o=[]
        for c in w:
            if skipF and c==0: o.append(0); continue
            k=keystream[i]; i+=1
            o.append((c-k)%29 if sign<0 else (c+k)%29)
        out.append(tuple(o))
    return out
CD={}
for u,body in S.items():
    n=sum(map(len,body))
    for name,k in (('runes7,8',(7,8)),('primes17,19',(17,19))):
        ks=[k[i%2] for i in range(n)]
        for sg in (-1,1): CD[f'{u} C {name} {"c-k" if sg<0 else "c+k"}']=score(dec(body,ks,sg))
    for s in (7,8,15,56):
        ks=[int(totient(prime(s+i+1)))%29 for i in range(n)]
        for sg in (-1,1):
            for sk in (False,True):
                CD[f'{u} D s={s} {"c-k" if sg<0 else "c+k"} skipF={sk}']=score(dec(body,ks,sg,sk))
res['CD_scores']={k:round(v,3) for k,v in CD.items()}
res['CD_best']=max(CD.items(),key=lambda x:x[1])
res['CD_pass']=[k for k,v in CD.items() if v>cal['pass_threshold']]
# E
L=[l for l in csv.DictReader(open('/mnt/project-files/atomic/lines.csv'))]
E={}
for u in S:
    lines=[l for l in L if l['page']==PAGE[u] and int(l['n_runes'])>0]
    ws=[]
    for ln in (6,7):
        txt=lines[ln]['text']
        ws+=[[IDX[c] for c in w] for w in txt.replace('.','-').split('-') if w and all(c in IDX for c in w)]
    real=sum(op(KEY[u],w) in DS for w in ws)
    null=sorted(sum(op(k,w) in DS for w in ws) for k in itertools.product(range(29),repeat=3))
    E[u]=dict(words=len(ws),hits=real,p99=null[int(.99*len(null))],P=sum(x>=real for x in null)/len(null))
res['E']=E; res['E_pass']=all(E[u]['hits']>E[u]['p99'] for u in S)
print(json.dumps({k:v for k,v in res.items() if k!='CD_scores'},indent=1,ensure_ascii=False))
json.dump(res,open('../results/t75_three_dot_rules.json','w'),indent=1,ensure_ascii=False,default=str)
