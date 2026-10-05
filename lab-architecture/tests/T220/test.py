"""T220 (own assumption): the book chains itself. Each LP2 page (or drop-cap section) is keyed by a hash of the thing
right before it: the previous page image file, or the previous page's / section's ciphertext as text, or everything printed before it.
Key read from the digest stream (hex digits with a hex-digit coin, or bytes with a byte coin), LP2 skip rule, decoded from the unit's
first rune; score = T205 swd kernel, first 80 runes, shift 0. python3 test.py control | run"""
import sys, os, csv, json, time, hashlib, math, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T208'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T206')
import t208lib as H, t206lib as H6
from bench import data, lm, gp
OUT = '/mnt/project-files/lab-architecture/tests/T220/'; IMG = '/mnt/project-files/external/primary/iddqd/liber-primus__images--full/%02d.jpg'
L2 = data.lp2(); C = np.ascontiguousarray(L2.c, dtype=np.int32); W = 80; BAR = 30.0; LOG = 25.0
RA = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune']
LP2R = [r for r in RA if r['part'] == 'LP2' and r['solved'] == 'False']
assert len(LP2R) == len(C)
img2 = np.array([int(r['img']) for r in LP2R]); dcap = np.asarray(L2.dropcap).astype(bool)
UNITS = [('page', int(img2[i]), i) for i in range(len(C)) if i == 0 or img2[i] != img2[i - 1]] + \
        [('section', int(img2[i]), i) for i in range(1, len(C)) if dcap[i]]

def text_forms(rows):
    """ciphertext as printed: rune chars; runes with word dots; Latin; Latin with spaces; GP values as bytes."""
    words = []; cur = []; last = None
    for r in rows:
        if last is not None and r['word_gid'] != last: words.append(cur); cur = []
        cur.append(int(r['value'])); last = r['word_gid']
    if cur: words.append(cur)
    run = lambda w: ''.join(gp.RUNES[x] for x in w); lat = lambda w: gp.lat(w).replace('(', '').replace(')', '')
    return {'runes': ''.join(run(w) for w in words).encode(), 'runes_dots': '•'.join(run(w) for w in words).encode(),
            'latin': ''.join(lat(w) for w in words).encode(), 'latin_sp': ' '.join(lat(w) for w in words).encode(),
            'gpbytes': bytes(x for w in words for x in w)}

IMGS = sorted(set(int(r['img']) for r in RA)); BYIMG = {}
for r in RA: BYIMG.setdefault(int(r['img']), []).append(r)
POS = {id(r): k for k, r in enumerate(RA)}
from functools import lru_cache
@lru_cache(maxsize=None)
def _forms_cached(key):
    kind, a, b = key
    rows = [r for im in IMGS if a <= im < b for r in BYIMG[im]] if kind == 'imgs' else RA[a:b]
    return text_forms(rows)
def sources(kind, img, i):
    S = {}
    prev_img = img - 1
    if os.path.exists(IMG % prev_img): S['prev_image_file'] = open(IMG % prev_img, 'rb').read()
    if kind == 'page':
        prevs = [im for im in IMGS if im < img]; prev_rows = BYIMG[prevs[-1]] if prevs else []
    else:
        starts = sorted([u[2] for u in UNITS if u[0] == 'section'] + [0]); k = starts.index(i); prev_rows = LP2R[starts[k - 1]:i] if k > 0 else []
    for f, b in (text_forms(prev_rows).items() if prev_rows else []): S['prev_' + kind + '_' + f] = b
    F = _forms_cached(('imgs', 0, img)) if kind == 'page' else _forms_cached(('ra', 0, POS[id(LP2R[i])]))
    for f in ('runes', 'latin', 'gpbytes'): S['all_before_' + f] = F[f]
    return S

def streams(seed):
    """digit arrays (values, base, rules) from a seed: hex digits of 4 hashes x chain/counter, and their bytes."""
    out = []
    for alg in H.HASHES:
        for mode in H.MODES:
            h = getattr(hashlib, alg); raw = b''
            if mode == 'chain':
                x = h(seed).digest()
                while len(raw) < 200: raw += x; x = h(x).digest()
            else:
                j = 0
                while len(raw) < 200: raw += h(seed + str(j).encode()).digest(); j += 1
            hx = np.array([int(ch, 16) for ch in raw.hex()[:320]], np.int32); by = np.frombuffer(raw[:200], np.uint8).astype(np.int32)
            out.append((alg, mode, 'hex', hx))
            out.append((alg, mode, 'byte', by))
    return out

BYTE_RULES = {'b_mod': lambda b: (b, 256), 'b_rej232': lambda b: (b, 232), 'b_low5': lambda b: (b & 31, 29), 'b_high5': lambda b: (b >> 3, 29)}
def tables_byte(by, rule):
    v, lim = BYTE_RULES[rule](by); N = len(v); K = np.zeros(N, np.int32); A = np.full(N, -1, np.int32)
    for s in range(N - 1, -1, -1):
        if v[s] < lim: K[s] = v[s] % 29; A[s] = s + 1
        elif s + 1 < N and A[s + 1] >= 0: K[s] = K[s + 1]; A[s] = A[s + 1]
    return K, A

def sweep(ct=C, units=UNITS):
    res = []
    for kind, img, i in units:
        c = np.ascontiguousarray(ct[i:i + W], dtype=np.int32)
        for sname, seed in sources(kind, img, i).items():
            for alg, mode, typ, d in streams(seed):
                rules = [(r, H.tables(d, r)) for r in H.RULES] if typ == 'hex' else [(r, tables_byte(d, r)) for r in BYTE_RULES]
                for rule, (K, A) in rules:
                    for sg in ('vig', 'beau', 'varb'):
                        sc, ei, ej = H.score0(c, K, A, sg)
                        res.append((sc, kind, img, i, sname, alg, mode, rule, sg))
    return res

if __name__ == '__main__':
    if sys.argv[1] == 'control':
        rng = np.random.default_rng(220); ok = 0; out = []
        for k in range(6):
            kind, img, i = UNITS[int(rng.integers(1, len(UNITS)))]; S = sources(kind, img, i); sname = list(S)[int(rng.integers(0, len(S)))]
            st = streams(S[sname]); alg, mode, typ, d = st[int(rng.integers(0, len(st)))]
            rule = list(H.RULES)[int(rng.integers(0, 4))] if typ == 'hex' else list(BYTE_RULES)[int(rng.integers(0, 4))]
            sg = ('vig', 'beau', 'varb')[int(rng.integers(0, 3))]; p = lm.heldout_text(W, rng)
            if typ == 'hex': pc, _ = H6.program(p, d, rule, 0, 0, sg, int(C[i - 1]) if i else None, keep=tuple(rng.choice(16, 3, replace=False).tolist()))
            else:
                K, A = tables_byte(d, rule); pc = []; pos = 0; last = int(C[i - 1]) if i else None
                for x in p:
                    while True:
                        kk = K[pos]; pos = A[pos]; y = (x + kk) % 29 if sg == 'vig' else (kk - x) % 29 if sg == 'beau' else (x - kk) % 29
                        if last is None or y != last: break
                        coin = d[pos]; pos += 1
                        if coin < 51: break
                    pc.append(y); last = y
            ct = C.copy(); ct[i:i + W] = pc
            r = max(sweep(ct, [(kind, img, i)]))
            good = r[0] >= BAR and r[4] == sname and r[5:7] == (alg, mode)
            ok += good; out.append([kind, img, sname, alg, mode, rule, sg, round(r[0], 1), list(r[4:]), bool(good)])
            print('CONTROL', kind, img, sname, alg, mode, rule, sg, round(r[0], 1), r[4:], 'PASS' if good else 'FAIL', flush=True)
        json.dump(out, open(OUT + 'controls.json', 'w'), indent=1); print('controls %d/6' % ok)
    else:
        t = time.time(); res = sweep(); res.sort(reverse=True)
        null = [x[0] for x in res]
        json.dump(dict(n=len(res), top=[list(map(str, x)) for x in res[:20]], logged=[list(map(str, x)) for x in res if x[0] >= LOG], secs=round(time.time() - t)), open(OUT + 'run.json', 'w'), indent=1)
        print('units', len(UNITS), 'alignments', len(res), 'best', [round(res[0][0], 1)] + list(res[0][1:]), '>=25:', sum(x >= LOG for x in null), round(time.time() - t), 's')
