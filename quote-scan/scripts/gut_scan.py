"""Ordered quote scan over every English Project Gutenberg book (GITenberg mirror on GitHub), both tokenizations
(hyphenated compounds split / kept whole). Checkpoint: one JSON line per book in OUT."""
import re, sys, json, os, time, urllib.request, numpy as np
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(__file__)); import qlib
OUT = '/home/claude/qs/gut.jsonl'; Q = json.load(open('/mnt/project-files/quote-scan/results/queries.json'))
def fetch(repo):
    i = repo.rsplit('_', 1)[-1]
    for fn in (i + '.txt', i + '-0.txt', i + '-8.txt'):
        for attempt in range(3):
            try:
                with urllib.request.urlopen('https://raw.githubusercontent.com/GITenberg/%s/master/%s' % (repo, fn), timeout=40) as r:
                    return r.read().decode('utf-8', 'ignore')
            except urllib.error.HTTPError as e:
                if e.code == 404: break
                time.sleep(30 if e.code == 429 else 2 ** attempt)
            except Exception: time.sleep(2 ** attempt)
    return None
def strip_pg(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw)
    if m: raw = raw[m.end():]
    m = re.search(r'\*\*\* ?END OF', raw)
    if m: raw = raw[:m.start()]
    return raw
def work(repo):
    t = fetch(repo); rec = dict(repo=repo)
    if t is None: rec['status'] = 'missing'; return rec
    ws, wj = qlib.words_lengths(strip_pg(t))
    low = [x.lower() for x in ws[:20000]]
    if len(ws) < 200 or low.count('the') < 0.02 * len(low): rec['status'] = 'nonen'; return rec
    rec['status'] = 'ok'; rec['words'] = len(ws); best = {}; hits = []
    for tag, W in (('s', ws), ('j', wj)):
        v = np.minimum(np.fromiter((len(x) for x in W), np.int64, len(W)), 120).astype(np.int8)
        for d, r in zip(Q, qlib.scan(v, Q, keep=1)):
            if not r: continue
            sc, pos = r[0]
            if d['name'] not in best or sc > best[d['name']][0]: best[d['name']] = [sc, pos, tag]
            if d['kind'] in ('real', 'ctl') and sc >= (len(d['q']) - 2 if len(d['q']) < 20 else len(d['q']) - 8):
                hits.append(dict(q=d['name'], score=sc, m=len(d['q']), tag=tag, pos=pos, text=' '.join(W[max(0, pos - 5):pos + len(d['q']) + 5])))
    rec['best'] = best; rec['hits'] = hits; return rec
def chunk(repos):
    out = []
    with ThreadPoolExecutor(14) as ex:
        for rec in ex.map(work, repos): out.append(rec)
    return out
if __name__ == '__main__':
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            try: done.add(json.loads(l)['repo'])
            except Exception: pass
    repos = [l.split('\t')[1].strip() for l in open('/home/claude/q/gitberg/gitenberg/data/GITenberg_repo_list.tsv') if '\t' in l]
    repos = [r for r in repos if r not in done]
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else len(repos); repos = repos[:lim]
    chunks = [repos[i:i + 50] for i in range(0, len(repos), 50)]; t0 = time.time(); n = 0
    with ProcessPoolExecutor(4) as px, open(OUT, 'a') as f:
        for out in px.map(chunk, chunks):
            for rec in out: f.write(json.dumps(rec) + '\n')
            f.flush(); n += len(out)
            if n % 1000 < 50: print('%d books %.0f s' % (n, time.time() - t0), flush=True)
    print('finished', n, time.time() - t0, flush=True)
