"""T192: heterogeneity of word lengths (H) and quote word order (Q). See PREREG_T192_is_there_a_text.md."""
import sys, json, random
import numpy as np, pandas as pd
sys.path.insert(0, '/mnt/project-files/lp2-structure/scripts')
from t170 import load_corpus, chunks, clauses, join, tok, Model, B, ROOT, stats

WS = (25, 50, 100, 200, 400)
NPERM = 2000
OUT = ROOT + 'rethink-2026-10-03/results/'


def feats(L, W):
    n = len(L) // W
    b = L[:n * W].reshape(n, W)
    return np.array([b.mean(1).var(), (b <= 3).mean(1).var(), (b >= 7).mean(1).var()])


def allfeats(L):
    return np.concatenate([feats(L, W) for W in WS])


def H(L, nperm=NPERM, seed=1):
    L = np.asarray(L)
    rng = np.random.default_rng(seed)
    real = allfeats(L)
    nl = np.array([allfeats(rng.permutation(L)) for _ in range(nperm)])
    mu, sd = nl.mean(0), nl.std(0)
    z = (real - mu) / sd
    S = z.sum(); Sn = ((nl - mu) / sd).sum(1)
    return dict(n=int(len(L)), S=round(float(S), 2), P=float(((Sn >= S).sum() + 1) / (nperm + 1)),
                z=[round(float(x), 2) for x in z])


def words(seq):
    return [t for t in seq if t != B]


def shuffle_clauses(seq, rng):
    return words(join([rng.sample(c, len(c)) for c in clauses(seq)]))


def shuffle_pages(seq, rng, page=55):
    w = words(seq); out = []
    for i in range(0, len(w), page):
        p = w[i:i + page]; out += rng.sample(p, len(p))
    return out


def lp2_seq():
    from t170 import lp2_tokens
    return lp2_tokens()


def quotes_seq():
    """LP2 quotations as clause token sequences (rune counts per word, clause marks inside quotes as boundaries)."""
    q = json.load(open(ROOT + 'atomic/derived/quotes.json'))
    cls = []
    for s in q['quote_spans']:
        if s['part'] != 'LP2': continue
        for part in s['text'].split('.'):
            ws = [tok(len(x)) for x in part.split('-') if x]
            if ws: cls.append(ws)
    return cls


if __name__ == '__main__':
    mode = sys.argv[1]
    corp = load_corpus(); res = {}
    if mode == 'calib':
        rng = random.Random(7)
        for t, s in corp.items():
            for i, ch in enumerate((chunks(s, 2896) or [s])[:6]):
                w = words(ch)
                r = dict(nat=H(w, 1000), cl=H(shuffle_clauses(ch, rng), 1000), pg=H(shuffle_pages(ch, rng), 1000),
                         glob=H(rng.sample(w, len(w)), 1000))
                res[f'{t}{i}'] = r
                print(t, i, {k: (v['S'], v['P']) for k, v in r.items()}, flush=True)
        for k in ('nat', 'cl', 'pg', 'glob'):
            ps = [v[k]['P'] for v in res.values()]
            res.setdefault('summary', {})[k] = dict(n=len(ps), share_P_lt_0_01=sum(p < 0.01 for p in ps) / len(ps))
        lp1 = words(__import__('t170').lp1_tokens())
        res['LP1'] = H(lp1, 1000); print('LP1', res['LP1'])
        print(res['summary'])
    elif mode == 'qcalib':
        model = Model(list(corp.values()))
        sizes = [sum(len(c) for c in [cl]) for cl in quotes_seq()]
        rng = random.Random(3); allcl = [(k, clauses(v)) for k, v in corp.items()]
        zs = []
        for it in range(300):
            out = []
            for n in sizes:
                k, cls = rng.choice(allcl)
                flat = [x for c in cls for x in c]
                st = rng.randrange(len(flat) - n); out.append(flat[st:st + n])
            r = stats(model, join(out), nshuf=500, rng=random.Random(it))
            zs.append(r['P_N'])
        res = dict(sizes=sizes, power=sum(p < 0.01 for p in zs) / len(zs), Ps=zs)
        print('Q power', res['power'], 'sizes', sizes)
    elif mode == 'lp2':
        seq = lp2_seq(); w = words(seq)
        res['H'] = H(w); print('H', res['H'])
        model = Model(list(corp.values()))
        res['Q'] = stats(model, join(quotes_seq()), nshuf=2000, rng=random.Random(11)); print('Q', res['Q'])
    json.dump(res, open(OUT + f't192_{mode}.json', 'w'), indent=1)
