"""T247: is LP2 (whole, or any section) a contiguous passage of ANY Project Gutenberg book with its words shuffled?
Library: the GITenberg mirror on GitHub (repo list from gitenberg-dev/gitberg). For each book, every window of exactly as many words as
LP2 (or the section) is compared by its bag of word lengths (L1 distance, letter spelling, lengths capped at 20). The right source gives ~0;
the library's own distribution of best distances is the null. Checkpointed: one JSON line per book."""
import re, sys, json, os, time, threading, urllib.request, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
CAP = 20; ROOT = '/mnt/project-files/'
OUT = '/home/claude/t247/results.jsonl'
w = pd.read_csv(ROOT + 'atomic/words.csv'); w = w[(w.page_start >= 15) & (~w.solved)].sort_values('word_gid')
lens = np.minimum(w.length.values, CAP); seg = w.segment.values
UNITS = [('all', lens)] + [('seg%d' % s, lens[seg == s]) for s in sorted(set(seg)) if (seg == s).sum() > 20]
TARGETS = [(n, len(x), np.bincount(x, minlength=CAP + 1)) for n, x in UNITS]
done = set()
if os.path.exists(OUT):
    for l in open(OUT):
        try: done.add(json.loads(l)['repo'])
        except Exception: pass
repos = [l.split('\t')[1].strip() for l in open('/home/claude/t247/GITenberg_repo_list.tsv') if '\t' in l]
repos = [r for r in repos if r not in done]
lock = threading.Lock(); stats = dict(ok=0, miss=0, nonen=0, t0=time.time())
def fetch(repo):
    i = repo.rsplit('_', 1)[-1]
    for fn in (i + '.txt', i + '-0.txt', i + '-8.txt'):
        for attempt in range(3):
            try:
                with urllib.request.urlopen('https://raw.githubusercontent.com/GITenberg/%s/master/%s' % (repo, fn), timeout=40) as r:
                    return r.read().decode('utf-8', 'ignore')
            except urllib.error.HTTPError as e:
                if e.code == 404: break
                if e.code == 429: time.sleep(30)
                time.sleep(2 ** attempt)
            except Exception:
                time.sleep(2 ** attempt)
    return None
def strip_pg(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw)
    if m: raw = raw[m.end():]
    m = re.search(r'\*\*\* ?END OF', raw)
    if m: raw = raw[:m.start()]
    return raw
def work(repo):
    t = fetch(repo); rec = dict(repo=repo)
    if t is None:
        rec['status'] = 'missing'
    else:
        t = strip_pg(t).replace("'", '').replace('’', '').replace('‘', '')
        ws = re.findall(r"[A-Za-z]+", t)
        wj = [x.replace('-', '') for x in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", t)]   # hyphenated compounds kept whole
        low = [x.lower() for x in ws[:20000]]
        if len(ws) < 200 or low.count('the') < 0.02 * len(low):
            rec['status'] = 'not_english_or_short'; rec['words'] = len(ws)
        else:
            rec['status'] = 'ok'; rec['words'] = len(ws)
            for tag, W in (('', ws), ('j', wj)):
                v = np.minimum(np.fromiter((len(x) for x in W), np.int64, len(W)), CAP)
                P = np.zeros((len(v) + 1, CAP + 1), np.int32); P[1:] = np.cumsum(np.eye(CAP + 1, dtype=np.int32)[v], 0)
                for name, n, o in TARGETS:
                    if len(v) < n: continue
                    d = np.abs(P[n:] - P[:-n] - o[None, :]).sum(1); k = int(d.argmin())
                    if name not in rec or d[k] < rec[name][0]: rec[name] = [int(d[k]), k, tag]
    with lock:
        with open(OUT, 'a') as f: f.write(json.dumps(rec) + '\n')
        stats['ok' if rec['status'] == 'ok' else 'miss' if rec['status'] == 'missing' else 'nonen'] += 1
        n = stats['ok'] + stats['miss'] + stats['nonen']
        if n % 500 == 0:
            print('%d done (%d ok, %d missing, %d non-English) %.0f s' % (n, stats['ok'], stats['miss'], stats['nonen'], time.time() - stats['t0']), flush=True)
lim = int(sys.argv[1]) if len(sys.argv) > 1 else len(repos)
with ThreadPoolExecutor(int(os.environ.get("T247_THREADS", "48"))) as ex:
    list(ex.map(work, repos[:lim]))
print('finished', stats, flush=True)
