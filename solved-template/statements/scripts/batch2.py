"""Batch 2: 'the I is the voice of the circumference', 'shed our own circumferences', 'like the instar tunneling to
the surface'. (a) side-frame pieces per LP2 page; (b) text-block width on framed vs bare pages; (c) where the one-rune
words sit in their line and page; (d) heights of the insect pictures in reading order. Raw counts."""
import sys, json, csv, collections
sys.path.insert(0, '/mnt/project-files/solved-template/statements/scripts')
from lib import load, sec_of, half_of, B
D = json.load(open(B+'image-key/results/drawings.json'))
pieces = collections.defaultdict(list)
for d in D:
    for img in [d['img']] + d.get('also', []):
        pieces[img].append(d)
def side(d): return d['x0'] < 400 or d['x0'] + d['w'] > 2000
print("(a) side-frame pieces per page (left/right margins), LP2 img 17-72")
framed = {}
for img in range(17, 73):
    s = [d for d in pieces[img] if side(d)]; framed[img] = len(s) > 0
runs = []; cur = None
for img in range(17, 73):
    if cur and cur[2] == framed[img]: cur[1] = img
    else: cur = [img, img, framed[img]]; runs.append(cur)
print("  ", ' | '.join(f"{a}-{b} {'framed' if f else 'bare'}" for a, b, f in runs))
for h in 'AB':
    imgs = [i for i in range(17, 73) if half_of(i) == h]
    print(f"   half {h}: framed {sum(framed[i] for i in imgs)}, bare {sum(not framed[i] for i in imgs)}")
# (b) text width
L = [r for r in csv.DictReader(open(B+'atomic/lines.csv')) if r['img'] and 17 <= int(r['img']) <= 72 and r['located'] == 'True']
byimg = collections.defaultdict(list)
for r in L:
    try: byimg[int(r['img'])].append((float(r['x_start']), float(r['x_end_img'] or r['x_end_pred'])))
    except ValueError: pass
def med(v): v = sorted(v); return v[len(v)//2] if v else None
print("\n(b) text block: median line start x and the widest line end x per page, framed vs bare")
for f in (True, False):
    xs = [med([a for a, _ in byimg[i]]) for i in range(17, 73) if framed[i] and byimg[i]] if f else [med([a for a, _ in byimg[i]]) for i in range(17, 73) if not framed[i] and byimg[i]]
    xe = [max(b for _, b in byimg[i]) for i in range(17, 73) if framed[i] == f and byimg[i]]
    print(f"   {'framed' if f else 'bare  '}: pages {len(xe)}, line start x {min(xs):.0f}-{max(xs):.0f}, widest line end x {min(xe):.0f}-{max(xe):.0f}")
# (c) one-rune words in line and page
W = load()
lines = collections.defaultdict(list)
for w in W: lines[(w['img'], w['line'])].append(w)
pages = collections.defaultdict(list)
for w in W: pages[w['img']].append(w)
pos = collections.Counter(); allpos = collections.Counter()
for k, ws in lines.items():
    for i, w in enumerate(ws):
        p = 'first' if i == 0 else ('last' if i == len(ws)-1 else 'inner')
        allpos[(w['half'], p)] += 1
        if w['length'] == 1: pos[(w['half'], p)] += 1
print("\n(c) one-rune words by place in their printed line (all words in brackets)")
for h in 'AB':
    print(f"   half {h}: " + ', '.join(f"{p} {pos[(h,p)]} ({allpos[(h,p)]})" for p in ('first', 'inner', 'last')))
pe = collections.Counter()
for img, ws in pages.items():
    for w in (ws[0], ws[-1]):
        if w['length'] == 1: pe[w['half']] += 1
print("   one-rune words as a page's first or last word:", dict(pe), "of", 2*len(pages), "page edges")
# rune I: value 10. One-rune words by value
v = collections.Counter((w['half'], w['values'][0]) for w in W if w['length'] == 1)
print("   one-rune word values (cipher, key-scrambled):", {h: sorted(((val, n) for (hh, val), n in v.items() if hh == h), key=lambda t: -t[1])[:5] for h in 'AB'})
# (d) insect pictures, reading order, heights
ins = [('s1', 19), ('s3', 31), ('s5', 41), ('s6', 44), ('s8', 70), ('s9', 72)]
print("\n(d) insect pictures by height on the page (y0 top, y0+h bottom; page height 3600)")
for s, img in ins:
    for d in D:
        if d['img'] == img and not side(d):
            print(f"   {s} img {img}: y {d['y0']}-{d['y0']+d['h']}, x {d['x0']}-{d['x0']+d['w']}")
    if s == 's5':
        for d in D:
            if d['img'] == 41 and side(d): print(f"   s5 img 41 frame insect: y {d['y0']}-{d['y0']+d['h']}, x {d['x0']}")
json.dump({'framed': framed, 'runs': runs}, open(B+'solved-template/statements/batch2.json', 'w'))
