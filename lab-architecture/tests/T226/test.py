"""T226 (own assumption): "Cicada's keys always came from its own material", and LP2's key is random-looking, so the pad is Cicada's
own random-looking published bytes: PGP signature packets (every signed message), the public key packets, the three onion RSA hex
strings, the 2014 LP hash-block payload, binary OutGuess outputs of LP pages (04, 06/07/09), the 03 hex-dumped JPEG, Cicada OS
'wisdom'. Each as a pad from any byte at any LP2 rune, 4 byte reductions, forward/reversed, any shift, 3 signs, skip rule.
Kernel: T202 sw4 with a in {1, 28} (vig, varb, beau). Nulls per file and reduction (6 byte shuffles each; the T201 lesson)."""
import sys, os, re, glob, base64, hashlib, json, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
import t202lib as X
from bench import data, lm, cipher, controls
EP = '/mnt/project-files/external/primary/'; L2 = data.lp2(); C = L2.c.astype(np.int64)
def armor_blocks(txt, kind):
    out = []
    for m in re.finditer(r'-----BEGIN PGP %s-----\s*(.*?)-----END PGP %s-----' % (kind, kind), txt, re.S):
        body = [l.strip() for l in m.group(1).splitlines() if l.strip() and ':' not in l and not l.strip().startswith('=')]
        try: out.append(base64.b64decode(''.join(body)))
        except Exception: pass
    return out
def pads():
    P = {}; seen = set(); sig = b''
    files = sorted(glob.glob(EP + '**/*', recursive=True))
    for f in files:
        if not os.path.isfile(f) or os.path.getsize(f) > 2_000_000: continue
        try: t = open(f, 'r', errors='ignore').read()
        except Exception: continue
        for b in armor_blocks(t, 'SIGNATURE'):
            h = hashlib.sha1(b).hexdigest()
            if h not in seen: seen.add(h); sig += b
    P['pgp_signatures'] = sig
    key = b''
    for f in glob.glob(EP + 'signed-messages/keys/*.asc'):
        for b in armor_blocks(open(f, errors='ignore').read(), 'PUBLIC KEY BLOCK'):
            if hashlib.sha1(b).hexdigest() not in seen: seen.add(hashlib.sha1(b).hexdigest()); key += b
    P['pgp_pubkeys'] = key
    P['onion_rsahex'] = b''.join(open(f, 'rb').read() for f in sorted(glob.glob(EP + 'onion-pages/rsahex_*.bin')))
    P['lp_hashblock'] = open(EP + 'signed-payloads/2014-01-liber-primus-hash-block.bin', 'rb').read()
    og = {}
    for f in sorted(glob.glob(EP + 'iddqd/lp_outguessed/*.txt')):
        b = open(f, 'rb').read()
        if b and b[:5] != b'-----' and not b.strip().startswith(b'For') and hashlib.sha1(b).hexdigest() not in og: og[hashlib.sha1(b).hexdigest()] = (os.path.basename(f), b)
    for nm, b in og.values():
        if len(b) != 58152 or nm[:2] == '06': P['outguess_' + nm[:2]] = b  # 19 same-size OutGuess dumps share one header: 06 stands for the family
    t03 = open(EP + 'iddqd/lp_outguessed/03.txt', errors='ignore').read(); hx = ''.join(re.findall(r'^[0-9a-f]{20,}$', t03, re.M))
    P['outguess_03_hexjpeg'] = bytes.fromhex(hx[:len(hx) // 2 * 2])
    P['cicadaos_wisdom'] = open(EP + 'iddqd/2013/02/wisdom', 'rb').read()
    return P
def reduce(b, r):
    b = np.frombuffer(b, np.uint8).astype(np.int64)
    if r == 'mod': return b % 29
    if r == 'rej232': return b[b < 232] % 29
    if r == 'low5': x = b & 31; return x[x < 29]
    x = b >> 3; return x[x < 29]
RED = ('mod', 'rej232', 'low5', 'high5')
PADS = pads()
def job(spec):
    kind, nm, r, rev, k = spec; K = reduce(PADS[nm], r)
    if rev: K = K[::-1]
    rng = np.random.default_rng(abs(hash(spec)) % 2**32); c = C
    if kind == 'null': K = rng.permutation(K)
    if kind == 'control':
        off = int(rng.integers(0, max(1, len(K) - 400))); at = int(rng.integers(10, len(C) - 300)); sg = ('vig', 'beau', 'varb')[k % 3]
        c, _, _ = controls.plant(cipher.KeySource(keys=(K[off:off + 400] + 5) % 29), at, n=120, rng=rng, sign=sg)
    res = X.best_affine4(c, K, a_list=(1, 28))
    out = dict(kind=kind, pad=nm, red=r, rev=rev, k=k, N=int(len(K)), score=res['score'], end=res['end'])
    if kind == 'control': out.update(at=at)
    return out
if __name__ == '__main__':
    print({k: len(v) for k, v in PADS.items()}, flush=True)
    specs = [('real', nm, r, rev, 0) for nm in PADS for r in RED for rev in (0, 1)]
    specs += [('null', nm, r, 0, k) for nm in PADS for r in RED for k in range(6)]
    specs += [('control', nm, 'mod', 0, i) for i, nm in enumerate(['pgp_signatures', 'outguess_06', 'cicadaos_wisdom', 'pgp_pubkeys'])]
    CK = 'jobs.jsonl'; done = {}
    if os.path.exists(CK):
        for l in open(CK): o = json.loads(l); done[(o['kind'], o['pad'], o['red'], o['rev'], o['k'])] = o
    todo = [s for s in specs if s not in done]; print(len(done), 'done,', len(todo), 'to do', flush=True)
    with Pool(4) as p, open(CK, 'a') as fh:
        for o in p.imap_unordered(job, todo, chunksize=1): fh.write(json.dumps(o, default=float) + '\n'); fh.flush(); done[(o['kind'], o['pad'], o['red'], o['rev'], o['k'])] = o
    R = [done[s] for s in specs]
    from collections import defaultdict
    nul = defaultdict(list)
    for o in R:
        if o['kind'] == 'null': nul[(o['pad'], o['red'])].append(o['score'])
    rows = []
    for o in R:
        if o['kind'] != 'real': continue
        v = np.array(nul[(o['pad'], o['red'])]); beta = v.std() * np.sqrt(6) / np.pi + 1e-9; mu = v.mean() - 0.5772 * beta
        p1 = 1 - np.exp(-np.exp(-(o['score'] - mu) / beta)); rows.append((float(p1), o['pad'], o['red'], o['rev'], round(o['score'], 1), round(float(v.max()), 1), o['N']))
    rows.sort(); ncell = len(rows)
    ctrl = [(o['pad'], round(o['score'], 1), o['end'], o['at'], bool(o['at'] <= o['end'][0] <= o['at'] + 130 and o['score'] > max(nul[(o['pad'], 'mod')]) + 3)) for o in R if o['kind'] == 'control']
    res = dict(sizes={k: len(v) for k, v in PADS.items()}, cells=ncell, best=rows[:5], family_P=min(1.0, rows[0][0] * ncell), controls=ctrl)
    json.dump(res, open('/mnt/project-files/lab-architecture/tests/T226/result.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
