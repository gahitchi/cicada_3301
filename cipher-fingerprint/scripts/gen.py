"""T91 constructions (see ../PREREG_T91_cipher_fingerprint.md). Each construction: make(p, rng, q) -> ciphertext array."""
import numpy as np, random
import fplib as F
N = F.N; POS = F.POS
def rv(w): return F.runes_of(w)
DIVINITY = rv('DIVINITY'); FIRF = [F.L2I[x] for x in 'F I R F U M F E R E N F E'.split()]
def _primes(n):
    s = np.ones(n, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
PR = _primes(400000)
TOT = [int((p - 1) % 29) for p in PR]; PRM = [int(p % 29) for p in PR]
FIB = [0, 1]
while len(FIB) < 60000: FIB.append((FIB[-1] + FIB[-2]) % 29)
SQ = [(i * i) % 29 for i in range(60000)]; TRI = [(i * (i + 1) // 2) % 29 for i in range(60000)]
STARTS = {u: F.starts(u) for u in ('word', 'clause', 'line', 'page', 'segment')}

def run(p, rng, q, keyfn, rule='adv', fskip=False, restart=None):
    """generic encryptor. keyfn(state, i, p, c) -> key and advances state['t']; state['t'] is the key-stream index.
    restart: unit name at whose starts state['t'] is reset to 0."""
    c = np.zeros(N, dtype=np.int64); st = {'t': 0, 'k': np.zeros(N, dtype=np.int64)}
    rs = STARTS[restart] if restart else None
    for i in range(N):
        if rs is not None and rs[i]: st['t'] = 0
        if fskip and p[i] == 0: c[i] = 0; continue
        k = keyfn(st, i, p, c); x = (p[i] + k) % 29
        if i and x == c[i - 1] and q > 0 and rng.random() < q:
            n = 0
            while x == c[i - 1] and n < 60:
                n += 1
                if rule == 'adv': k = keyfn(st, i, p, c)
                elif rule == 'adv2': keyfn(st, i, p, c); k = keyfn(st, i, p, c)
                elif rule == 'fresh': k = rng.randrange(29)
                elif rule == 'plus1': k = k + 1
                elif rule == 'prevkey': k = (st['k'][i - 1] + (n - 1)) if i else k + 1
                x = (p[i] + k) % 29
        st['k'][i] = k % 29; c[i] = x
    return c

def seqkey(seq, offset=0):
    def f(st, i, p, c):
        v = seq[(st['t'] + offset) % len(seq)]; st['t'] += 1; return v
    return f
def iid(rng):
    def f(st, i, p, c): st['t'] += 1; return rng.randrange(29)
    return f

REG = {}
def reg(name, fam, rule='adv'):
    def d(fn): REG[name] = (fam, fn, rule); return fn
    return d

# A keyless
for nm, fn in (('A1 plaintext', lambda p: p), ('A2 Atbash', lambda p: (28 - p) % 29), ('A3 Atbash+3', lambda p: (28 - p + 3) % 29)):
    REG[nm] = ('A', (lambda fn: lambda p, rng, q: fn(p).copy())(fn), None)
# B word keys
REG['B1 DIVINITY F-skip'] = ('B', lambda p, rng, q, rule='adv': run(p, rng, q, seqkey(DIVINITY), rule, fskip=True), 'adv')
REG['B2 FIRFUMFERENFE F-skip'] = ('B', lambda p, rng, q: run(p, rng, q, seqkey(FIRF), fskip=True), 'adv')
for L in (5, 8, 13, 21, 34, 55, 97):
    REG['B3 periodic L=%d' % L] = ('B', (lambda L: lambda p, rng, q: run(p, rng, q, seqkey([rng.randrange(29) for _ in range(L)])))(L), 'adv')
for u in ('word', 'clause', 'line', 'page', 'segment'):
    REG['B4 DIVINITY restart/%s' % u] = ('B', (lambda u: lambda p, rng, q: run(p, rng, q, seqkey(DIVINITY), restart=u))(u), 'adv')
REG['B5 DIVINITY no F-skip'] = ('B', lambda p, rng, q: run(p, rng, q, seqkey(DIVINITY)), 'adv')
# C number streams
REG['C1 totient F-skip'] = ('C', lambda p, rng, q: run(p, rng, q, seqkey(TOT), fskip=True), 'adv')
REG['C2 totient'] = ('C', lambda p, rng, q, rule='adv': run(p, rng, q, seqkey(TOT), rule), 'adv')
for u in ('word', 'clause', 'line', 'page', 'segment'):
    REG['C3 totient restart/%s' % u] = ('C', (lambda u: lambda p, rng, q: run(p, rng, q, seqkey(TOT), restart=u))(u), 'adv')
for nm, s in (('primes', PRM), ('fibonacci', FIB), ('squares', SQ), ('triangular', TRI)):
    REG['C4 %s mod 29' % nm] = ('C', (lambda s: lambda p, rng, q: run(p, rng, q, seqkey(s)))(s), 'adv')
def _prog(rng):
    a, b = rng.randrange(1, 29), rng.randrange(29)
    def f(st, i, p, c): v = (a * st['t'] + b) % 29; st['t'] += 1; return v
    return f
REG['C5 progressive continuous'] = ('C', lambda p, rng, q: run(p, rng, q, _prog(rng)), 'adv')
def _iprog(rng, per_word_step):
    a0 = rng.randrange(1, 29); bw = {}; aw = {}
    def f(st, i, p, c):
        w = F.WORD[i]
        if w not in bw: bw[w] = rng.randrange(29); aw[w] = rng.randrange(1, 29) if per_word_step else a0
        v = (aw[w] * st['t'] + bw[w]) % 29; st['t'] += 1; return v
    return f
REG['C6 interrupted progressive per word'] = ('C', lambda p, rng, q: run(p, rng, q, _iprog(rng, False), restart='word'), 'adv')
REG['C7 per-word step progressive'] = ('C', lambda p, rng, q: run(p, rng, q, _iprog(rng, True), restart='word'), 'adv')
# D autokeys (collision rule fresh)
def _ak(L, src, inword, rng):
    def f(st, i, p, c):
        st['t'] += 1
        ok = (POS[i] >= L) if inword else (i >= L)
        if not ok: return rng.randrange(29)
        return p[i - L] if src == 'p' else c[i - L]
    return f
for L in range(1, 13):
    for tag, src, inw in (('D1 plain autokey', 'p', False), ('D2 cipher autokey', 'c', False), ('D3 in-word plain autokey', 'p', True), ('D4 in-word cipher autokey', 'c', True)):
        REG['%s L=%d' % (tag, L)] = ('D', (lambda L, src, inw: lambda p, rng, q: run(p, rng, q, _ak(L, src, inw, rng), 'fresh'))(L, src, inw), 'fresh')
# E running keys
REG['E1 running key English'] = ('E', lambda p, rng, q: run(p, rng, q, seqkey(list(F.text_stream('moby', N + 3000, rng)))), 'adv')
_LPRUN = None
def _lprun():
    global _LPRUN
    if _LPRUN is None:
        import json, re
        seq = []
        for s in json.load(open(F.ROOT + '/decryption-schema/results/sections.json')):
            for w in re.findall('[A-Z]+', s['plaintext']): seq += F.runes_of(w)
        _LPRUN = seq
    return _LPRUN
REG['E2 running key solved LP'] = ('E', lambda p, rng, q: run(p, rng, q, seqkey(_lprun(), rng.randrange(3000))), 'adv')
# F random / generator keys
REG['F1 iid'] = ('F', lambda p, rng, q, rule='adv': run(p, rng, q, iid(rng), rule), 'adv')
for u in ('page', 'line', 'word'):
    REG['F2 key reuse restart/%s' % u] = ('F', (lambda u: lambda p, rng, q: run(p, rng, q, seqkey([rng.randrange(29) for _ in range(800)]), restart=u))(u), 'adv')
def _prep(rng, r, inword, L=5):
    def f(st, i, p, c):
        st['t'] += 1
        ok = (POS[i] >= L) if inword else (i >= L)
        if ok and rng.random() < r: return st['k'][i - L]
        return rng.randrange(29)
    return f
for r in (0.3, 0.6, 0.9):
    REG['F3 in-word lag-5 key repeat r=%.1f' % r] = ('F', (lambda r: lambda p, rng, q: run(p, rng, q, _prep(rng, r, True)))(r), 'adv')
for r in (0.3, 0.6):
    REG['F4 global lag-5 key repeat r=%.1f' % r] = ('F', (lambda r: lambda p, rng, q: run(p, rng, q, _prep(rng, r, False)))(r), 'adv')
def _wkey(rng, kind):
    K = [rng.randrange(29) for _ in range(20)]; per = {}
    def f(st, i, p, c):
        w = F.WORD[i]; t = st['t']; st['t'] += 1
        if kind == 'p5':
            if w not in per: per[w] = [rng.randrange(29) for _ in range(5)]
            return per[w][t % 5]
        if kind == 'poslock':
            if w not in per: per[w] = rng.randrange(29)
            return (K[t % 20] + per[w]) % 29
        if kind == 'const':
            if w not in per: per[w] = rng.randrange(29)
            return (per[w] + (t - POS[i])) % 29      # constant per word; a redraw steps it by one
    return f
REG['F5 per-word period-5 key'] = ('F', lambda p, rng, q: run(p, rng, q, _wkey(rng, 'p5'), restart='word'), 'adv')
REG['F6 position-locked key K[j]+o_w'] = ('F', lambda p, rng, q: run(p, rng, q, _wkey(rng, 'poslock'), restart='word'), 'adv')
REG['F7 constant key per word'] = ('F', lambda p, rng, q: run(p, rng, q, _wkey(rng, 'const'), restart='word'), 'adv')
# G two-layer
def _sum(a, b):
    def f(st, i, p, c): return (a(st, i, p, c) + b(st, i, p, c)) % 29
    return f
def _both(seqa, seqb):
    def f(st, i, p, c):
        t = st['t']; st['t'] += 1; return (seqa[t % len(seqa)] + seqb[t % len(seqb)]) % 29
    return f
REG['G1 totient + DIVINITY'] = ('G', lambda p, rng, q: run(p, rng, q, _both(TOT, DIVINITY)), 'adv')
def _g2(rng):
    def f(st, i, p, c):
        t = st['t']; st['t'] += 1
        a = p[i - 5] if i >= 5 else rng.randrange(29)
        return (a + DIVINITY[t % 8]) % 29
    return f
REG['G2 plain autokey L5 then DIVINITY'] = ('G', lambda p, rng, q: run(p, rng, q, _g2(rng)), 'adv')
def _g3():
    def f(st, i, p, c):
        t = st['t']; st['t'] += 1
        return (DIVINITY[t % 8] + (c[i - 1] if i else 0)) % 29
    return f
REG['G3 DIVINITY then cipher autokey L1'] = ('G', lambda p, rng, q: run(p, rng, q, _g3()), 'adv')
REG['G4 Atbash then totient'] = ('G', lambda p, rng, q: run((28 - p) % 29, rng, q, seqkey(TOT)), 'adv')
def _g5():
    def f(st, i, p, c):
        t = st['t']; st['t'] += 1
        return (DIVINITY[t % 8] + TOT[POS[i]]) % 29
    return f
REG['G5 DIVINITY then totient per word'] = ('G', lambda p, rng, q: run(p, rng, q, _g5()), 'adv')
# collision-rule variants
for rule in ('adv2', 'fresh', 'prevkey'):
    REG['B1 DIVINITY F-skip rule=%s' % rule] = ('B', (lambda rule: lambda p, rng, q: run(p, rng, q, seqkey(DIVINITY), rule, fskip=True))(rule), rule)
    REG['C2 totient rule=%s' % rule] = ('C', (lambda rule: lambda p, rng, q: run(p, rng, q, seqkey(TOT), rule))(rule), rule)
for rule in ('adv2', 'fresh', 'plus1', 'prevkey'):
    REG['F1 iid rule=%s' % rule] = ('F', (lambda rule: lambda p, rng, q: run(p, rng, q, iid(rng), rule))(rule), rule)

def make(name, p, rng, q):
    return REG[name][1](p, rng, q)
