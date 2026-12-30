"""The fitted toy encrypter of T422 (30 Dec 2026), for use as the standard synthetic null: books that carry all 12 known
LP2 fingerprints and nothing else. ASSUMPTIONS: LP1 plaintext stand-in, even/odd word flag, knobs set from LP2's own counts.
Use: from bench import machine; ws = machine.book(rng)  -> 2,896 cipher words (lists of rune values)."""
import importlib.util
_s = importlib.util.spec_from_file_location('t422', '/mnt/project-files/lab-architecture/tests/T422/t422.py')
t422 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t422)
RULES = {**t422.BASE, 'order': 'split', 'mix': 0.2, 'echo': 'copy2', 'near': 'skip1', 'first': 0.9, 'aff': 0.03}


def book(rng, **changes):
    return t422.build({**RULES, **changes}, rng)
