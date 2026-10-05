# T330: do the odd sections (s1,s3,s5,s7,s9; all six layout exceptions) differ from the even ones in the text? raw counts
import csv, collections
A='/mnt/project-files/atomic/'
R=[r for r in csv.DictReader(open(A+'runes.csv')) if 17<=int(r['img'])<=72 and r['kind']=='rune']
sec=lambda i:(1 if i<=19 else 2 if i<=24 else 3 if i<=31 else 4 if i<=39 else 5 if i<=43 else 6 if i<=49 else 7 if i<=56 else 8 if i<=70 else 9)
W=collections.OrderedDict()
for r in R: W.setdefault(r['word_gid'],[]).append(r)
C=collections.OrderedDict()
for r in R: C.setdefault(r['clause_gid'],set()).add(r['word_gid'])
stat=collections.defaultdict(collections.Counter)
for g,rs in W.items():
    s=sec(int(rs[0]['img'])); c=stat[s]; v=[int(r['value']) for r in rs]; n=len(v)
    c['words']+=1; c['runes']+=n; c[f'len{min(n,9)}']+=1
    c['dbl']+=sum(v[k]==v[k+1] for k in range(n-1)); c['dslot']+=max(n-1,0)
    c['l5']+=sum(v[k]==v[k+5] for k in range(n-5)); c['l5slot']+=max(n-5,0)
    c['prime_words']+=0
for g,ws in C.items():
    s=sec(int(W[next(iter(ws))][0]['img'])); stat[s]['clauses']+=1; stat[s]['clause_words']+=len(ws)
pages={s:sorted(set(int(r['img']) for r in R if sec(int(r['img']))==s)) for s in range(1,10)}
for s in range(1,10):
    c=stat[s]; print(f"s{s} {'odd ' if s%2 else 'even'} img{pages[s][0]}-{pages[s][-1]} pages {len(pages[s])} runes {c['runes']} words {c['words']} clauses {c['clauses']} 1-rune {c['len1']} 2-rune {c['len2']} 9+ {c['len9']} dbl {c['dbl']}/{c['dslot']} lag5 {c['l5']}/{c['l5slot']}")
for name,grp in (('odd',(1,3,5,7,9)),('even',(2,4,6,8))):
    t=collections.Counter()
    for s in grp: t.update(stat[s])
    print(name,'runes',t['runes'],'words',t['words'],'clauses',t['clauses'],'runes/word x100',round(100*t['runes']/t['words']),'words/clause x10',round(10*t['clause_words']/t['clauses']),'2-rune',t['len2'],'dbl',t['dbl'],'/',t['dslot'],'lag5',t['l5'],'/',t['l5slot'])
