"""T144 part B: phrase cribs at both quote openings (primary THEIR MEANING IS THE ROAD + 320 corpus phrases of shape 5,7,2,3,4).
B1 T142 lattice (drand48/Perl, Java; any seed, any position), pass = state reproducing >= 19 of the 21 crib runes and decoding > 0.00 over 300 runes
(amended after control 2: the decoder can resolve a discard inside the crib differently, e.g. STRETCI for STRETCH).
B2 exact 13-gram lookup of the 21 crib key values in every T144 stream (incl. 340,691 OEIS sequences mod 29).
B3 English-likeness of the 42 key values (bigram, letter or book model, best mode); primary rank among the 321 phrases.
Usage: python3 t144_partB_cribs.py controls | real"""
import sys, os, json, random, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/directions/scripts')
import t144lib as L
import t142_heading_crib_state_recovery as T
B = L.B
OUT = L.PF + '/directions/t144'
QS = (L.Q55, L.Q68)
def phrases():
    d = json.load(open(OUT + '/phrases.json'))
    return [('primary', p['phrase']) for p in d['cicada']] + [('corpus', p['phrase']) for p in d['external']]
from fpylll import IntegerMatrix, LLL, GSO, FPLLL
FPLLL.set_precision(256)
_BASES = {}
def _basis(offs):
    key = tuple(offs)
    if key not in _BASES:
        n = len(offs); Ai = [pow(T.A, o, T.M) for o in offs]; Bi = []
        for o in offs:
            b = 0
            for _ in range(o): b = (b * T.A + T.Cc) % T.M
            Bi.append(b)
        Mx = IntegerMatrix(n, n)
        for j in range(n): Mx[0, j] = Ai[j]
        for i in range(1, n): Mx[i, i] = T.M
        LLL.reduction(Mx)
        _BASES[key] = (Mx, GSO.Mat(Mx, float_type='mpfr', update=True), Ai, Bi)
    return _BASES[key]
def solve(gen, ks, offs):
    """T142 solve() with a cached LLL basis and Babai in 256-bit mpfr (fpylll's double-precision CVP can loop forever on some targets)."""
    Mx, G, Ai, Bi = _basis(offs); iv = [T.interval(gen, k) for k in ks]
    w = G.babai([((lo + hi) // 2 - Bi[i]) % T.M for i, (lo, hi) in enumerate(iv)])
    v = Mx.multiply_left(w); x = v[0] % T.M
    for (lo, hi), b, a in zip(iv, Bi, Ai):
        if not lo <= (a * x + b) % T.M < hi: return None
    return x
def recover21(ct, at, crib):
    found = []
    for gen, g in T.GENS.items():
        for mode in range(3):
            ks = [T.keyval(mode, int(ct[at + i]), crib[i]) for i in range(13)]
            for cm, (b, e) in g['models'].items():
                for ev, offs in T.patterns(b, e):
                    x = solve(gen, ks, offs)
                    if x is None: continue
                    dd = B.decode((g['map'], g['cf'], cm), mode, T.states(x), at, 300)
                    nm = sum(int(v) == c for v, c in zip(dd['plain'][:21], crib))
                    found.append(dict(gen=gen, mode=mode, cm=cm, events=list(ev), state=int(x), score=dd['score'], crib21=nm >= 19, crib_match=nm,
                                      plain=B.lat(dd['plain'][:60])))
    found.sort(key=lambda h: (-h['crib21'], -h['score']))
    return found
def _init():
    B.setup(B.REAL)
def _b1(item):
    grp, ph = item; crib = B.letters_runes(ph.replace(' ', '')); out = {}
    for Q in QS:
        f = recover21(B.REAL, Q, crib)
        out[str(Q)] = dict(n_consistent=len(f), n_crib21=sum(h['crib21'] for h in f), passed=[h for h in f if h['crib21'] and h['score'] > 0.0],
                           top=f[0] if f else None)
    return grp, ph, out
def keyfrags(ph):
    crib = np.array(B.letters_runes(ph.replace(' ', '')))
    return {(Q, m): np.array([L.kval(m, int(B.REAL[Q + i]), int(crib[i])) for i in range(21)]) for Q in QS for m in range(3)}
def bigram_models():
    mods = {}
    for nm, seq in (('letter', B.SEQ_L), ('book', B.SEQ_B)):
        M = np.ones((29, 29)); np.add.at(M, (seq[:-1], seq[1:]), 1); mods[nm] = np.log(M / M.sum(1, keepdims=True))
    return mods
def b3(items):
    mods = bigram_models(); res = []
    for grp, ph in items:
        kf = keyfrags(ph); best = -99; arg = None
        for m in range(3):
            for nm, lm in mods.items():
                s = np.mean([lm[kf[(Q, m)][i], kf[(Q, m)][i + 1]] for Q in QS for i in range(20)])
                if s > best: best, arg = s, (m, nm)
        res.append(dict(group=grp, phrase=ph, score=float(best), mode=arg[0], model=arg[1]))
    sc = np.array([r['score'] for r in res]); mu, sd = sc.mean(), sc.std()
    for r in res: r['z'] = float((r['score'] - mu) / sd); r['rank'] = int((sc > r['score']).sum() + 1)
    return res
def b2(items):
    S = L.all_streams(); q = []; meta = []
    for grp, ph in items:
        for (Q, m), k in keyfrags(ph).items():
            for w in range(9): q.append(int(L.codes(k[w:w + 13])[0])); meta.append((grp, ph, Q, m, w))
    q = np.array(q, dtype=np.uint64); hits = []
    for name, St in S.items():
        G = L.codes(St.astype(np.int64))
        if len(G) == 0: continue
        Gs = np.sort(G); idx = np.searchsorted(Gs, q); ok = idx < len(Gs)
        for j in np.nonzero(ok)[0]:
            if Gs[idx[j]] == q[j]: hits.append(dict(stream=name, phrase=meta[j][1], group=meta[j][0], quote=meta[j][2], mode=meta[j][3], w=meta[j][4],
                                                   pos=int(np.nonzero(G == q[j])[0][0])))
    return hits, len(q)
def oracle_reading():
    out = {}
    for Q in QS:
        for nm, rng_, word in (('IS', range(12, 14), 'IS'), ('THE', range(14, 17), 'THE')):
            cr = B.letters_runes(word); pr = [float(np.exp(B.ORC[Q + i][cr[j]]) / 29) for j, i in enumerate(rng_)]
            top = [B.F.LAT[int(np.argmax(B.ORC[Q + i]))] for i in rng_]
            out['%d_%s' % (Q, nm)] = dict(p_each=pr, top=top)
    return out
def real():
    items = phrases(); t = time.time(); res1 = []
    with Pool(4, initializer=_init) as pool:
        for k, (grp, ph, out) in enumerate(pool.imap(_b1, items, chunksize=4)):
            res1.append(dict(group=grp, phrase=ph, **{'q' + q: v for q, v in out.items()}))
            p = [x for v in out.values() for x in v['passed']]
            if p or grp == 'primary': print('B1', grp, ph, {q: (v['n_consistent'], v['n_crib21'], len(v['passed'])) for q, v in out.items()}, flush=True)
            if k % 40 == 0: print('  B1 %d/%d %.0fs' % (k, len(items), time.time() - t), flush=True)
    npass = sum(len(r['q%d' % Q]['passed']) for r in res1 for Q in QS)
    print('B1: %d phrases x 2 quotes, consistent states %d, reproducing all 21 runes %d, passing gate %d' % (len(items),
          sum(r['q%d' % Q]['n_consistent'] for r in res1 for Q in QS), sum(r['q%d' % Q]['n_crib21'] for r in res1 for Q in QS), npass), flush=True)
    hits, nq = b2(items); print('B2: %d key 13-grams looked up, exact hits %d' % (nq, len(hits)), hits[:10], flush=True)
    r3 = b3(items); prim = [r for r in r3 if r['group'] == 'primary'][0]
    print('B3: primary score %.3f rank %d/%d z %.2f (mode %d, %s); max z %.2f %s' % (prim['score'], prim['rank'], len(r3), prim['z'], prim['mode'], prim['model'],
          max(r['z'] for r in r3), max(r3, key=lambda r: r['z'])['phrase']), flush=True)
    orc = oracle_reading(); print('oracle reading', orc)
    json.dump(dict(B1=res1, B2=hits, B2_queries=nq, B3=r3, oracle=orc), open(OUT + '/partB_real.json', 'w'), indent=1, default=str)
def plant21(rng, gen, cm, mode, force_event, crib):
    g = T.GENS[gen]; Q = L.Q55
    for attempt in range(5000):
        x0 = rng.randrange(T.M); W = T.states(x0)
        pl = B.plain_aligned(Q, 300, rng).copy(); pl[:21] = crib
        ext = np.array([rng.random() for _ in range(320)])
        c, used = B.encrypt((g['map'], g['cf'], cm), mode, W, pl, 0.8, ext)
        base = g['models'][cm][0] * 13
        c13, used13 = B.encrypt((g['map'], g['cf'], cm), mode, W, pl[:13], 0.8, ext)
        if any(int(c[i]) == int(c[i - 1]) for i in range(1, 21)): continue
        if (used13 > base) == force_event:
            ct = B.REAL.copy(); ct[Q - 1] = (int(c[0]) + 1) % 29; ct[Q:Q + 300] = c
            return ct, x0
    raise RuntimeError('no plant')
def controls():
    rng = random.Random(1441); items = phrases()[1:]; res = []
    for gen, g in T.GENS.items():
        for cm in g['models']:
            for force in (False, True):
                mode = rng.randrange(3); ph = rng.choice(items)[1]; crib = B.letters_runes(ph.replace(' ', ''))
                ct, x0 = plant21(rng, gen, cm, mode, force, crib); B.setup(ct)
                f = recover21(ct, L.Q55, crib); top = f[0] if f else None
                ok = bool(top and top['state'] == x0 and top['crib21'] and top['score'] > 0.0)
                res.append(dict(gen=gen, cm=cm, mode=mode, forced_event=force, phrase=ph, passed=ok, n_consistent=len(f), top=top))
                print('CONTROL %-16s cm %d mode %d event %-5s %-28s -> %s consistent %d top %s' % (gen, cm, mode, force, ph, 'PASS' if ok else 'FAIL', len(f),
                      top and (top['gen'], top['mode'], top['crib21'], round(top['score'], 3))), flush=True)
    # B2/B3 planted: a crib whose key is a running text at a random offset must be found by B2 and rank first in B3
    S = L.all_streams(); St = S['src_extra_emerson_essays|letter'].astype(np.int64); o = 123457
    ph = items[7][1]; crib = B.letters_runes(ph.replace(' ', ''))
    backup = B.REAL.copy()
    for Q, oo in ((L.Q55, o), (L.Q68, o + 5000)):
        k = St[oo:oo + 21]; B.REAL[Q:Q + 21] = [(crib[i] + int(k[i])) % 29 for i in range(21)]
    h, nq = b2([('corpus', ph)]); r3 = b3([('primary', ph)] + items[:200])
    B.REAL[:] = backup
    print('B2 planted running key found: %s; B3 planted z %.2f rank %d' % (any(x['stream'].startswith('src_extra_emerson') for x in h), r3[0]['z'], r3[0]['rank']))
    json.dump(res, open(OUT + '/partB_controls.json', 'w'), indent=1, default=str)
    print('B1 controls %d/%d' % (sum(r['passed'] for r in res), len(res)))
if __name__ == '__main__':
    {'controls': controls, 'real': real}[sys.argv[1]]()
