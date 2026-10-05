# LP1 plaintext as an assumed stand-in for LP2 plaintext. In-word equal pairs at lags 2-8, before and after deleting one rune per word.
import csv,collections,numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune' and (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
W=collections.OrderedDict()
for r in R: W.setdefault((r['segment'],r['word_gid']),[]).append(int(r['plain_value']))
words=list(W.values()); rng=np.random.default_rng(7)
rules={'none':lambda w:w,
 'middle':lambda w:w[:len(w)//2]+w[len(w)//2+1:] if len(w)>=4 else w,
 'second':lambda w:w[:1]+w[2:] if len(w)>=4 else w,
 'second-last':lambda w:w[:-2]+w[-1:] if len(w)>=4 else w,
 'random':lambda w:(lambda k:w[:k]+w[k+1:])(int(rng.integers(len(w)))) if len(w)>=4 else w}
def run(ws,bshift=False):
    # in-word counts, and a control: same stream, word boundaries moved (T354 style), median over 80 shifts
    v=np.array([x for w in ws for x in w]); st=np.cumsum([0]+[len(w) for w in ws[:-1]]); ln=np.array([len(w) for w in ws]); n=len(v)
    def cnt(d):
        c=collections.Counter()
        for s,L in zip(st,ln):
            a=s+d
            if a<0 or a+L>n: continue
            w=v[a:a+L]
            for k in range(2,9):
                if L>k: c[k]+=int((w[:-k]==w[k:]).sum())
        return c
    r=cnt(0); sh=[cnt(d) for d in list(range(-40,0))+list(range(1,41))]
    return {k:(r[k],int(np.median([s[k] for s in sh]))) for k in range(2,9)}
print('LP1 plaintext words',len(words),'runes',sum(map(len,words)))
for nm,f in rules.items():
    ws=[f(list(w)) for w in words]; o=run(ws)
    print(f"{nm:12s}",' '.join(f"lag{k} {o[k][0]}/{o[k][1]}" for k in range(2,9)))
