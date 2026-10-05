"""Copy this folder to tests/<ID>/ after claiming the id in registry/ID_BLOCKS.md, fill prereg.md, then run."""
import sys; sys.path.insert(0, '/mnt/project-files/lab-architecture')
import numpy as np
from bench import data, lm, cipher, nulls, controls, run

ID = 'T___'
L = data.lp2(); T = lm.trigram(); rng = np.random.default_rng(0)
t = run.Test(ID, '<title>', thread='<thread title>', coverage={'key_class': ['math_sequence'], 'key_material': ['lp_numbers_artwork'],
             'stream_start': ['page0'], 'coin_model': ['independent_coin'], 'alphabet': ['gp_order']},
             instrument=['english_trigram'], null='per_stream x200', range='<exact range>')

def best_score(ct, stream):
    return max(cipher.decrypt(ct[s:s + 300], cipher.KeySource(keys=stream[:900]), prev=int(ct[s - 1]) if s else None)['lm']
               for s in L.start_positions()[:5])

stream = np.arange(2000) % 29                       # <- the candidate key stream
for k in range(3):                                  # planted controls through the same pipeline
    ct, p, _ = controls.plant(cipher.KeySource(keys=stream), start=L.start_positions()[k], rng=rng)
    t.control(f'plant {k}', best_score(ct, stream) > -2.8)
real = best_score(L.c, stream)
null = [best_score(L.c, nulls.draw(nulls.choose(stream), stream=stream, rng=rng)) for _ in range(200)]
t.real(real, null)
print(t.finish())
