# T51: prime sentence sums in Cicada's signed English messages (see ../PREREG_T50-T53.md)
import json,re,glob,numpy as np
from gp import *
from primes import isprime
rng=np.random.default_rng(1033)
L2I={l:i for i,l in enumerate(LAT)}
DI=['TH','EO','NG','OE','AE','IA','IO','EA']
def tr(w):
    w=w.upper().replace('QU','CW').replace('K','C').replace('Q','C').replace('V','U').replace('Z','S').replace('ING','NG')
    out=[];i=0
    while i<len(w):
        if w[i:i+2] in DI: out.append(L2I['IA' if w[i:i+2]=='IO' else w[i:i+2]]); i+=2
        elif w[i] in L2I: out.append(L2I[w[i]]); i+=1
        else: i+=1
    return out
def trL(w):  # one rune per letter
    w=w.upper().replace('QU','CW').replace('K','C').replace('Q','C').replace('V','U').replace('Z','S')
    return [L2I[c] for c in w if c in L2I]
PRA=np.array(PR)
def gsum(ws,f): return sum(int(PRA[f(w)].sum()) for w in ws)
def body(path):
    t=open(path,errors='replace').read().replace('\r','')
    if '-----BEGIN PGP SIGNED MESSAGE-----' not in t: return ''
    t=t.split('-----BEGIN PGP SIGNED MESSAGE-----',1)[1].split('-----BEGIN PGP SIGNATURE-----')[0]
    lines=[l for l in t.split('\n')[1:] if not l.startswith('Hash:')]
    keep=[]
    for l in lines:
        s=l.strip()
        if not s: keep.append(''); continue
        toks=s.split()
        # drop base64/hex-like lines: long tokens without vowels pattern or containing digits mostly
        if any(len(x)>25 for x in toks) and len(toks)<4: continue
        keep.append(s)
    return '\n'.join(keep)
def sentences(text):
    text=re.sub(r'\S+\.onion\S*|https?://\S+|\S+@\S+|@\d+','',text)
    out=[]
    for s in re.split(r'[.!?;]+',text.replace('\n',' ')):
        ws=[re.sub(r"[^A-Za-z]","",w) for w in s.split() if not re.search(r'\d',w)]
        ws=[w for w in ws if w]
        if len(ws)>=2: out.append(ws)
    return out
def dedupe(S):
    seen=set();out=[]
    for ws in S:
        k=' '.join(w.lower() for w in ws)
        if k not in seen: seen.add(k); out.append(ws)
    return out
def test(S,f,trials=10000):
    obs=sum(isprime(gsum(ws,f)) for ws in S)
    words=[w for ws in S for w in ws]; lens=[len(ws) for ws in S]
    wv=np.array([int(PRA[f(w)].sum()) for w in words])
    cuts=np.cumsum([0]+lens)
    null=np.empty(trials,int)
    for t in range(trials):
        p=wv[rng.permutation(len(wv))]; cs=np.add.reduceat(p,cuts[:-1])
        null[t]=sum(isprime(int(x)) for x in cs)
    return dict(obs=int(obs),n=len(S),rate=round(obs/len(S),3),null_mean=round(float(null.mean()),2),null_sd=round(float(null.std()),2),P=float((1+(null>=obs).sum())/(1+trials)))
res={}
files=sorted(glob.glob('/mnt/project-files/external/primary/signed-messages/messages/*.asc'))
allS=[];permsg={}
for f in files:
    S=sentences(body(f)); permsg[f.split('/')[-1]]=S; allS+=S
S=dedupe(allS)
json.dump([' '.join(w) for w in S],open('../results/t51_sentences.json','w'),indent=0)
res['T51a_GP']=test(S,tr)
res['T51b_letter']=test(S,trL)
# 2016 message
m=permsg['2016-01-liber-primus.asc']
res['msg2016']=[(' '.join(ws),gsum(ws,tr),isprime(gsum(ws,tr)),gsum(ws,trL),isprime(gsum(ws,trL))) for ws in m]
# pipeline positive control: solved aphoristic clauses from their Latin transliteration
seq=json.load(open('../results/solved_seq.json')); PAGES=list(range(15))+[71,72]; APH={0,1,2,3,7,11,14,71,72}
pc=[];cl=[];w=[];pi=0
for x in seq:
    if isinstance(x,int): w.append(x); continue
    if w: cl.append(lat(w)); w=[]
    if x in '.&$%' and cl:
        if PAGES[pi] in APH: pc.append(cl)
        cl=[]
    if x=='%': pi+=1
res['posctl_aph_via_pipeline']=test(pc,tr,5000)
# negative control: IRC lines from non-Cicada users
irc=open('/mnt/project-files/external/community/dukotah-C/irc/2013_winners-leak_irc-log.txt',errors='replace').read().split('\n')
ircS=[]
for l in irc:
    parts=l.split('\t')
    if len(parts)>=3: ircS+=sentences(parts[2])
ircS=dedupe(ircS); idx=rng.permutation(len(ircS))[:len(S)]
res['negctl_irc']=test([ircS[i] for i in idx],tr,5000)
json.dump(res,open('../results/t51.json','w'),indent=1); print(json.dumps(res,indent=1))
