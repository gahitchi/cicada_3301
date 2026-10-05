import re, sys, json, os, gzip, time, threading, urllib.request, numpy as np, importlib.util as u
from concurrent.futures import ThreadPoolExecutor
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
CAP = 20; MINW = 12; ROOT = '/mnt/project-files/'; HERE = ROOT + 'lab-architecture/tests/T266/'
SH = int(os.environ.get('SHARD', '0')); NSH = int(os.environ.get('NSHARD', '1'))
OUT = HERE + ('seqonly_%d.jsonl' if os.environ.get('ONLYSEQ') else 'books_%d.jsonl') % SH
L, cl = T.lp2(); L = np.minimum(L, CAP)
def bags_of(L, cl):
    return [L[cl == c] for c in range(cl.max() + 1)]
rng = np.random.default_rng(266)
TG = []   # (kind, id, n, bag)
for k, x in enumerate(bags_of(L, cl)):
    if len(x) >= MINW: TG.append(('lp2', k, len(x), np.bincount(x, minlength=CAP + 1)))
for d in range(20):
    for k, x in enumerate(bags_of(rng.permutation(L), cl)):
        if len(x) >= MINW: TG.append(('decoy%d' % d, k, len(x), np.bincount(x, minlength=CAP + 1)))
ctl = []
for name in ('mobydick2', 'pride', 'sherlock'):
    S = T.sentences(T.strip_pg(open(ROOT + T.TEXTS[name], errors='ignore').read()))
    S = [x for x in S if 15 <= len(x) <= 40]
    for j in rng.choice(len(S), 2, replace=False):
        x = np.minimum(np.array(S[j]), CAP); TG.append(('control_' + name, int(j), len(x), np.bincount(x, minlength=CAP + 1)))
SIZES = np.bincount(cl)
SEQ = [('lp2', SIZES)] + [('perm%d' % d, rng.permutation(SIZES)) for d in range(20)]
_md = [len(x) for x in T.sentences(T.strip_pg(open(ROOT + T.TEXTS['mobydick2'], errors='ignore').read()))]
SEQ.append(('control_mobydick_sizes', np.array(_md[3000:3168])))
json.dump([[n, [int(v) for v in a]] for n, a in SEQ], open(HERE + 'seq_targets.json', 'w'))
ONLYSEQ = bool(os.environ.get('ONLYSEQ'))
def _codes(x):
    x = np.minimum(np.asarray(x, np.int64), 255)
    return (x[:-3] << 24) | (x[1:-2] << 16) | (x[2:-1] << 8) | x[3:] if len(x) >= 4 else np.zeros(0, np.int64)
G4 = {}
for _ti, (_n, _A) in enumerate(SEQ):
    for _j, _c in enumerate(_codes(_A)): G4.setdefault(int(_c), []).append((_ti, _j))
G4KEYS = np.array(sorted(G4), np.int64)
def seq_runs(B):
    """Longest run (>= 4) of equal consecutive sizes between B and each SEQ target, via a 4-gram filter."""
    B = np.asarray(B, np.int64); cb = _codes(B); out = {}
    hit = np.flatnonzero(np.isin(cb, G4KEYS))
    for i in hit:
        for ti, j in G4[int(cb[i])]:
            A = SEQ[ti][1]
            if i > 0 and j > 0 and B[i - 1] == A[j - 1]: continue      # not the start of a run
            r = 4
            while i + r < len(B) and j + r < len(A) and B[i + r] == A[j + r]: r += 1
            if r > out.get(ti, (0,))[0]: out[ti] = (r, int(i), int(j))
    return out
BYN = {}
for i, (kd, k, n, b) in enumerate(TG): BYN.setdefault(n, []).append(i)
BAG = np.array([t[3] for t in TG])
json.dump([[t[0], t[1], t[2]] for t in TG], open(HERE + 'targets.json', 'w'))
done = set(); GBEST = {}
if os.path.exists(OUT):
    for l in open(OUT):
        try:
            r = json.loads(l); done.add(r['repo'])
            for k, v in r.get('best', {}).items():
                if int(k) not in GBEST or v[0] < GBEST[int(k)]: GBEST[int(k)] = v[0]
        except Exception: pass
repos = [json.loads(l)['repo'] for l in gzip.open(ROOT + 'warmth-signal/results/t247_library_scan.jsonl.gz', 'rt')]
repos = sorted(set(repos))
ok = {json.loads(l)['repo'] for l in gzip.open(ROOT + 'warmth-signal/results/t247_library_scan.jsonl.gz', 'rt') if '"ok"' in l}
repos = [r for r in repos if r in ok]
if os.environ.get('REPOLIST'): _keep = set(open(os.environ['REPOLIST']).read().split()); repos = [r for r in repos if r in _keep]
repos = repos[SH::NSH] if NSH > 1 else repos
import glob as _g
for _f in _g.glob(HERE + ('seqonly_*.jsonl' if os.environ.get('ONLYSEQ') else 'books_[0-9].jsonl')):
    for _l in open(_f):
        try: done.add(json.loads(_l)['repo'])
        except Exception: pass
repos = [r for r in repos if r not in done]
print('to do', len(repos), flush=True)
if os.environ.get('ONLY'): repos = [r for r in repos if r.endswith(tuple(os.environ['ONLY'].split(',')))]
lock = threading.Lock(); stats = dict(n=0, t0=time.time())
def fetch(repo):
    i = repo.rsplit('_', 1)[-1]
    for fn in (i + '.txt', i + '-0.txt', i + '-8.txt'):
        for attempt in range(3):
            try:
                with urllib.request.urlopen('https://raw.githubusercontent.com/GITenberg/%s/master/%s' % (repo, fn), timeout=40) as r:
                    return r.read().decode('utf-8', 'ignore')
            except urllib.error.HTTPError as e:
                if e.code == 404: break
                if e.code == 429: time.sleep(30)
                time.sleep(2 ** attempt)
            except Exception:
                time.sleep(2 ** attempt)
    return None
TOK = (('s', r"[A-Za-z]+"), ('j', r"[A-Za-z]+(?:-[A-Za-z]+)*"))
def work(repo):
    t = fetch(repo); rec = dict(repo=repo, best={}, seq={})
    if t is None: rec['status'] = 'missing'
    else:
        rec['status'] = 'ok'
        t = T.strip_pg(t).replace("'", '').replace('’', '').replace('‘', '')
        best = {}
        for seg, pat in (('S', r'[.!?]+'), ('C', r'[.!?;:]+')):
            parts = re.split(pat, t)
            for tk, wp in TOK:
                sizes = np.array([len(re.findall(wp, p)) for p in parts]); sizes = sizes[sizes > 0]
                for ti, (r_, i_, j_) in seq_runs(sizes).items():
                    name = SEQ[ti][0]
                    if r_ > rec['seq'].get(name, [0])[0]: rec['seq'][name] = [r_, seg + tk, i_, j_]
                if ONLYSEQ: continue
                rows = {}
                for pi, p in enumerate(parts):
                    ws = re.findall(wp, p); n = len(ws)
                    if n in BYN: rows.setdefault(n, []).append((pi, np.bincount(np.minimum([len(w.replace('-', '')) for w in ws], CAP), minlength=CAP + 1)))
                for n, lst in rows.items():
                    B = np.array([b for _, b in lst]); idx = BYN[n]
                    D = np.abs(B[:, None, :] - BAG[idx][None, :, :]).sum(2)   # sentences x targets
                    am = D.argmin(0)
                    for j, ti in enumerate(idx):
                        d = int(D[am[j], j])
                        if d <= 6 and (ti not in best or d < best[ti][0]): best[ti] = [d, seg + tk, int(lst[am[j]][0])]
        zeros = {}
        rec['zeros'] = {}
    with lock:
        if t is not None:
            imp = {}
            for k, v in best.items():
                if v[0] == 0: rec['zeros'][str(k)] = 1
                if k not in GBEST or v[0] < GBEST[k]: GBEST[k] = v[0]; imp[str(k)] = v
            rec['best'] = imp
        with open(OUT, 'a') as f: f.write(json.dumps(rec) + '\n')
        stats['n'] += 1
        if stats['n'] % 500 == 0: print(stats['n'], round(time.time() - stats['t0']), flush=True)
lim = int(sys.argv[1]) if len(sys.argv) > 1 else len(repos)
with ThreadPoolExecutor(int(os.environ.get('THREADS', '48'))) as ex: list(ex.map(work, repos[:lim]))
print('finished', stats, flush=True)
