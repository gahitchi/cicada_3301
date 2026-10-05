"""T234 part B controls: plant 80 runes enciphered with a stretch of a pristine page image (own page) at that page's window."""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T205'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
import importlib.util as _iu; _sp = _iu.spec_from_file_location('t220test', '/mnt/project-files/lab-architecture/tests/T220/test.py'); T = _iu.module_from_spec(_sp); _sp.loader.exec_module(T)
import t205lib as D
from bench import lm
PR = '/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/lp_pristine/%02d.jpg'
PAGES = [u for u in T.UNITS if u[0] == 'page']; rng = np.random.default_rng(234); out = []
for k in range(4):
    kind, img, i = PAGES[int(rng.integers(1, len(PAGES)))]; rule = list(T.BYTE_RULES)[k]; sg = ('vig', 'beau', 'varb', 'vig')[k]
    by = np.frombuffer(open(PR % img, 'rb').read(), np.uint8).astype(np.int32); K, A = T.tables_byte(by, rule)
    pos = int(rng.integers(1000, len(by) - 2000)); p = lm.heldout_text(T.W, rng); last = int(T.C[i - 1]) if i else None; pc = []
    for x in p:
        while True:
            while A[pos] < 0: pos += 1
            kk = K[pos]; nxt = A[pos]
            y = (x + kk) % 29 if sg == 'vig' else (kk - x) % 29 if sg == 'beau' else (x - kk) % 29
            if last is None or y != last: pos = nxt; break
            coin = by[nxt]; pos = nxt + 1
            if coin < 51: break  # keep the doublet (coin byte read, as swd models)
        pc.append(y); last = y
    r = D.best(np.array(pc, np.int32), K, A); out.append(dict(img=img, rule=rule, sign=sg, score=r['score'], recovered=bool(r['score'] > 27.41 + 3)))
    print(out[-1], flush=True)
json.dump(out, open('/mnt/project-files/lab-architecture/tests/T234/controls.json', 'w'), indent=1)
