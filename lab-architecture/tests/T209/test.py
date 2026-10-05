"""T209 (own assumption, key source named): each word's key is the hash of the PREVIOUS PLAINTEXT WORD, read as hex digits,
with LP2's skip rule (coin = next hex digit, any keep set). A plaintext-feedback hash key looks random, needs no shared pad, and
leaves no key in the book. Test: from any section/page start, guess the plaintext of one word (every dictionary word of that length),
then the chain is forced: key(word i+1) = H(word i). Detection = 3 consecutive forced words that are all dictionary words.
python3 test.py control | run | finish"""
import sys, os, json, time, hashlib, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from collections import Counter
from bench import data, lm, gp, run
OUT = '/mnt/project-files/lab-architecture/tests/T209/'
L2 = data.lp2(); C = L2.c.astype(int)
WS = np.r_[np.asarray(L2.word_start), len(C)]  # word start positions
WORDS = [(int(a), int(b)) for a, b in zip(WS[:-1], WS[1:])]
RULES = {'2h': (2, 256), '2h_rej232': (2, 232), '3h': (3, 4096), '3h_rej4089': (3, 4089)}
BAR = 25.0; HASHES = ('md5', 'sha1', 'sha256', 'sha512'); FORMS = ('latin', 'runes'); SIGNS = ('vig', 'beau', 'varb')
cnt = Counter(w.upper() for nm in lm.TRAIN for w in lm.corpus_words(nm) if w.isalpha())
VOCAB = [w for w, k in cnt.most_common(30000)]
SPELL = {}
for w in VOCAB:
    t = tuple(int(x) for x in gp.letters(w))
    if t: SPELL.setdefault(t, w)
BYLEN = {}
for t, w in SPELL.items(): BYLEN.setdefault(len(t), []).append(t)
DICT = set(SPELL)
import math
SURP = {L: -math.log(min(1.0, len(v) / 29.0 ** L)) for L, v in BYLEN.items()}  # nats of evidence when a forced word of length L is a dictionary word

def hexd(word_t, alg, form):
    s = gp.lat(list(word_t)).replace('(', '').replace(')', '') if form == 'latin' else ''.join(gp.RUNES[x] for x in word_t)
    return [int(ch, 16) for ch in getattr(hashlib, alg)(s.encode()).hexdigest()]

def dec1(c, k, sg): return (c - k) % 29 if sg == 'vig' else (k - c) % 29 if sg == 'beau' else (c + k) % 29
def enc1(p, k, sg): return (p + k) % 29 if sg == 'vig' else (k - p) % 29 if sg == 'beau' else (p - k) % 29

def decode_word(cw, prev_c, hx, rule, sg):
    """all plaintexts consistent with the program (branch at possible discards); hx = hex digits of the key source."""
    w, lim = RULES[rule]; outs = []
    def key(pos):
        while pos + w <= len(hx):
            v = 0
            for t in range(w): v = v * 16 + hx[pos + t]
            pos += w
            if v < lim: return v % 29, pos
        return None, pos
    def rec(i, pos, last, acc):
        if i == len(cw): outs.append(tuple(acc)); return
        k, np_ = key(pos)
        if k is None: return
        p = dec1(cw[i], k, sg)
        if cw[i] != last:
            rec(i + 1, np_, cw[i], acc + [p])
            # or: key k was discarded (it would have repeated last), coin digit, then the next key
            if last is not None and np_ < len(hx):
                k2, np2 = key(np_ + 1)
                if k2 is not None:
                    p2 = dec1(cw[i], k2, sg)
                    if enc1(p2, k, sg) == last: rec(i + 1, np2, cw[i], acc + [p2])
        else:  # doublet kept: coin digit consumed
            rec(i + 1, np_ + 1, cw[i], acc + [p])
    rec(0, 0, prev_c, []); return outs

def chain_from(wi, guess, alg, form, rule, sg, depth=10, ct=C):
    """guess = plaintext of word wi; follows the forced chain while every word is a dictionary word.
    Returns (evidence in nats = sum of SURP over forced words, number of words)."""
    cur = guess; n = 0; ev = 0.0
    for j in range(wi + 1, min(wi + 1 + depth, len(WORDS))):
        a, b = WORDS[j]
        if b <= a: break
        outs = decode_word(list(ct[a:b]), int(ct[a - 1]), hexd(cur, alg, form), rule, sg)
        hit = [o for o in outs if o in DICT]
        if not hit: break
        n += 1; ev += SURP.get(b - a, 0.0); cur = hit[0]
    return ev, n

def sweep(starts, ct=C):
    best = []; hits = []
    for wi in starts:
        a, b = WORDS[wi]
        for g in BYLEN.get(b - a, []):
            for alg in HASHES:
                for form in FORMS:
                    for rule in RULES:
                        for sg in SIGNS:
                            ev, n = chain_from(wi, g, alg, form, rule, sg, ct=ct)
                            if ev >= 12: best.append([round(ev, 1), n, wi, SPELL[g], alg, form, rule, sg])
                            if ev >= BAR: hits.append([round(ev, 1), n, wi, SPELL[g], alg, form, rule, sg])
    return best, hits

def start_words(pos_list): return sorted(set(int(np.searchsorted(WS, p, side='right') - 1) for p in pos_list))

if __name__ == '__main__':
    import csv
    pg = np.asarray(L2.page); dcap = np.asarray(L2.dropcap).astype(bool)
    starts = [w for w in start_words([0] + [i for i in range(1, len(C)) if dcap[i] or pg[i] != pg[i - 1]]) if w >= 0]
    mode = sys.argv[1]
    if mode == 'control':
        rng = np.random.default_rng(209); res = []
        for k in range(4):
            wi = starts[int(rng.integers(0, len(starts)))]; alg = HASHES[k % 4]; form = FORMS[k % 2]; rule = list(RULES)[(k + 1) % 4]; sg = SIGNS[k % 3]
            keep = set(rng.choice(16, 3, replace=False).tolist())
            # plant: English words (letter spelling) re-encrypted from word wi on, keyed by the hash of the previous plaintext word
            ws = [w for w in lm.corpus_words('1661.txt') if w.isalpha()][int(rng.integers(0, 50000)):][:12]
            ct = C.copy(); prev_word = None; pos = WORDS[wi][0]; plain = []
            words_t = [tuple(int(x) for x in gp.letters(w.upper())) for w in ws]
            # word wi keeps its real ciphertext length: choose a guess word of that length as its plaintext
            LB = BYLEN[WORDS[wi][1] - WORDS[wi][0]]; g = LB[int(rng.integers(0, len(LB)))]; cur = g
            seq = []; j = wi + 1; ok_plant = True
            for wt in words_t[:10]:
                a = WORDS[j][0]; hx = hexd(cur, alg, form); w_, lim = RULES[rule]; ppos = 0; out = []; last = int(ct[a - 1])
                for x in wt:
                    while True:
                        v = 0
                        while True:
                            v = 0
                            for t in range(w_): v = v * 16 + hx[ppos + t]
                            ppos += w_
                            if v < lim: break
                        kk = v % 29; y = enc1(x, kk, sg)
                        if y != last: break
                        coin = hx[ppos]; ppos += 1
                        if coin in keep: break
                    out.append(y); last = y
                ct = np.r_[ct[:a], out, ct[WORDS[j][1]:]] if False else ct
                seq.append((wt, out)); cur = wt; j += 1
            # rebuild a ciphertext whose word lengths follow the planted words (re-segment locally)
            ct2 = list(C[:WORDS[wi + 1][0]]); W2 = WORDS[:wi + 1]
            for wt, out in seq: W2.append((len(ct2), len(ct2) + len(out))); ct2 += list(out)
            ct2 = np.array(ct2)
            globals()['WORDS'] = W2 + [(len(ct2), len(ct2))]
            n, nw = chain_from(wi, g, alg, form, rule, sg, depth=10, ct=ct2)
            globals()['WORDS'] = [(int(a), int(b)) for a, b in zip(WS[:-1], WS[1:])]
            res.append(dict(wi=wi, alg=alg, form=form, rule=rule, sign=sg, evidence=n, words=nw, passed=bool(n >= BAR)))
            print('CONTROL', k, alg, form, rule, sg, 'evidence %.1f words %d' % (n, nw), [w for w in ws[:4]], flush=True)
        json.dump(res, open(OUT + 'controls.json', 'w'), indent=1)
        # chance rate: random ciphertext words
        for rep in range(0):
            t = time.time(); rb, rh = sweep(starts, ct=np.random.default_rng(rep).integers(0, 29, len(C)))
            print('random ciphertext, all starts: max evidence', max([b[0] for b in rb] or [0]), 'n>=12', len(rb), '>=bar', len(rh), '%.0fs' % (time.time() - t), flush=True)
    elif mode == 'run':
        t = time.time(); best, hits = sweep(starts)
        json.dump(dict(starts=len(starts), best=best, hits=hits, secs=round(time.time() - t)), open(OUT + 'run.json', 'w'), indent=1)
        print('starts', len(starts), 'evidence>=12', len(best), 'hits', len(hits), sorted(best, reverse=True)[:5], round(time.time() - t), 's')
