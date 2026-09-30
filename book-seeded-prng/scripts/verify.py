"""Check the C generator programs against native PHP 8.4, Ruby 3.3, Perl 5.38, Java, CPython 3.11 and glibc (ctypes)."""
import sys, ctypes, numpy as np
sys.path.insert(0, '.'); import bsplib as B
PL = [(i*7 + i//3) % 29 for i in range(2000)]
MAPFAM = {('php7', 3): 'php7', ('ruby', 6): 'ruby', ('perl', 9): 'perl', ('java', 7): 'java', ('java', 8): 'java', ('py3', 0): 'py3', ('py3', 1): 'py3', ('py3', 2): 'py3'}
ok = bad = 0
for s in (3301, 1033, 0, 1595277641):
    for line in open('../verify/native_%d.txt' % s):
        name, mp, cm, vals = line.split(); mp = int(mp[3:]); cm = int(cm[2:]); nat = [int(x) for x in vals.split(',')]
        fams = [name] + (['rubyg'] if name == 'ruby' else [])
        res = []
        for fam in fams:
            W = B.raw(fam, B.init_words(fam, s), 6000*3)[:6000] if False else B.raw(fam, B.init_words(fam, s))
            # 2000 runes need more units than MAXW for some programs: compare the prefix the C side can produce
            c, used = B.encrypt((mp, B.FAM[fam]['cf'], cm), 0, W, PL[:1000])
            res.append((fam, list(c) == nat[:1000]))
        good = any(r[1] for r in res); ok += good; bad += not good
        print(s, name, 'map', mp, 'cm', cm, res)
# glibc via ctypes
libc = ctypes.CDLL('libc.so.6')
for s in (3301, 1033, 1, 1595277641):
    libc.srandom(ctypes.c_uint(s)); nat = [libc.random() for _ in range(50)]
    W = B.raw('glibc', B.init_words('glibc', s)); m = [int(x) for x in W[:50]] == nat; ok += m; bad += not m; print('glibc', s, m)
print('OK', ok, 'BAD', bad)
