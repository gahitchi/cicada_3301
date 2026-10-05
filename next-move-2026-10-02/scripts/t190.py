"""T190: sacred streams behind a keyed rune alphabet. Grouped IoC (sigma-free). See PREREG_T190."""
import sys, csv, math
import numpy as np
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib
from mpmath import mp
C = fplib.REAL.copy(); N = len(C)
SEGS = list(np.flatnonzero(fplib.starts('segment'))); SEGE = SEGS[1:] + [N]
SECS = [(a, b) for a, b in zip(SEGS, SEGE) if b - a >= 100]
NOFF_A, NOFF_B, NOFF_C = 40000, 4000, 16
NEED = NOFF_A + N + 300

def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = False
    return s
def arith(n):
    phi = np.arange(n + 1, dtype=np.int64); sig = np.zeros(n + 1, np.int64); tau = np.zeros(n + 1, np.int64)
    for p in np.flatnonzero(sieve(n)): phi[p::p] -= phi[p::p] // p
    for d in range(1, n + 1): sig[d::d] += d; tau[d::d] += 1
    return phi[1:], sig[1:], tau[1:]
def digits(const, base, n):
    mp.dps = int(n * math.log10(base)) + 40
    x = {'pi': mp.pi, 'e': mp.e, 'phi': (1 + mp.sqrt(5)) / 2, 'sqrt2': mp.sqrt(2)}[const]
    if base == 10:
        s = mp.nstr(x, n + 20, strip_zeros=False).split('.')[1]; return np.array([int(ch) for ch in s[:n]], np.int64)
    # base-29 fractional digits via big integer
    f = int(mp.floor((x - int(x)) * mp.mpf(29) ** n)); out = []
    for _ in range(n): out.append(f % 29); f //= 29
    return np.array(out[::-1], np.int64)

def build():
    isbig = sieve(10_500_000); big = np.flatnonzero(isbig).astype(np.int64)
    phiN, sigN, tauN = arith(NEED)
    S = {
     'S1_primes': big[:NEED] % 29, 'S2_phi_p': (big[:NEED] - 1) % 29, 'S3_phi_n': phiN % 29, 'S4_sigma_n': sigN % 29,
     'S5_tau_n': tauN % 29, 'S6_p_pn': big[big[:NEED] - 1] % 29, 'S7_gaps': np.diff(big[:NEED + 1]) % 29,
     'S8_sum_p': np.cumsum(big[:NEED]) % 29, 'S9_composites': np.flatnonzero(~isbig)[2:NEED + 2] % 29,
     'S10_pi_n': np.searchsorted(big, np.arange(1, NEED + 1), side='right') % 29}
    for c_ in ('pi', 'e', 'phi', 'sqrt2'): S['S11_d10_' + c_] = digits(c_, 10, NEED)
    for c_ in ('pi', 'e'): S['S15_d29_' + c_] = digits(c_, 29, NEED)
    rows = sorted([r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune' and r['solved'] == 'True'],
                  key=lambda r: int(r['rune_gid']))
    SP = np.array([int(r['plain_value']) for r in rows]); SC = np.array([int(r['value']) for r in rows])
    book = {'S17_book_plain_f': SP, 'S18_book_plain_r': SP[::-1], 'S19_book_ciph_f': SC, 'S20_book_ciph_r': SC[::-1]}
    cyclen = {}
    for k, a in book.items(): S[k] = np.resize(a, NEED); cyclen[k] = len(a)
    return S, cyclen

def alph(name): return 10 if '_d10_' in name else 29

def kappa_offsets(c, s, M, offs):
    n = len(c); out = np.empty(len(offs))
    for t, o in enumerate(offs):
        cnt = np.bincount(s[o:o+n] * 29 + c, minlength=M * 29).reshape(M, 29)
        ng = cnt.sum(1)
        out[t] = 29 * (cnt * (cnt - 1)).sum() / (ng * (ng - 1)).sum()
    return out

def modeA(c, s, M, noff):
    k = kappa_offsets(c, s, M, range(noff)); return float(k.max()), int(k.argmax())
def modeB(c, s, M, noff):
    return [float(kappa_offsets(c[a:b], s, M, range(noff)).max()) for a, b in SECS]

def beam(c, s, M, o, B=24, beta=0.5, pskip=0.028, maxskip=2):
    """mode C: redraw drift. state = drift d; online Dirichlet predictive per key group. returns best total LLR"""
    lp_stay, lp_sk = math.log(1 - pskip), math.log(pskip)
    cnt = np.zeros((1, M, 29), np.int32); tot = np.zeros((1, M), np.int32)
    d = np.zeros(1, np.int64); sc = np.zeros(1)
    l29 = math.log(29)
    for i in range(len(c)):
        ci = c[i]
        cand_b, cand_d, cand_s, cand_g = [], [], [], []
        for t in range(maxskip + 1):
            dd = d + t; g = s[o + i + dd]
            nb = np.arange(len(d))
            pr = (cnt[nb, g, ci] + beta) / (tot[nb, g] + 29 * beta)
            cand_b.append(nb); cand_d.append(dd); cand_g.append(g)
            cand_s.append(sc + np.log(pr) + l29 + (lp_stay if t == 0 else t * lp_sk))
        cb = np.concatenate(cand_b); cd = np.concatenate(cand_d); cs = np.concatenate(cand_s); cg = np.concatenate(cand_g)
        # dedupe identical drift: keep best per drift value
        order = np.argsort(-cs); seen = set(); keep = []
        for j in order:
            if cd[j] in seen: continue
            seen.add(cd[j]); keep.append(j)
            if len(keep) == B: break
        keep = np.array(keep)
        cnt = cnt[cb[keep]].copy(); tot = tot[cb[keep]].copy()
        idx = np.arange(len(keep)); g = cg[keep]
        cnt[idx, g, ci] += 1; tot[idx, g] += 1
        d = cd[keep]; sc = cs[keep]
    return float(sc.max())

def modeC(c, s, M, noff):
    """best LLR per (start unit, offset): continuous from 0 and each section restart"""
    res = {}
    res['cont'] = max(beam(c, s, M, o) for o in range(noff))
    res['secs'] = [max(beam(c[a:b], s, M, o) for o in range(noff)) for a, b in SECS]
    return res

# ---------- plants ----------
def english(n, rng, anagram=False, subst=False):
    txt = open('/mnt/project-files/directions/sources/extra_emerson_essays.txt', encoding='utf-8', errors='ignore').read()
    words = [w for w in __import__('re').findall(r"[A-Za-z]+", txt)]
    st = rng.integers(0, len(words) - 5 * n // 4); out = []
    perm = rng.permutation(29)
    for w in words[st:]:
        r = fplib.runes_of(w)
        if anagram: r = list(rng.permutation(r))
        if subst: r = [int(perm[x]) for x in r]
        out += r
        if len(out) >= n + 2000: break
    return np.array(out, np.int64)

def encrypt(p, s, o, rng, locked, q=0.81, sign=1):
    sigma = rng.permutation(29); out = []; j = o; i = 0
    while len(out) < N:
        x = (p[i] + sign * s[j]) % 29; c = sigma[x]
        if out and c == out[-1] and rng.random() < q:
            if locked:            # insert a null, key position consumed by the null, plaintext rune retried
                nul = rng.integers(0, 29)
                while nul == out[-1]: nul = rng.integers(0, 29)
                out.append(int(nul)); j += 1
            else: j += 1          # redraw: key slips
            continue
        out.append(int(c)); i += 1; j += 1
    return np.array(out[:N], np.int64)
