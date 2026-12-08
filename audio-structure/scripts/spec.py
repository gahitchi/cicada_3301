import numpy as np, sys
names=[('761',44100),('inter',44100),('c03',24000)]
P=sys.argv[1]
NOTES='C C# D D# E F F# G G# A A# B'.split()
for n,sr in names:
    x=np.fromfile(f'{P}/pcm/{n}.f32',dtype='<f4').reshape(-1,2); m=x.mean(1)
    print(f'== {n}: samples/ch {len(m)}, {len(m)/sr:.4f} s, L-R corr {np.corrcoef(x[:,0],x[:,1])[0,1]:.4f}, side/mid rms {np.std(x[:,0]-x[:,1])/np.std(x[:,0]+x[:,1]):.4f}')
    N=65536 if len(m)>200000 else 8192
    hop=N//2; w=np.hanning(N); acc=np.zeros(N//2+1); k=0
    for i in range(0,len(m)-N,hop):
        acc+=np.abs(np.fft.rfft(m[i:i+N]*w))**2; k+=1
    acc/=k; f=np.fft.rfftfreq(N,1/sr)
    db=10*np.log10(acc+1e-20)
    # local peaks: > neighbours within +-8 bins and 15 dB over 200-bin median
    from numpy.lib.stride_tricks import sliding_window_view as sw
    pk=[]
    for i in range(10,len(db)-10):
        if db[i]==db[i-8:i+9].max():
            lo,hi=max(0,i-200),min(len(db),i+200)
            pr=db[i]-np.median(db[lo:hi])
            if pr>15: pk.append((db[i],f[i],pr))
    pk.sort(reverse=True)
    print(' top tonal peaks (Hz, dB, prominence):',[(round(b,1),round(a,1),round(c,1)) for a,b,c in pk[:14]])
    hb=[(round(b,1),round(c,1)) for a,b,c in pk if b>12000]
    print(' tonal peaks >12 kHz:',hb[:10])
    # band cutoff: highest freq with energy within 60 dB of max
    print(' spectrum cutoff (-60 dB):', round(f[np.where(db>db.max()-60)[0].max()],1),'Hz')
    # chroma
    ch=np.zeros(12)
    for i in range(1,len(f)):
        if 55<f[i]<4000: ch[int(round(12*np.log2(f[i]/261.6256)))%12]+=acc[i]
    o=np.argsort(ch)[::-1]; print(' strongest pitch classes:',[NOTES[i] for i in o[:5]])
    # tempo: onset envelope from 1024-hop spectral flux
    if len(m)>200000:
        H=512; fr=1024; E=[]
        prev=None
        for i in range(0,len(m)-fr,H):
            s=np.abs(np.fft.rfft(m[i:i+fr]*np.hanning(fr)))
            if prev is not None: E.append(np.maximum(s-prev,0).sum())
            prev=s
        E=np.array(E); E-=E.mean()
        ac=np.correlate(E,E,'full')[len(E)-1:]
        fps=sr/H; lags=np.arange(len(ac))
        bpm=60*fps/lags[1:]; sel=(bpm>50)&(bpm<200)
        best=lags[1:][sel][np.argsort(ac[1:][sel])[::-1][:5]]
        print(' tempo candidates (BPM):',[round(60*fps/l,1) for l in best])
