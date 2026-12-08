import csv,collections,random,sys
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind']=='rune' and r['part']!='LP1']
print(collections.Counter(r['part'] for r in R), len(R))
R=[r for r in R if 17<=int(r['img'])<=72]
print('LP2 runes',len(R))
words=collections.OrderedDict()
for r in R: words.setdefault(r['word_gid'],[]).append(r)
def hits(lag,ws):
    out=[]
    for w in ws:
        for i in range(len(w)-lag):
            if w[i]['ch']==w[i+lag]['ch']: out.append((w[i]['ch'],int(w[i]['img']),w))
    return out
W=list(words.values())
for lag in (5,6):
    h=hits(lag,W); c=collections.Counter(x[0] for x in h)
    print('lag',lag,'hits',len(h),'top',c.most_common(5))
h=hits(5,W); freq=collections.Counter(r['ch'] for r in R); N=len(R)
S='ᛋ'
print('S freq',freq[S],'of',N,'rank',sorted(freq.values(),reverse=True).index(freq[S])+1)
for half,(a,b) in {'A':(17,44),'B':(45,72)}.items():
    hh=[x for x in h if a<=x[1]<=b]; c=collections.Counter(x[0] for x in hh)
    print('half',half,'lag5 hits',len(hh),'S',c[S],'top',c.most_common(4))
# S=S hits: words and positions
for ch,img,w in h:
    if ch==S: print(img,''.join(x['ch'] for x in w),[i for i in range(len(w)-5) if w[i]['ch']==S and w[i+5]['ch']==S])
# null 1: hit positions fixed, rune drawn by LP2 frequency -> max count and S count
pool=[r['ch'] for r in R]; random.seed(396); n=len(h); obsS=sum(1 for x in h if x[0]==S)
geS=gemax=0;T=100000
for _ in range(T):
    c=collections.Counter(random.choice(pool) for _ in range(n))
    if c[S]>=obsS: geS+=1
    if max(c.values())>=obsS: gemax+=1
print('null fixed-positions: S>=%d in %d/%d, any rune >=%d in %d/%d'%(obsS,geS,T,obsS,gemax,T))
# null 2: shuffle runes inside each word (keeps word letter multisets), count S lag5 hits and max
ge2=gm2=0;T2=5000
for _ in range(T2):
    cc=collections.Counter()
    for w in W:
        s=[x['ch'] for x in w]; random.shuffle(s)
        for i in range(len(s)-5):
            if s[i]==s[i+5]: cc[s[i]]+=1
    if cc[S]>=obsS: ge2+=1
    if max(cc.values() or [0])>=obsS: gm2+=1
print('null in-word shuffle: S>=%d in %d/%d, any >=%d in %d/%d'%(obsS,ge2,T2,obsS,gm2,T2))
