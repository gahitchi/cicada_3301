"""T144 part A: crib-free shared-stream search. If both quotes share their first 21 plaintext runes and the key is a known stream S read at
offsets o1 (p55) and o2 (p68), then S[o1+i] - S[o2+i] = s*d[i] (mod 29), d = c55 - c68, s = +1 (modes 0, 2) or -1 (mode 1), for every i not
separated by a discard. Exhaustive over all offset pairs via 13-gram code joins, windows w = 0..8 inside the 21 runes.
Usage: python3 t144_partA_shared_stream.py controls | real"""
import sys, json, random, time
import numpy as np
from multiprocessing import Pool
import t144lib as L
OUT = L.PF + '/directions/t144'
def search(S, d, maxhits=50):
    S = np.asarray(S, dtype=np.int64); G = L.codes(S)
    if len(G) == 0: return []
    order = np.argsort(G, kind='stable'); Gs = G[order]; hits = []
    for s in (1, -1):
        for w in range(9):
            dw = (s * d[w:w + 13]) % 29; Lh = len(S) - 12
            H = np.zeros(Lh, dtype=np.uint64)
            for j in reversed(range(13)): H = H * np.uint64(29) + ((S[j:j + Lh] + dw[j]) % 29).astype(np.uint64)
            idx = np.searchsorted(Gs, H); ok = idx < len(Gs)
            m = np.nonzero(ok)[0]; m = m[Gs[idx[m]] == H[m]]
            for p2 in m[:maxhits]:
                i = idx[p2]
                while i < len(Gs) and Gs[i] == H[p2] and len(hits) < 10 * maxhits:
                    hits.append(dict(s=s, w=w, p1=int(order[i]), p2=int(p2))); i += 1
    return hits
STREAMS = None
def _init():
    global STREAMS; STREAMS = L.all_streams()
def _real_one(name):
    t = time.time(); hits = search(STREAMS[name], L.d_of(L.REAL))
    return name, len(STREAMS[name]), hits, time.time() - t
def real():
    S = L.all_streams(); names = sorted(S, key=lambda k: -len(S[k]))
    efp = sum(float(len(v)) ** 2 for v in S.values()) * 18 / 29.0 ** 13
    print('streams %d, runes %d, expected false matches %.2e' % (len(S), sum(len(v) for v in S.values()), efp), flush=True)
    res = []
    with Pool(4, initializer=_init) as pool:
        for name, n, hits, dt in pool.imap_unordered(_real_one, names):
            res.append(dict(stream=name, n=n, hits=hits))
            if hits: print('HIT', name, n, hits[:5], flush=True)
    json.dump(dict(expected_false=efp, results=res), open(OUT + '/partA_real.json', 'w'), indent=1)
    print('real: %d streams searched, %d with hits' % (len(res), sum(1 for r in res if r['hits'])))
def controls(n=24):
    S = L.all_streams(); rng = random.Random(144)
    phr = [p['phrase'] for p in json.load(open(OUT + '/phrases.json'))['external']]
    pool_names = [k for k, v in S.items() if len(v) > 200000 and not k.startswith('lp')]
    res = []
    for t in range(n):
        name = rng.choice(pool_names); St = S[name].astype(np.int64); mode = rng.randrange(3)
        o1 = rng.randrange(0, len(St) - 400); o2 = rng.randrange(0, len(St) - 400)
        while abs(o2 - o1) < 300: o2 = rng.randrange(0, len(St) - 400)
        ph = L.B.letters_runes(rng.choice(phr).replace(' ', '')); assert len(ph) == 21
        ct = L.REAL.copy(); ev = []
        for Q, o in ((L.Q55, o1), (L.Q68, o2)):
            pl = np.r_[ph, L.B.holmes(40, rng)]
            c, end = L.encrypt_stream(St, o, pl, mode, int(ct[Q - 1]), rng)
            ct[Q:Q + len(c)] = c
            c21, end21 = L.encrypt_stream(St, o, pl[:21], mode, int(L.REAL[Q - 1]), random.Random(0))
            ev.append(end - o - len(pl))
        hits = search(St, L.d_of(ct))
        ok = [h for h in hits if abs(h['p1'] - h['w'] - o1) <= 3 and abs(h['p2'] - h['w'] - o2) <= 3]
        dec_ok = False
        if ok:
            h = ok[0]; mode_s = 1 if h['s'] == -1 else 0
            for o1g in range(o1 - 3, o1 + 1):
                if o1g < 0: continue
                for mm in ((1,) if h['s'] == -1 else (0, 2)):
                    if list(L.decode_stream(St, o1, ct, L.Q55, 21, mm)) == list(ph): dec_ok = True
        res.append(dict(stream=name, mode=mode, o1=o1, o2=o2, discards_in_61=ev, found=bool(ok), decoded=dec_ok, n_hits=len(hits)))
        print('CONTROL %2d %-34s mode %d discards %s -> %s (decode %s, hits %d)' % (t, name, mode, ev, 'FOUND' if ok else 'missed', dec_ok, len(hits)), flush=True)
    json.dump(res, open(OUT + '/partA_controls.json', 'w'), indent=1)
    print('controls found %d/%d' % (sum(r['found'] for r in res), n))
if __name__ == '__main__':
    {'controls': controls, 'real': real}[sys.argv[1]]()
