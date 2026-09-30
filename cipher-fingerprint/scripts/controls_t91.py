"""T91 positive controls (pre-registered): holmes plaintext pseudo-real streams scored against every construction on pool pp."""
import json, random, zlib
import fplib as F, gen, analyse_t91 as A
mats = A.load('pp'); by = F.pool('holmes'); out = {}
for name in ('B3 periodic L=21', 'C2 totient', 'D1 plain autokey L=3', 'F3 in-word lag-5 key repeat r=0.6'):
    rng = random.Random(zlib.crc32(name.encode()) + 77)
    fp = F.features(gen.make(name, F.plaintext(by, rng), rng, mats[name]['q']))
    res = {n: A.judge(fp, d) for n, d in mats.items()}
    own = res[name]['verdict']; base = res['F1 iid']['verdict']
    surv = [n for n, v in res.items() if v['verdict'] != 'EXCLUDED']
    lag5 = [n for n, v in res.items() if v['lag5']]
    out[name] = dict(own=own, own_worst=res[name]['worst'], iid=base, iid_fails=res['F1 iid']['fails'][:5], not_excluded_by=surv, lag5_flag_by=lag5, in5=fp['in5'], x5=fp['x5'])
    print(name, '| own:', own, res[name]['worst'], '| F1 iid:', base, res['F1 iid']['fails'][:3], '| not excluded by', len(surv), surv[:12], '| lag5 flagged by', lag5)
json.dump(out, open(F.HERE + '/results/t91_controls.json', 'w'), indent=1)
