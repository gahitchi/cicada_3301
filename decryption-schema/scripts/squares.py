"""The two KNOW THIS squares (pages 3 and 14): read words as Gematria Primus prime sums."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lpcore import *
def cell(tok): return int(tok) if tok.isdigit() else sum(PR[IDX[r]] for r in tok)
for p in (3, 14):
    body = pages()[p].split('ᚳᚾᚩᚹ-ᚦᛁᛋ./')[1].split('&')[0]
    rows = [[t for t in l.strip('/').split('-') if t] for l in body.strip().split('\n')]
    g = [[cell(t) for t in r] for r in rows]
    print(f'page {p} (image {img_of(p)})')
    for r, rr in zip(rows, g): print('  ', ' '.join(f'{t}={v}' if not t.isdigit() else t for t, v in zip(r, rr)), '| row sum', sum(rr))
    print('   col sums', [sum(g[i][j] for i in range(5)) for j in range(5)], 'diag', sum(g[i][i] for i in range(5)), sum(g[i][4-i] for i in range(5)))
    print('   symmetric under 180 deg rotation:', all(g[i][j] == g[4-i][4-j] for i in range(5) for j in range(5)))
