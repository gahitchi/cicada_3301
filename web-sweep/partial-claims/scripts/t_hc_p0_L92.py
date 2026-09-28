"""Follow-up: LP2 p0 with key length 92 (Wulfic's IoC-ranked length) ranked above all 20 shuffles under the book-spelling English model.
Re-run with 100 shuffles (pre-stated: pass only if real beats all 100, P < 0.01). Also 100 shuffles for L=113 as a companion."""
import sys; sys.argv = [sys.argv[0], '0', 'english_digraph']
exec(open('t_periodic_hillclimb.py').read().split("P = pclib.lp2_pages()")[0])
import pclib, random, json, numpy as np
P = pclib.lp2_pages(); out = {}
for L in (92, 113):
    c = [v for v, _, _ in P[0]]; rng = random.Random(4242 + L)
    real = climb(c, L, rng); nulls = [climb(pclib.shuffled(c, rng), L, rng)[0] for _ in range(100)]
    out[L] = dict(real=float(real[0]), null_max=float(max(nulls)), null_mean=float(np.mean(nulls)), rank=int(sum(x >= real[0] for x in nulls)), n=100, sample=pclib.lat(real[2][:120]))
    print(L, out[L]); sys.stdout.flush()
json.dump(out, open('../results/t_hc_p0_L92.json', 'w'), indent=1)
