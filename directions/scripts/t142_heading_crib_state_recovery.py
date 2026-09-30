"""T142 (thread "Where to move next", 2026-09-30): crib-anchored state recovery for 48-bit LCG generators, any seed and any stream start.
Crib: the LP2 page 3 red heading [2,11,...] read as "AN INSTRUCTION" (LP1's own heading; 13 runes at stream index 729).
Generators: Perl int(rand(29)) / C (int)(drand48()*29) (drand48), and Java (int)(nextDouble()*29) / Math.random()*29 (same 48-bit LCG).
Each hypothesis (sign, consumption model, up to 2 redraw events inside the crib) gives interval constraints on 13 states; a lattice CVP recovers
the state, which must reproduce the crib; survivors are decoded over 300 runes with the T120 exact decoder (pass > 0.00).
Controls: planted streams from random 48-bit states (i.e. any seed) with the crib as plaintext, every consumption model, forced redraw events,
no doublet inside the crib (as in the real text). Pass = the true state is recovered and decodes above 0.00; the generator label may swap
between drand48 and Java, which share the LCG constants.
Usage: python3 t142_heading_crib_state_recovery.py controls | real"""
import sys, os, json, random, itertools
import numpy as np
from fpylll import IntegerMatrix, LLL, CVP
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts'); os.chdir('/mnt/project-files/book-seeded-prng/scripts')
import bsplib as B
OUT = '/mnt/project-files/directions/results'
A, Cc, M = 0x5DEECE66D, 0xB, 1 << 48
AINV = pow(A, -1, M)
CRIB_AT = 729; CRIB = B.letters_runes('ANINSTRUCTION')
assert [int(x) for x in B.REAL[CRIB_AT:CRIB_AT + 13]] == [20, 11, 12, 8, 21, 5, 2, 16, 25, 11, 16, 14, 8]
# generator: key map, coin-float id, (base gap, event size) per coin model
GENS = {'drand48': dict(map=9, cf=3, models={0: (1, 1), 1: (1, 2), 3: (2, 2)}),
        'java_nextDouble': dict(map=8, cf=2, models={0: (2, 2), 1: (2, 4), 2: (2, 3), 3: (4, 4)})}
def keyval(mode, c, p):                                   # enc: mode0 c=p+k, mode1 c=p-k, mode2 c=k-p
    return (c - p) % 29 if mode == 0 else ((p - c) % 29 if mode == 1 else (c + p) % 29)
def interval(gen, k):
    if gen == 'drand48': return -(-k * M // 29), -(-(k + 1) * M // 29)            # X in [lo, hi)
    amin = (k << 53) // 29 >> 27; amax = (((k + 1) << 53) - 1) // 29 >> 27        # a = X >> 22 (26 bits)
    return amin << 22, (amax + 1) << 22
def solve(gen, ks, offs):
    """offs: stream offsets (units) of the 13 keys relative to the first; returns X at offset 0 or None."""
    n = len(ks); Ai = [pow(A, o, M) for o in offs]; Bi = []
    for o in offs:
        b = 0
        for _ in range(o): b = (b * A + Cc) % M
        Bi.append(b)
    iv = [interval(gen, k) for k in ks]
    Mx = IntegerMatrix(n, n)
    for j in range(n): Mx[0, j] = Ai[j]
    for i in range(1, n): Mx[i, i] = M
    LLL.reduction(Mx)
    v = CVP.closest_vector(Mx, [((lo + hi) // 2 - Bi[i]) % M for i, (lo, hi) in enumerate(iv)])
    x = v[0] % M
    for o, (lo, hi), b, a in zip(offs, iv, Bi, Ai):
        xi = (a * x + b) % M
        if not lo <= xi < hi: return None
    return x
def patterns(b, e, n=13):
    gaps = list(range(1, n))
    for r in (0, 1, 2):
        for ev in itertools.combinations_with_replacement(gaps, r):
            offs = [0]
            for g in gaps: offs.append(offs[-1] + b + e * ev.count(g))
            yield ev, offs
def states(x, n=B.MAXW):
    W = np.zeros(n, dtype=np.uint64)
    for i in range(n): W[i] = x; x = (x * A + Cc) % M
    return W
def recover(ct, at=CRIB_AT, crib=CRIB):
    B.setup(ct); found = []; tried = 0
    for gen, g in GENS.items():
        for mode in range(3):
            ks = [keyval(mode, int(ct[at + i]), crib[i]) for i in range(13)]
            for cm, (b, e) in g['models'].items():
                for ev, offs in patterns(b, e):
                    tried += 1; x = solve(gen, ks, offs)
                    if x is None: continue
                    d = B.decode((g['map'], g['cf'], cm), mode, states(x), at, 300)
                    found.append(dict(gen=gen, mode=mode, cm=cm, events=list(ev), state=x, score=d['score'], uni=d['uni'], orc=d['orc'],
                                      plain=B.lat(d['plain'][:60])))
    found.sort(key=lambda h: -h['score'])
    return found, tried
def plant(rng, gen, cm, mode, force_event):
    g = GENS[gen]
    for attempt in range(5000):
        x0 = rng.randrange(M); W = states(x0)
        pl = B.plain_aligned(CRIB_AT, 300, rng).copy(); pl[:13] = CRIB
        ext = np.array([rng.random() for _ in range(320)])
        c, used = B.encrypt((g['map'], g['cf'], cm), mode, W, pl, 0.8, ext)
        base = g['models'][cm][0] * 13
        c13, used13 = B.encrypt((g['map'], g['cf'], cm), mode, W, pl[:13], 0.8, ext)
        if any(int(c[i]) == int(c[i - 1]) for i in range(1, 13)): continue      # the real crib has no doublet, so no coin-only escape inside it
        if (used13 > base) == force_event:
            ct = B.REAL.copy(); ct[CRIB_AT - 1] = (int(c[0]) + 1) % 29; ct[CRIB_AT:CRIB_AT + 300] = c
            return ct, x0
    raise RuntimeError('no plant')
def controls():
    rng = random.Random(142); res = []
    for gen, g in GENS.items():
        for cm in g['models']:
            for force in (False, True):
                mode = rng.randrange(3); ct, x0 = plant(rng, gen, cm, mode, force)
                found, tried = recover(ct)
                top = found[0] if found else None
                ok = bool(top and top['state'] == x0 and top['mode'] == mode and top['score'] > 0.0)   # drand48 and Java share the LCG, so the label may swap
                res.append(dict(gen=gen, cm=cm, mode=mode, forced_event=force, passed=ok, n_consistent=len(found), tried=tried,
                                top={k: v for k, v in top.items() if k != 'plain'} if top else None))
                print('CONTROL %-16s cm %d mode %d event %-5s -> %s  consistent %d/%d  top %s' % (gen, cm, mode, force, 'PASS' if ok else 'FAIL', len(found), tried,
                      top and (top['gen'], top['mode'], top['cm'], top['state'] == x0, round(top['score'], 3))), flush=True)
    json.dump(res, open(OUT + '/t142_controls.json', 'w'), indent=1, default=str)
    print('controls %d/%d' % (sum(r['passed'] for r in res), len(res)))
def real():
    found, tried = recover(B.REAL)
    json.dump(dict(tried=tried, consistent=found), open(OUT + '/t142_real.json', 'w'), indent=1, default=str)
    print('REAL: %d hypotheses, %d states reproduce the crib' % (tried, len(found)))
    for h in found[:10]: print(' ', h['gen'], 'mode', h['mode'], 'cm', h['cm'], 'events', h['events'], 'score %.3f' % h['score'], h['plain'])
if __name__ == '__main__':
    {'controls': controls, 'real': real}[sys.argv[1]]()
