"""T147 language models (see ../PREREG_T147_mirror_decoder.md). Letter-level spelling (K,Q->C, V->U, Z->S); Holmes (1661) held out.
word mode: length-conditioned word-unigram tries, forward and reversed.  letter mode: Witten-Bell 5-gram over continuous letters, forward and reversed."""
import sys, os, re, json, collections
import numpy as np
sys.path.insert(0, '/mnt/project-files/directions/scripts'); sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import t144lib as T
import fplib as F
OUT = '/mnt/project-files/directions/t147/lm'; os.makedirs(OUT, exist_ok=True)
FREE_LP = -3.0
def lrunes(w):
    t = re.sub('[^A-Z]', '', w.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    return [F.L2I[ch] for ch in t if ch in F.L2I]
def training_words():
    ws = []
    for name, text in T.text_sources():
        if name == 'fp_1661': continue                       # Holmes held out
        ws += T._words(text)
    secs = json.load(open('/mnt/project-files/decryption-schema/results/sections.json'))
    for s in secs: ws += re.findall(r"[A-Z]+", s['plaintext'])
    return ws
def holmes_words():
    txt = open('/mnt/project-files/cipher-fingerprint/corpus/1661.txt', errors='ignore').read()
    a = txt.find('*** START'); return T._words(txt[a if a > 0 else 0:])[200:]

class Trie:
    """all lengths in one node table; root[L]; FREE node (any letter, FREE_LP) at index 0."""
    def __init__(self, counts, reverse):
        nodes = [dict()]; mass = [0.0]; self.root = {}
        bylen = collections.defaultdict(list)
        for w, c in counts.items(): bylen[len(w)].append((w[::-1] if reverse else w, c))
        for L, lst in sorted(bylen.items()):
            r = len(nodes); nodes.append(dict()); mass.append(0.0); self.root[L] = r
            for w, c in lst:
                n = r; mass[n] += c
                for x in w:
                    if x not in nodes[n]: nodes[n][x] = len(nodes); nodes.append(dict()); mass.append(0.0)
                    n = nodes[n][x]; mass[n] += c
        K = len(nodes); self.nxt = np.full((K, 29), -1, dtype=np.int32); self.lp = np.full((K, 29), -np.inf, dtype=np.float32)
        for n, ch in enumerate(nodes):
            for x, m in ch.items(): self.nxt[n, x] = m; self.lp[n, x] = np.log(mass[m] / mass[n])
        self.nxt[0, :] = 0; self.lp[0, :] = FREE_LP
        self.n = K
def build_word(min_count=2):
    cnt = collections.Counter()
    for w in training_words():
        r = tuple(lrunes(w))
        if r: cnt[r] += 1
    cnt = {w: c for w, c in cnt.items() if c >= min_count}
    out = {}
    for tag, rev in (('F', False), ('R', True)):
        t = Trie(cnt, rev); out[tag + '_nxt'] = t.nxt; out[tag + '_lp'] = t.lp
        out[tag + '_root'] = np.array([t.root.get(L, -1) for L in range(40)], dtype=np.int32)
    np.savez(OUT + '/word.npz', **out); print('word vocab', len(cnt), 'nodes', out['F_nxt'].shape[0], flush=True)
def build_letter(order=5):
    seq = []
    for w in training_words(): seq += lrunes(w)
    out = {}
    for tag, s in (('F', np.array(seq, dtype=np.int64)), ('R', np.array(seq[::-1], dtype=np.int64))):
        P = None
        for n in range(1, order + 1):
            idx = np.zeros(len(s) - n + 1, dtype=np.int64)
            for k in range(n): idx = idx * 29 + s[k:len(s) - n + 1 + k]
            c = np.bincount(idx, minlength=29 ** n).astype(np.float64).reshape(-1, 29)
            if n == 1: P = (c[0] + 1) / (c[0].sum() + 29); P = P.reshape(1, 29); continue
            tot = c.sum(1, keepdims=True); typ = (c > 0).sum(1, keepdims=True)
            low = P[np.arange(c.shape[0]) % P.shape[0]]                   # context h = a+h', backoff to h' (drop the oldest letter)
            P = np.where(tot > 0, (c + typ * low) / np.maximum(tot + typ, 1), low)
        out[tag + '_lp'] = np.log(P).astype(np.float32).ravel()
    np.savez(OUT + '/letter5.npz', **out); print('letter model built', len(seq), flush=True)
if __name__ == '__main__':
    if 'word' in sys.argv: build_word()
    if 'letter' in sys.argv: build_letter()
