"""Follow-up on run 1's sub-threshold F excess (z +1.80): if run 1 left plaintext F bare (LP1 rule),
the English word OF (~3% of words) would end in a bare F, so 2-rune words ending in F would be
far above 1/29 there. Same count for every run as the comparison."""
import csv, collections, json
B = '/mnt/project-files/'
runs = [(15,17),(18,22),(23,29),(30,37),(38,41),(42,47),(48,54),(55,68),(69,70)]
words = collections.defaultdict(list)
for r in csv.DictReader(open(B+'atomic/runes.csv')):
    p = int(r['page'])
    if 15 <= p <= 70: words[r['word_gid']].append((p, int(r['value'])))
res = []
for a, b in runs:
    w2 = [w for w in words.values() if len(w) == 2 and a <= w[0][0] <= b]
    endF = sum(1 for w in w2 if w[1][1] == 0); startF = sum(1 for w in w2 if w[0][1] == 0)
    nw = sum(1 for w in words.values() if a <= w[0][0] <= b)
    res.append((a, b, nw, len(w2), endF, round(len(w2)/29, 1), round(0.03*nw, 1)))
    print("run p%d-%d words %4d  2-rune %3d  ending in F %2d (chance %.1f; bare-F OF would add ~%.0f)  starting F %d" % (a, b, nw, len(w2), endF, len(w2)/29, 0.03*nw, startF))
json.dump(res, open(B+'solved-template/lens-matrix/probe_F_run1_OF.json', 'w'))
