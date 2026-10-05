# T263 (exploratory): would a deterministic within-sentence word ordering (sorting) reproduce LP2's word-length signature?
# LP2: s1 adjacent length MI 0.0204, s4 sentence-final excess -0.244, s5 sentence-initial excess -0.054.
import sys, re, glob, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
sys.path.insert(0, '/mnt/project-files/lab-architecture'); from bench import gp
def sents(raw):
    raw = raw.replace("'", '').replace('’', '').replace('‘', ''); out = []
    for x in re.split(r'[.!?]+', raw):
        W = re.findall(r'[A-Za-z]+', x)
        if W: out.append([w.upper() for w in W])
    return out
files = [f for f in glob.glob(T.ROOT + 'warmth-signal/corpora_extra/*.txt') if not any(p in f for p in T.POETRY)] + [T.ROOT + v for v in T.TEXTS.values()]
S = []
for f in files: S += sents(T.strip_pg(open(f, errors='ignore').read()))
def gem(w): return sum(gp.PRIME[i] for i in gp.letters(w))
def val(w): return sum(gp.letters(w))
KEYS = {'ordered': None, 'alpha_up': lambda w: w, 'alpha_down': lambda w: tuple(-ord(ch) for ch in w), 'reverse_alpha_word': lambda w: w[::-1],
        'gematria_up': gem, 'gematria_mod29': lambda w: gem(w) % 29, 'value_mod29': lambda w: val(w) % 29, 'last_letter': lambda w: w[-1],
        'shuffle': 'shuffle'}
rng = np.random.default_rng(263); res = {}
for name, key in KEYS.items():
    vals = []
    for rep in range(40):
        i = int(rng.integers(0, len(S))); L = []; cl = []; k = 0
        while len(L) < 2896:
            s_ = S[i % len(S)]; i += 1
            if key == 'shuffle': s_ = [s_[j] for j in rng.permutation(len(s_))]
            elif key is not None: s_ = sorted(s_, key=key)
            L += [len(w) for w in s_]; cl += [k] * len(s_); k += 1
        st = T.stats(np.array(L[:2896]), np.array(cl[:2896])); vals.append([st[0], st[3], st[4]])
    v = np.array(vals); res[name] = dict(mean=[round(x, 3) for x in v.mean(0)], sd=[round(x, 3) for x in v.std(0)])
    print(name, res[name], flush=True)
lp2 = [0.0204, -0.244, -0.054]
for n, r in res.items():
    r['z_lp2'] = [round((a - m) / s, 2) for a, m, s in zip(lp2, r['mean'], r['sd'])]
json.dump(res, open('result.json', 'w'), indent=1); print(json.dumps({n: r['z_lp2'] for n, r in res.items()}))
