"""Ordered quote scan over Google Books 'Reframing the Victorians' keyword snippets (gs://books/victorian, ~160-char
OCR snippets from 1789-1914 books, mostly outside Gutenberg). First and last token of each snippet dropped (cut words);
snippets joined with separator 0, which never matches. One JSON per file in OUTDIR."""
import re, sys, json, os, gzip, subprocess, numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(__file__)); import qlib
OUTDIR = '/home/claude/qs/vic'; Q = json.load(open('/mnt/project-files/quote-scan/results/queries.json'))
TOK = re.compile(r"[A-Za-z]+")
def thr(m): return m - 2 if m < 20 else 16
def flush(lens, meta, best, hits):
    v = np.array(lens, np.int8)
    for d in Q:
        q = d['q']; m = len(q); N = len(v)
        c = np.zeros(N - m + 1, np.int8)
        for j, x in enumerate(q): c += (v[j:N - m + 1 + j] == x)
        k = int(c.argmax()); sc = int(c[k])
        if sc > best.get(d['name'], -1): best[d['name']] = sc
        if d['kind'] in ('real', 'ctl'):
            for p in np.nonzero(c >= thr(m))[0][:200]:
                hits.append(dict(q=d['name'], score=int(c[p]), m=m, arrpos=int(p), meta=meta[int(np.searchsorted(meta[:, 0], p, 'right') - 1), 1].item()))
def run(fn):
    out = os.path.join(OUTDIR, fn + '.json')
    if os.path.exists(out): return fn
    p = subprocess.Popen('curl -s https://storage.googleapis.com/books/victorian/%s | zcat' % fn, shell=True, stdout=subprocess.PIPE)
    lens = [0]; starts = []; lines = []; best = {}; hits = []; nsn = 0; nw = 0; texts = {}
    for li, raw in enumerate(p.stdout):
        f = raw.decode('utf-8', 'ignore').rstrip('\n').split('\t')
        if len(f) < 7: continue
        ws = TOK.findall(f[6].replace("'", '').replace('’', ''))[1:-1]
        if len(ws) < 6: continue
        starts.append((len(lens), li)); lens.extend(min(len(w), 120) for w in ws); lens.append(0); nsn += 1; nw += len(ws)
        texts[li] = f
        if len(lens) > 3_000_000:
            meta = np.array(starts); h0 = len(hits); flush(lens, meta, best, hits)
            for h in hits[h0:]: h['line'] = texts[h['meta']]
            lens = [0]; starts = []; texts = {}
    if starts:
        meta = np.array(starts); h0 = len(hits); flush(lens, meta, best, hits)
        for h in hits[h0:]: h['line'] = texts[h['meta']]
    json.dump(dict(file=fn, snippets=nsn, words=nw, best=best, hits=hits), open(out, 'w'))
    return fn
if __name__ == '__main__':
    os.makedirs(OUTDIR, exist_ok=True)
    files = [l.split()[-1] for l in sys.argv[1:]] or None
    with ProcessPoolExecutor(int(os.environ.get('NPROC', '4'))) as px:
        for fn in px.map(run, files): print('done', fn, flush=True)
