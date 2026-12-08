import csv, numpy as np
R=[r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['part']=='LP2' and r['kind']=='rune'][:12956]
W=[];cur=None
for r in R:
    if r['word_gid']!=cur: W.append([0,0]); cur=r['word_gid']
    W[-1][0]+=1; W[-1][1]+=float(r['red'])>0.5
L=np.array([w[0] for w in W]); red=np.array([w[1]>=w[0]/2 for w in W])
starts=[0,158,413,796,1233,1457,1783]  # word indices of s1..s7 starts (stream runs)
n=1783; x=L[:n].astype(float); z=(x-x.mean())/x.std(); rd=red[:n]
pairs=np.arange(n-12)
sec=np.searchsorted(starts[1:6],np.arange(n),side='right')
cross=sec[pairs]!=sec[pairs+12]
which=sec[pairs+12]  # section of the later end
rng=np.random.default_rng(393)
def report(mask_ok,tag):
    C=pairs[cross&mask_ok]; I=pairs[(~cross)&mask_ok]
    prod=z[:-12]*z[12:]
    cm=prod[C].mean(); im=prod[I].mean()
    a=np.array([prod[rng.choice(I,len(C),replace=False)].mean() for _ in range(100000)])
    b=[]
    for _ in range(10000):
        zz=rng.permutation(z); b.append((zz[C]*zz[C+12]).mean())
    b=np.array(b)
    p25,p5=np.percentile(a,25),np.percentile(a,5); s95=np.percentile(b,95)
    verdict='BOOK-WIDE' if (cm>=p25 and cm>s95) else ('SECTION' if (cm<=s95 and cm<p5) else 'UNDECIDED')
    print(f"{tag}: CROSS n={len(C)} mean {cm:.3f} | INSIDE n={len(I)} mean {im:.3f} | inside-resample p5 {p5:.3f} p25 {p25:.3f}, at or below CROSS {int((a<=cm).sum())}/100000 | shuffle p95 {s95:.3f}, at or above CROSS {int((b>=cm).sum())}/10000 -> {verdict}")
    for g,ss in [('s2+s3 starts',(1,2)),('s4+s5+s6 starts',(3,4,5))]:
        Cg=pairs[cross&mask_ok&np.isin(which,ss)]
        print(f"   {g}: n={len(Cg)} mean {prod[Cg].mean():.3f}")
    # per boundary
    print('   per boundary s2..s6:',[round(float(prod[pairs[cross&mask_ok&(which==k)]].mean()),3) for k in range(1,6)])
ok=np.ones(n-12,bool)
report(ok,'V1 all pairs')
report(~(rd[:-12]|rd[12:]),'V2 no title words')
