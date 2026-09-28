"""Re-decrypt every solved Liber Primus section from the raw rune transcription.

Each section is decrypted with its documented method, from first principles, then
checked rune-for-rune against solved_plaintext_runes.json (prior research) when given.
Usage: python3 decrypt_solved.py [path/to/solved_plaintext_runes.json]
Writes ../results/sections.json and ../results/plaintexts.txt
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lpcore import *

P = pages()
def vals(ps): return [IDX[c] for p in ps for c in P[p] if c in IDX]
def text(ps): return ''.join(P[p] for p in ps)

def key_runes(word):
    word = word.replace('V', 'U').replace('K', 'C')
    order = sorted(range(29), key=lambda v: -len(LAT[v])); out = []; i = 0
    while i < len(word):
        v = next(v for v in order if word.startswith(LAT[v], i)); out.append(v); i += len(LAT[v])
    return out

# ---- the primitives -------------------------------------------------------
def direct(c): return list(c)
def atbash(c, shift=0): return [(28 - x + shift) % 29 for x in c]

def stream_decrypt(c, keyfn, is_literal_f):
    """p = c - k_j (mod 29). A literal plaintext F is written as a bare F rune and
    does not consume a key position (the 'F interrupter')."""
    out, j, lit = [], 0, []
    for i, x in enumerate(c):
        if x == 0 and is_literal_f(i, j):
            out.append(0); lit.append(i); continue
        out.append((x - keyfn(j)) % 29); j += 1
    return out, lit, j

def _bigram_model():
    """English rune bigrams from the solved pages that use no key (Warning, direct pages)."""
    import math
    ref = atbash(vals((0,))) + vals((3,)) + vals((8, 9, 10, 11)) + vals((14,))
    cnt = [[1.0] * 29 for _ in range(29)]
    for a, b in zip(ref, ref[1:]): cnt[a][b] += 1
    return [[math.log(cnt[a][b] / sum(cnt[a])) for b in range(29)] for a in range(29)]

def solve_interrupters(c, keyfn, beam=256):
    """Find the literal-F positions blind (no reference plaintext): beam search over
    'literal or enciphered' at every cipher F, scored by rune-bigram log-likelihood of
    the whole decryption. Returns the best set of literal-F indices."""
    lp = _bigram_model()
    fpos = [i for i, x in enumerate(c) if x == 0]
    def decode(lit):
        out, j = [], 0
        for i, x in enumerate(c):
            if x == 0 and i in lit: out.append(0); continue
            out.append((x - keyfn(j)) % 29); j += 1
        return out
    def score(lit, upto):
        o = decode(lit)[:upto]
        return sum(lp[a][b] for a, b in zip(o, o[1:]))
    states = [frozenset()]
    for n, f in enumerate(fpos):
        horizon = fpos[n + 1] + 12 if n + 1 < len(fpos) else len(c)
        cand = {s | {f} for s in states} | set(states)
        states = sorted(cand, key=lambda s: -score(s, horizon))[:beam]
    return set(max(states, key=lambda s: score(s, len(c))))

PR = primes(2000)
SECTIONS = [
  # (id, title, transcription pages, method label, decrypt function)
  ('warning', 'A WARNING', (0,), 'Atbash (p = 28 - c)', lambda c: (atbash(c), [])),
  ('welcome', 'WELCOME / SOME WISDOM / AN INSTRUCTION', (1, 2), 'Vigenere, key DIVINITY, p = c - k, literal F does not advance the key', 'vig:DIVINITY'),
  ('wisdom1', 'SOME WISDOM + KNOW THIS square', (3,), 'none (runes are plaintext)', lambda c: (direct(c), [])),
  ('koan1', 'A KOAN / AN INSTRUCTION', (4, 5, 6, 7), 'Atbash then +3 (p = 28 - c + 3)', lambda c: (atbash(c, 3), [])),
  ('loss', 'THE LOSS OF DIVINITY / SOME WISDOM / AN INSTRUCTION', (8, 9, 10, 11), 'none (runes are plaintext)', lambda c: (direct(c), [])),
  ('koan2', 'A KOAN (the I)', (12, 13), 'Vigenere, key FIRFUMFERENFE, p = c - k, literal F does not advance the key', 'vig:FIRFUMFERENFE'),
  ('instr', 'AN INSTRUCTION + KNOW THIS square', (14,), 'none (runes are plaintext)', lambda c: (direct(c), [])),
  ('anend', 'AN END', (71,), 'Totient stream: k_j = phi(p_j) = p_j - 1 over the primes 2,3,5,..., p = c - k, literal F does not advance', 'totient'),
  ('parable', 'PARABLE', (72,), 'none (runes are plaintext)', lambda c: (direct(c), [])),
]

def main():
    ref = None
    if len(sys.argv) > 1: ref = json.load(open(sys.argv[1]))
    res = []; txt = []
    for sid, title, ps, label, fn in SECTIONS:
        c = vals(ps); info = {}
        if isinstance(fn, str):
            keyfn = (lambda j, k=key_runes(fn[4:]): k[j % len(k)]) if fn.startswith('vig') else (lambda j: (PR[j] - 1) % 29)
            lit = solve_interrupters(c, keyfn)
            pl, lit, used = stream_decrypt(c, keyfn, lambda i, j: i in lit)
            info = {'literal_F_index': lit, 'cipher_F_index': [i for i, x in enumerate(c) if x == 0], 'key_positions_used': used}
            if fn.startswith('vig'): info['key_runes'] = key_runes(fn[4:])
            else: info['last_prime'] = PR[used - 1]
        else:
            pl, _ = fn(c)
        info['plain_F_count'] = pl.count(0)
        match = None
        if ref:
            r = sum((ref[str(p)]['plain'] for p in ps), [])
            match = [sum(a == b for a, b in zip(pl, r)), len(r)]
        rendered = render(text(ps), pl)
        res.append(dict(id=sid, title=title, pages=list(ps), images=[img_of(p) for p in ps],
                        lp2_file=[f'{p-15}.jpg' for p in ps if p >= 15], method=label,
                        n_runes=len(c), check_vs_reference=match, plaintext=rendered, **info))
        txt.append(f'== {title}  (pages {list(ps)}, images {[img_of(p) for p in ps]})\n   {label}\n   match: {match}  {info}\n{rendered}\n')
        print(sid, len(c), 'match', match, {k: v for k, v in info.items() if k != 'key_runes'})
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results'); os.makedirs(out, exist_ok=True)
    json.dump(res, open(os.path.join(out, 'sections.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(out, 'plaintexts.txt'), 'w').write('\n'.join(txt))

if __name__ == '__main__': main()
