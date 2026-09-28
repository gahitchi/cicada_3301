"""Shared helpers for the community-retry tests (2026-09-28)."""
import csv, json, re, numpy as np
M = 29
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
L2I = {l: i for i, l in enumerate(LAT)}
ROOT = '/mnt/project-files'
CORPUS = '/tmp/claude-0/-home-claude/6d45fe55-4f40-556b-b6c8-36b6a6513f03/scratchpad/corpus/book-war-and-peace.txt'

def load_lp2():
    """Unsolved LP2 stream in atomic order, with page and word ids."""
    R = [r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv'))
         if int(r['page']) >= 15 and r['solved'] not in ('True', 'true', '1')]
    c = np.array([int(r['value']) for r in R], dtype=np.int64)
    page = np.array([int(r['page']) for r in R]); word = np.array([int(r['word_gid']) for r in R])
    return c, page, word

def tr(w):
    """English word -> runes, letter by letter (checkpoint E3: LP2 plaintext is not in LP1 digraph spelling)."""
    w = w.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S')
    return [L2I[ch] for ch in w if ch in L2I]

def english_words(n_runes, start=0):
    txt = open(CORPUS, encoding='utf-8', errors='ignore').read()
    ws = [tr(w) for w in re.findall(r"[A-Za-z]+", txt)]
    ws = [w for w in ws if w]
    out, tot, i = [], 0, start
    while tot < n_runes:
        out.append(ws[i]); tot += len(ws[i]); i += 1
    return out

def encrypt(words, keyfn, p_keep=0.18, f_literal=True, rng=None):
    """c = p + k(j) with the LP2-style ciphertext anti-repeat filter.
    keyfn(j) gives key value for key index j. A would-be doublet is kept with prob p_keep,
    otherwise the key index advances (key skip) and it retries. Plaintext F passes through
    without consuming key when f_literal. Returns ciphertext stream and word ids."""
    rng = rng or np.random.default_rng(1)
    c, wid, j, prev = [], [], 0, -1
    for w_i, w in enumerate(words):
        for p in w:
            if f_literal and p == 0:
                x = 0
            else:
                while True:
                    x = (p + keyfn(j)) % M; j += 1
                    if x != prev or rng.random() < p_keep: break
            c.append(x); wid.append(w_i); prev = x
    return np.array(c, dtype=np.int64), np.array(wid)

def null_stream(n, p_keep=0.18, seed=0):
    """Machine sampler: uniform runes with the same soft anti-repeat filter."""
    rng = np.random.default_rng(seed); out = np.empty(n, dtype=np.int64); prev = -1
    for i in range(n):
        while True:
            x = int(rng.integers(M))
            if x != prev or rng.random() < p_keep: break
        out[i] = x; prev = x
    return out

def ioc(x, m=M):
    h = np.bincount(x, minlength=m).astype(float); n = h.sum()
    return m * (h * (h - 1)).sum() / (n * (n - 1))
