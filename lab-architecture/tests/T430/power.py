"""T430 power: can undoing the RIGHT shuffle be recognised from word lengths alone? Trigram/4-gram on rune-length tokens, no boundaries."""
import sys, re, json, time, numpy as np
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import fplib as F
from bench import data
R = '/mnt/project-files/'
TX = {'sherlock': 'cipher-fingerprint/corpus/1661.txt', 'moby': 'cipher-fingerprint/corpus/2701.txt', 'pride': 'cipher-fingerprint/corpus/pp.txt',
      'emerson': 'directions/sources/extra_emerson_essays.txt', 'mabin': 'directions/sources/extra_mabinogion_guest_pg5160.txt',
      'kybalion': 'directions/sources/kybalion_pg14209_user_upload.txt', 'discordia': 'directions/sources/principia_discordia_javanicus.txt',
      'blake': 'directions/sources/extra_blake_marriage_heaven_hell_pg45315.txt', 'liberal': 'directions/sources/liber_al_vel_legis_sacredtexts.txt'}
CAP = 13; V = CAP + 1
def toks(words): return np.array([min(len(F.runes_of(w)), CAP) for w in words if F.runes_of(w)], dtype=np.int64)
def words_of(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw); raw = raw[m.end():] if m else raw
    m = re.search(r'\*\*\* ?END OF', raw); raw = raw[:m.start()] if m else raw
    return re.findall(r"[A-Za-z]+", raw.replace("'", '').replace('’', ''))
corp = {k: toks(words_of(open(R + v, errors='ignore').read())) for k, v in TX.items()}
secs = json.load(open(R + 'decryption-schema/results/sections.json'))
lp1 = toks([w for s in secs if s['id'] != 'anend' for w in re.findall(r'[A-Z]+', s['plaintext'])])
class M:
    def __init__(s, seqs, order):
        s.o = order; c = np.full((V,) * order, 0.3)
        for a in seqs:
            np.add.at(c, tuple(a[i:len(a) - order + 1 + i] for i in range(order)), 1)
        lo = [np.log(c.sum(axis=tuple(range(order - 1)))/c.sum())]  # unigram
        s.lp = np.log(c / c.sum(-1, keepdims=True)) * 0.8 + np.log(c.sum(axis=tuple(range(order - 1)), keepdims=False) / c.sum()) * 0.2
    def ll(s, A):  # A: (b, n) int
        return s.lp[tuple(A[:, i:A.shape[1] - s.o + 1 + i] for i in range(s.o))].mean(1)
def z_of(m, seq, rng, nperm=2000):
    real = m.ll(seq[None])[0]
    P = np.argsort(rng.random((nperm, len(seq))), 1); nul = m.ll(seq[P])
    return (real - nul.mean()) / nul.std()
rng = np.random.default_rng(426)
lp2 = np.array([min(x, CAP) for x in data.word_lengths_csv()]); s79 = lp2[1783:]
out = {'n_lp2': len(lp2), 'n_s7_9': len(s79)}
t0 = time.time()
for order in (3, 4):
    res = {}
    for held in corp:
        m = M([v for k, v in corp.items() if k != held], order)
        for n in (len(s79), len(lp2)):
            a = corp[held]; zs = []
            for st in rng.integers(0, len(a) - n, 4): zs.append(round(float(z_of(m, a[st:st + n], rng, 600)), 2))
            res.setdefault(n, {})[held] = zs
    mall = M(list(corp.values()), order)
    res['LP1_all_%d' % len(lp1)] = round(float(z_of(mall, lp1, rng)), 2)
    # null tail on LP2's own lengths (wrong shuffle undone = a random permutation)
    for nm, seq in (('s7_9', s79), ('book', lp2)):
        vals = []
        for _ in range(100):
            P = np.argsort(rng.random((2000, len(seq))), 1); vals.append(mall.ll(seq[P]))
        v = np.concatenate(vals); z = (v - v.mean()) / v.std()
        res['null_' + nm] = dict(n=len(v), max_z=round(float(z.max()), 2), over4=int((z > 4).sum()), over3=int((z > 3).sum()), skew=round(float(((z**3).mean())), 3))
        res['LP2_' + nm + '_as_printed_z'] = round(float((mall.ll(seq[None])[0] - v.mean()) / v.std()), 2)
    out['order%d' % order] = res
    print(order, json.dumps(res), round(time.time() - t0), flush=True)
json.dump(out, open('power.json', 'w'), indent=1, default=str)
