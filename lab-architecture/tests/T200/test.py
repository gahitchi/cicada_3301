"""T200 runner.  python3 test.py control | run [procs] | finish"""
import sys, os, json, time, random, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t200lib as X
from bench import lm, gp, run
T_AB, THR_AB, THR40, THR300 = 12, -3.6, -3.1, -3.0
CHUNK = 1 << 22; OUT = os.path.dirname(os.path.abspath(__file__)) + '/results/'

def stage2(hits):
    out = []
    for h in sorted(hits, key=lambda h: -h['score'])[:200]:
        sc, pl = X.decode(h['seed'], h['map'], h['mode'], n=300, want_plain=True)
        out.append(dict(h, score300=float(sc), plain=gp.lat(pl[:80])))
    return out

def job(lo):
    fn = OUT + 'chunk_%d.json' % lo
    if os.path.exists(fn): return json.load(open(fn))['best']
    t = time.time(); best, hits, alive = X.sweep(lo, lo + CHUNK, T_AB, THR_AB, THR40)
    s2 = stage2(hits)
    json.dump(dict(lo=lo, hi=lo + CHUNK, best40=best, alive12=alive, n_hits40=len(hits), best=max([h['score300'] for h in s2], default=-99),
                   hits=[h for h in s2 if h['score300'] >= THR300] or s2[:3], sec=round(time.time() - t)), open(fn + '.tmp', 'w'))
    os.replace(fn + '.tmp', fn); return max([h['score300'] for h in s2], default=-99)

def plain_text(kind, rng, n=300):
    ws = lm.corpus_words(lm.HELDOUT); a = int(rng.integers(0, len(ws) - 400)); ws = ws[a:a + 300]
    if kind == 'shuf': ws = list(rng.permutation(ws))
    s = []
    for w in ws: s += gp.letters(w)
    return np.array(s[:n], dtype=np.int8)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); mode = sys.argv[1]
    if mode == 'control':
        rng = np.random.default_rng(2000); res = []
        for i in range(24):
            s = int(rng.integers(1000, 2**32 - 1000)); m = i % 2; sg = (i // 2) % 3; kind = 'shuf' if i % 4 >= 2 else 'ord'
            p = plain_text(kind, rng); ct = X.REAL.copy(); ct[:300] = X.reference_encrypt(s, p, m, sg); X.set_ct(ct)
            best, hits, alive = X.sweep(s - 1000, s + 1000, T_AB, THR_AB, THR40)
            s2 = stage2(hits); top = s2[0] if s2 else None
            ok = bool(top and top['seed'] == s and top['map'] == m and top['mode'] == sg and top['score300'] >= THR300)
            res.append(dict(seed=s, map=m, mode=sg, kind=kind, top=top, n_hits=len(hits), passed=ok))
            print('CONTROL', i, s, m, sg, kind, '->', top and (top['seed'], top['map'], top['mode'], round(top['score300'], 3)), 'PASS' if ok else 'FAIL', flush=True)
        X.set_ct(X.REAL)
        json.dump(res, open(OUT + 'controls.json', 'w'), indent=1); print('controls %d/%d' % (sum(r['passed'] for r in res), len(res)))
    elif mode == 'run':
        jobs = list(range(0, 1 << 32, CHUNK)); t = time.time(); done = 0; best = -99
        with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
            for b in pool.imap_unordered(job, jobs):
                done += 1; best = max(best, b)
                if done % 16 == 0: print('done %d/%d best300 %.3f %ds' % (done, len(jobs), best, time.time() - t), flush=True)
        print('FINISHED best300 %.3f' % best, flush=True)
    elif mode == 'finish':
        ch = [json.load(open(OUT + f)) for f in sorted(os.listdir(OUT)) if f.startswith('chunk_')]
        assert len(ch) == 1024, len(ch)
        ctrl = json.load(open(OUT + 'controls.json'))
        t = run.Test('T200', 'Python 3 MT, all 32-bit seeds, coin drawn every loop test (cm3), page 0', thread='Architecting the research lab',
                     coverage={'plaintext': ['english_ordered', 'english_global_shuffle', 'decoy_breaks'], 'key_class': ['prng'], 'generator': ['py_mt'],
                               'key_material': ['small_integer_seed', 'clock_dates', 'full_seed_space'], 'stream_start': ['page0'],
                               'coin_model': ['same_generator_coin'], 'alphabet': ['gp_order']},
                     instrument=['english_trigram'], null='keyspace: best 300-rune score over all 2^32 x 6 programs vs fixed bar -3.0 (random max -3.53 per 1e5)',
                     range='integer seeds 0..2^32-1 (random.seed(n)), maps randrange/int(random()*29), signs 3, q 0.8, cm3 only, start rune 0',
                     blind_spots=['G1', 'G5'], overwrite=True)
        for r in ctrl: t.control('seed %d map %d sign %d %s' % (r['seed'], r['map'], r['mode'], r['kind']), r['passed'])
        best = max(c['best'] for c in ch)
        # gate: per-chunk best 300-rune scores form the keyspace null; the real question is any decode above the bar
        t.bar(best, THR300, label='best 300-rune decode over all 2^32 seeds x 6 programs',
              null_note='bar from controls (true paths -2.2 to -2.4) and random tail; %d stage-1 survivors, best 40-rune %.3f' %
                        (sum(c['n_hits40'] for c in ch), max(c['best40'] for c in ch)))
        hits = [h for c in ch for h in c['hits'] if h.get('score300', -99) >= THR300]
        rec = t.finish(notes='%d decodes >= %.1f over 300 runes. cm1/cm2 not re-run here (decode3 audit 0.87-0.97 for most programs).' % (len(hits), THR300))
        print(json.dumps(rec, indent=1))
