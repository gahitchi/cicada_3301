"""T238: one key stream shared by every page / section, with a per-unit shift, under the skip rule (see prereg.md)."""
import sys, csv, json, os, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T238')
from multiprocessing import Pool
from bench import data, lm, warmth
from hmmfit import fit, head_gibbs
L2 = data.lp2(); C = L2.c.astype(np.int64); N = len(C)
RA = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] == 'False']
PAGE = np.array([int(r['page']) for r in RA]); assert len(PAGE) == N
def bounds(starts): starts = sorted(set(starts)); return [(s, e) for s, e in zip(starts, starts[1:] + [N])]
UNITS = {'U1_pages': bounds([0] + [i for i in range(1, N) if PAGE[i] != PAGE[i - 1]]),
         'U2_dropcaps': bounds([0] + list(np.flatnonzero(L2.dropcap))),
         'U3_clauses': bounds([0] + [i for i in range(1, N) if L2.clause[i] != L2.clause[i - 1]]),
         'U4_lines': bounds([0] + [i for i in range(1, N) if L2.line[i] != L2.line[i - 1]])}
W0 = {'U1_pages': 30, 'U2_dropcaps': 30, 'U3_clauses': 30, 'U4_lines': 15}
SEL = os.environ.get('UNITS_SEL', 'U1_pages,U2_dropcaps').split(',')
def depth_mask(units, depth=4):
    L = sorted((e - s for s, e in units), reverse=True); cut = L[depth - 1]; m = np.zeros(N, bool)
    for s, e in units: m[s:min(e, s + cut)] = True
    return m
MASK = {u: depth_mask(v) for u, v in UNITS.items()}
_f = np.bincount(lm.heldout_text(300000, np.random.default_rng(1)), minlength=29) + 1.0; PU = _f / _f.sum()
def skip_enc(p, key, last, rng):
    out = np.zeros(len(p), np.int64); j = 0
    for i, x in enumerate(p):
        while True:
            y = int((x + key[j]) % 29); j += 1
            if y != last or rng.random() > 0.8: break
        out[i] = y; last = y
    return out, last
def synth(rng, units):
    p = np.array(lm.heldout_text(N + 5, rng))[:N]; out = np.zeros(N, np.int64); last = -1
    for s, e in units:
        out[s:e], last = skip_enc(p[s:e], rng.integers(0, 29, 2 * (e - s) + 50), last, rng)
    return out
def planted(rng, units):
    p = np.array(lm.heldout_text(N + 5, rng))[:N]; out = np.zeros(N, np.int64); last = -1
    K = rng.integers(0, 29, 4000)
    for s, e in units:
        out[s:e], last = skip_enc(p[s:e], (K + rng.integers(0, 29)) % 29, last, rng)
    return out
def job(spec):
    kind, uname, sign, seed = spec; rng = np.random.default_rng(seed); units = UNITS[uname]
    c = C if kind == 'real' else synth(rng, units) if kind == 'null' else planted(rng, units)
    if sign == 'beau': c = (-c) % 29
    ll, p, R = fit(c, units, PU, rng, init=head_gibbs(c, units, PU, rng, W0=W0[uname]))
    m = warmth.meter(p[MASK[uname]]); a = warmth.meter(p)
    return dict(kind=kind, units=uname, sign=sign, seed=seed, ll=ll, f=m['f'], longest=m['longest'], llr=m['llr'], llr_all=a['llr'], f_all=a['f'])
if __name__ == '__main__':
    NN = int(os.environ.get('NNULL', 100)); NC = int(os.environ.get('NCTRL', 3))
    specs = [('control', u, 'vig', 23900 + k) for u in SEL for k in range(NC)]
    specs += [('real', u, s, 0) for u in SEL for s in ('vig', 'beau')]
    specs += [('null', u, 'vig', 24000 + k) for u in SEL for k in range(NN)]
    CK = os.environ.get('CKPT', '/mnt/project-files/lab-architecture/tests/T238/jobs_' + '_'.join(SEL) + '.jsonl')
    R = [json.loads(l) for l in open(CK)] if os.path.exists(CK) else []
    done = {(r['kind'], r['units'], r['sign'], r['seed']) for r in R}; todo = [s for s in specs if tuple(s) not in done]
    with Pool(4) as pool, open(CK, 'a') as fh:
        for r in pool.imap(job, todo): R.append(r); fh.write(json.dumps(r) + '\n'); fh.flush(); print(json.dumps(r), flush=True)
    summ = {}
    for u in SEL:
        nl = np.array([r['llr'] for r in R if r['kind'] == 'null' and r['units'] == u])
        if len(nl) == 0: continue
        for s in ('vig', 'beau'):
            r = [x for x in R if x['kind'] == 'real' and x['units'] == u and x['sign'] == s][0]
            summ[f'{u}_{s}'] = dict(real_llr=r['llr'], real_f=r['f'], longest=r['longest'], null_mean=float(nl.mean()), null_max=float(nl.max()), P=float(np.mean(nl >= r['llr'])))
        summ[f'{u}_controls'] = [dict(llr=x['llr'], f=x['f'], recovered=bool(x['llr'] > nl.max())) for x in R if x['kind'] == 'control' and x['units'] == u]
    json.dump(dict(rows=R, summary=summ), open(os.environ.get('OUT', '/mnt/project-files/lab-architecture/tests/T238/result.json'), 'w'), indent=1)
    print(json.dumps(summ, indent=1))
