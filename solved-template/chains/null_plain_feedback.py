"""Proper null for probe_plain_feedback.py: synthetic LP2s (flat key + skip rule at 0.81, same page layout).
The shuffled-head null of the probe destroyed LP2's doublet deficit, which by itself lifts the chain
k = running sum of plaintext (decode = first difference) above flat."""
import random, runpy, sys
src = open('/mnt/project-files/solved-template/chains/probe_plain_feedback.py').read()
src = src.split("rng = random.Random(1033)")[0]
ns = {}; exec(src, ns)
import json
out = {'page': [], 'run': []}
for seed in range(5):
    r = random.Random(seed); syn = []; prev = None
    for p, _ in ns['lp2']:
        x = r.randrange(29)
        while x == prev and r.random() < 0.81: x = r.randrange(29)
        syn.append((p, x)); prev = x
    ns['lp2'][:] = syn
    for mode, H in (('page', 30), ('run', 60)):
        U = ns['heads'](mode, H); best = 0
        for fn, f in ns['F'].items():
            for gn, g in ns['G'].items():
                for sgn in (1, -1):
                    for b in range(29):
                        best = max(best, ns['ioc'](sum((ns['dec'](u, f, g, sgn, b) for u in U), [])))
        out[mode].append(round(best, 4))
print(out)
json.dump(out, open('/mnt/project-files/solved-template/chains/null_plain_feedback.json', 'w'))
