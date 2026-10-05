# T383: step-12 word-length profile on hermetic/esoteric texts (structure only; no key use).
# Stat as T339/T373: mean product of standardised word lengths at lags 1-40. Word length in runes
# (Gematria Primus greedy: ING,TH,EO,NG,OE,AE,IA,IO,EA = 1 rune; Q = 2), letters as a side check.
import sys,re,numpy as np
rng=np.random.default_rng(383)
DI=['ING','TH','EO','NG','OE','AE','IA','IO','EA']
def runes(w):
    w=w.upper().replace("'",'').replace('’',''); n=i=0
    while i<len(w):
        for d in DI:
            if w.startswith(d,i): i+=len(d); n+=1; break
        else:
            n+=2 if w[i]=='Q' else 1; i+=1
    return n
def prof(x,L=40):
    z=(x-x.mean())/x.std(); return np.array([np.mean(z[:-l]*z[l:]) for l in range(1,L+1)])
def single(p,q95):
    t=p.argmax()+1; ok=p.max()>q95 and (2*t>40 or p[2*t-1]<p.max()/2) and (3*t>40 or p[3*t-1]<p.max()/2)
    return t,ok
def run(name,words,nsh=200,win=1783):
    for unit,f in (('runes',runes),('letters',lambda w:len(re.sub(r"[^A-Za-z]",'',w)))):
        x=np.array([f(w) for w in words],float); x=x[x>0]
        p=prof(x); sh=np.array([prof(rng.permutation(x)) for _ in range(nsh)]); mx=sh.max(1); q=np.quantile(mx,.95)
        t,ok=single(p,q)
        print(f'{name} [{unit}] {len(x)} words: lag1 {p[0]:.3f} lag12 {p[11]:.3f} (rank {int((p>p[11]).sum())+1}/40, shuffles>= {int((sh[:,11]>=p[11]).sum())}/{nsh}) lag24 {p[23]:.3f} lag36 {p[35]:.3f}; top lag {t} {p.max():.3f}; shuffle-max 95th {q:.3f}; single peak {ok}')
        if unit=='letters' or len(x)<2*win: continue
        nw=len(x)//win; tops=[]; sig12=0
        for k in range(nw):
            xx=x[k*win:(k+1)*win]; pp=prof(xx); m=np.array([prof(rng.permutation(xx)).max() for _ in range(100)])
            tops.append(pp.argmax()+1); sig12+= (pp.argmax()==11 and pp.max()>np.quantile(m,.95))
        c=np.bincount(tops,minlength=41)[1:]
        print(f'   windows of {win} words: {nw}; lag 12 top in {c[11]}, top+above shuffle 95th in {sig12}; most frequent top lag {c.argmax()+1} ({c.max()}); top lags {tops}')
def words(t): return re.findall(r"[A-Za-z][A-Za-z'’]*",t)
D=sys.argv[1]
T={}
k=open(D+'/kyb.txt',errors='ignore').read(); k=k.split('*** START OF THIS PROJECT GUTENBERG EBOOK THE KYBALION ***')[1].split('*** END OF')[0]; T['Kybalion (1908)']=k
m=open(D+'/mead.txt',errors='ignore').read(); m=m[m.find('Poemandres, The Shepherd Of Men',600):] if 'Poemandres, The Shepherd Of Men' in m[600:] else m; T['Corpus Hermeticum, Mead 1906']=m
e=open(D+'/a43420.txt',errors='ignore').read(); T['Divine Pymander, Everard 1650/1657']=e
T['Book of the Law (Crowley 1904)']=open(D+'/law.txt',errors='ignore').read()
em=open(D+'/emer.txt',errors='ignore').read().split('ENGLISH TRANSLATION')[1].split('LATIN TEXT')[0]; em=re.sub(r'^\s*\d+\.','',em,flags=re.M); T['Emerald Tablet (Newton tr.)']=em
for n,t in T.items(): run(n,words(t))
