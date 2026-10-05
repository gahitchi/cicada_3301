# T348: do words 12 apart (s1-s6) line up on the page (same x, lines apart)? compare x offset and line step for lag 12 vs lags 11, 13
import csv, collections, numpy as np
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
ws=list(W.values())[:1783]; L=np.array([len(w) for w in ws])
x=np.array([int(w[0]['x']) for w in ws]); ln=np.array([int(w[0]['line']) for w in ws]); im=np.array([int(w[0]['img']) for w in ws])
for lag in (11,12,13):
    same=im[:-lag]==im[lag:]; dx=np.abs(x[lag:]-x[:-lag])[same]; dl=(ln[lag:]-ln[:-lag])[same]
    lg=((L[:-lag]>=8)&(L[lag:]>=8))[same]
    print(f'lag {lag}: same-page pairs {same.sum()}, |dx|<60 px {int((dx<60).sum())}, line step {dict(sorted(collections.Counter(dl).items()))}; long-long pairs {lg.sum()} with |dx|<60: {int((dx[lg]<60).sum())}, median |dx| {int(np.median(dx[lg])) if lg.sum() else -1}')
