"""T183 (2026-10-02): LP2 red headings read as section titles / picture topics -> cribs for 48-bit LCG state recovery (T142 lattice:
Perl/C drand48 and Java nextDouble, any seed, any start, 3 signs, coin models, 0-2 redraw events inside the crib).
Usage: python3 t183.py build | time | controls | real"""
import sys, os, re, json, glob, random, itertools, time, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/directions/scripts')
import t144_partB_cribs as P                      # cached-basis 256-bit Babai solve()
T = P.T; B = P.B
OUT = '/mnt/project-files/image-key/t183/'
HEAD = {  # stream index: (page, run-length pattern, picture topic)
    0: (15, [8, 5], 'cross'), 729: (18, [2, 11, 3], 'spiral'), 1541: (21, [4, 1, 4, 2], 'spiral'), 1860: (22, [2, 4, 3, 2, 3], 'spiral dots'),
    1874: (23, [4, 8], 'tree'), 3612: (30, [4, 2, 5], 'grid infinity'), 5506: (38, [2, 6, 3, 5], 'dots'), 6527: (42, [3, 12, 4], 'wing'),
    12597: (68, [5, 4, 4, 11, 2, 3, 2, 6, 5, 5, 2, 2], 'vine cicada')}
TITLES = ['A WARNING', 'WELCOME', 'SOME WISDOM', 'AN INSTRUCTION', 'A KOAN', 'THE LOSS OF DIVINITY', 'KNOW THIS', 'AN END', 'PARABLE', 'CONSUMPTION',
          'PRESERVATION', 'ADHERENCE', 'INTUS', 'CHAPTER ONE', 'CHAPTER TWO', 'LIBER PRIMUS', 'WIDSOM']
STAGE = """DEATH DEAD DIE DYING LIFE LIVING BIRTH REBIRTH BODY SOUL SPIRIT MIND SELF EGO CROSS CROSSES CRUCIFIX TREE TREES ROOT ROOTS VINE VINES
SPIRAL WING WINGS CORPSE SHROUD GRAVE TOMB BURIAL EARTH DUST ASHES SEED SHELL HUSK SKIN INSTAR NYMPH MAYFLY CICADA INSECT EMERGENCE EMERGE
CIRCUMFERENCE CIRCUMFERENCES DIVINITY PRIMALITY TRUTH WISDOM KNOWLEDGE LIGHT DARKNESS VOID NOTHING NOTHINGNESS INFINITY ETERNITY ETERNAL END
BEGINNING JOURNEY PATH WAY ROAD PILGRIM PILGRIMAGE DESCENT ASCENT RETURN SURFACE WITHIN WITHOUT INSIDE OUTSIDE DEEP DEPTH UNDERWORLD SLEEP DREAM
AWAKENING ENLIGHTENMENT CONSCIOUSNESS ILLUSION ILLUSIONS REALITY DECEPTION SHADOW SHADOWS MIRROR REFLECTION SILENCE STILLNESS MEDITATION
SACRIFICE SUFFERING STRUGGLE CERTAINTY INNOCENCE LESSON LESSONS INSTRUCTIONS WARNINGS KOANS PARABLES MASTER STUDENT TEACHER QUESTION ANSWER
SECRET SECRETS MYSTERY MYSTERIES SACRED HOLY PRIMES TOTIENT NUMBERS WORDS SIGNS SYMBOLS DOTS FIVE THREE SEVEN SEASONS WINTER SPRING DOOR GATE
KEY KEYS ANCIENT TABLET WEDGE CUNEIFORM BABYLON MOTHER FATHER CHILD GOD GODS DIVINE HUMAN BEING BEINGS NATURE TIME SPACE MATTER ENERGY
TRANSFORMATION METAMORPHOSIS RESURRECTION CRUCIFIXION ASCENSION INITIATION PURIFICATION ILLUMINATION REVELATION LIBERATION SALVATION
THE OF A AN AND TO IS IN ON BY FOR WITH FROM OUR YOUR MY ALL BE IT AS AT ARE WE YOU I"""
def runes(ph): return B.letters_runes(ph.replace(' ', ''))
def shape(ws): return [len(B.letters_runes(w)) for w in ws]
def build():
    secs = json.load(open('/mnt/project-files/decryption-schema/results/sections.json'))
    V = set(STAGE.split())
    for s in secs: V |= set(re.findall(r"[A-Z]+", s['plaintext'].upper()))
    for t in TITLES: V |= set(t.split())
    byL = collections.defaultdict(set)
    for w in V: byL[len(B.letters_runes(w))].add(w)
    # corpus n-grams (solved LP, 8 sacred sources, hand stage phrases from T182) for multi-slot shapes, any word order (T170)
    texts = [s['plaintext'] for s in secs] + [open(f, errors='ignore').read() for f in glob.glob('/mnt/project-files/directions/sources/*.txt') if 'clean' not in f]
    sys.path.insert(0, '/mnt/project-files/image-key/scripts'); import t182
    texts.append(' . '.join(t182.HAND.replace('\n', '').split('|')))
    toks = [re.findall(r"[A-Z]+", t.upper()) for t in texts]
    out = {}
    for at, (pg, pat, topic) in HEAD.items():
        n = min(13, sum(pat)); k = 0; acc = 0
        while acc < n: acc += pat[k]; k += 1
        slots = pat[:k]; C = set()
        for t in TITLES:                                              # LP1 titles in any order
            ws = t.split()
            for perm in set(itertools.permutations(ws)):
                if shape(perm)[:k - 1] == slots[:k - 1] and shape(perm)[k - 1] >= slots[k - 1] - 0 and len(perm) >= k and shape(perm)[:k] [:k-1] == slots[:k-1]:
                    if shape(perm)[:k] == slots[:k - 1] + [shape(perm)[k - 1]] and shape(perm)[k - 1] == slots[k - 1] or (k == len(pat) and shape(perm)[:k] == slots):
                        C.add(' '.join(perm[:k]))
        # vocabulary enumeration when small enough
        tot = 1
        for L in slots: tot *= max(1, len(byL[L]))
        if tot <= 100000:
            for combo in itertools.product(*[sorted(byL[L]) for L in slots]): C.add(' '.join(combo))
        # corpus n-grams of k words: in order, and every reorder of them (T170)
        for tk in toks:
            for i in range(len(tk) - k + 1):
                g = tk[i:i + k]
                if sorted(shape(g)) == sorted(slots):
                    for perm in set(itertools.permutations(g)):
                        if shape(perm) == slots: C.add(' '.join(perm))
        cr = {}
        for c in C:
            r = runes(c)[:n]
            if len(r) == n: cr[tuple(int(x) for x in r)] = c
        out[str(at)] = dict(page=pg, pattern=pat, topic=topic, n=n, slots=slots, vocab_product=tot, n_cribs=len(cr), cribs=[[c, list(r)] for r, c in cr.items()])
        print(at, pg, pat, 'n', n, 'slots', slots, 'vocab product', tot, 'cribs', len(cr), flush=True)
    json.dump(out, open(OUT + 'cribs.json', 'w'))
def recover(ct, at, crib):
    n = len(crib); found = []
    for gen, g in T.GENS.items():
        for mode in range(3):
            ks = [T.keyval(mode, int(ct[at + i]), crib[i]) for i in range(n)]
            for cm, (b, e) in g['models'].items():
                for ev, offs in T.patterns(b, e, n):
                    x = P.solve(gen, ks, offs)
                    if x is None: continue
                    dd = B.decode((g['map'], g['cf'], cm), mode, T.states(x), at, 300)
                    nm = sum(int(v) == c for v, c in zip(dd['plain'][:n], crib))
                    found.append(dict(gen=gen, mode=mode, cm=cm, events=list(ev), state=int(x), score=float(dd['score']), crib_match=nm, plain=B.lat(dd['plain'][:60])))
    found.sort(key=lambda h: -h['score'])
    return found
def _init(): B.setup(B.REAL)
def _job(item):
    at, txt, r = item; f = recover(B.REAL, at, r)
    return at, txt, len(f), [h for h in f if h['score'] > 0.0 and h['crib_match'] >= len(r) - 2], (f[0] if f else None)
def real(limit=None):
    C = json.load(open(OUT + 'cribs.json')); items = [(int(a), c, r) for a, d in C.items() for c, r in d['cribs']]
    if limit: random.Random(1).shuffle(items); items = items[:int(limit)]
    t = time.time(); res = collections.defaultdict(lambda: dict(n=0, consistent=0, best=-99.0, best_crib=None)); passed = []
    with Pool(4, initializer=_init) as pool:
        for k, (at, txt, nc, ps, top) in enumerate(pool.imap_unordered(_job, items, chunksize=16)):
            R = res[at]; R['n'] += 1; R['consistent'] += nc
            if top and top['score'] > R['best']: R['best'] = top['score']; R['best_crib'] = txt
            passed += [dict(h, crib=txt, at=at) for h in ps]
            if k % 2000 == 0: print('  %d/%d %.0fs passed %d' % (k, len(items), time.time() - t, len(passed)), flush=True)
    sec = time.time() - t
    json.dump(dict(per_heading=res, passed=passed, n_items=len(items), seconds=sec), open(OUT + ('real.json' if not limit else 'timing.json'), 'w'), indent=1, default=str)
    for at, R in sorted(res.items()): print(at, HEAD[at][:2], R)
    print('items %d passed %d %.0fs' % (len(items), len(passed), sec))
def plant(rng, at, crib, gen, cm, mode, force):
    g = T.GENS[gen]; n = len(crib)
    for _ in range(5000):
        x0 = rng.randrange(T.M); W = T.states(x0); pl = B.plain_aligned(at, 300, rng).copy(); pl[:n] = crib
        ext = np.array([rng.random() for _ in range(320)])
        c, used = B.encrypt((g['map'], g['cf'], cm), mode, W, pl, 0.8, ext)
        cn, un = B.encrypt((g['map'], g['cf'], cm), mode, W, pl[:n], 0.8, ext)
        if any(int(c[i]) == int(c[i - 1]) for i in range(1, n)): continue
        if (un > g['models'][cm][0] * n) == force:
            ct = B.REAL.copy(); ct[at:at + 300] = c
            if at > 0: ct[at - 1] = (int(c[0]) + 1) % 29
            return ct, x0
    raise RuntimeError
def controls():
    C = json.load(open(OUT + 'cribs.json')); rng = random.Random(183); res = []
    for gen, g in T.GENS.items():
        for cm in g['models']:
            for force in (False, True):
                at = rng.choice([a for a in C if C[a]['n_cribs']]); txt, r = rng.choice(C[at]['cribs']); at = int(at); mode = rng.randrange(3)
                ct, x0 = plant(rng, at, r, gen, cm, mode, force); B.setup(ct); f = recover(ct, at, r); top = f[0] if f else None
                ok = bool(top and top['state'] == x0 and top['score'] > 0 and top['crib_match'] >= len(r) - 2)
                res.append(dict(gen=gen, cm=cm, force=force, at=at, crib=txt, n=len(r), passed=ok))
                print('CONTROL', gen, cm, force, at, len(r), txt, 'PASS' if ok else 'FAIL', top and round(top['score'], 3), flush=True)
    json.dump(res, open(OUT + 'controls.json', 'w'), indent=1); print('controls %d/%d' % (sum(r['passed'] for r in res), len(res)))
if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'build': build()
    elif a == 'time': real(limit=sys.argv[2])
    elif a == 'controls': controls()
    elif a == 'real': real()
