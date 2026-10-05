"""Batch 3: where the solved text names its own methods vs where it uses them, and which earlier sections the end
pages (AN END, PARABLE) draw their words from. Solved text only (decryption-schema sections.json)."""
import json, re, collections
S = json.load(open('/mnt/project-files/decryption-schema/results/sections.json'))
plain = {'wisdom1', 'loss', 'instr', 'parable'}
words = {s['id']: re.findall(r'[A-Z]+', s['plaintext']) for s in S}
def find(stem):
    return [(s['id'], 'plain' if s['id'] in plain else 'enciphered', n) for s in S
            for n in [sum(1 for w in words[s['id']] if w.startswith(stem))] if n]
print("Method names in the text (book spelling: U for V, C for K, NG/IA runes):")
for label, stem in (('DIVINITY (key of welcome)', 'DIUINIT'), ('CIRCUMFERENCE (key of koan2)', 'CIRCUMFERENC'),
                    ('PRIME / PRIMALITY (anend key)', 'PRIM'), ('TOTIENT (anend key)', 'TOTIENT'),
                    ('ENCRYPT', 'ENCRYPT'), ('ATBASH / REVERSE / MIRROR', 'REUERS'), ('SHIFT', 'SHIFT'), ('NUMBER', 'NUMBER')):
    print(f"  {label:32s}", find(stem) or 'never named')
STOP = set('A AN THE OF TO AND IS IT IN OR WE OUR YOU YOUR ARE THAT THIS THERE WHAT WHO FOR BE BY ON AS NOT ALL WILL WITH AT'.split())
print("\nEnd pages: each content word and the other sections it occurs in")
for end in ('anend', 'parable'):
    print(f"  {end}:")
    for w in dict.fromkeys(words[end]):
        if w in STOP or len(w) < 3: continue
        where = [(s['id'], 'P' if s['id'] in plain else 'E') for s in S if s['id'] != end and w in words[s['id']]]
        print(f"     {w:16s} {where if where else '-'}")
