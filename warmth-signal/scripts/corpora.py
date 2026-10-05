"""Word-length corpora for the warmth meters. Lengths = letters (LP2 plaintext is spelled letter by letter, T12/C8)."""
import re, glob, json, os
import pandas as pd
ROOT = '/mnt/project-files/'
TEXTS = {
    'sherlock': 'cipher-fingerprint/corpus/1661.txt', 'mobydick': 'cipher-fingerprint/corpus/2701.txt',
    'pride': 'cipher-fingerprint/corpus/pp.txt', 'emerson': 'directions/sources/extra_emerson_essays.txt',
    'mabinogion': 'directions/sources/extra_mabinogion_guest_pg5160.txt', 'kybalion': 'directions/sources/kybalion_pg14209_user_upload.txt',
    'discordia': 'directions/sources/principia_discordia_javanicus.txt', 'blake': 'directions/sources/extra_blake_marriage_heaven_hell_pg45315.txt',
    'thomas': 'directions/sources/gospel_of_thomas_lambdin_clean.txt', 'liberal': 'directions/sources/liber_al_vel_legis_sacredtexts.txt',
}

def strip_pg(raw):
    m = re.search(r'\*\*\* ?START OF.*?\*\*\*', raw)
    if m: raw = raw[m.end():]
    m = re.search(r'\*\*\* ?END OF', raw)
    if m: raw = raw[:m.start()]
    return raw

def lengths(raw):
    raw = raw.replace("'", '').replace('’', '').replace('‘', '')
    return [len(w) for w in re.findall(r"[A-Za-z]+", raw)]

def lp2():
    w = pd.read_csv(ROOT + 'atomic/words.csv')
    w = w[(w.page_start >= 15) & (~w.solved)].sort_values('word_gid')
    return list(w.length)

def lp1():
    secs = json.load(open(ROOT + 'decryption-schema/results/sections.json'))
    out = []
    for s in secs:
        for piece in re.findall(r"[A-Z]+", s['plaintext']):
            w = piece.replace('NG', 'ING') if 'NG' in piece and 'ING' not in piece else piece
            out.append(len(w))
    return out

def signed():
    out = []
    for f in sorted(glob.glob(ROOT + 'external/primary/signed-messages/messages/*.asc')):
        t = open(f, errors='ignore').read()
        m = re.search(r'-----BEGIN PGP SIGNED MESSAGE-----.*?\n\n(.*?)-----BEGIN PGP SIGNATURE', t, re.S)
        body = m.group(1) if m else ''
        body = '\n'.join(l for l in body.splitlines() if not re.fullmatch(r'[0-9a-fA-F\s]{20,}', l))
        out += lengths(body)
    return out

def books_from_json():
    out = {}
    for k, f in (('book_of_lies', 'book_of_lies_lengths.json'), ('corpus_hermeticum', 'corpus_hermeticum_mead_lengths.json')):
        d = json.load(open(ROOT + 'directions/sources/' + f))
        out[k] = [int(ch, 36) for ch in d['letter']]
    return out

def all_corpora():
    C = {k: lengths(strip_pg(open(ROOT + v, encoding='utf-8', errors='ignore').read())) for k, v in TEXTS.items()}
    C.update(books_from_json())
    C['cicada_signed'] = signed()
    C['lp1_cicada'] = lp1()
    return C

def extras():
    out = {}
    for f in sorted(glob.glob(ROOT + 'warmth-signal/corpora_extra/*.txt')):
        k = os.path.basename(f)[:-4]; t = open(f, errors='ignore').read()
        if k.startswith('cicada-questions'):
            t = '\n'.join(l.split('\t', 1)[-1] for l in t.splitlines() if not l.startswith('#'))
        out[k] = lengths(strip_pg(t))
    return out

def everything():
    C = all_corpora(); C.update(extras()); return C
