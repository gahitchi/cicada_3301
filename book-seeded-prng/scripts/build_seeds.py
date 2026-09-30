"""Pre-registered seed list for T120 (written before any real-data decode). Output: ../results/seeds.json"""
import json, re, glob, sys, datetime, hashlib
sys.path.insert(0, '/mnt/project-files/cicada-puzzles/scripts'); import gp as G
ROOT = '/mnt/project-files'
strings = {}   # string -> source tag
def add_s(s, tag):
    s = s.strip()
    if s and len(s) <= 5000 and s not in strings: strings[s] = tag
# A. solved LP text phrases
secs = json.load(open(ROOT + '/decryption-schema/results/sections.json'))
phr = []
for sec in secs:
    txt = sec['plaintext']; phr.append(('section', txt)); phr.append(('title', sec['title']))
    for t in re.split(r'\s*/\s*|\s*\+\s*', sec['title']): phr.append(('title', t))
    for sent in re.split(r'[.:;!?]', txt):
        words = re.findall(r"[A-Z0-9']+", sent.upper())
        if not words: continue
        phr.append(('sentence', ' '.join(words)))
        for cl in re.split(r',', sent):
            w2 = re.findall(r"[A-Z0-9']+", cl.upper())
            if w2: phr.append(('clause', ' '.join(w2)))
        for L in range(1, 9):
            for a in range(len(words) - L + 1): phr.append(('run%d' % L, ' '.join(words[a:a+L])))
extra = ['DIVINITY', 'FIRFUMFERENFE', 'CIRCUMFERENCE', 'CIRCUMFERENCES', 'CICADA', 'CICADA 3301', 'LIBER PRIMUS', 'PRIMUS', 'LIBER', 'INSTAR', 'INSTAR EMERGENCE',
         'EMERGENCE', 'KOAN', 'PARABLE', 'AN END', 'THE LOSS OF DIVINITY', 'WELCOME', 'PILGRIM', 'SOME WISDOM', 'AN INSTRUCTION', 'INTUS', 'THE PRIMES ARE SACRED',
         'THE TOTIENT FUNCTION IS SACRED', 'ALL THINGS SHOULD BE ENCRYPTED', 'KNOW THIS', 'WITHIN THE DEEP WEB THERE EXISTS A PAGE THAT HASHES TO',
         'GEMATRIA PRIMUS', 'LIBER PRIMUS IS THE WAY', 'FIND THE DIVINITY WITHIN AND EMERGE', 'SHED OUR OWN CIRCUMFERENCES', 'SELF RELIANCE', 'SELF-RELIANCE']
for e in extra: phr.append(('keyword', e))
def forms(s):
    out = {s, s.lower(), s.title(), s[:1] + s[1:].lower(), s.replace(' ', ''), s.replace(' ', '').lower()}
    return out
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
sys.path.insert(0, ROOT + '/cipher-fingerprint/scripts')
LAT = ["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
L2I = {l: i for i, l in enumerate(LAT)}
def rune_str(s):
    out = []
    for w in s.split():
        rs = [r if r != 'ING' else 'NG' for r in G.runes(w)]
        out.append(''.join(RUNES[L2I['IA' if r == 'IO' else r]] for r in rs if ('IA' if r == 'IO' else r) in L2I))
    return '•'.join(out)
for tag, p in phr:
    for f in forms(p): add_s(f, 'lp:' + tag)
    add_s(rune_str(p), 'lp-runes:' + tag)
# B. signed messages: every short line and whole bodies (PGP armor, hex blobs and signatures removed)
for fn in sorted(glob.glob(ROOT + '/external/primary/signed-messages/messages/*.asc')):
    txt = open(fn, errors='ignore').read()
    body = txt.split('-----BEGIN PGP SIGNATURE-----')[0]
    body = re.sub(r'-----BEGIN PGP SIGNED MESSAGE-----\s*(Hash:[^\n]*\n)?', '', body)
    lines = [l.strip() for l in body.split('\n')]
    keep = [l for l in lines if l and not re.fullmatch(r'[0-9a-fA-F]{40,}', l) and len(l) <= 200]
    for l in keep:
        for f in {l, l.upper(), l.lower()}: add_s(f, 'msg-line')
    add_s('\n'.join(keep), 'msg-body'); add_s(' '.join(keep), 'msg-body')
    add_s(fn.split('/')[-1][:-4], 'msg-name')
# numbers
nums = {}
def add_n(n, tag):
    n = int(n)
    if n >= 0 and n not in nums: nums[n] = tag
for n in range(0, 4097): add_n(n, 'small(0-4096: page, section, line, count, 761, 1033, 3301)')
for n in [1595277641, 3301**2, 3301**3, 1033*3301, 33011033, 10333301, 13301, 33010, 330133, 3301*29, 1033*29, 761*3301, 761*1033, 3301 * 2, 1033 * 2,
          12956, 12880, 13184, 2**32 - 3301, 2**31 - 3301, 0x3301, 0x1033, 0x7A35090F, 0x181F01E57A35090F]:
    add_n(n, 'book/cicada constant')
for sec in secs:
    for t in re.findall(r'\d+', sec['plaintext']): add_n(t, 'lp-number')
    add_n(sec['n_runes'], 'section rune count')
for fn in glob.glob(ROOT + '/external/primary/signed-messages/messages/*.asc'):
    body = open(fn, errors='ignore').read().split('-----BEGIN PGP SIGNATURE-----')[0]
    for t in re.findall(r'(?<![0-9A-Za-z])\d{1,19}(?![0-9A-Za-z])', body): add_n(t, 'msg-number')
tl = json.load(open(ROOT + '/external/primary/signed-messages/SIGNATURE-TIMELINE.json'))
for r in tl['distinct_signatures']:
    ts = r.get('signature_timestamp_unix')
    if ts is None:
        u = r.get('utc') or r.get('created_utc')
        if u: ts = int(datetime.datetime.fromisoformat(u.replace('Z', '+00:00')).timestamp())
    if ts is not None: add_n(ts, 'signature timestamp')
for y in range(2012, 2018):
    for d in (4, 5):
        dt = datetime.datetime(y, 1, d, tzinfo=datetime.timezone.utc)
        for n in (int(dt.timestamp()), y * 10000 + 100 + d, d * 1000000 + 10000 + y, 1000000 + d * 10000 + y, (y % 100) * 10000 + 100 + d, 10000 * d + 100 + (y % 100)):
            add_n(n, 'date')
for tag, p in phr:           # Gematria Primus sums of every phrase (numeric seed form for the non-Python generators)
    add_n(G.gp(p), 'gp-sum')
for s in list(strings):
    if re.fullmatch(r'[A-Za-z \']+', s) and len(s) < 200: add_n(G.gp(s), 'gp-sum')
out = dict(n_strings=len(strings), n_numbers=len(nums), strings=strings, numbers={str(k): v for k, v in sorted(nums.items())},
           sha256=hashlib.sha256(json.dumps([sorted(strings), sorted(nums)]).encode()).hexdigest())
json.dump(out, open('../results/seeds.json', 'w'), ensure_ascii=False, indent=0)
import collections
print('strings', len(strings), collections.Counter(v.split(':')[0] for v in strings.values()))
print('numbers', len(nums), collections.Counter(nums.values()).most_common())
print('sha256', out['sha256'])
