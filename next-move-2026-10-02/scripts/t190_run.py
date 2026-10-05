import sys, json, time, numpy as np
from multiprocessing import Pool
import t190 as T
OUT = '/mnt/project-files/next-move-2026-10-02/results/'
S, CL = T.build()
NA, NB, NC = T.NOFF_A, T.NOFF_B, T.NOFF_C

def cell(args):
    name, s, M, c = args
    a = T.modeA(c, s, M, NA); b = T.modeB(c, s, M, NB); cc = T.modeC(c, s, M, NC)
    return name, {'A': a, 'B': b, 'C': cc}

def nulljob(args):
    M, seed, doC = args
    rng = np.random.default_rng(seed); s = rng.integers(0, M, T.NEED)
    r = {'A': T.modeA(T.C, s, M, NA)[0], 'B': T.modeB(T.C, s, M, NB)}
    if doC: r['C'] = T.modeC(T.C, s, M, NC)
    return M, r

def plants():
    rng = np.random.default_rng(190)
    jobs = []
    p = T.english(T.N, rng)
    jobs.append(('P1_S2_locked_A', S['S2_phi_p'], 29, T.encrypt(p, S['S2_phi_p'], 23457, rng, True)))
    jobs.append(('P2_S4_locked_A', S['S4_sigma_n'], 29, T.encrypt(T.english(T.N, rng), S['S4_sigma_n'], 777, rng, True, sign=-1)))
    pa = T.english(T.N, rng, anagram=True, subst=True)
    jobs.append(('P3_S2_anagram_subst_locked', S['S2_phi_p'], 29, T.encrypt(pa, S['S2_phi_p'], 5000, rng, True)))
    # P4: locked restart at section 4 start only (other sections random cipher) -> mode B
    c = rng.integers(0, 29, T.N); a, b = T.SECS[3]
    seg = T.encrypt(T.english(T.N, rng), S['S1_primes'], 321, rng, True)[:b - a]; c[a:b] = seg
    jobs.append(('P4_S1_locked_section_B', S['S1_primes'], 29, c))
    jobs.append(('P5_S2_redraw_cont_C', S['S2_phi_p'], 29, T.encrypt(T.english(T.N, rng), S['S2_phi_p'], 5, rng, False)))
    c = rng.integers(0, 29, T.N); a, b = T.SECS[2]
    c[a:b] = T.encrypt(T.english(T.N, rng), S['S11_d10_pi'] if False else S['S4_sigma_n'], 9, rng, False)[:b - a]
    jobs.append(('P6_S4_redraw_section_C', S['S4_sigma_n'], 29, c))
    return jobs

if __name__ == '__main__':
    what = sys.argv[1]; t0 = time.time()
    with Pool(4) as pool:
        if what == 'plants':
            res = dict(pool.map(cell, plants()))
        elif what == 'nulls':
            jobs = [(M, 1000 * M + i, i < 20) for M in (29, 10) for i in range(100)]
            res = pool.map(nulljob, jobs)
        elif what == 'real':
            res = dict(pool.map(cell, [(k, v, T.alph(k), T.C) for k, v in S.items()]))
    json.dump(res, open(OUT + f't190_{what}.json', 'w'))
    print(what, 'done', round(time.time() - t0), 's')
