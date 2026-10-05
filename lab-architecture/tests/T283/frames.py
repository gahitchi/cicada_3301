# T283: sentence frames from above (observation first). Sentences split as connected/scripts/sentences.py
# (clause '.', paragraph end, segment end); frame = what survives encryption: word/rune counts, red ink, quote/apostrophe ticks,
# section, paragraph, page crossing, position in section. H1 = images 17-44, H2 = 45-72 (as connected/HALVES).
import csv, json, numpy as np
R = '/mnt/project-files/'
C = list(csv.DictReader(open(R + 'atomic/chars.csv')))
Q = json.load(open(R + 'atomic/derived/quotes.json'))['ticks']; tick = {int(t['char_gid']): t['kind'] for t in Q}
S = []; cur = None; inword = False
def close():
    global cur
    if cur and cur['runes']: S.append(cur)
    cur = None
for r in C:
    k = r['kind']; g = int(r['gid'])
    if k == 'rune':
        if cur is None: cur = dict(img0=int(r['img']), img1=int(r['img']), runes=0, words=[], solved=r['solved'] == 'True', red=0, para=int(r['paragraph']), seg=int(r['segment']), quote=0, apos=0, pages={int(r['page'])}, plain='', wl=0)
        if not inword: cur['words'].append(0); inword = True; cur['plain'] += ' '
        cur['words'][-1] += 1; cur['runes'] += 1; cur['img1'] = int(r['img']); cur['red'] += float(r['red'] or 0) > 0.5; cur['pages'].add(int(r['page']))
        cur['plain'] += r['plain_latin'] or ''
    else:
        if k in ('word_sep', 'line_end', 'page_end', 'clause_sep', 'paragraph_end', 'segment_end'): inword = False
        if k in ('clause_sep', 'paragraph_end', 'segment_end'): close()
    if g in tick and cur is not None: cur['quote' if tick[g] == 'quote' else 'apos'] += 1
close()
for s in S: s['n'] = len(s['words']); s['heading'] = s['red'] >= 0.5 * s['runes']; s['cross_page'] = len(s['pages']) > 1; s['pages'] = sorted(s['pages'])
lp2 = [s for s in S if not s['solved'] and s['img0'] >= 17]; lp1 = [s for s in S if s['solved']]
json.dump(dict(lp2=lp2, lp1=lp1), open(R + 'lab-architecture/tests/T283/sentences.json', 'w'))
def desc(ss, name):
    n = np.array([s['n'] for s in ss if not s['heading']]); r = np.array([s['runes'] / s['n'] for s in ss if not s['heading']])
    print(f"{name}: {len(ss)} sentences, {sum(s['heading'] for s in ss)} headings; words/sentence mean {n.mean():.1f} median {np.median(n):.0f} "
          f"sd {n.std():.1f} min {n.min()} max {n.max()}; <=4 words {np.mean(n<=4):.2f}; >=30 {np.mean(n>=30):.2f}; runes/word {r.mean():.2f}; "
          f"quotes {sum(s['quote'] for s in ss)} apos {sum(s['apos'] for s in ss)}; cross-page {np.mean([s['cross_page'] for s in ss]):.2f}")
desc(lp1, 'LP1 solved'); desc(lp2, 'LP2'); desc([s for s in lp2 if s['img0'] <= 44], 'LP2 H1'); desc([s for s in lp2 if s['img0'] >= 45], 'LP2 H2')
