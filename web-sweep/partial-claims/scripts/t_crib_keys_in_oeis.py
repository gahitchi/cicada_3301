"""W-001 / K-001 (wetsand 2016): p0 red word SHEOGMIAF read as YOURSELF, key k-1 = 18,5,17,28,20,1,7,0 (plain = c - k).
The key was computed from the guessed word. If the guess were right and the key came from a sequence, the 8 key values (or their negatives,
or the +1 'table line' form) would appear as a run in some integer sequence mod 29. Search every OEIS sequence (cadrypt mod-29 file, 340,691)."""
import pclib, re
P = pclib.lp2_pages()
red = [v for v, _, r in P[0] if r][:8]
yours = pclib.tr('YOURSELF')
k = [(c - p) % 29 for c, p in zip(red, yours)]
print('cipher', pclib.lat(red), 'crib YOURSELF', pclib.lat(yours), 'key c-p', k)
variants = {'c-p': k, 'p-c': [(-x) % 29 for x in k], 'c-p+1 (table lines)': [(x + 1) % 29 for x in k]}
F = '/mnt/project-files/external/community/cadrypt/mod29_oeis_sequences.txt'
hits = {n: [] for n in variants}; nseq = 0; nwin = 0
for line in open(F):
    m = re.match(r'\s*(\d+)\s+(.*)', line)
    if not m: continue
    m_id = 'A%06d' % int(m.group(1))
    seq = [int(x) for x in re.findall(r'\d+', m.group(2))]
    nseq += 1; nwin += max(0, len(seq) - 7)
    s = ',' + ','.join(map(str, seq)) + ','
    for n, v in variants.items():
        if ',' + ','.join(map(str, v)) + ',' in s: hits[n].append(m_id)
print('sequences', nseq, 'windows of 8', nwin, 'expected chance hits per variant', round(nwin / 29**8, 6))
for n, h in hits.items(): print(n, variants[n], 'hits:', h[:20], len(h))

# Positive control: the same search on the key of the solved AN END page (LP2 p56, key = phi(prime) = p - 1), first 8 enciphered runes.
rows = [r for r in pclib.load_rows('LP2') if int(r['img']) - 17 == 56 and r['solved'] == 'True' and r['key_diff'] not in ('', None)]
ctl = [int(float(r['key_diff'])) % 29 for r in rows[:8]]
print('control key (p56 first 8):', ctl)
chits = []
for line in open(F):
    m = re.match(r'\s*(\d+)\s+(.*)', line)
    if not m: continue
    s = ',' + ','.join(re.findall(r'\d+', m.group(2))) + ','
    for v in (ctl, [(-x) % 29 for x in ctl]):
        if ',' + ','.join(map(str, v)) + ',' in s: chits.append('A%06d' % int(m.group(1)))
print('control hits:', len(chits), chits[:10])
