"""T143 (thread "Where to move next", 2026-10-01): known-plaintext search by word shape. Does any passage of a source text have the same
sequence of word lengths as the unsolved pages? Word lengths survive the whole LP2 cipher, including in-word anagram or letter substitution of the
plaintext, so a match gives the plaintext of that passage and therefore exact key values (input for the T142 state-recovery attack).
See ../PREREG_T143_wordshape_scan.md.
Usage: python3 t143_wordshape_scan.py calibrate | scan FILE [FILE ...]"""
import sys, os, re, json, random, subprocess
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F
OUT = '/mnt/project-files/directions/results'
RUNES = 'ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ'
LP = np.bincount(F.WORD).astype(np.int16)                         # 2,896 LP2 word lengths in reading order
W = 20                                                              # window for the near-match statistic
NNULL = 200

# ---------------- the 7 quoted passages (atomic/derived/quotes.json), located in the stream ----------------
def quotes():
    q = json.load(open('/mnt/project-files/atomic/derived/quotes.json'))['quote_spans']
    s = ''.join(RUNES[x] for x in F.REAL); out = []
    for sp in q:
        if sp['part'] != 'LP2': continue
        r = ''.join(ch for ch in sp['text'] if ch in RUNES)
        i = s.find(r); assert i >= 0 and s.find(r, i + 1) < 0, 'quote not unique'
        w0, w1 = int(F.WORD[i]), int(F.WORD[i + len(r) - 1])
        out.append(dict(page=sp['open_page'], runes=len(r), words=w1 - w0 + 1, w0=w0, w1=w1, lens=LP[w0:w1 + 1].tolist()))
        assert out[-1]['words'] == sp['words'], sp
    return out

# ---------------- source text -> word lengths ----------------
def read_text(path):
    if path.lower().endswith('.pdf') or open(path, 'rb').read(5) == b'%PDF-':
        return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout
    b = open(path, 'rb').read()
    for enc in ('utf-8', 'cp1252', 'latin-1'):
        try: return b.decode(enc)
        except UnicodeDecodeError: pass
def words_of(text):
    text = re.sub(r"[’'`]", '', text)                               # contractions: the apostrophe is not a rune
    return re.findall(r'[A-Za-z]+', text)
def lengths(words, spelling):
    if spelling == 'letter': return np.array([len(w) for w in words], np.int16)
    return np.array([len(F.runes_of(w)) for w in words], np.int16)

# ---------------- scan: diagonal DP over the 2,896 LP2 words ----------------
def scan(src, lp=LP):
    """longest exact run of equal lengths and best W-word window (matches out of W), over every alignment. Returns dict with positions."""
    n, m = len(lp), len(src)
    S = np.concatenate([src, np.full(W + 2, -1, np.int16)])
    run = np.zeros(m + 1, np.int32); cnt = np.zeros(m + 1, np.int32); hist = []
    best_run = (0, 0, 0); best_win = (0, 0, 0)
    for i in range(n):
        e = (S[:m] == lp[i]).astype(np.int32)
        run = np.concatenate([[1], (run[:-1] + 1)])[:m] * e if i else e.copy()   # a diagonal entering at source word 0 starts a run of 1
        hist.append(e)
        c = np.concatenate([[0], cnt[:-1]])[:m] + e if i else e.copy()
        if i >= W:
            old = hist[i - W]                                       # the element leaving the window sits W steps back on the same diagonal
            c[W:] -= old[:m - W]
        cnt = c
        if len(hist) > W + 1: hist[i - W - 1] = None
        j = int(run.argmax())
        if run[j] > best_run[0]: best_run = (int(run[j]), i - int(run[j]) + 1, j - int(run[j]) + 1)
        if i >= W - 1:
            j = int(cnt.argmax())
            if cnt[j] > best_win[0]: best_win = (int(cnt[j]), i - W + 1, j - W + 1)
    return dict(run=best_run[0], run_lp=best_run[1], run_src=best_run[2], win=best_win[0], win_lp=best_win[1], win_src=best_win[2])
def quote_scan(src, qs):
    out = []
    for q in qs:
        L = np.array(q['lens'], np.int16); k = len(L)
        if len(src) < k: out.append(0); continue
        M = np.lib.stride_tricks.sliding_window_view(src, k)
        sc = (M == L).sum(1); j = int(sc.argmax()); out.append(dict(best=int(sc[j]), of=k, at=j))
    return out

# ---------------- nulls ----------------
CONTROL = None
def control_words():
    global CONTROL
    if CONTROL is None:
        ws = []
        for f in ('1661.txt', '2701.txt', 'pp.txt'):
            ws += words_of(open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]
        CONTROL = ws
    return CONTROL
def _null(args):
    kind, k, src, spelling, seed = args; rng = random.Random(seed)
    if kind == 'shuffle':                                          # same source, LP2 word order shuffled (same length distributions, no sequence)
        lp = LP.copy(); rng.shuffle(lp); r = scan(src, lp); qs = None
    else:                                                          # matched-size chunk of unrelated English (Holmes, Moby-Dick, Pride and Prejudice)
        cw = control_words(); a = rng.randrange(len(cw) - k); r = scan(lengths(cw[a:a + k], spelling))
    return r
def nulls(src, spelling, procs=4, n=NNULL, tag=0):
    jobs = [('shuffle', len(src), src, spelling, 1000 * tag + s) for s in range(n // 2)] + \
           [('control', len(src), None, spelling, 1000 * tag + 500 + s) for s in range(n // 2)]
    with Pool(procs) as p: rs = p.map(_null, jobs)
    return rs
def pval(obs, xs): return (1 + sum(x >= obs for x in xs)) / (1 + len(xs))

def analyse(name, words, procs=4, tag=0):
    res = dict(source=name, n_words=len(words))
    for spelling in ('letter', 'book'):
        src = lengths(words, spelling)
        fwd = scan(src); rev = scan(src, LP[::-1].copy())
        ns = nulls(src, spelling, procs, tag=tag)
        runs = [r['run'] for r in ns]; wins = [r['win'] for r in ns]
        QS = quotes(); qs = quote_scan(src, QS)
        cw = control_words(); rng = random.Random(77 + tag); qn = [[] for _ in QS]          # quote-anchored null: matched-size unrelated English
        for _ in range(100):
            a = rng.randrange(len(cw) - len(src)); z = quote_scan(lengths(cw[a:a + len(src)], spelling), QS)
            for t, x in enumerate(z): qn[t].append(x['best'] if x else 0)
        for t, x in enumerate(qs):
            if x: x['null_max'] = max(qn[t]); x['p'] = pval(x['best'], qn[t]); x['passage'] = ' '.join(words[x['at']:x['at'] + x['of']])
        res[spelling] = dict(forward=fwd, reversed=rev, null_run_max=max(runs), null_run_p99=float(np.percentile(runs, 99)),
                             null_win_max=max(wins), p_run_fwd=pval(fwd['run'], runs), p_win_fwd=pval(fwd['win'], wins),
                             p_run_rev=pval(rev['run'], runs), p_win_rev=pval(rev['win'], wins), quotes=qs,
                             passage=' '.join(words[fwd['run_src']:fwd['run_src'] + fwd['run']]) if fwd['run'] else '')
    return res

A36 = '0123456789abcdefghijklmnopqrstuvwxyz'
def analyse_lens(name, enc, procs=4, tag=0):
    """same as analyse(), from word-length strings only (enc = {'letter': str, 'book': str}, one base-36 char per word), no passages.
    Used for texts read on the user's own computer, where only the length sequences were sent across."""
    n = len(enc['letter']); assert len(enc['book']) == n
    res = dict(source=name, n_words=n, from_lengths=True)
    for spelling in ('letter', 'book'):
        src = np.array([A36.index(ch) for ch in enc[spelling]], np.int16)
        fwd = scan(src); rev = scan(src, LP[::-1].copy())
        ns = nulls(src, spelling, procs, tag=tag)
        runs = [r['run'] for r in ns]; wins = [r['win'] for r in ns]
        QS = quotes(); qs = quote_scan(src, QS)
        cw = control_words(); rng = random.Random(77 + tag); qn = [[] for _ in QS]
        for _ in range(100):
            a = rng.randrange(len(cw) - len(src)); z = quote_scan(lengths(cw[a:a + len(src)], spelling), QS)
            for t, x in enumerate(z): qn[t].append(x['best'] if x else 0)
        for t, x in enumerate(qs):
            if x: x['null_max'] = max(qn[t]); x['p'] = pval(x['best'], qn[t])
        res[spelling] = dict(forward=fwd, reversed=rev, null_run_max=max(runs), null_run_p99=float(np.percentile(runs, 99)),
                             null_win_max=max(wins), p_run_fwd=pval(fwd['run'], runs), p_win_fwd=pval(fwd['win'], wins),
                             p_run_rev=pval(rev['run'], runs), p_win_rev=pval(rev['win'], wins), quotes=qs)
    return res

def calibrate():
    """null levels for sizes like the expected uploads, and planted quotes of 12, 16, 20, 34 words in a copy of LP2."""
    cw = control_words(); rng = random.Random(143); out = {}
    for k in (8000, 30000, 100000):
        src = lengths(cw[1000:1000 + k], 'letter')
        ns = nulls(src, 'letter', tag=k % 997)
        out['null_%d' % k] = dict(run_max=max(r['run'] for r in ns), run_p99=float(np.percentile([r['run'] for r in ns], 99)),
                                  win_max=max(r['win'] for r in ns), win_p99=float(np.percentile([r['win'] for r in ns], 99)))
        print('null %6d words: longest run max %d (p99 %.1f), best %d-word window max %d/%d' % (k, out['null_%d' % k]['run_max'], out['null_%d' % k]['run_p99'],
              W, out['null_%d' % k]['win_max'], W), flush=True)
    plants = []
    for qlen in (12, 16, 20, 34):
        a = rng.randrange(200000, len(cw) - 50000); src_words = cw[a:a + 30000]; src = lengths(src_words, 'letter')
        j = rng.randrange(0, 29000); i = rng.randrange(0, len(LP) - qlen)
        lp = LP.copy(); lp[i:i + qlen] = src[j:j + qlen]
        r = scan(src, lp); ok = r['run'] >= qlen and r['run_lp'] <= i and r['run_src'] <= j
        plants.append(dict(qlen=qlen, i=i, j=j, found=r, passed=bool(ok)))
        print('plant %2d words at LP2 word %d / source word %d -> run %d at (%d, %d), window %d/%d: %s' % (qlen, i, j, r['run'], r['run_lp'], r['run_src'],
              r['win'], W, 'PASS' if ok else 'FAIL'), flush=True)
    out['plants'] = plants
    out['quotes'] = quotes()
    json.dump(out, open(OUT + '/t143_calibration.json', 'w'), indent=1)
    print('quotes located:', [(q['page'], q['words']) for q in out['quotes']])
if __name__ == '__main__':
    if sys.argv[1] == 'calibrate': calibrate()
    elif sys.argv[1] == 'scanlens':                                # scanlens FILE.json ... with {"name", "letter", "book"}
        allres = []
        for t, f in enumerate(sys.argv[2:]):
            e = json.load(open(f)); r = analyse_lens(e['name'], e, tag=t + 11); allres.append(r)
            for sp in ('letter', 'book'):
                x = r[sp]
                print('%-30s %-6s words %6d | run fwd %2d (P %.3f) rev %2d (P %.3f) null max %d | window fwd %2d/%d (P %.3f) rev %2d (P %.3f) null max %d | quotes %s' % (
                    r['source'][:30], sp, r['n_words'], x['forward']['run'], x['p_run_fwd'], x['reversed']['run'], x['p_run_rev'], x['null_run_max'],
                    x['forward']['win'], W, x['p_win_fwd'], x['reversed']['win'], x['p_win_rev'], x['null_win_max'],
                    [(q['best'], q['of'], q['null_max'], round(q['p'], 3)) for q in x['quotes']]), flush=True)
        json.dump(allres, open(os.environ.get('T143_OUT', OUT + '/t143_scan.json'), 'w'), indent=1)
    else:
        allres = []
        for t, f in enumerate(sys.argv[2:]):
            words = words_of(read_text(f)); r = analyse(os.path.basename(f), words, tag=t + 1); allres.append(r)
            for sp in ('letter', 'book'):
                x = r[sp]
                print('%-30s %-6s words %6d | run fwd %2d (P %.3f) rev %2d (P %.3f) null max %d | window fwd %2d/%d (P %.3f) rev %2d (P %.3f) null max %d | quotes %s | "%s"' % (
                    r['source'][:30], sp, r['n_words'], x['forward']['run'], x['p_run_fwd'], x['reversed']['run'], x['p_run_rev'], x['null_run_max'],
                    x['forward']['win'], W, x['p_win_fwd'], x['reversed']['win'], x['p_win_rev'], x['null_win_max'],
                    [(q['best'], q['of']) for q in x['quotes']], x['passage'][:60]), flush=True)
        json.dump(allres, open(os.environ.get('T143_OUT', OUT + '/t143_scan.json'), 'w'), indent=1)
