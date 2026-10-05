# T258 (post hoc): where do LP2's 4 apostrophes sit inside their words? Real contractions/possessives put 1 letter after the
# apostrophe ('s 't 'd 'm). If LP2's word breaks were decoys laid over the stream, an apostrophe would sit at a random interior gap.
import json, csv, re, glob, sys, numpy as np
sys.path.insert(0, '../T255'); import test as T
ROOT = '/mnt/project-files/'
q = json.load(open(ROOT + 'atomic/derived/quotes.json'))['ticks']
ap = [t for t in q if t['kind'] == 'apostrophe']
def geom(t):  # runes before/after the apostrophe within its word (transcription: - word break, . clause, / line, % page)
    b = re.split(r'[-.%]', t['before'].replace('/', ''))[-1]; a = re.split(r'[-.%]', t['after'].replace('/', ''))[0]
    return len(b), len(a)
G = [dict(page=t['page'], before=geom(t)[0], after=geom(t)[1]) for t in ap]
lp2 = [g for g in G if g['page'] >= 15]
# decoy null: share of interior gaps (inside LP2 words) that are exactly one rune before the word end
rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
L = np.array([int(r['length']) for r in rows]); interior = (L - 1).clip(0).sum(); one_before = (L >= 2).sum()
p_decoy = one_before / interior
# English rate: letters after the apostrophe in contractions/possessives (straight and curly), all corpora
cnt = {}
for f in glob.glob(ROOT + 'warmth-signal/corpora_extra/*.txt') + [ROOT + v for v in T.TEXTS.values()]:
    for m in re.finditer(r"[A-Za-z](['’])([A-Za-z]+)", open(f, errors='ignore').read()):
        k = min(len(m.group(2)), 3); cnt[k] = cnt.get(k, 0) + 1
tot = sum(cnt.values()); p_eng = cnt.get(1, 0) / tot
k = sum(g['after'] == 1 for g in lp2); n = len(lp2)
out = dict(apostrophes=G, lp2_one_after=k, lp2_n=n, p_one_after_if_decoy=round(float(p_decoy), 4), P_decoy_all=float(p_decoy ** k) if k == n else None,
           english_after_counts=cnt, p_one_after_english=round(p_eng, 4), likelihood_ratio_real_vs_decoy=float((p_eng / p_decoy) ** k * ((1 - p_eng) / (1 - p_decoy)) ** (n - k)))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
