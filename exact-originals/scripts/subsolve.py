import json,random,math,sys
Q=json.load(open('quad.json')); FL=-7.5
def score(s): return sum(Q.get(s[i:i+4],FL) for i in range(len(s)-3))
def solve(sym,restarts=30,iters=6000,seed=1):
    # sym: list of symbol ids; returns best plaintext
    rnd=random.Random(seed); syms=sorted(set(sym)); A='ETAOINSHRDLCUMWFGYPBVKJXQZ'
    freq=sorted(syms,key=lambda x:-sym.count(x))
    best=(-1e9,None)
    for r in range(restarts):
        key={s:A[i] if i<26 else 'Z' for i,s in enumerate(freq)}
        if r: 
            for _ in range(r%5+1):
                a,b=rnd.sample(syms,2); key[a],key[b]=key[b],key[a]
        pt=''.join(key[x] for x in sym); sc=score(pt)
        for it in range(iters):
            a=rnd.choice(syms)
            if rnd.random()<0.5: 
                b=rnd.choice(syms); key2=dict(key); key2[a],key2[b]=key[b],key[a]
            else:
                key2=dict(key); key2[a]=rnd.choice(A)
            p2=''.join(key2[x] for x in sym); s2=score(p2)
            if s2>sc: key,pt,sc=key2,p2,s2
        if sc>best[0]: best=(sc,pt,key)
    return best
