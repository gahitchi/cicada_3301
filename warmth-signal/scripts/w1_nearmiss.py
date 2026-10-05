"""Which near misses can a warmth meter see? Planted LP2-sized cipher with the skip rule; four kinds of almost-right guess."""
import json, numpy as np
from w1_meter import meter, old_score, M
from bench import lm, cipher
rng = np.random.default_rng(243); N = 12956
p = lm.heldout_text(N, rng)
# true construction: generator floats -> key, skip rule with an independent coin q = 0.8
def gen(seed, n): return np.random.default_rng(seed).random(n)
u = gen(3301, 2 * N); src = cipher.KeySource(draws=u)
c, used, ev = cipher.encrypt(p, src, coin='independent', q=0.8, sign='vig', rng=np.random.default_rng(1))
rows = []
def rec(name, d, note):
    m = meter(d); rows.append(dict(case=name, f=round(m['f'], 3), longest=m['longest'], llr=round(m['llr'], 1), old=round(old_score(d), 3), note=note))
    print('%-46s f %.3f  longest %5d  LLR %9.1f  old %.3f  %s' % (name, m['f'], m['longest'], m['llr'], old_score(d), note), flush=True)
k = src.k
# 1. exact key, but decoded ignoring the skip rule (wrong idea of the coin): right until the first discard, then shifted
rec('right key, skip rule ignored', (c - k[:N]) % M, 'drifts at each discard')
# 2. exact key with the right rule: reference
rec('right key, right rule (Viterbi)', cipher.decrypt(c, src, coin='independent', q=0.8, sign='vig', beam=16)['p'], 'reference')
# 3. right generator, seed off by one
rec('right generator, seed 3302 instead of 3301', (c - np.floor(gen(3302, N) * M).astype(int)) % M, 'no gradient in seed space')
# 4. right key floats, wrong key map: floor(29u) vs round(28u)
rec('right floats, key map round(28u) not floor(29u)', (c - np.round(u[:N] * 28).astype(int)) % M, 'maps agree on some values')
# 5. right key, plaintext under a partly wrong secret alphabet (k of 29 letters placed right)
q = cipher.decrypt(c, src, coin='independent', q=0.8, sign='vig', beam=16)['p']
for right_letters in (0, 10, 20, 26, 29):
    perm = np.arange(M); wrong = rng.permutation(M)[: M - right_letters]
    if len(wrong) > 1: perm[wrong] = np.roll(perm[wrong], 1)
    rec('right key, alphabet order %d/29 letters right' % right_letters, perm[q], 'hill-climbable')
# 6. one page right, rest wrong
d = rng.integers(0, M, N); d[5000:5240] = q[5000:5240]; rec('key right on one page only (240 runes)', d, 'local stretch')
json.dump(rows, open('../results/w1_nearmiss.json', 'w'), indent=1)
