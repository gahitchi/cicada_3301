"""Fourier / frequency view of LP2 along reading routes (T287 draft).
Grid = transcription char grid per page (line x col, separators included) and rune-only grid.
Signals: rune identity (key-masked, via coincidence autocorrelation = summed power spectrum of the 29
indicator channels), separator indicator (key-free), red ink (key-free)."""
import pandas as pd, numpy as np, json, sys
rng=np.random.default_rng(287)
c=pd.read_csv('/mnt/project-files/atomic/chars.csv')
c=c[(c.page>=15)&(c.page<=70)&c.line.notna()&c.kind.isin(['rune','word_sep','clause_sep','digit','latin'])]
PAGES=sorted(c.page.unique())
def page_grid(p, rune_only=False):
    d=c[c.page==p]
    if rune_only: d=d[d.kind=='rune']
    rows=[]
    for ln,g in d.groupby('line'):
        g=g.sort_values('col')
        rows.append(list(zip(g.kind=='rune', g.value.fillna(-1).astype(int), g.red.fillna(0)>0.5)))
    return rows
def route(rows, name):
    if not rows: return []
    H=len(rows); W=max(len(r) for r in rows)
    cells=[(i,j) for i in range(H) for j in range(len(rows[i]))]
    S=set(cells)
    if name=='read': order=cells
    elif name=='reverse': order=cells[::-1]
    elif name=='boustro': order=[(i,j) for i in range(H) for j in (range(len(rows[i])) if i%2==0 else range(len(rows[i])-1,-1,-1))]
    elif name=='column': order=[(i,j) for j in range(W) for i in range(H) if (i,j) in S]
    elif name=='column_boustro': order=[(i,j) for j in range(W) for i in (range(H) if j%2==0 else range(H-1,-1,-1)) if (i,j) in S]
    elif name=='diag': order=[(i,s-i) for s in range(H+W) for i in range(H) if (i,s-i) in S]
    elif name=='antidiag': order=[(i,j) for s in range(-W,H) for i in range(H) for j in [i-s] if (i,j) in S]
    elif name=='spiral':
        order=[];t,b,l,r=0,H-1,0,W-1
        while t<=b and l<=r:
            order+= [(t,j) for j in range(l,r+1)]; t+=1
            order+= [(i,r) for i in range(t,b+1)]; r-=1
            if t<=b: order+= [(b,j) for j in range(r,l-1,-1)]; b-=1
            if l<=r: order+= [(i,l) for i in range(b,t-1,-1)]; l+=1
        order=[x for x in order if x in S]
    return [rows[i][j] for i,j in order]
ROUTES=['read','reverse','boustro','column','column_boustro','diag','antidiag','spiral']
