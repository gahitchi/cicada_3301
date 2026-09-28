# T61: acrostic / telestich in the solved text (see PREREG)
import sys,json,re,numpy as np
sys.path.insert(0,'.')
from crlib import CORPUS
LAT=["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
L2I={l:i for i,l in enumerate(LAT)}; DI=['TH','EO','NG','OE','AE','IA','IO','EA']
def trGP(w):  # LP1 GP spelling (as t54)
    w=w.upper().replace('QU','CW').replace('K','C').replace('Q','C').replace('V','U').replace('Z','S').replace('ING','NG')
    out=[];i=0
    while i<len(w):
        if w[i:i+2] in DI: out.append(L2I['IA' if w[i:i+2]=='IO' else w[i:i+2]]); i+=2
        elif w[i] in L2I: out.append(L2I[w[i]]); i+=1
        else: i+=1
    return out
txt=open(CORPUS,encoding='utf-8',errors='ignore').read()
WP=[trGP(w) for w in re.findall(r"[A-Za-z]+",txt)]; WP=[w for w in WP if w]
tr_=np.concatenate([np.array(w) for w in WP])
T=np.full((29,29,29),0.1); np.add.at(T,(tr_[:-2],tr_[1:-1],tr_[2:]),1)
LT3=np.log(T/T.sum(2,keepdims=True))
def ll(streams):  # mean trigram log-likelihood over trigrams inside each section's stream
    tot=0.0;n=0
    for s in streams:
        s=np.asarray(s)
        if len(s)<3: continue
        tot+=LT3[s[:-2],s[1:-1],s[2:]].sum(); n+=len(s)-2
    return tot/n
# solved text -> sections (method groups) -> clauses -> words
seq=json.load(open('../results/solved_seq.json'))
PAGES=list(range(15))+[71,72]
SECT={0:'WARNING',1:'WELCOME',2:'WELCOME',3:'WISDOM_1033',4:'KOAN1',5:'KOAN1',6:'KOAN1',7:'KOAN1',8:'LOSS',9:'LOSS',10:'LOSS',11:'LOSS',12:'KOAN2',13:'KOAN2',14:'INSTR_3301',71:'AN_END',72:'PARABLE'}
order=[];secs={}
pi=0;w=[];cl=[]
for x in seq:
    if isinstance(x,int): w.append(x); continue
    if w: cl.append(w); w=[]
    if x in '.&$%' and cl:
        s=SECT[PAGES[pi]]
        if s not in secs: secs[s]=[]; order.append(s)
        secs[s].append(cl); cl=[]
    if x=='%': pi+=1
def streams(sections):
    F=[[wd[0] for c in cl for wd in c] for cl in sections]
    Lr=[[wd[-1] for c in cl for wd in c] for cl in sections]
    C=[[c[0][0] for c in cl] for cl in sections]
    return {'first':F,'last':Lr,'clause_first':C}
def shuffle(sections,rng):
    out=[]
    for cl in sections:
        ws=[wd for c in cl for wd in c]; p=rng.permutation(len(ws)); ws=[ws[i] for i in p]
        o=[];k=0
        for c in cl: o.append(ws[k:k+len(c)]); k+=len(c)
        out.append(o)
    return out
def test(sections,nsh=2000,seed=61):
    rng=np.random.default_rng(seed); obs={k:ll(v) for k,v in streams(sections).items()}
    null={k:[] for k in obs}
    for t in range(nsh):
        for k,v in streams(shuffle(sections,rng)).items(): null[k].append(ll(v))
    return {k:dict(obs=obs[k],null_mean=float(np.mean(null[k])),null_sd=float(np.std(null[k])),
                   z=float((obs[k]-np.mean(null[k]))/np.std(null[k])),P=float((1+(np.array(null[k])>=obs[k]).sum())/(1+nsh))) for k in obs}
SECTIONS=[secs[s] for s in order]
res={'sections':{s:dict(clauses=len(secs[s]),words=sum(len(c) for c in secs[s])) for s in order}}
res['real']=test(SECTIONS); print('real',json.dumps(res['real'],indent=0))
# per-section descriptive P (first-rune stream), 2000 shuffles each
rng=np.random.default_rng(611); per={}
for s in order:
    o=ll([[wd[0] for c in secs[s] for wd in c]]); nl=[ll([[wd[0] for c in shuffle([secs[s]],rng)[0] for wd in c]]) for _ in range(2000)]
    per[s]=dict(obs=o,P=float((1+(np.array(nl)>=o).sum())/2001))
res['per_section_first']=per; print(per)
# control: replace the LOSS section with a fake of the same clause/word shape whose word initials spell War and Peace
vocab={}
for cl in SECTIONS:
    for c in cl:
        for wd in c: vocab.setdefault(wd[0],[]).append(wd)
rng=np.random.default_rng(3301); letters=np.concatenate([np.array(w) for w in WP[300000:301000]])
letters=[x for x in letters if x in vocab]
fake=[];k=0
for c in secs['LOSS']:
    fc=[]
    for wd in c: fc.append(vocab[letters[k]][rng.integers(len(vocab[letters[k]]))]); k+=1
    fake.append(fc)
CS=[fake if s=='LOSS' else secs[s] for s in order]
res['control_acrostic_in_LOSS']=test(CS,seed=62); print('control',res['control_acrostic_in_LOSS']['first'])
json.dump(res,open('../results/t61.json','w'),indent=1)
