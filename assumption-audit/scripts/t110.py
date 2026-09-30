"""T110: LP2 printed word lengths vs languages, spellings and collision-rule variants (see ../PREREG_T110-T112.md)."""
import sys, re, json, unicodedata, collections
import numpy as np
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F
ROOT = '/mnt/project-files/assumption-audit'
BINS = 13   # 1..12, 13+
R = 0.8 / 29
def deaccent(w):
    w = w.replace('ß', 'ss')
    return ''.join(ch for ch in unicodedata.normalize('NFD', w) if unicodedata.category(ch) != 'Mn')
SPECIAL = {'þ': 1, 'ð': 1, 'æ': 1, 'ƿ': 1, 'Þ': 1, 'Ð': 1, 'Æ': 1}
DG = ['TH', 'EO', 'NG', 'OE', 'AE', 'IA', 'IO', 'EA']
def rlen(w, book):
    w0 = w
    w = ''.join('#' if ch in SPECIAL else ch for ch in w)
    w = deaccent(w).upper(); w = re.sub('[^A-Z#]', '', w)
    if not book: return len(w)
    n = i = 0
    while i < len(w):
        if any(w.startswith(d, i) for d in DG): i += 2
        else: i += 1
        n += 1
    return n
def ud(fn):
    ws = []
    for l in open(ROOT + '/corpus/' + fn, encoding='utf-8'):
        if l.startswith('# text = '): ws += re.findall(r"[^\W\d_]+", l[9:])
    return ws
def gut(fn):
    t = open(F.HERE + '/corpus/' + fn, errors='ignore').read(); a = t.find('*** START'); t = t[a if a > 0 else 0:]
    return re.findall(r"[A-Za-z]+", t)[200:]
def oe():
    ws = []; cur = None
    for l in open('/mnt/project-files/t37-t40/langs.txt', encoding='utf-8'):
        l = l.strip()
        if l.startswith('#'): cur = l[1:]; continue
        if cur == 'oldenglish': ws += re.findall(r"[^\W\d_]+", l)
    return ws + ud('ang_cairo-ud-test.conllu')
CORPORA = {
 'English/Holmes': lambda: gut('1661.txt'), 'English/Moby-Dick': lambda: gut('2701.txt'), 'English/Pride-Prejudice': lambda: gut('pp.txt'),
 'English/UD-EWT': lambda: ud('en_ewt-ud-test.conllu'),
 'Latin/PROIEL': lambda: ud('la_proiel-ud-test.conllu'), 'Latin/Perseus': lambda: ud('la_perseus-ud-test.conllu'), 'Latin/ITTB': lambda: ud('la_ittb-ud-test.conllu'),
 'German/GSD': lambda: ud('de_gsd-ud-test.conllu'), 'French/GSD': lambda: ud('fr_gsd-ud-test.conllu'), 'Spanish/GSD': lambda: ud('es_gsd-ud-test.conllu'),
 'Italian/ISDT': lambda: ud('it_isdt-ud-test.conllu'), 'Dutch/Alpino': lambda: ud('nl_alpino-ud-test.conllu'), 'Welsh/CCG': lambda: ud('cy_ccg-ud-test.conllu'),
 'Irish/IDT': lambda: ud('ga_idt-ud-test.conllu'), 'Icelandic/IcePaHC': lambda: ud('is_icepahc-ud-test.conllu'), 'Swedish/Talbanken': lambda: ud('sv_talbanken-ud-test.conllu'),
 'Norwegian/Bokmaal': lambda: ud('no_bokmaal-ud-test.conllu'), 'Finnish/TDT': lambda: ud('fi_tdt-ud-test.conllu'), 'OldEnglish/Cairo+langs': oe,
}
def hist(lengths):
    h = np.zeros(BINS)
    for L in lengths:
        if L >= 1: h[min(L, BINS) - 1] += 1
    return h
def variant(lengths, kind, rng):
    L = np.asarray(lengths)
    if kind == 'none': return L
    if kind == 'skip-plaintext': return L - rng.binomial(L, R)
    if kind == 'insert-null': return L + rng.binomial(L, R)
def G(obs, ref):
    e = (ref + 0.5) / (ref + 0.5).sum() * obs.sum(); m = obs > 0
    return float(2 * (obs[m] * np.log(obs[m] / e[m])).sum())
if __name__ == '__main__':
    obs = hist(F.WORDLENS); rng = np.random.default_rng(110)
    print('LP2 words', int(obs.sum()), 'hist', obs.astype(int).tolist(), flush=True)
    rows = []
    for name, fn in CORPORA.items():
        ws = fn()
        for book in (False, True):
            base = [rlen(w, book) for w in ws]
            for kind in ('none', 'skip-plaintext', 'insert-null'):
                ref = hist(np.repeat(variant(base, kind, rng), 1) if kind == 'none' else np.concatenate([variant(base, kind, rng) for _ in range(5)]))
                rows.append(dict(corpus=name, spelling='book' if book else 'letter', variant=kind, words=len(ws), G=G(obs, ref),
                                 ref_share=(ref / ref.sum()).round(4).tolist()))
        print(name, len(ws), ' '.join('%s/%s %.0f' % (r['spelling'], r['variant'][:4], r['G']) for r in rows[-6:]), flush=True)
    rows.sort(key=lambda r: r['G'])
    json.dump(dict(obs=obs.tolist(), rows=rows), open(ROOT + '/results/t110.json', 'w'), indent=1)
    print('\nRANK (G, 12 df; lower = better fit)')
    for r in rows[:25]: print('%7.1f  %-24s %-6s %s' % (r['G'], r['corpus'], r['spelling'], r['variant']))
    best = {}
    for r in rows:
        lang = r['corpus'].split('/')[0]
        if lang not in best or r['G'] < best[lang]['G']: best[lang] = r
    print('\nBEST PER LANGUAGE'); [print('%7.1f  %-24s %-6s %s' % (r['G'], r['corpus'], r['spelling'], r['variant'])) for r in sorted(best.values(), key=lambda r: r['G'])]
    eb = min((r for r in rows if r['corpus'].startswith('English')), key=lambda r: r['G'])
    print('\nbest English cell', eb['corpus'], eb['spelling'], eb['variant'], '%.1f' % eb['G'])
    for kind in ('none', 'skip-plaintext', 'insert-null'):
        r = [x for x in rows if x['corpus'] == eb['corpus'] and x['spelling'] == eb['spelling'] and x['variant'] == kind][0]
        print('  variant %-15s G %.1f  delta vs none %+.1f' % (kind, r['G'], r['G'] - [x for x in rows if x['corpus'] == eb['corpus'] and x['spelling'] == eb['spelling'] and x['variant'] == 'none'][0]['G']))
