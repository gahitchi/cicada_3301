"""T130 (thread "How would an expert design the cipher", 2026-09-30): keyed cryptographic streams of the 2010s (hash chains, hash/HMAC counters,
RC4, AES-CTR, `openssl enc`), keyed by the T120 book/message seed list, decoded as literal programs with the LP2 collision rule (coin outside the stream,
coin = one stream unit on each collision, coin at every loop test). Engine: libcdz.so (copy of book-seeded-prng bsp.c + byte maps + sweep_stream).
Usage: python3 cdz.py controls | real [nproc] | nulls K [nproc]"""
import sys, os, json, hashlib, hmac, ctypes, random, time
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/../results'
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts')
import bsplib as B                                      # read-only use: data, oracle, plaintext helpers
from Crypto.Cipher import AES, ARC4                     # pycryptodome (system `cryptography` is broken here)
lib = ctypes.CDLL(HERE + '/libcdz.so'); lib.decode.restype = ctypes.c_float
NB = 4800                                               # bytes per stream (1200 32-bit words; enough for 300 runes with a coin per loop test)

def _ctr(h, s, n):
    out = b''; i = 0
    while len(out) < n: out += h(s + str(i).encode()).digest(); i += 1
    return out[:n]
def _chain(h, s, n):
    out = b''; d = h(s).digest()
    while len(out) < n: out += d; d = h(d).digest()
    return out[:n]
def _hmac(s, n):
    out = b''; i = 0
    while len(out) < n: out += hmac.new(s, str(i).encode(), hashlib.sha256).digest(); i += 1
    return out[:n]
def _rc4(s, n, drop):
    if not s: s = b'\0'
    s = s[:256]
    if len(s) < 5: s = s * (5 // len(s) + 1)            # library needs >= 40 bits; repeating the key gives the same RC4 schedule
    return ARC4.new(s).encrypt(b'\0' * (drop + n))[drop:]
def _aesctr(s, n):
    return AES.new(hashlib.sha256(s).digest(), AES.MODE_CTR, nonce=b'', initial_value=0).encrypt(b'\0' * n)
def _evp(s):                                            # openssl enc -aes-256-cbc -nosalt -k s  (EVP_BytesToKey, MD5, 1 round)
    d = b''; prev = b''
    while len(d) < 48: prev = hashlib.md5(prev + s).digest(); d += prev
    return d[:32], d[32:48]
def _osslcbc(s, n):
    k, iv = _evp(s); return AES.new(k, AES.MODE_CBC, iv=iv).encrypt(b'\0' * n)
STREAMS = {
    'md5_chain': lambda s: _chain(hashlib.md5, s, NB), 'sha1_chain': lambda s: _chain(hashlib.sha1, s, NB),
    'sha256_chain': lambda s: _chain(hashlib.sha256, s, NB), 'sha512_chain': lambda s: _chain(hashlib.sha512, s, NB),
    'sha256_ctr': lambda s: _ctr(hashlib.sha256, s, NB), 'sha512_ctr': lambda s: _ctr(hashlib.sha512, s, NB),
    'hmac_sha256_ctr': lambda s: _hmac(s, NB), 'rc4': lambda s: _rc4(s, NB, 0), 'rc4_drop768': lambda s: _rc4(s, NB, 768),
    'aes256_ctr_sha256key': lambda s: _aesctr(s, NB), 'openssl_aes256cbc_nosalt': lambda s: _osslcbc(s, NB),
}
SNAMES = list(STREAMS)
# programs: (unit, map, coin-float, coin model). unit b = byte, wbe/wle = 32-bit word big/little endian
MAPS = [('b', 10), ('b', 21), ('b', 6), ('b', 22), ('wbe', 10), ('wle', 10)]
MAPNAME = {('b', 10): 'byte%29', ('b', 21): 'byte<232 then %29', ('b', 6): 'byte&31, reject >28', ('b', 22): 'byte*29>>8',
           ('wbe', 10): 'u32be%29', ('wle', 10): 'u32le%29'}
PROGS = [(u, m, 8 if u == 'b' else 7, cm) for (u, m) in MAPS for cm in (0, 2, 3)]
A40, P40, P100, THR, ITHR, NRUN = -0.15, 33, 230, 0.0, 1.40, 300
STARTS = np.array(B.STARTS, dtype=np.int32)
def units(b, u):
    a = np.frombuffer(b, dtype=np.uint8)
    if u == 'b': return a.astype(np.uint64)
    return np.frombuffer(b[:len(b) // 4 * 4], dtype='>u4' if u == 'wbe' else '<u4').astype(np.uint64)
def setup(ct=None):
    ct = B.REAL if ct is None else np.asarray(ct, dtype=np.int8)
    lib.set_ct(ct.ctypes.data_as(ctypes.c_void_p), len(ct)); lib.set_uni(B.UNI.ctypes.data_as(ctypes.c_void_p))
    lib.set_orc(B.ORC.ctypes.data_as(ctypes.c_void_p), 0)
_P = {}
for u in ('b', 'wbe', 'wle'):
    idx = [i for i, p in enumerate(PROGS) if p[0] == u]
    _P[u] = (idx, np.array([PROGS[i][1] for i in idx], np.int32), np.array([PROGS[i][2] for i in idx], np.int32), np.array([PROGS[i][3] for i in idx], np.int32))
def sweep_key(s, starts=STARTS):
    """all streams x programs x starts x signs for one key string (bytes). Returns best score, best IoC, hits."""
    best = ctypes.c_float(-9); bio = ctypes.c_float(0); ns = ctypes.c_long(0); hits = []; H = np.zeros(5 * 64, np.float32)
    for sn in SNAMES:
        raw = STREAMS[sn](s)
        for u, (idx, maps, cfs, cms) in _P.items():
            W = np.ascontiguousarray(units(raw, u))
            nh = lib.sweep_stream(W.ctypes.data_as(ctypes.c_void_p), len(W), maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p),
                                  cms.ctypes.data_as(ctypes.c_void_p), len(idx), starts.ctypes.data_as(ctypes.c_void_p), len(starts), NRUN,
                                  ctypes.c_float(A40), P40, P100, ctypes.c_float(THR), ctypes.c_float(ITHR), H.ctypes.data_as(ctypes.c_void_p), 64,
                                  ctypes.byref(best), ctypes.byref(bio), ctypes.byref(ns))
            for h in H[:5 * nh].reshape(-1, 5):
                hits.append(dict(score=float(h[0]), ioc=float(h[1]), start=int(starts[int(h[2])]), sign=int(h[3]), stream=sn, prog=PROGS[idx[int(h[4])]]))
    return best.value, bio.value, ns.value, hits
def encrypt_stream(s, sn, prog, sign, pl, rng, q=0.8):
    u, m, cf, cm = prog; W = np.ascontiguousarray(units(STREAMS[sn](s), u)); lib.set_keylimit(len(W))
    pl = np.asarray(pl, np.int8); c = np.zeros(len(pl), np.int8); ext = np.array([rng.random() for _ in range(len(pl) + 10)])
    used = lib.encrypt(m, cf, cm, sign, ctypes.c_double(q), W.ctypes.data_as(ctypes.c_void_p), pl.ctypes.data_as(ctypes.c_void_p), len(pl),
                       ext.ctypes.data_as(ctypes.c_void_p), c.ctypes.data_as(ctypes.c_void_p))
    lib.set_keylimit(6000); assert used > 0, 'stream too short'
    return c
def keys():
    d = json.load(open('/mnt/project-files/book-seeded-prng/results/seeds.json'))
    ks = list(d['strings']) + [str(int(x)) for x in d['numbers']]
    return list(dict.fromkeys(ks))
# ---------------- controls ----------------
def transform(pl, start, kind, rng):
    pl = pl.copy(); W = B.F.WORD[start:start + len(pl)]
    if 'sub' in kind: perm = list(range(29)); rng.shuffle(perm); pl = np.array([perm[x] for x in pl], np.int8)
    if 'ana' in kind:
        for w in np.unique(W):
            ix = np.nonzero(W == w)[0]; v = pl[ix].copy(); rng.shuffle(v); pl[ix] = v
    return pl
def controls(nproc=4):
    rng = random.Random(130); ks = keys(); jobs = []
    kinds = ['plain', 'ana', 'sub', 'sub+ana'] * 3
    for j, kind in enumerate(kinds):
        s = rng.choice(ks); sn = rng.choice(SNAMES); prog = rng.choice(PROGS); sign = rng.randrange(3); st = int(rng.choice(B.STARTS))
        jobs.append((j, s, sn, prog, sign, st, kind, rng.randrange(10**9)))
    with Pool(nproc) as p: res = p.map(_control, jobs)
    ok = sum(r['pass'] for r in res)
    json.dump(res, open(OUT + '/controls.json', 'w'), indent=1); print('controls %d/%d' % (ok, len(res)))
    for r in res: print(r['pass'], r['kind'], r['stream'], r['prog'], r['sign'], r['start'], 'top', r['top'])
def _control(job):
    j, s, sn, prog, sign, st, kind, sd = job; rng = random.Random(sd)
    pl = B.plain_aligned(st, NRUN, rng, digraph=bool(j % 2)); pl2 = transform(pl, st, kind, rng)
    c = encrypt_stream(s.encode(), sn, prog, sign, pl2, rng); ct = B.REAL.copy(); ct[st:st + NRUN] = c; setup(ct)
    best, bio, ns, hits = sweep_key(s.encode())
    top = max(hits, key=lambda h: (h['score'] if h['score'] > THR else -9) + 10 * (h['ioc'] >= ITHR)) if hits else None
    passed = bool(top and top['stream'] == sn and tuple(top['prog']) == tuple(prog) and top['start'] == st and
                  (top['sign'] == sign or ('sub' in kind and {top['sign'], sign} == {0, 2})))   # substitution absorbs the k-p/p+k sign
    return dict(j=j, key=s, stream=sn, prog=prog, sign=sign, start=st, kind=kind, best=best, bestioc=bio, nhits=len(hits), top=top, pass_=passed, **{'pass': passed})
# ---------------- real run ----------------
def _chunk(args):
    lo, hi, tag = args; f = OUT + '/%s/%06d.json' % (tag, lo)
    if os.path.exists(f): return json.load(open(f))
    ks = keys() if tag == 'real' else ['null%d_%d' % (int(tag[4:]), i) for i in range(hi)]
    if tag == 'real': setup()
    else:
        r = np.random.default_rng(1000 + int(tag[4:])); setup(r.integers(0, 29, B.N).astype(np.int8))
    t = time.time(); b, bi, allh, ns = -9, 0, [], 0
    for s in ks[lo:hi]:
        x, xi, n, h = sweep_key(s.encode()); ns += n
        if x > b: b, bk = x, s
        if xi > bi: bi, bik = xi, s
        for hh in h: hh['key'] = s; allh.append(hh)
    r = dict(lo=lo, hi=hi, best=b, best_key=bk, bestioc=bi, bestioc_key=bik, nsurv=ns, hits=allh, sec=time.time() - t)
    os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(r, open(f, 'w')); return r
def real(nproc=4, step=200, tag='real', n=None):
    n = n or len(keys())
    jobs = [(lo, min(n, lo + step), tag) for lo in range(0, n, step)]
    with Pool(nproc) as p:
        for i, r in enumerate(p.imap_unordered(_chunk, jobs)):
            print('%s %d/%d best %.3f (%s) ioc %.3f hits %d' % (tag, i + 1, len(jobs), r['best'], r['best_key'][:40], r['bestioc'], len(r['hits'])), flush=True)
if __name__ == '__main__':
    cmd = sys.argv[1]; npr = int(sys.argv[-1]) if len(sys.argv) > 2 else 4
    if cmd == 'controls': controls(npr)
    elif cmd == 'real': real(npr)
    elif cmd == 'nulls':
        for K in range(int(sys.argv[2])): real(npr, tag='null%d' % K, n=2000)
    elif cmd == 'time':
        setup(); ks = keys(); t = time.time()
        for s in ks[:20]: r = sweep_key(s.encode())
        print('%.3f s per key' % ((time.time() - t) / 20), r[:3])
# ---------------- T130b: raw-byte keys (Amendment 1) ----------------
def rawkeys():
    H = bytes.fromhex('36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4')
    FP = bytes.fromhex('6D854CD7933322A601C3286D181F01E57A35090F')
    ks = {'anend_digest': H, 'anend_digest_rev': H[::-1], 'pgp_fpr': FP, 'pgp_keyid64': FP[-8:], 'pgp_keyid32': FP[-4:]}
    for n in (29, 761, 1033, 1729, 3301, 1595277641, 845145127):
        for L in (2, 4, 8):
            if n < 1 << (8 * L):
                ks['%d_be%d' % (n, L)] = n.to_bytes(L, 'big'); ks['%d_le%d' % (n, L)] = n.to_bytes(L, 'little')
    # extra stream for these keys: the key bytes themselves first, then the hash chain (h0 = key)
    for hn, h in (('sha512', hashlib.sha512), ('sha256', hashlib.sha256), ('md5', hashlib.md5)):
        def f(s, h=h):
            out = s; d = s
            while len(out) < NB: d = h(d).digest(); out += d
            return out[:NB]
        STREAMS['self_then_%s_chain' % hn] = f
    SNAMES[:] = list(STREAMS)
    setup(); res = {}
    for name, k in ks.items():
        b, bi, ns, hits = sweep_key(k); res[name] = dict(best=b, bestioc=bi, hits=hits); print(name, round(b, 3), round(bi, 3), len(hits), flush=True)
    # control: plant under the AN END digest with the self-chain stream
    rng = random.Random(1301); st = 0; pl = B.plain_aligned(st, NRUN, rng)
    c = encrypt_stream(H, 'self_then_sha512_chain', ('b', 21, 8, 2), 0, pl, rng); ct = B.REAL.copy(); ct[:NRUN] = c; setup(ct)
    b, bi, ns, hits = sweep_key(H); top = max(hits, key=lambda h: h['score']) if hits else None
    res['_control'] = dict(best=b, top=top); print('control', b, top)
    json.dump(res, open(OUT + '/t130b_rawkeys.json', 'w'), indent=1)
if __name__ == '__main__' and sys.argv[1] == 'rawkeys': rawkeys()
