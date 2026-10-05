"""Summarise: per real quote, library best vs its 20 decoys (10 permutations, 10 English windows); tail counts; top hits."""
import json, glob, collections, numpy as np
R = '/mnt/project-files/quote-scan/results/'; Q = json.load(open(R + 'queries.json'))
gut = [json.loads(l) for l in open('/home/claude/qs/gut.jsonl')]; ok = [g for g in gut if g['status'] == 'ok']
vic = [json.load(open(f)) for f in glob.glob('/home/claude/qs/vic/*.json')]
out = dict(gutenberg=dict(books=len(ok), words=sum(g['words'] for g in ok), missing=sum(g['status'] == 'missing' for g in gut)),
           victorian=dict(files=len(vic), snippets=sum(v['snippets'] for v in vic), words=sum(v['words'] for v in vic)), quotes={})
def lib_stats(name):
    gb = [g['best'][name][0] for g in ok if name in g['best']]; vb = [v['best'].get(name, 0) for v in vic]
    c = collections.Counter(gb)
    return max(gb), max(vb), c
for d in Q:
    if d['kind'] != 'real': continue
    n = d['name']; m = len(d['q']); gmax, vmax, gc = lib_stats(n)
    dec = {k: lib_stats('%s_%s%d' % (n, k, i)) for k in ('perm', 'eng') for i in range(10)} if False else None
    dg = []; dv = []; dtail = []
    for k in ('perm', 'eng'):
        for i in range(10):
            a, b, c = lib_stats('%s_%s%d' % (n, k, i)); dg.append(a); dv.append(b); dtail.append(sum(v for s, v in c.items() if s >= gmax))
    tail_real = sum(v for s, v in gc.items() if s >= gmax)
    out['quotes'][n] = dict(m=m, gut_best=gmax, gut_books_at_best=tail_real, gut_decoy_best=sorted(dg), vic_best=vmax, vic_decoy_best=sorted(dv),
                            P_gut=(1 + sum(x >= gmax for x in dg)) / 21, P_vic=(1 + sum(x >= vmax for x in dv)) / 21,
                            gut_hits=[(g['repo'], h['score'], h['tag'], h['text']) for g in ok for h in g.get('hits', []) if h['q'] == n][:40],
                            vic_hits=[(h['score'], h['line'][1][:60], h['line'][5], h['line'][6]) for v in vic for h in v['hits'] if h['q'] == n and h['score'] >= gmax][:40])
ctl = {}
for d in Q:
    if d['kind'] == 'ctl':
        found = [(g['repo'], g['best'][d['name']][0]) for g in ok if g['best'].get(d['name'], [0])[0] == len(d['q'])]
        ctl[d['name']] = dict(m=len(d['q']), exact_found_in=found[:8])
out['controls'] = ctl
json.dump(out, open(R + 'summary.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'quotes'}, indent=1))
for n, s in out['quotes'].items():
    print(n, 'm', s['m'], 'GUT best', s['gut_best'], 'books', s['gut_books_at_best'], 'decoys', s['gut_decoy_best'], 'P', round(s['P_gut'], 3),
          '| VIC best', s['vic_best'], 'decoys', s['vic_decoy_best'], 'P', round(s['P_vic'], 3))
