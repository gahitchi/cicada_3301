"""Library-exact generators and cipher programs, from the T120 C engine (book-seeded-prng/scripts/bsp.c, read-only).

Families: py3 py2 php7 php5 ruby rubyg java perl glibc msvc. A program is (key map, coin-float id, coin model);
key maps reproduce each language's rand-to-29 call exactly, including rejection sampling, which is why
library sweeps go through here and not through cipher.KeySource (one draw per key).
Coin models in the C engine: cm0 independent coin, cm1-cm3 coin from the same generator (see bsp.c header).

    from bench import gens
    W = gens.raw('py3', gens.init_words('py3', 1033))     # raw 32-bit (or 48-bit) outputs
    gens.setup(); gens.decode(prog, mode, W, start, n)     # fast skip-aware decode, T120 scoring
"""
import sys
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts')
import bsplib as _B   # noqa: E402

FAM, programs, init_words, raw, encrypt, decode, setup = _B.FAM, _B.programs, _B.init_words, _B.raw, _B.encrypt, _B.decode, _B.setup
STARTS = _B.STARTS
