"""T153 Cicada numbers as stride / modulus of the prime stream (see ../PREREG_T150-T151.md, T153).
usage: t153.py LIBDIR(with stride build of sgab) controls|real|null [procs]"""
import sys, os, json, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
what = sys.argv[2]; procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
sys.argv = [sys.argv[0], sys.argv[1], 'none']
import numpy as np
import t152 as T
F = T.F; gen = T.gen
RES = '/mnt/project-files/sacred-numbers/results/t153'; os.makedirs(RES, exist_ok=True)
P29 = T.PR % 29
STR = {}; STEP = {}
for s in (2, 3, 5, 7, 8, 11, 13, 17, 21, 29): STR['p/step%d' % s] = P29; STEP['p/step%d' % s] = s
for m in (107, 167, 229, 503, 509, 563, 569, 729, 761, 1031, 1229, 1259, 1729, 2131, 2819, 2999):
    STR['p mod %d' % m] = (T.PR[:60000] % m) % 29; STEP['p mod %d' % m] = 1
T.STREAMS = STR
def set_stream(name):
    if T._cur[0] != name: T.lib.set_p(T.I8(STR[name]), len(STR[name])); T.lib.set_step(STEP[name]); T._cur[0] = name
T.set_stream = set_stream
if what == 'controls':
    rng = random.Random(153); st = T.starts(); out = []; ok_all = True
    for sname, kind in (('p/step11', 'english'), ('p/step29', 'anagram'), ('p mod 761', 'substitution'), ('p mod 1729', 'latin')):
        s = rng.choice(st[1:-2]); o = rng.randrange(400, 19000); d = rng.choice([1, -1]); a = rng.randrange(29); mode = rng.randrange(3); gap = rng.choice([1, 2])
        S = STR[sname]; k = STEP[sname]; ct = F.REAL.copy()
        c = T.encrypt(T.plain(kind, 300, rng), int(ct[s - 1]), lambda t: (int(S[o + d * k * t]) + a) % 29, mode, gap, rng); ct[s:s + 300] = c
        best, res = T.search(ct, [s], [sname], tag='ctl ' + sname, procs=procs); top = res[0]
        same = top['o'] == o and top['dir'] == d and top['gap'] == gap and (top['mode'] == 1) == (mode == 1)
        ok = bool(same and top['z'] >= 12); ok_all &= ok
        print('CONTROL', sname, kind, dict(s=s, o=o, d=d, mode=mode, gap=gap), '| top', {x: top[x] for x in ('start', 'o', 'dir', 'mode', 'gap', 'z')}, 'PASS' if ok else 'FAIL', flush=True)
        out.append(dict(stream=sname, kind=kind, truth=dict(s=s, o=o, d=d, a=a, mode=mode, gap=gap), top={x: v for x, v in top.items() if x != 'pl'}, passed=ok))
    json.dump(out, open(RES + '/controls.json', 'w'), indent=1); print('ALL CONTROLS', 'PASS' if ok_all else 'FAIL')
if what in ('real', 'null', 'nullfull'):
    st = T.starts()
    if what == 'real': ct = F.REAL.copy()
    else:
        rng = random.Random(1531); ct = gen.make('F1 iid', F.plaintext(F.pool('holmes'), rng), rng, 0.8); st = st[::4] if what == 'null' else st   # nullfull: Amendment 4
    best, res = T.search(ct, st, list(STR), tag=what, procs=procs)
    json.dump(dict(stage1_best=best, best_z=res[0]['z'], top=[{x: v for x, v in r.items() if x != 'pl'} for r in res[:300]], top_pl=res[0]['pl']), open(RES + '/%s.json' % what, 'w'), indent=1)
    print(what, 'stage1 best %.3f' % best, 'best', {x: v for x, v in res[0].items() if x != 'pl'}, flush=True)
