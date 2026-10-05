"""T233 tier 2 extra controls (the first answering-MP3 plant was found at the right byte, shift and sign but scored 26.0 < 28.9)."""
import sys, json; sys.argv = ['x']
exec(open('/mnt/project-files/lab-architecture/tests/T233/tier2.py').read().split("if __name__")[0])
from multiprocessing import Pool
specs = [('control', 'answering_mp3', 'rej232', (STARTS[5], 120_000)), ('control', 'answering_mp3', 'high5', (STARTS[10], 450_000)),
         ('control', 'phone_ogg', 'mod', (STARTS[1], 650_000)), ('control', 'phone_ogg', 'rej232', (STARTS[12], 90_000))]
if __name__ == '__main__':
    with Pool(4) as p: R = p.map(job, specs)
    out = [dict(o, recovered=bool(o['score'] > 28.87)) for s, r in zip(specs, R) for o in r if o['start'] == s[3][0]]
    json.dump(out, open(HERE + 'tier2_controls2.json', 'w'), indent=1); print(out)
