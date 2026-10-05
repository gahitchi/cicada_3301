"""T236 whole-procedure null for the 27x27 '2z/3z totient fork' claim. See prereg.md."""
import sys, json, itertools, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T236')
from multiprocessing import Pool
from fractions import Fraction as Fr
from motifs import motifs, PHI
from bench import data
REAL = data.lp2().c[:729].reshape(27, 27).astype(int)
def gen(rng, n=729, s=0.8363):
    out = []; last = -1
    for _ in range(n):
        while True:
            v = int(rng.integers(0, 29))
            if v != last or rng.random() > s: break
        out.append(v); last = v
    return np.array(out).reshape(27, 27)
def undirected(G):
    R = motifs(G, 'c_mirror'); seen = {}; 
    for a, c, z, cen, cells in R:
        key = frozenset(cells)
        if key not in seen: seen[key] = (a, c, z, cen)
    return list(seen.values())
def stats(G):
    U = undirected(G); n2z3z = 0; ratios = []
    for a, c, z, cen in U:
        if z == 0: continue
        ra, rc = Fr(PHI[a], z), Fr(PHI[c], z)
        if (ra, rc) in ((2, 3), (3, 2)): n2z3z += 1
        ratios.append(((a, c), (ra, rc)))
    share = False; pairs = []
    for (ac1, r1), (ac2, r2) in itertools.combinations(ratios, 2):
        if set(ac1) == set(ac2): continue
        if r1 == r2 or r1 == r2[::-1]: share = True; pairs.append((r1, ac1, ac2))
    return dict(motifs=len(U), n2z3z=n2z3z, share=share, n_share_pairs=len(pairs), pairs=[(str(p[0][0]) + ',' + str(p[0][1]), p[1], p[2]) for p in pairs][:5])
def plant(seed):
    rng = np.random.default_rng(seed); G = gen(rng)
    # SOON-style: EA mirror at row 24 cols 9,14,19 (0-based), generators L-C-EA (step 3 left), L-I-EA (vertical step 5), L-EO-EA (step 6 left)
    for (r, c), v in {(24, 9): 28, (24, 14): 28, (24, 19): 28, (24, 3): 20, (24, 6): 5, (14, 14): 20, (19, 14): 10, (24, 7): 20, (24, 13): 12}.items(): G[r, c] = v
    # I-N motif: N mirror at col 3 rows 2,6,10; I-O-N (row 2, step 4 from col 11), I-R-N (row 6), I-G-N (row 10)
    for (r, c), v in {(2, 3): 9, (6, 3): 9, (10, 3): 9, (2, 11): 10, (2, 7): 3, (6, 11): 10, (6, 7): 4, (10, 11): 10, (10, 7): 6}.items(): G[r, c] = v
    s = stats(G); return s['n2z3z'] >= 2 and s['share']
def job(seed): s = stats(gen(np.random.default_rng(seed))); s.pop('pairs'); return s
if __name__ == '__main__':
    real = stats(REAL); print('real', real, flush=True)
    with Pool(4) as p:
        ctrl = p.map(plant, range(236000, 236020))
        R = p.map(job, range(237000, 238000), chunksize=10)
    share = np.array([r['share'] for r in R]); n23 = np.array([r['n2z3z'] for r in R]); nm = np.array([r['motifs'] for r in R])
    out = dict(real=real, controls_found=int(sum(ctrl)), n_maps=len(R), motifs_mean=float(nm.mean()), motifs_P_ge_real=float(np.mean(nm >= real['motifs'])),
               share_rate=float(share.mean()), n2z3z_ge1=float(np.mean(n23 >= 1)), n2z3z_ge2=float(np.mean(n23 >= 2)),
               verdict='LIVE' if share.mean() < 0.01 else 'CLOSED' if share.mean() > 0.05 else 'UNDECIDED')
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/T236/result.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
