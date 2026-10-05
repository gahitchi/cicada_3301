"""T180a: drawing words, motif sequence and drawing numbers as seeds for the T120 generators and T130 crypto streams (engines unchanged).
Usage: python3 t180a.py build | t120 | t130 | controls"""
import sys, os, json, re, random, numpy as np
from PIL import Image
from scipy import ndimage as nd
from multiprocessing import Pool
OUT = '/mnt/project-files/image-key/'
sys.path.insert(0, '/mnt/project-files/cicada-puzzles/scripts'); import gp as G
D = '/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
WORDS = """CROSS CROSSES|TWO CROSSES|THREE CROSSES|DOUBLE CROSS|ORTHODOX CROSS|PATRIARCHAL CROSS|RUSSIAN CROSS|CROSS OF LORRAINE|SLAVONIC CROSS|CRUCIFIX|CRUCIFIXION|
GOLGOTHA|CALVARY|FALLEN CROSS|TREE|TREES|TWO TREES|DEAD TREE|DEAD TREES|BARE TREE|WINTER TREE|TREE OF LIFE|TREE OF KNOWLEDGE|WORLD TREE|YGGDRASIL|ROOTS|ROOT|
VINE|VINES|SPIRAL|SPIRALS|SCROLL|SCROLLS|FERN|FIDDLEHEAD|TENDRIL|MAYFLY|MAYFLIES|EPHEMERA|EPHEMERAL|EPHEMEROPTERA|MOSQUITO|MOSQUITOES|CRANE FLY|CRANEFLY|GNAT|
DRAGONFLY|INSECT|INSECTS|CICADA|CICADAS|DUNDUBIA|DUNDUBIA SPLENDIDA|MAGICICADA|CICADA WING|WING|WINGS|CORPSE|BODY|DEAD BODY|DEAD MAN|THE DEAD|SHROUD|SHROUDED|
BURIAL|TOMB|GRAVE|LYING MAN|SLEEPER|INFINITY|LEMNISCATE|OUROBOROS|MOBIUS|EIGHT|CUNEIFORM|BABYLONIAN|SUMERIAN|FIVE DOTS|FIVEDOTS|THREE DOTS|DOTS|THEREFORE|
ILLUMINATION|NYMPH|EXUVIA|METAMORPHOSIS|RESURRECTION|DEATH|REBIRTH|LIFE|GROWTH|SEED|BRANCH|BRANCHES|LEAF|LEAVES|CROSS AND CORPSE|THE CROSS|THE TREE|
THE MAYFLY|THE CICADA|THE WING|THE CORPSE|THE VINE|IMAGES|DRAWINGS|PICTURES|ART|ARTWORK|ILLUSTRATIONS|FIGURES|SYMBOLS"""
MOTIF_SEQ = ['CROSS', 'SPIRAL', 'TREE', 'MAYFLY', 'INFINITY', 'CROSS', 'CORPSE', 'DOTS', 'MOSQUITO', 'WING', 'TREE', 'CUNEIFORM', 'VINE', 'CICADA']
MOTIF_PAGES_IMG = [17, 20, 25, 31, 32, 39, 39, 40, 41, 44, 49, 50, 57, 70]
def forms(s): return {s, s.lower(), s.title(), s[:1] + s[1:].lower(), s.replace(' ', ''), s.replace(' ', '').lower()}
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]; L2I = {l: i for i, l in enumerate(LAT)}
def rune_str(s):
    out = []
    for w in s.split():
        rs = ['IA' if r == 'IO' else ('NG' if r == 'ING' else r) for r in G.runes(w)]
        out.append(''.join(RUNES[L2I[r]] for r in rs if r in L2I))
    return '•'.join(out)
def dots(img):
    a = np.asarray(Image.open(D + '%02d.jpg' % img).convert('L')) < 128
    lab, n = nd.label(a); out = []
    for i, sl in enumerate(nd.find_objects(lab)):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if 55 <= h <= 85 and 55 <= w <= 85 and (lab[sl] == i + 1).sum() > 0.6 * h * w:
            cy, cx = nd.center_of_mass(lab[sl] == i + 1); out.append((round(sl[1].start + cx), round(sl[0].start + cy)))
    return out
def build():
    phr = [w.strip() for w in WORDS.replace('\n', '').split('|') if w.strip()]
    seq = [' '.join(MOTIF_SEQ), ''.join(MOTIF_SEQ), ' '.join(dict.fromkeys(MOTIF_SEQ)), ''.join(dict.fromkeys(MOTIF_SEQ)), ', '.join(MOTIF_SEQ)]
    strings = {}
    for p in phr + seq:
        for f in forms(p): strings[f] = 'drawing-word'
        strings[rune_str(p)] = 'drawing-word-runes'
    lp2 = [i - 17 for i in MOTIF_PAGES_IMG]
    for L in (MOTIF_PAGES_IMG, lp2, sorted(set(MOTIF_PAGES_IMG)), sorted(set(lp2))):
        for sep in (',', ' ', '', '-'): strings[sep.join(map(str, L))] = 'motif-pages'
    nums = {}
    def add(n, tag):
        n = int(n)
        if n >= 0: nums.setdefault(n, tag)
    for s in list(strings):
        if re.fullmatch(r'[A-Za-z ,]+', s): add(G.gp(s), 'gp-sum')
    for L in (MOTIF_PAGES_IMG, lp2, sorted(set(MOTIF_PAGES_IMG)), sorted(set(lp2))): add(int(''.join(map(str, L))), 'motif-pages-concat')
    counts = [2, 3, 9, 1, 2, 4, 5, 3, 8, 12, 14]          # crosses/page, bars per cross, bars on 17-19, corpse, trees/page, insects/page 41-43, dots, three-dots, lemniscate, insects 41-43, motif runs
    for c in counts: add(c, 'count')
    add(int(''.join(map(str, counts))), 'counts-concat')
    D5 = {}
    for img in (24, 40, 73):
        p = sorted(dots(img)); D5[img] = p
        for unit, f in (('px', 1), ('pt', 72 / 400)):
            q = [(round(x * f), round(y * f)) for x, y in p]
            flat = [v for xy in q for v in xy]
            add(int(''.join(map(str, flat))), 'dots%d-%s-concat' % (img, unit)); strings[','.join(map(str, flat))] = 'dots-coords'
            add(sum(flat), 'dots-sum'); [add(v, 'dot-coord') for v in flat]
    json.dump(dict(strings=strings, numbers={str(k): v for k, v in sorted(nums.items())}, dots=D5), open(OUT + 'results/t180a_seeds.json', 'w'), ensure_ascii=False, indent=0)
    old = json.load(open('/mnt/project-files/book-seeded-prng/results/seeds.json'))
    ns = [s for s in strings if s not in old['strings']]; nn = [n for n in nums if str(n) not in old['numbers']]
    print('strings', len(strings), 'new', len(ns), '| numbers', len(nums), 'new', len(nn), '| dots', {k: len(v) for k, v in D5.items()})
def seeds():
    d = json.load(open(OUT + 'results/t180a_seeds.json')); return list(d['strings']), [int(x) for x in d['numbers']]
def t120():
    sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts'); os.chdir('/mnt/project-files/book-seeded-prng/scripts')
    import run as R
    R.STRS, R.NUMS = seeds(); r = R.search(R.B.REAL); r['top'] = r['top'][:20]
    json.dump(r, open(OUT + 'results/t180a_t120_real.json', 'w'), indent=1)
    print('T120 engine: best %.3f candidates %d hits %d %ds' % (r['best'], r['n_candidates'], r['n_hits'], r['seconds']))
    if r['top']: print('top', r['top'][0])
_Z = []
def _init():
    sys.path.insert(0, '/mnt/project-files/cipher-design/scripts'); import cdz as Z; Z.setup(); _Z.append(Z)
def _one(s):
    b, bi, ns, h = _Z[0].sweep_key(s.encode()); return s, b, bi, h
def t130():
    S, N = seeds(); keys = list(dict.fromkeys(S + [str(n) for n in N]))
    with Pool(4, initializer=_init) as p: R = p.map(_one, keys, chunksize=8)
    b = max(R, key=lambda r: r[1]); bi = max(R, key=lambda r: r[2]); hits = [dict(h, key=r[0]) for r in R for h in r[3]]
    json.dump(dict(n_keys=len(keys), best=b[1], best_key=b[0], bestioc=bi[2], bestioc_key=bi[0], hits=hits[:200]), open(OUT + 'results/t180a_t130_real.json', 'w'), indent=1)
    print('T130 engine: keys %d best %.3f (%s) ioc %.3f (%s) hits %d' % (len(keys), b[1], b[0], bi[2], bi[0], len(hits)))
if __name__ == '__main__':
    {'build': build, 't120': t120, 't130': t130}[sys.argv[1]]()
