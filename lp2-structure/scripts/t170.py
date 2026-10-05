"""T170: does the LP2 word-length sequence run like English forwards, backwards, or not at all? (PREREG_T170-T171.md)"""
import re, sys, json, math, random
import numpy as np, pandas as pd

ROOT = '/mnt/project-files/'
TEXTS = {
    'sherlock': 'cipher-fingerprint/corpus/1661.txt', 'mobydick': 'cipher-fingerprint/corpus/2701.txt',
    'pride': 'cipher-fingerprint/corpus/pp.txt', 'emerson': 'directions/sources/extra_emerson_essays.txt',
    'mabinogion': 'directions/sources/extra_mabinogion_guest_pg5160.txt', 'kybalion': 'directions/sources/kybalion_pg14209_user_upload.txt',
    'discordia': 'directions/sources/principia_discordia_javanicus.txt', 'blake': 'directions/sources/extra_blake_marriage_heaven_hell_pg45315.txt',
    'thomas': 'directions/sources/gospel_of_thomas_lambdin_clean.txt', 'liberal': 'directions/sources/liber_al_vel_legis_sacredtexts.txt',
}
B = 0          # boundary token
CAP = 13       # lengths 13+ pooled
V = CAP + 1


def tok(n):
    return min(n, CAP)


def text_tokens(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw)
    if m: raw = raw[m.end():]
    m = re.search(r'\*\*\* ?END OF', raw)
    if m: raw = raw[:m.start()]
    raw = raw.replace("'", '').replace('’', '').replace('‘', '')
    out = [B]
    for piece in re.findall(r"[A-Za-z]+|[.!?]|\d+", raw):
        if piece in '.!?':
            if out[-1] != B: out.append(B)
        elif piece.isdigit():
            continue
        else:
            out.append(tok(len(piece)))
    return out


def load_corpus():
    return {k: text_tokens(open(ROOT + v, encoding='utf-8', errors='ignore').read()) for k, v in TEXTS.items()}


class Model:
    def __init__(self, seqs):
        self.c1 = np.full(V, 0.5); self.c2 = np.full((V, V), 0.5); self.c3 = np.full((V, V, V), 0.5)
        for s in seqs:
            a = np.asarray(s)
            np.add.at(self.c1, a, 1)
            np.add.at(self.c2, (a[:-1], a[1:]), 1)
            np.add.at(self.c3, (a[:-2], a[1:-1], a[2:]), 1)
        p1 = self.c1 / self.c1.sum()
        p2 = self.c2 / self.c2.sum(1, keepdims=True)
        p3 = self.c3 / self.c3.sum(2, keepdims=True)
        self.lp = np.log(0.6 * p3 + 0.3 * p2[None, :, :] + 0.1 * p1[None, None, :])

    def ll(self, s):
        a = np.asarray(s)
        return float(self.lp[a[:-2], a[1:-1], a[2:]].sum()) / (len(a) - 2)


def clauses(seq):
    """split a token sequence (starting and ending with B) into clauses of word tokens"""
    out, cur = [], []
    for t in seq[1:]:
        if t == B:
            out.append(cur); cur = []
        else:
            cur.append(t)
    if cur: out.append(cur)
    return out


def join(cls):
    s = [B]
    for c in cls:
        s += c + [B]
    return s


def stats(model, seq, nshuf=1000, rng=None):
    rng = rng or random.Random(1)
    cls = clauses(seq)
    ll = model.ll(seq); d = ll - model.ll(seq[::-1])
    lls, ds = [], []
    for _ in range(nshuf):
        sh = [rng.sample(c, len(c)) for c in cls]
        s = join(sh); l = model.ll(s)
        lls.append(l); ds.append(l - model.ll(s[::-1]))
    lls, ds = np.array(lls), np.array(ds)
    return dict(n_words=sum(len(c) for c in cls), n_clauses=len(cls), LL=ll, N=ll - lls.mean(),
                zN=(ll - lls.mean()) / lls.std(), P_N=float(((lls >= ll).sum() + 1) / (nshuf + 1)),
                D=d, zD=(d - ds.mean()) / ds.std(), P_fwd=float(((ds >= d).sum() + 1) / (nshuf + 1)),
                P_rev=float(((ds <= d).sum() + 1) / (nshuf + 1)))


def chunks(seq, nwords):
    cls = clauses(seq); out, cur, n = [], [], 0
    for c in cls:
        cur.append(c); n += len(c)
        if n >= nwords:
            out.append(join(cur)); cur, n = [], 0
    return out


def lp2_tokens():
    """words.csv order; a clause mark between two words = boundary. Words split by line or page breaks are whole (words.csv)."""
    w = pd.read_csv(ROOT + 'atomic/words.csv')
    w = w[(w.page_start >= 15) & (~w.solved)].sort_values('word_gid')
    out, prev = [B], None
    for L, cg in zip(w.length, w.clause_gid):
        if prev is not None and cg != prev and out[-1] != B: out.append(B)
        out.append(tok(L)); prev = cg
    if out[-1] != B: out.append(B)
    return out


def lp1_tokens():
    secs = json.load(open(ROOT + 'decryption-schema/results/sections.json'))
    keep = {'THNGS': 'THINGS'}
    txt = ' '.join(s['plaintext'] for s in secs if s['id'] not in ('anend',))
    out = [B]
    for piece in re.findall(r"[A-Z]+|[.]", txt):
        if piece == '.':
            if out[-1] != B: out.append(B)
            continue
        w = piece.replace('NG', 'ING') if 'NG' in piece and 'ING' not in piece else piece   # GP transliteration writes ING as NG
        out.append(tok(len(w)))
    if out[-1] != B: out.append(B)
    return out


if __name__ == '__main__':
    mode = sys.argv[1]
    corp = load_corpus()
    if mode == 'calib':
        res = []
        nw = 2896
        for held in corp:
            m = Model([v for k, v in corp.items() if k != held])
            chs = chunks(corp[held], nw) or [corp[held]]
            for i, ch in enumerate(chs[:6]):
                for orient in ('fwd', 'rev'):
                    s = ch if orient == 'fwd' else ch[::-1]
                    st = stats(m, s, nshuf=300); st.update(text=held, chunk=i, orient=orient); res.append(st)
                    print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in st.items()}), flush=True)
        m = Model(list(corp.values()))
        lp1 = lp1_tokens()
        for orient in ('fwd', 'rev'):
            s = lp1 if orient == 'fwd' else lp1[::-1]
            st = stats(m, s, nshuf=1000); st.update(text='LP1', orient=orient); res.append(st)
            print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in st.items()}), flush=True)
        json.dump(res, open(ROOT + 'lp2-structure/results/t170_calib.json', 'w'), indent=1)
    elif mode == 'real':
        m = Model(list(corp.values()))
        s = lp2_tokens()
        st = stats(m, s, nshuf=1000); st.update(text='LP2')
        print(json.dumps(st, indent=1))
        json.dump(st, open(ROOT + 'lp2-structure/results/t170_real.json', 'w'), indent=1)
