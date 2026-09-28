"""Helpers for testing community partial-decoding claims (thread "full scrape of the internet", 2026-09-30).
Rune alphabet in Gematria Primus order; LP2 stream from atomic/runes.csv; letter-level English trigram model."""
import csv, math, re, collections, random, os
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
L2I = {l: i for i, l in enumerate(LAT)}
ROOT = '/mnt/project-files'
CORPUS = os.environ.get('PC_CORPUS', '/tmp/claude-0/-home-claude/9c17c78d-9500-5e36-99de-470020681794/scratchpad/kjv.txt')  # Gutenberg KJV (pg10)

def load_rows(part='LP2'):
    return [r for r in csv.DictReader(open(ROOT + '/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == part]

def lp2_pages():
    """dict lp2_page -> list of (value, word_gid, red) in reading order (img = lp2 page + 17)."""
    P = collections.OrderedDict()
    for r in load_rows('LP2'):
        p = int(r['img']) - 17
        P.setdefault(p, []).append((int(r['value']), int(r['word_gid']), float(r['red'] or 0) > 0.5))
    return P

def words_of(page_rows):
    out, cur, last = [], [], None
    for v, w, _ in page_rows:
        if last is not None and w != last: out.append(cur); cur = []
        cur.append(v); last = w
    if cur: out.append(cur)
    return out

def tr(word):
    """English word -> rune values, letter by letter (LP2 plaintext is letter-level, research map C8)."""
    w = word.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S')
    return [L2I[ch] for ch in w if ch in L2I]

def tr_digraph(word):
    """LP1-style greedy spelling (TH, EO, NG, OE, AE, IA, EA as one rune)."""
    w = word.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S')
    out, i = [], 0
    while i < len(w):
        for L in (3, 2, 1):
            s = w[i:i+L]
            if s in L2I and (L > 1 or True):
                out.append(L2I[s]); i += L; break
        else: i += 1
    return out

_model = None
def model():
    global _model
    if _model: return _model
    txt = open(CORPUS, encoding='utf-8', errors='ignore').read()
    txt = txt[txt.find('Genesis'):]
    seq = []
    for w in re.findall(r"[A-Za-z]+", txt):
        seq.extend(tr(w))
    c3 = collections.Counter(zip(seq, seq[1:], seq[2:])); c2 = collections.Counter(zip(seq, seq[1:]))
    _model = (c3, c2, len(seq))
    return _model

def score(vals):
    """mean log P(x_t | x_{t-2}, x_{t-1}) in nats, add-0.5 smoothing. English ~ -2.2, random ~ -3.6 (29 symbols: ln 29 = 3.37 is uniform)."""
    c3, c2, _ = model()
    if len(vals) < 3: return float('nan')
    s = 0.0
    for a, b, c in zip(vals, vals[1:], vals[2:]):
        s += math.log((c3.get((a, b, c), 0) + 0.5) / (c2.get((a, b), 0) + 0.5 * 29))
    return s / (len(vals) - 2)

def lat(vals): return ''.join(LAT[v] if len(LAT[v]) == 1 else '(' + LAT[v] + ')' for v in vals)

def shuffled(vals, rng):
    v = list(vals); rng.shuffle(v); return v

# ---- Multi-language scoring (added after the Mathematical analysis note, 2026-09-30): LP2's solved pages spell TH, EO, NG, OE, AE, IA, EA
# as single runes, so a letter-level model under-rates true decodes. score_multi() rates text under several models and returns the best
# normalised score: 0 = random runes, 1 = typical held-out text of that language in that spelling.
DG = ['TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA']
def runes_of(text, digraph):
    t = re.sub('[^A-Z]', '', text.upper().replace('Þ', 'TH').replace('Ð', 'TH').replace('Æ', 'AE').replace('Ƿ', 'W').replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    out, i = [], 0
    while i < len(t):
        if digraph:
            m = [d for d in DG if t.startswith(d, i)]
            if m: out.append(L2I['IA' if m[0] == 'IO' else m[0]]); i += 2; continue
        if t[i] in L2I: out.append(L2I[t[i]])
        i += 1
    return out
def _tri(seq):
    import numpy as np
    T = np.full((29, 29, 29), 0.5); 
    for a, b, c in zip(seq, seq[1:], seq[2:]): T[a, b, c] += 1
    return np.log(T / T.sum(axis=2, keepdims=True))
_multi = None
def multi():
    global _multi
    if _multi: return _multi
    import numpy as np
    kjv = open(CORPUS, encoding='utf-8', errors='ignore').read(); kjv = kjv[kjv.find('Genesis'):]
    secs, cur = {}, None
    for l in open(ROOT + '/t37-t40/langs.txt'):
        l = l.strip()
        if l.startswith('#'): cur = l[1:]; secs[cur] = ''; continue
        if cur: secs[cur] += ' ' + l
    src = {'english_letters': (kjv, False), 'english_digraph': (kjv, True)}
    if 'oldenglish' in secs:
        src['oldenglish_letters'] = (secs['oldenglish'], False); src['oldenglish_digraph'] = (secs['oldenglish'], True)
    if 'latin' in secs: src['latin_digraph'] = (secs['latin'], True)
    rng = random.Random(0); out = {}
    for name, (txt, dg) in src.items():
        seq = runes_of(txt, dg); cut = int(len(seq) * 0.85)
        T = _tri(seq[:cut]); hold = seq[cut:]
        f = lambda v, T=T: float(np.mean(T[v[:-2], v[1:-1], v[2:]]))
        lang = np.mean([f(np.array(hold[a:a+60])) for a in range(0, max(1, len(hold) - 60), 30)])
        rnd = np.mean([f(np.array([rng.randrange(29) for _ in range(60)])) for _ in range(200)])
        out[name] = (f, lang, rnd)
    _multi = out
    return out
def score_multi(vals):
    import numpy as np
    v = np.array(vals); best = (-9, None)
    for name, (f, lang, rnd) in multi().items():
        s = (f(v) - rnd) / (lang - rnd)
        if s > best[0]: best = (s, name)
    return best
