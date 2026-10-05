# T403: does s1-s6 keep slow drift in word length (window means over 24/48/96 words vary more than within-section shuffles)?
# Local scramble (fixed order inside 12-blocks) keeps plaintext drift; book-wide random scramble removes it.
# Primary: W=48, non-overlapping windows from each section start, null = shuffle inside section. LP1 plaintext = stand-in (assumption).
import csv,collections,numpy as np,sys
A='/mnt/project-files/atomic/'
rng=np.random.default_rng(403)
rows=list(csv.DictReader(open(A+'runes.csv')))
def words(cond, plain=False):
    W=collections.OrderedDict()
    for r in rows:
        if r['kind']!='rune' or not cond(int(r['img'])): continue
        if plain and r['plain_value']=='': continue
        k=(r['segment'],r['word_gid']); W[k]=W.get(k,0)+1
    seg=np.array([int(k[0]) for k in W]); x=np.array(list(W.values()),float)
    return x,seg
def stat(x,seg,Wn):
    m=[]
    for s in np.unique(seg):
        xs=x[seg==s]
        for i in range(0,len(xs)-Wn+1,Wn): m.append(xs[i:i+Wn].mean()-xs.mean())
    return np.var(m) if m else np.nan
def shuf(x,seg):
    y=x.copy()
    for s in np.unique(seg):
        i=np.nonzero(seg==s)[0]; y[i]=rng.permutation(y[i])
    return y
def test(x,seg,N=2000,Ws=(24,48,96)):
    out={}
    for Wn in Ws:
        r=stat(x,seg,Wn); nl=np.array([stat(shuf(x,seg),seg,Wn) for _ in range(N)])
        out[Wn]=(r, np.median(nl), int((nl>=r).sum()), N)
    return out
def show(nm,o):
    print(nm,' | '.join(f'W{w}: {r:.4f} vs null med {m:.4f}, null>= {k}/{N}' for w,(r,m,k,N) in o.items()))
def fixed12(x,seg,perm):
    y=x.copy()
    for s in np.unique(seg):
        i=np.nonzero(seg==s)[0]
        for b in range(0,len(i)-11,12): y[i[b:b+12]]=x[i[b:b+12]][perm]
    return y
mode=sys.argv[1]
if mode=='control':
    x1,s1=words(lambda g:g<=16 or g>=73, plain=True)
    print('LP1 plaintext words',len(x1),'sections',len(np.unique(s1)))
    show('LP1 as is        ',test(x1,s1,1000))
    # tile to s1-s6 size (1,783), keep LP1 sections as units
    reps=int(np.ceil(1783/len(x1))); xt=np.tile(x1,reps)[:1783]; st=np.concatenate([s1+100*k for k in range(reps)])[:1783]
    show('tiled as is      ',test(xt,st,1000))
    hits=collections.Counter()
    for t in range(20):
        y=fixed12(xt,st,rng.permutation(12)); o=test(y,st,300,(48,))
        hits['fixed12 W48 null>= under 15/300']+= o[48][2]<15
        z=shuf(xt,st); o2=test(z,st,300,(48,)); hits['random W48 null>= under 15/300']+= o2[48][2]<15
    print('planted, 20 trials each:',dict(hits))
else:
    for nm,cond in [('s1-s6 img17-49',lambda g:17<=g<=49),('half A img17-44',lambda g:17<=g<=44),('half B img45-72',lambda g:45<=g<=72),('s7-s9 img50-72',lambda g:50<=g<=72)]:
        x,s=words(cond); show(f'{nm} n={len(x)}',test(x,s))
