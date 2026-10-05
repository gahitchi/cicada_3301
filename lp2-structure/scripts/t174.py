import numpy as np, json, re, random, sys
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/lp2-structure/scripts')
import t173
D = '/mnt/project-files/directions/sources/'
CAP = 13
SRC = {'thomas': 'gospel_of_thomas_lambdin_clean.txt', 'discordia': 'principia_discordia_javanicus.txt', 'liberal': 'liber_al_vel_legis_sacredtexts.txt',
       'emerald': 'emerald_tablet_newton_and_latin12c_sacredtexts.txt', 'blake': 'extra_blake_marriage_heaven_hell_pg45315.txt',
       'mabinogion': 'extra_mabinogion_guest_pg5160.txt', 'emerson': 'extra_emerson_essays.txt', 'kybalion': 'kybalion_pg14209_user_upload.txt'}
def words(path): return [len(w) for w in re.findall(r'[A-Za-z]+', re.sub(r"[’'`]", '', open(path, encoding='utf-8', errors='ignore').read()))]
def src_lengths():
    out = {k: np.minimum(words(D + v), CAP) for k, v in SRC.items()}
    for k, f in (('hermeticum', 'corpus_hermeticum_mead_lengths.json'), ('book_of_lies', 'book_of_lies_lengths.json')):
        out[k] = np.minimum(np.array([int(ch, 36) for ch in json.load(open(D + f))['letter']]), CAP)
    return out
def cum(a):
    oh = np.zeros((len(a) + 1, CAP + 1), np.int32); oh[np.arange(1, len(a) + 1), a] = 1; return np.cumsum(oh, 0)
SL = src_lengths(); CUM = {k: cum(v) for k, v in SL.items()}
def best(clause, k):
    n = len(clause); c = np.bincount(np.minimum(clause, CAP), minlength=CAP + 1); C = CUM[k]
    if C.shape[0] <= n: return 0
    win = C[n:] - C[:-n]; return int(np.minimum(win, c).sum(1).max())
def count(clauses):
    return {k: sum(best(c, k) >= len(c) - 1 for c in clauses) for k in SL}
NULLTXT = []
for f in ('/mnt/project-files/cipher-fingerprint/corpus/1661.txt', '/mnt/project-files/cipher-fingerprint/corpus/pp.txt'): NULLTXT += words(f)
def null_draw(args):
    seed, sizes = args; r = random.Random(seed)
    cl = []
    for n in sizes:
        i = r.randrange(len(NULLTXT) - n); cl.append(np.array(r.sample(NULLTXT[i:i + n], n)))
    return count(cl)
if __name__ == '__main__':
    lp = [np.array(c) for p in t173.units_lp2() for c in p if len(c) >= 8]
    sizes = [len(c) for c in lp]
    real = count(lp)
    # controls: three source passages, shuffled, added as clauses
    r = random.Random(3); ctl = []
    for k, n in (('kybalion', 14), ('emerson', 18), ('liberal', 25)):
        i = r.randrange(len(SL[k]) - n); ctl.append((k, n, int(best(np.array(r.sample(list(SL[k][i:i + n]), n)), k))))
    with Pool(4) as pool: nulls = pool.map(null_draw, [(s, sizes) for s in range(100)])
    res = {'n_clauses': len(lp), 'controls': ctl, 'real': real, 'null_mean': {k: float(np.mean([x[k] for x in nulls])) for k in SL},
           'P': {k: float((1 + sum(x[k] >= real[k] for x in nulls)) / 101) for k in SL},
           'z': {k: float((real[k] - np.mean([x[k] for x in nulls])) / (np.std([x[k] for x in nulls]) + 1e-9)) for k in SL}}
    print(json.dumps(res, indent=1))
    json.dump(res, open('/mnt/project-files/lp2-structure/results/t174.json', 'w'), indent=1)
