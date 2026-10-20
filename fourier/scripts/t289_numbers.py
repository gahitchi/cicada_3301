import pandas as pd, numpy as np, json, string
l=pd.read_csv('/mnt/project-files/atomic/lines.csv')
# base-60 block, img 66-68 (pages 64-66), reading order
A=string.digits+string.ascii_uppercase+string.ascii_lowercase[:24]
pairs=[]
for p in (64,65,66):
    for t in l[l.page==p].text:
        if t and t[0].isdigit(): pairs+=t.split('-')
B=[A.index(x[0])*60+A.index(x[1]) for x in pairs]
T30=[int(x) for p in [30] for t in l[l.page==p].text if t[0].isdigit() for x in t.split('-')]
json.dump(dict(base60_tokens=pairs,base60_values=B,p30=T30),open('/mnt/project-files/fourier/t289/numbers.json','w'))
print(len(pairs),min(B),max(B),len(set(B)),B[:16]); print(T30)
