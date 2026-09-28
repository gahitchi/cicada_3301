"""T34b: integer-sequence keys k(j) = S(j+o) mod 29 decoded with the skip-aware Viterbi (vit.c padscan),
so key-index drift from the anti-repeat redraw is followed. Windows: 56 runes at the start of every LP2 page.
Index hypotheses: continuous over the book (offset o = 0..15000) and restarting per page (o = 0..1000)."""
import numpy as np, ctypes, json, sys, re
from crlib import *
import t34
LIB = '/tmp/claude-0/-home-claude/e3b79ce4-cff2-51a7-bc79-973e8852b8b2/scratchpad/libvit2.so'
L = ctypes.CDLL(LIB)
txt = open(CORPUS, encoding='utf-8', errors='ignore').read()[:2500000]
tr_ = np.concatenate([np.array(tr(w)) for w in re.findall(r"[A-Za-z]+", txt) if tr(w)])
T = np.full((29, 29, 29), 0.1); np.add.at(T, (tr_[:-2], tr_[1:-1], tr_[2:]), 1)
LT3 = np.log(T / T.sum(2, keepdims=True)).astype(np.float32)
L.set_lm(LT3.ravel().ctypes.data_as(ctypes.c_void_p)); KLEN = L.klen()
def padscan(key, ct):
    key8 = np.ascontiguousarray(key, dtype=np.int8); ct8 = np.ascontiguousarray(ct[:56], dtype=np.int8)
    n = len(key8); m = max(0, n - KLEN + 1); out = np.empty(3 * m, np.float32)
    L.padscan(key8.ctypes.data_as(ctypes.c_void_p), ctypes.c_int64(n), ct8.ctypes.data_as(ctypes.c_void_p), out.ctypes.data_as(ctypes.c_void_p))
    return out.reshape(-1, 3)
NAMES = list(t34.VAL) + list(t34.MODS)
def keys_for(nm):
    R = t34.seqmod(nm, 29).astype(np.int64)
    return {'S': R, '-S': (-R) % 29}  # the three decode modes (c-k, c+k, k-c) cover sign conventions too
def run(c, page, label):
    starts = np.r_[0, np.nonzero(np.diff(page))[0] + 1]
    starts = [s for s in starts if s + 56 <= len(c)]
    best = []
    for nm in NAMES:
        for f, K in keys_for(nm).items():
            for s in starts:
                ct = c[s:s + 56]
                sc_page = padscan(K[:1000 + KLEN], ct)       # restart per page
                lo = max(0, s - 100); sc_cont = padscan(K[lo:min(len(K), s + 700 + KLEN)], ct)  # continuous: offset ~ s + drift
                for mode, sc, base in (('page', sc_page, 0), ('cont', sc_cont, lo)):
                    i = np.unravel_index(np.argmax(sc), sc.shape)
                    best.append((float(sc[i]), nm, f, mode, int(page[s]), int(i[0] + base), int(i[1])))
    best.sort(reverse=True)
    return best
if __name__ == '__main__':
    what = sys.argv[1]; out = {}
    c, page, word = load_lp2()
    if what == 'calib':
        ew = english_words(3000, start=123456); pe = np.concatenate([np.array(w) for w in ew])
        rng = np.random.default_rng(2)
        K = rng.integers(29, size=5000); x, _ = encrypt(ew, lambda j: K[j], f_literal=False)
        print('true key', padscan(K[:200], x[:56])[0], ' random wrong keys max over 1e5:',
              max(padscan(rng.integers(29, size=100000), x[:56]).max(0)))
        # planted controls: sequence key with drift, at page starts
        for nm, off in (('prime-1', 37), ('phi', 250), ('fibonacci', 11), ('collatz', 400)):
            R = t34.seqmod(nm, 29); x, _ = encrypt(ew, lambda j: R[j + off], f_literal=False)
            sc = padscan(R[:1000 + KLEN], x[:56]); i = np.unravel_index(np.argmax(sc), sc.shape)
            # mid-text window (drift already accumulated)
            sc2 = padscan(R[:3000 + KLEN], x[1500:1556]); j = np.unravel_index(np.argmax(sc2), sc2.shape)
            print(nm, 'start', float(sc[i]), i, 'mid', float(sc2[j]), j, flush=True)
    else:
        streams = {'real': c} if what == 'real' else {f'null{s}': null_stream(len(c), seed=400 + s) for s in range(3)}
        for k, x in streams.items():
            b = run(x, page, k); out[k] = {'n_scores': len(b), 'top15': b[:15]}; print(k, b[:5], flush=True)
        json.dump(out, open(f'../results/t34b_{what}.json', 'w'), indent=1)
