"""T233 tier 1 (official files new to the project, from cicada-official/ byte-exact archives, extracted to the scratchpad):
small Cicada binaries as a pad from any byte at any LP2 rune (T226 runner: sw4, a in {1,28}, 4 reductions, fwd/rev, 6 shuffle nulls
per file and reduction). Also the first 2,048 pristine bytes of 761.mp3 and Interconnectedness (the only bytes T201's store-altered
copies lacked: the store rewrote their first 206 / 54 bytes)."""
import sys, os, re, glob, base64, hashlib, json, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
import t202lib as X
from bench import data, lm, cipher, controls
EP = '/mnt/project-files/external/primary/'; L2 = data.lp2(); C = L2.c.astype(np.int64)
S = '/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/official/'
FILES = {'midi_song': 'neuroretransmit/2012/009-midi-puzzle/song.mid', 'twitter_bin': 'neuroretransmit/2013/003-twitter/twitter.bin',
         'onion2_01bin': 'neuroretransmit/2014/003-second-onion/01.bin', 'og48_bin': 'neuroretransmit/2014/011-seventh-onion/48.jpg.bin',
         'og8_bin': 'neuroretransmit/2014/011-seventh-onion/8.jpg.bin', 'stage11_56bin': 'scream314/assets/2014/stage11/56.bin',
         'sexagesimal': 'scream314/assets/2014/stage11/ky2khlqdf7qdznac.onion/sexagesimal.bin', 'lp00x01': 'neuroretransmit/2014/004-first-three-pages/00^01.bin',
         'clue_bin': 'neuroretransmit/2013/004-first-onion/clue.txt.bin', 'onion5_03mp3': 'neuroretransmit/2014/007-fifth-onion/03.mp3'}
def pads():
    P = {k: open(S + v, 'rb').read() for k, v in FILES.items()}
    P['761mp3_head'] = open(S + 'neuroretransmit/2013/002-3301/3301-contents/audio/761.mp3', 'rb').read()[:2048]
    P['interconnectedness_head'] = open(S + 'scream314/assets/2014/stage07/index.mp3', 'rb').read()[:2048]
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
    specs += [('control', nm, 'mod', 0, i) for i, nm in enumerate(['twitter_bin', 'onion2_01bin', 'midi_song', 'og48_bin'])]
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
    json.dump(res, open('/mnt/project-files/lab-architecture/tests/T233/result.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
