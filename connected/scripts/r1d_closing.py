"""Road R1d: sections close with a block of short sayings (LP1 template). Key-free: sentence lengths survive encryption.
P-B: sentences on each section's last page vs sentences on other pages (red title sentences excluded).
P-A: the 5 sentences after each non-opening red heading.
Null: same statistic on random page sets (P-B) / random heading positions (P-A), 20,000 draws."""
import sys, numpy as np, json
sys.path.insert(0,'/mnt/project-files/connected/scripts')
from sentences import sentences
rng=np.random.default_rng(3301)
S=sentences()
def body(s): return s['red']==0
def test_B(imgs, last_pages, label):
    ss=[s for s in S if s['img0'] in imgs and body(s)]
    pages=sorted(set(s['img0'] for s in ss))
    L=np.array([s['n_words'] for s in ss]); P=np.array([s['img0'] for s in ss])
    m=np.isin(P,last_pages); obs=np.median(L[m]); rest=np.median(L[~m])
    cand=[p for p in pages]; k=len([p for p in last_pages if p in pages])
    null=[]
    for _ in range(20000):
        pick=rng.choice(cand,k,replace=False); mm=np.isin(P,pick)
        null.append(np.median(L[mm]))
    null=np.array(null); p=(np.sum(null<=obs)+1)/(len(null)+1)
    print(f"{label}: last-page sentences n={m.sum()} median {obs} words; other pages n={(~m).sum()} median {rest}; P(random {k} pages this short) = {p:.4f}")
    return dict(label=label,n_last=int(m.sum()),median_last=float(obs),median_other=float(rest),k_pages=k,P=float(p))
def test_A(imgs, label, opening_imgs):
    idx=[i for i,s in enumerate(S) if s['img0'] in imgs]
    heads=[i for i in idx if not body(S[i]) and not (S[i]['img0'] in opening_imgs and S[i]['first_gid']==min(S[j]['first_gid'] for j in idx if S[j]['img0']==S[i]['img0']))]
    def stat(hs):
        v=[]
        for h in hs:
            got=0;j=h+1
            while j<len(S) and got<5 and S[j]['img0'] in imgs:
                if body(S[j]): v.append(S[j]['n_words']); got+=1
                j+=1
        return np.median(v), len(v)
    obs,n=stat(heads)
    bodyidx=[i for i in idx if body(S[i])]
    null=np.array([stat(rng.choice(bodyidx,len(heads),replace=False))[0] for _ in range(5000)])
    p=(np.sum(null<=obs)+1)/(len(null)+1)
    print(f"{label}: {len(heads)} internal headings, {n} following sentences, median {obs} words; null median {np.median(null)}; P = {p:.4f}")
    return dict(label=label,n_heads=len(heads),n_sent=n,median=float(obs),null_median=float(np.median(null)),P=float(p))
out={}
# LP1 calibration: sections (img runs) 01 | 03-05 | 06-09 | 10-13 | 14-16 ; last pages 01? use 05,09,13,16 (01 is a one-page section)
lp1=list(range(1,17)); lp1_last=[5,9,13,16]; lp1_open=[1,3,6,10,14]
out['LP1_B']=test_B(lp1,lp1_last,'LP1 calibration P-B')
out['LP1_A']=test_A(lp1,'LP1 calibration P-A',lp1_open)
lp2=list(range(17,73)); lp2_open=[17,20,25,32,40,44,50,57,71]; lp2_last=[19,24,31,39,43,49,56,70,72]
out['LP2_B']=test_B(lp2,lp2_last,'LP2 P-B')
out['LP2_A']=test_A(lp2,'LP2 P-A',lp2_open)
json.dump(out,open('/mnt/project-files/connected/results_r1d.json','w'),indent=1)
