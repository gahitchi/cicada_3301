"""Lens probe: was a would-be doubled rune fixed by a deterministic LP1-style move
(shift c+-d, atbash 28-c, reversal) instead of a fresh key value? Key-free, seconds.
A fixed move leaves an excess of one difference (c[i]-c[i-1]) or one sum (c[i]+c[i-1]) mod 29.
Stream: cribs/cribs_lp2.json (12,956 LP2 runes, reading order); pairs taken inside words and across
breaks alike (T207: encryption runs straight across breaks)."""
import json, math, random
s = json.load(open('/mnt/project-files/cribs/cribs_lp2.json'))['stream']
n = len(s) - 1
diff = [0]*29; summ = [0]*29
for a, b in zip(s, s[1:]):
    diff[(b-a) % 29] += 1; summ[(a+b) % 29] += 1
# expected under redraw: diff 0 depleted, other 28 share the rest equally
rest = n - diff[0]; e = rest/28; sd = math.sqrt(e*(1-1/28))
print("pairs", n, " doublets", diff[0], "ratio", round(diff[0]/(n/29), 3))
print("difference d : count  z   (expected %.1f)" % e)
zs = {d: (diff[d]-e)/sd for d in range(1, 29)}
for d in sorted(zs, key=lambda d: -abs(zs[d]))[:6]: print("  d=%2d %4d %+.2f" % (d, diff[d], zs[d]))
# sums: uniform expectation n/29 (doublet depletion removes the even-sum share slightly; correct by simulation)
rng = random.Random(1); sims = []
freq = [s.count(v)/len(s) for v in range(29)]
for _ in range(200):
    c = [rng.randrange(29)]
    for _ in range(n):
        x = rng.randrange(29)
        while x == c[-1] and rng.random() < 0.81: x = rng.randrange(29)
        c.append(x)
    t = [0]*29
    for a, b in zip(c, c[1:]): t[(a+b) % 29] += 1
    sims.append(t)
mu = [sum(t[k] for t in sims)/200 for k in range(29)]
sdv = [math.sqrt(sum((t[k]-mu[k])**2 for t in sims)/199) for k in range(29)]
zsum = {k: (summ[k]-mu[k])/sdv[k] for k in range(29)}
print("sum k : count  z")
for k in sorted(zsum, key=lambda k: -abs(zsum[k]))[:4]: print("  k=%2d %4d %+.2f" % (k, summ[k], zsum[k]))
print("atbash fix (k=28):", summ[28], "z %+.2f" % zsum[28])
# size of the signal a fixed move would leave: ~0.81 of the 1/29 would-be doublets land on one cell
print("signal a deterministic fix would add to one cell: ~%d pairs (~%.0f sd)" % (0.81*n/29, 0.81*n/29/sd))
json.dump({"diff": diff, "sum": summ, "z_diff": zs, "z_sum": zsum}, open('/mnt/project-files/solved-template/lens-matrix/probe_collision_fix.json', 'w'))
