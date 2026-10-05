"""Ordered word-length scan of LP2's quotations (T-QS). Lengths = letters (LP2 is spelled letter by letter, C8/W3).
Queries: the 4 LP2 quotes of 13+ words, 10 permutation decoys and 10 English decoys (texts not in Gutenberg) per quote,
and planted controls (exact Gutenberg windows). Score = number of aligned positions with equal word length (Hamming)."""
import json, re, random, numpy as np
ROOT = '/mnt/project-files/'
def lp2_quotes():
    d = json.load(open(ROOT + 'atomic/derived/quotes.json'))
    out = []
    for q in d['quote_spans']:
        if q['part'] == 'LP1': continue
        ws = [w for w in re.split(r'[-./ ]+', q['text']) if w]
        if len(ws) >= 13: out.append(('p%d-%d' % (q['open_page'], q['close_page']), [len(w) for w in ws]))
    return out
def words_lengths(raw):
    raw = raw.replace("'", '').replace('’', '').replace('‘', '')
    ws = re.findall(r"[A-Za-z]+", raw)
    wj = [x.replace('-', '') for x in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", raw)]
    return ws, wj
def english_pool():
    pools = []
    pools.append([len(w) for w in words_lengths(open(ROOT + 'directions/sources/gospel_of_thomas_lambdin_clean.txt').read())[0]])
    for f in ('book_of_lies_lengths.json', 'corpus_hermeticum_mead_lengths.json'):
        pools.append([int(c, 36) for c in json.load(open(ROOT + 'directions/sources/' + f))['letter']])
    ewt = [l.split('\t')[1] for l in open(ROOT + 'assumption-audit/corpus/en_ewt-ud-test.conllu') if l[:1].isdigit() and '\t' in l]
    pools.append([len(w) for w in ewt if w.isalpha()])
    return pools
def build_queries(seed=3301):
    rng = random.Random(seed); pools = english_pool(); Q = []
    for name, q in lp2_quotes():
        Q.append(dict(name=name, kind='real', q=q))
        for i in range(10):
            p = q[:]; rng.shuffle(p); Q.append(dict(name='%s_perm%d' % (name, i), kind='perm', q=p))
        for i in range(10):
            pool = pools[i % len(pools)]; s = rng.randrange(len(pool) - len(q))
            Q.append(dict(name='%s_eng%d' % (name, i), kind='eng', q=pool[s:s + len(q)]))
    # planted controls: exact windows from Gutenberg books (Moby-Dick #2701, Pride and Prejudice #1342)
    for f, tag in (('cipher-fingerprint/corpus/2701.txt', 'ctl_moby'), ('cipher-fingerprint/corpus/pp.txt', 'ctl_pride')):
        ws = words_lengths(open(ROOT + f, errors='ignore').read())[0]
        for m in (14, 34):
            s = rng.randrange(1000, len(ws) - 1000); Q.append(dict(name='%s_%d' % (tag, m), kind='ctl', q=[len(w) for w in ws[s:s + m]], src=' '.join(ws[s:s + m])))
    return Q
def scan(v, Q, keep=3):
    """v: int8 array of word lengths (0 = separator, never matches). Returns per query [best, pos] list of top `keep` (score, pos)."""
    N = len(v); res = []
    for d in Q:
        q = d['q']; m = len(q)
        if N < m: res.append([]); continue
        c = np.zeros(N - m + 1, np.int8)
        for j, x in enumerate(q): c += (v[j:N - m + 1 + j] == x)
        if keep == 1:
            k = int(c.argmax()); res.append([(int(c[k]), k)])
        else:
            idx = np.argpartition(c, -keep)[-keep:]; idx = idx[np.argsort(-c[idx])]
            res.append([(int(c[k]), int(k)) for k in idx])
    return res
