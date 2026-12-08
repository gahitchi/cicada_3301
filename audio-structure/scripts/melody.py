# T386: rune contents as sound. Gematria primes read as pitch (intervals, contour) and as waveform (best sine per section, phase agreement). LP2 vs own shuffles; LP1 cipher and plaintext as controls.
import csv,numpy as np
A='/mnt/project-files/atomic/'; rng=np.random.default_rng(17)
PR=np.array([2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109])
R=[r for r in csv.DictReader(open(A+'runes.csv')) if r['kind']=='rune']
L2=[int(r['value']) for r in R if 17<=int(r['img'])<=72]
SEC=[729,1145,1729,1903,1021,1433,1680,3008,308]; cut=np.r_[0,np.cumsum(SEC)]
lp2=[np.array(L2[cut[i]:cut[i+1]]) for i in range(9)]
L1=[r for r in R if (int(r['img'])<=16 or int(r['img'])>=73) and r['plain_value']!='']
segs=sorted(set(r['segment'] for r in L1),key=int)
lp1c=[np.array([int(r['value']) for r in L1 if r['segment']==s]) for s in segs]
lp1p=[np.array([int(r['plain_value']) for r in L1 if r['segment']==s]) for s in segs]
lp1c=[a for a in lp1c if len(a)>=60]; lp1p=[a for a in lp1p if len(a)>=60]
CONS=np.array([0,702,498,386,316,884,814])  # octave/unison class, fifth, fourth, M3, m3, M6, m6
def stats(parts):
    cons=smooth=turns=uni=n=0
    for a in parts:
        p=PR[a]; lo=np.minimum(p[:-1],p[1:]); hi=np.maximum(p[:-1],p[1:]); eq=lo==hi
        c=(1200*np.log2(hi/lo))%1200; d=np.min(np.abs(c[:,None]-CONS[None,:]),1); d=np.minimum(d,1200-c*(c>600)) if False else d
        d=np.minimum(d,np.abs(1200-c))
        cons+=int(((d<=15)&~eq).sum()); uni+=int(eq.sum())
        di=np.diff(a); smooth+=int(((np.abs(di)<=2)&(di!=0)).sum())
        s=np.sign(di); s=s[s!=0]; turns+=int((s[1:]!=s[:-1]).sum()); n+=len(a)-1
    return dict(steps=n,consonant=cons,unison=uni,smooth=smooth,turns=turns)
def wave(parts,Pmax=400):
    best=[]; phases={}
    for a in parts:
        z=(PR[a]-PR[a].mean())/PR[a].std(); N=len(z); t=np.arange(N)
        Ps=np.arange(2,min(Pmax,N//3)+1); pw=[]
        for P in Ps:
            e=np.exp(-2j*np.pi*t/P); c=(z*e).sum(); pw.append(abs(c)**2/N)
            if P<=60: phases.setdefault(P,[]).append(c/abs(c))
        pw=np.array(pw); best.append((int(Ps[pw.argmax()]),pw.max()))
    Rmax=max(abs(np.mean(v)) for v in phases.values()); Rbest=max(phases,key=lambda P:abs(np.mean(phases[P])))
    return best,Rmax,Rbest
def shuf(parts): return [rng.permutation(a) for a in parts]
for nm,parts in (('LP2 cipher',lp2),('LP1 cipher',lp1c),('LP1 plain',lp1p)):
    s=stats(parts); sh=[stats(shuf(parts)) for _ in range(300)]
    print(f'== {nm}: {len(parts)} parts, {s["steps"]} steps')
    for k in ('consonant','unison','smooth','turns'):
        v=np.array([x[k] for x in sh]); print(f'  {k:9s} real {s[k]:5d}  shuffles median {int(np.median(v)):5d}  range {v.min()}-{v.max()}  shuffles >= real {int((v>=s[k]).sum())}/300  <= real {int((v<=s[k]).sum())}/300')
    b,Rm,Rb=wave(parts); shw=[wave(shuf(parts)) for _ in range(100)]
    shmax=np.array([max(p for _,p in w[0]) for w in shw]); shR=np.array([w[1] for w in shw])
    print('  best sine per part (period, power):',[(P,round(p,1)) for P,p in b])
    print(f'  largest sine power {max(p for _,p in b):.1f}; shuffles median {np.median(shmax):.1f}, >= real {int((shmax>=max(p for _,p in b)).sum())}/100')
    print(f'  phase agreement across parts (periods 2-60): best period {Rb}, resultant {Rm:.3f}; shuffles median {np.median(shR):.3f}, >= real {int((shR>=Rm).sum())}/100')
