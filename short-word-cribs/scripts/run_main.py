"""Real statistics + word-shuffle nulls for T100-T103. Usage: run_main.py FAMILY NNULL NPROC"""
import sys, json, random, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/short-word-cribs/scripts')
import swlib as L

FAM, NNULL, NPROC = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
OUT = '/mnt/project-files/short-word-cribs/results'
rows, DS, U = L.real_dataset(); PR = L.priors(rows)

def stats(ds):
    if FAM == 'T100':
        r = L.t100(ds, PR); r.update(L.t100(ds, PR, fskip=True)); r.pop('_pi', None); return r
    if FAM == 'T101': return L.t101(ds, PR)
    if FAM == 'T102': return L.t102(ds, PR)
    if FAM == 'T103': return L.t103(ds, PR)[0]
    if FAM == 'T100u':  # uniform random ciphertext null for T100
        return None

def job(seed):
    rng = random.Random(1000 + seed)
    return {k: float(v) for k, v in stats(L.shuffled(DS, rng)).items()}

def uniform_job(seed):
    rng = np.random.default_rng(seed); ds = dict(DS)
    ds['words'] = [dict(w, c=rng.integers(0, 29, w['L'])) for w in DS['words']]
    r = L.t100(ds, PR); r.update(L.t100(ds, PR, fskip=True)); r.pop('_pi', None)
    return {k: float(v) for k, v in r.items()}

if __name__ == '__main__':
    if FAM == 'T100u':
        with Pool(NPROC) as p: nulls = p.map(uniform_job, range(NNULL))
        json.dump(nulls, open(f'{OUT}/T100_uniform_nulls.json', 'w')); sys.exit()
    if FAM == 'T103':
        real, arg = L.t103(DS, PR)
    else:
        real = stats(DS); arg = None
        if FAM == 'T100':
            r = L.t100(DS, PR); json.dump(r['_pi'], open(f'{OUT}/T100_key_distribution_EM.json', 'w'), indent=1)
    real = {k: float(v) for k, v in real.items()}
    with Pool(NPROC) as p: nulls = p.map(job, range(NNULL), chunksize=1)
    keys = list(real)
    A = np.array([[n[k] for k in keys] for n in nulls]); mu, sd = A.mean(0), A.std(0) + 1e-9
    zr = (np.array([real[k] for k in keys]) - mu) / sd; zn = ((A - mu) / sd).max(1)
    per = {k: {'real': real[k], 'null_mean': float(mu[i]), 'null_sd': float(sd[i]), 'z': float(zr[i]),
               'P_single': float((1 + (A[:, i] >= real[k]).sum()) / (1 + len(nulls)))} for i, k in enumerate(keys)}
    best = keys[int(zr.argmax())]
    summary = {'family': FAM, 'n_null': len(nulls), 'max_z': float(zr.max()), 'best_variant': best,
               'best_params_T103': arg[best] if arg else None,
               'P_family': float((1 + (zn >= zr.max()).sum()) / (1 + len(nulls))), 'variants': per}
    json.dump(summary, open(f'{OUT}/{FAM}_result.json', 'w'), indent=1)
    json.dump(nulls, open(f'{OUT}/{FAM}_nulls.json', 'w'))
    print(FAM, 'max z %.2f (%s) P_family %.4f' % (summary['max_z'], best, summary['P_family']))
