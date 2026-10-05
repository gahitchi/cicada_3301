"""T208 runner: python3 test.py control | run [procs] | finish"""
import sys, os, json, time, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T208'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T206')
from multiprocessing import Pool
import t208lib as H, t206lib as H6
from bench import data, lm, run
OUT = '/mnt/project-files/lab-architecture/tests/T208/results/'
L2 = data.lp2(); C = np.ascontiguousarray(L2.c, dtype=np.int32)
import csv
RR = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part'] == 'LP2' and r['kind'] == 'rune' and r['solved'] == 'False']
STARTS = [0] + [i for i, r in enumerate(RR) if r['dropcap'] == 'True' and i > 0]
SIGNS = ('vig', 'beau', 'varb'); BAR, LOG = 30.0, 25.0; W = 80
SEEDS = H.seeds()

def sweep(seeds, ct=C, starts=STARTS):
    best = (-1, None); logged = []
    sl = {s: np.ascontiguousarray(ct[s:s + W], dtype=np.int32) for s in starts}
    for sd in seeds:
        for alg in H.HASHES:
            for mode in H.MODES:
                d = H.hexstream(sd, alg, mode)
                for rule in H.RULES:
                    K, A = H.tables(d, rule)
                    for sg in SIGNS:
                        for st in starts:
                            sc, ei, ej = H.score0(sl[st], K, A, sg)
                            if sc > best[0]: best = (sc, [sd[:80], alg, mode, rule, sg, st, ei, ej])
                            if sc >= LOG: logged.append([sc, sd[:200], alg, mode, rule, sg, st, ei, ej])
    return best, logged

def chunk(i, size=200):
    fn = OUT + 'chunk_%04d.json' % i
    if os.path.exists(fn): return json.load(open(fn))
    t = time.time(); best, logged = sweep(SEEDS[i * size:(i + 1) * size])
    o = dict(i=i, best=best, logged=logged, secs=round(time.time() - t)); json.dump(o, open(fn + '.tmp', 'w')); os.replace(fn + '.tmp', fn)
    print('chunk', i, round(best[0], 1), best[1][1:6], o['secs'], 's', flush=True); return o

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'control':
        rng = np.random.default_rng(208); res = []
        for k in range(6):
            j = int(rng.integers(0, len(SEEDS) - 200)); sd = SEEDS[j + int(rng.integers(0, 200))]
            alg = H.HASHES[int(rng.integers(0, 4))]; md = H.MODES[int(rng.integers(0, 2))]; rule = list(H.RULES)[int(rng.integers(0, 4))]
            sg = SIGNS[int(rng.integers(0, 3))]; st = STARTS[int(rng.integers(0, len(STARTS)))]; keep = tuple(rng.choice(16, 3, replace=False).tolist())
            d = H.hexstream(sd, alg, md, nh=4000)
            pc, end = H6.program(lm.heldout_text(W + 20, rng), d, rule, 0, 0, sg, int(C[st - 1]) if st > 0 else None, keep=keep)
            ct = C.copy(); ct[st:st + len(pc)] = pc
            best, logged = sweep(SEEDS[j:j + 200], ct=ct, starts=STARTS)
            ok = best[0] >= BAR and best[1][0] == sd[:80] and best[1][1:6] == [alg, md, rule, sg, st]
            res.append(dict(seed=sd[:80], alg=alg, mode=md, rule=rule, sign=sg, start=st, keep=keep, found=best, passed=bool(ok)))
            print('CONTROL', k, alg, md, rule, sg, st, round(best[0], 1), 'PASS' if ok else 'FAIL', flush=True)
        json.dump(res, open(OUT + 'controls.json', 'w'), indent=1); print('controls %d/6' % sum(r['passed'] for r in res))
    elif mode == 'run':
        P = int(sys.argv[2]) if len(sys.argv) > 2 else 4; n = (len(SEEDS) + 199) // 200
        with Pool(P) as p: list(p.imap_unordered(chunk, range(n)))
        print('ALL DONE', flush=True)
    elif mode == 'finish':
        ch = [json.load(open(OUT + f)) for f in sorted(os.listdir(OUT)) if f.startswith('chunk_')]
        best = max(ch, key=lambda o: o['best'][0])['best']; logged = sorted([l for o in ch for l in o['logged']], key=lambda l: -l[0])
        ctrl = json.load(open(OUT + 'controls.json'))
        t = run.Test('T208', 'Hash chains of every book phrase as hex-digit key and coin (own assumption, completes T206)', thread='Architecting the research lab',
                     coverage={'key_class': ['crypto_stream'], 'key_material': ['solved_lp_text', 'cicada_strings_hints', 'small_integer_seed', 'lp_headings'],
                               'generator': ['hash_chain'], 'stream_start': ['page0', 'section_starts'], 'coin_model': ['same_generator_coin'], 'alphabet': ['gp_order'],
                               'plaintext': ['english_ordered', 'english_global_shuffle', 'english_local_reorder', 'decoy_breaks']},
                     instrument=['other'], null='fixed bar 30 on 80 runes (random hex streams: mean 9.1, sd 1.3, max 18.7 of 3,000; plant 37)',
                     range=f'{len(SEEDS)} seeds x 4 hashes x chain/counter x 4 hex rules x 3 signs x {len(STARTS)} starts (rune 0 + drop caps), nibble coin, any keep set',
                     question='Was LP2 keyed by a hash chain of a book phrase, read as hex digits, with the skip coin from the same digits?',
                     blind_spots=['seeds outside the T120 list', 'hexdigest-fed chains', 'other starts', 'secret alphabet'])
        for c in ctrl: t.control('%s %s %s %s start %d' % (c['alg'], c['mode'], c['rule'], c['sign'], c['start']), c['passed'])
        t.bar(best[0], BAR, label='best 80-rune score over the sweep', null_note='best ' + json.dumps(best[1])[:200])
        print(json.dumps(t.finish(notes='%d alignments >= %.0f logged; top: %s' % (len(logged), LOG, json.dumps(logged[:3])[:600])), indent=1))
