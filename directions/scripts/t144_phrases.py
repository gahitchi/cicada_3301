"""T144 step 1: collect every 5-word phrase with letter-level word lengths 5,7,2,3,4 (the shared opening of the p55 and p68 quotes).
Sources: Cicada's own texts (signed messages, solved LP translation, onion/pastebin texts) and external English (T143 sources, fplib corpora,
NLTK Gutenberg 18 texts, Brown corpus). Phrases with a sentence break (. ! ? ; :) inside are dropped. Output: t144/phrases.json"""
import re, glob, json, os, collections
SHAPE = (5, 7, 2, 3, 4)
SP = '/tmp/claude-0/-home-claude/f8801f13-53a6-5088-8d76-3e7c5d2a4c3c/scratchpad/nltk'
PF = '/mnt/project-files'
def tokens(text):
    text = re.sub(r"[’'`]", '', text)
    return re.findall(r"[A-Za-z]+|[.!?;:]", text)
def phrases(text):
    t = tokens(text); out = []
    for i in range(len(t) - 4):
        w = t[i:i + 5]
        if any(not x[0].isalpha() for x in w): continue
        if tuple(len(x) for x in w) == SHAPE: out.append(' '.join(x.upper() for x in w))
    return out
def strip_pgp(s):
    s = re.sub(r'-----BEGIN PGP SIGNATURE-----.*?-----END PGP SIGNATURE-----', ' ', s, flags=re.S)
    return re.sub(r'^(Hash|Version|Comment):.*$', ' ', s, flags=re.M)
src = collections.OrderedDict()
cic = []
for f in sorted(glob.glob(PF + '/external/primary/signed-messages/messages/*.asc')): cic.append((os.path.basename(f), strip_pgp(open(f, errors='ignore').read())))
for f in sorted(glob.glob(PF + '/external/primary/iddqd/liber-primus__translation/*.txt')): cic.append((os.path.basename(f), open(f, errors='ignore').read()))
for f in sorted(glob.glob(PF + '/external/primary/onion-pages/*.txt') + glob.glob(PF + '/external/primary/2014-2017/2016-2017/*.txt')):
    cic.append((os.path.basename(f), open(f, errors='ignore').read()))
ext = []
for f in sorted(glob.glob(PF + '/directions/sources/*.txt')):
    if 'clean' in f and 'thomas' in f: continue
    ext.append((os.path.basename(f), open(f, errors='ignore').read()))
for f in ('pp.txt', '2701.txt', '1661.txt'): ext.append((f, open(PF + '/cipher-fingerprint/corpus/' + f, errors='ignore').read()))
for f in sorted(glob.glob(SP + '/gutenberg/*.txt')): ext.append(('nltk_' + os.path.basename(f), open(f, errors='ignore').read()))
brown = ' '.join(re.sub(r'/\S+', '', open(f, errors='ignore').read()) for f in sorted(glob.glob(SP + '/brown/c[a-r]*')))
ext.append(('nltk_brown', brown))
res = dict(cicada=[], external=[]); seen = {}
for grp, lst in (('cicada', cic), ('external', ext)):
    for name, text in lst:
        nw = len(tokens(text))
        for p in phrases(text):
            if p in seen: seen[p]['sources'].append(name); continue
            seen[p] = dict(phrase=p, group=grp, sources=[name]); res[grp].append(seen[p])
        print('%-50s words %8d' % (name, nw))
print({k: len(v) for k, v in res.items()})
for p in res['cicada']: print('CICADA', p['phrase'], p['sources'])
json.dump(res, open(PF + '/directions/t144/phrases.json', 'w'), indent=1)
