"""Shared LP2 loader for the statements lane. LP2 = img 17-72 (transcription pages 15-70).
words: list of dicts (gid, img, line, length, values, sent, sec, half). Sentences split at clause_sep,
paragraph_end, segment_end (as connected/scripts/sentences.py)."""
import csv
B = '/mnt/project-files/'
SECS = [(1,17,19,'P'),(2,20,24,'M'),(3,25,31,'M'),(4,32,39,'M'),(5,40,43,'P'),(6,44,49,'P'),(7,50,56,'M'),(8,57,70,'M'),(9,71,72,'P')]
def sec_of(img):
    for s,a,b,k in SECS:
        if a <= img <= b: return s
    return None
def half_of(img): return 'A' if img <= 44 else 'B'
def load():
    C = list(csv.DictReader(open(B+'atomic/chars.csv')))
    words = []; sent = 0; inword = False; cur = None; para = 0
    for r in C:
        img = int(r['img']) if r['img'] else None
        k = r['kind']
        if k == 'rune':
            if img is None or not (17 <= img <= 72): continue
            if not inword:
                cur = dict(img=img, line=int(r['line']), length=0, values=[], sent=sent, para=para,
                           red=0, gid=len(words), first_rune=int(r['rune_gid']))
                words.append(cur); inword = True
            cur['length'] += 1; cur['values'].append(int(r['value'])); cur['red'] += float(r['red'] or 0) > 0.5
        else:
            if k in ('word_sep','clause_sep','paragraph_end','segment_end'): inword = False
            if k in ('clause_sep','paragraph_end','segment_end') and words and words[-1]['sent'] == sent: sent += 1
            if k in ('paragraph_end','segment_end'): para += 1
    for w in words:
        w['sec'] = sec_of(w['img']); w['half'] = half_of(w['img'])
    return words
if __name__ == '__main__':
    W = load(); print(len(W), 'words', sum(w['length'] for w in W), 'runes', len({w['sent'] for w in W}), 'sentences')
