import csv,random,collections,re,sys,itertools,json
G="F U TH O R C G W H N I J EO P X S T B E M L NG OE D A AE Y IA EA".split()
V={g:i for i,g in enumerate(G)}; V['K']=5; V['V']=1; V['Z']=15; V['IO']=27; V['ING']=21
DG=['ING','TH','EO','NG','OE','AE','IA','IO','EA']
def spell(w,cap=64):
    w=w.upper().replace('Q','CW')
    out=set()
    def rec(i,acc):
        if len(out)>cap: return
        if i==len(w): out.add(tuple(acc)); return
        for d in DG:
            if w.startswith(d,i): rec(i+len(d),acc+[V[d]])
        if w[i] in V: rec(i+1,acc+[V[w[i]]])
    rec(0,[]); return out
words=collections.Counter()
import glob
for f in glob.glob('../corp/gutenberg/*.txt')+glob.glob('../corp/brown/c*'):
    t=open(f,errors='ignore').read()
    if 'brown' in f: t=re.sub(r'/\S+','',t)
    words.update(re.findall(r"[a-z]+",t.lower()))
lpw=set(w['plain_latin'].replace('-','') for w in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if w['solved']=='True')
dic=set(w for w,c in words.items() if c>=2 and len(w)>=6)|set(w.lower() for w in lpw if len(w)>=6)
SP={}
for w in dic:
    for s in spell(w):
        if len(s)>=6: SP.setdefault(s,w)
print('dict words',len(dic),'spellings',len(SP),file=sys.stderr)
def keyf(s,p): return tuple((s[j]-s[j+p])%29 for j in range(len(s)-p))
IDX={p:collections.defaultdict(set) for p in range(2,9)}
for s in SP:
    for p in range(2,9): IDX[p][(len(s),keyf(s,p))].add(s)
R=sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['solved']!='True' and r['part']=='LP2'],key=lambda r:int(r['rune_gid']))
S=[int(r['value']) for r in R]
spans=collections.OrderedDict()
for i,r in enumerate(R): spans.setdefault(r['word_gid'],[]).append(i)
spans=[v for v in spans.values()]
dr=sum(S[i]==S[i-1] for i in range(1,len(S)))/(len(S)-1); q=1-dr*29
def stat(c,p,Lmin=8,ret=False):
    h=0; hits=[]
    for sp in spans:
        L=len(sp)
        if L<Lmin or L<=p: continue
        w=[c[i] for i in sp]; k=keyf(w,p); kn=tuple((-x)%29 for x in k)
        m=IDX[p].get((L,k),set())|IDX[p].get((L,kn),set())
        if m: h+=1; hits.append((w,[SP[s] for s in m][:5]))
    return (h,hits) if ret else h
def synth(r,n):
    c=[r.randrange(29)]
    while len(c)<n:
        v=r.randrange(29)
        if v==c[-1] and r.random()<q: continue
        c.append(v)
    return c
