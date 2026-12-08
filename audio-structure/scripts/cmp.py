class sp:
  @staticmethod
  def factorint(n):
    f={};d=2
    while d*d<=n:
      while n%d==0: f[d]=f.get(d,0)+1; n//=d
      d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
A={ # own measurements, integer forms
'761 name':761,'761 tag number':1595277641,'761 bytes':4010732,'761 frames':6395,'761 samples':7365632,'761 seconds':167,'761 ms':167021,
'761 ID3 size':196,'761 LAME delay':576,'761 LAME pad':1984,'761 tone Hz':15646,'761 low Hz':59,'761 peak2 Hz':410,'761 peak3 Hz':492,'761 kbps':192,
'inter bytes':6651873,'inter frames':10610,'inter samples':12222720,'inter seconds':277,'inter ms':277159,'inter ID3 size':44,'inter D2 Hz':73,'inter A Hz':440,
'c03 bytes':9288,'c03 frames':129,'c03 samples':74304,'c03 ms':3096,'c03 rate':24000,'c03 kbps':24,'c03 peak1 Hz':788,'c03 peak2 Hz':888,
'mid bytes':10889,'mid tpq':96,'mid bpm':120,'mid notes':1272,'mid ticks1':81912,'mid ticks2':93936,'mid tr1 len':4765,'mid tr2 len':6044,'mid pitches':15,
'sample rate':44100}
T=[729,1145,1729,1903,1021,1433,1680,3008,308,12956,2896,168,604,16,12,541,19]
for k,v in A.items():
    print(f'{k:16s} {v:>11d}  {sp.factorint(v)}')
def score(TT):
    eq=sum(1 for v in A.values() for t in TT if v==t)
    dv=sum(1 for v in A.values() for t in TT if t>=100 and v%t==0)
    return eq,dv
real=score(T); print('real (equal, divisible by target>=100):',real,[ (k,t) for k,v in A.items() for t in T if v==t or (t>=100 and v%t==0)])
import statistics
nb=[score([t+d for t in T]) for d in range(-50,51) if d]
for i,nm in enumerate(['equal','divisible']):
    xs=[s[i] for s in nb]; print(nm,'real',real[i],'neighbour median',statistics.median(xs),'max',max(xs),'neighbour sets >= real',sum(x>=real[i] for x in xs),'of',len(xs))
