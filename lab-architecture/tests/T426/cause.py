# T426 step 5 (cause of the two hits not known before): rank shape in LP1 plaintext, doublets under LP1's real keys. Labelled follow-up, run after the counts.
import numpy as np, sys, t426 as A
R = np.random.default_rng(4261); LP1 = A.LP1; pl = [w['p'] for w in LP1]; sg = np.array([w['seg'] for w in LP1])
def prof(ws, keep, uniq=False):
    X = np.full((len(ws), 5), -1)
    for i, w in enumerate(ws): X[i, :min(5, len(w))] = w[:5]
    E = np.where(keep)[0]; o = []
    for z in range(1, 6):
        a, b = X[E[:-z]], X[E[z:]]; g = (E[z:] - E[:-z]) <= 5; good = (a >= 0) & (b >= 0) & g[:, None]
        if uniq: good &= np.array([ws[i] != ws[j] for i, j in zip(E[:-z], E[z:])])[:, None]
        o.append(((a == b) & good).sum() / max(1, good.sum()))
    return np.array(o) * 1000
ev = np.array([sum(w) % 2 == 0 for w in pl]); al = np.ones(len(pl), bool)
sh = lambda p: p[0] - p[1:4].mean()
for nm, k, u in (('even words', ev, 0), ('odd words', ~ev, 0), ('all words', al, 0), ('all, identical word pairs left out', al, 1)):
    o = prof(pl, k, u); idx = np.where(k)[0]; v = []
    for _ in range(1000):
        i = np.arange(len(pl)); i[idx] = R.permutation(idx); v.append(sh(prof([pl[j] for j in i], k, u)))
    print('%-36s same-place equality by order 1st..5th: %s | 1st minus 2nd-4th %+.0f | shuffles as low %d/1000' % (nm, o.round().astype(int), sh(o), (np.array(v) <= sh(o)).sum()))
print('by section (all words):', {int(s): prof([w for w, q in zip(pl, sg) if q == s], np.ones((sg == s).sum(), bool)).round().astype(int).tolist() for s in range(6)})
f = lambda s, k: np.concatenate([w[k] for w in LP1 if w['seg'] in s])
for nm, s in (('Vigenere pages (seg 1, 5)', (1, 5)), ('Atbash pages (seg 0, 3)', (0, 3)), ('plain pages', (2, 4, 6))):
    c, p = f(s, 'c'), f(s, 'p'); print(nm, 'doublets printed', (c[1:] == c[:-1]).sum(), 'plaintext', (p[1:] == p[:-1]).sum(), 'of', len(c) - 1, '| 1 in 29 would be %.0f, LP2 rate %.0f' % ((len(c) - 1) / 29, (len(c) - 1) * 86 / 12955), '| doubled plaintext runes', dict(zip(*[x.tolist() for x in np.unique(p[1:][p[1:] == p[:-1]], return_counts=True)])))
