"""T182 (2026-10-02): stage phrases (death / burial / emergence themes matching the LP2 pictures, plus every sentence of the short sacred texts
in directions/sources) as passwords of the T120 generators and T130 crypto streams, reseeded at every page/segment/heading start.
Usage: python3 t182.py build | t120 | t130"""
import sys, os, re, json, glob
from multiprocessing import Pool
OUT = '/mnt/project-files/image-key/'
sys.path.insert(0, OUT + 'scripts'); import t180a as A
HAND = """EXPERIENCE YOUR DEATH|TAKE UP YOUR CROSS|TAKE UP HIS CROSS AND FOLLOW ME|IT IS FINISHED|CONSUMMATUM EST|INTO THY HANDS I COMMEND MY SPIRIT|
ELI ELI LAMA SABACHTHANI|I AM THE RESURRECTION AND THE LIFE|I AM THE WAY THE TRUTH AND THE LIFE|DUST TO DUST|ASHES TO ASHES DUST TO DUST|MEMENTO MORI|
DIE BEFORE YOU DIE|AS ABOVE SO BELOW|SOLVE ET COAGULA|VITRIOL|VISITA INTERIORA TERRAE RECTIFICANDO INVENIES OCCULTUM LAPIDEM|KNOW THYSELF|NOSCE TE IPSUM|
GNOTHI SEAUTON|THE KINGDOM OF GOD IS WITHIN YOU|EVERY MAN AND EVERY WOMAN IS A STAR|DO WHAT THOU WILT SHALL BE THE WHOLE OF THE LAW|LOVE IS THE LAW LOVE UNDER WILL|
COMING FORTH BY DAY|THE BOOK OF THE DEAD|BARDO THODOL|LIBERATION THROUGH HEARING|GATE GATE PARAGATE PARASAMGATE BODHI SVAHA|OM MANI PADME HUM|CARPE DIEM|
TEMPUS FUGIT|INRI|IESUS NAZARENUS REX IUDAEORUM|IN HOC SIGNO VINCES|REQUIESCAT IN PACE|DEATH IS NOT THE END|ETERNAL RETURN|VANITY OF VANITIES ALL IS VANITY|
TO EVERY THING THERE IS A SEASON|A TIME TO BE BORN AND A TIME TO DIE|EXCEPT A CORN OF WHEAT FALL INTO THE GROUND AND DIE IT ABIDETH ALONE|
O DEATH WHERE IS THY STING|O GRAVE WHERE IS THY VICTORY|WE SHALL NOT ALL SLEEP BUT WE SHALL ALL BE CHANGED|BEHOLD I MAKE ALL THINGS NEW|
I DIED AS A MINERAL AND BECAME A PLANT|THE WOUND IS THE PLACE WHERE THE LIGHT ENTERS YOU|I KNOW THAT I HUNG ON A WINDY TREE NINE LONG NIGHTS|
HE WHO SAW THE DEEP|THE DESCENT OF INANNA|THE DESCENT OF ISHTAR|DESCENT INTO THE UNDERWORLD|THE DARK NIGHT OF THE SOUL|NIGREDO|ALBEDO|RUBEDO|CITRINITAS|
THE GREAT WORK|MAGNUM OPUS|PHILOSOPHERS STONE|THE PHOENIX RISES FROM THE ASHES|BORN AGAIN|EXCEPT A MAN BE BORN AGAIN|THE LAST SHALL BE FIRST|
LET THE DEAD BURY THEIR DEAD|THE TREE OF LIFE|THE TREE OF KNOWLEDGE OF GOOD AND EVIL|BY THEIR FRUITS YE SHALL KNOW THEM|I AM THE VINE YE ARE THE BRANCHES|
THE ROOT OF ALL|AN END TO SELF|THE END OF ALL THINGS|THE GREAT JOURNEY|THE PILGRIM|PILGRIMAGE|THE PATH LIES EMPTY|EPIPHANY SEEKS THE DEVOTED|
ALL THAT LIVES IS HOLY|FOR ALL IS SACRED|SHED OUR OWN CIRCUMFERENCES|LIKE THE INSTAR TUNNELING TO THE SURFACE|FIND THE DIVINITY WITHIN AND EMERGE|
THE INSTAR EMERGES|IN THE BEGINNING WAS THE WORD|FIAT LUX|LET THERE BE LIGHT|ALPHA AND OMEGA|I AM ALPHA AND OMEGA THE BEGINNING AND THE END|
THE BEGINNING AND THE END|TETELESTAI|ZHUANGZI DREAMED HE WAS A BUTTERFLY|THE CICADA SHELL|UTSUSEMI|TITHONUS|THE MAYFLY LIVES ONE DAY|EPHEMERAL|
THE BODY IS A TOMB|SOMA SEMA|THE SOUL IS IMMORTAL|ENTER BY THE NARROW GATE|SEEK AND YOU WILL FIND|SEEK AND YOU WILL BE FOUND|KNOCK AND IT SHALL BE OPENED|
THE TRUTH SHALL MAKE YOU FREE|NOTHING IS TRUE EVERYTHING IS PERMITTED|THE MAP IS NOT THE TERRITORY|DEATH AND REBIRTH|DEATH OF THE EGO|EGO DEATH|
THE SELF|THE VOID|SUNYATA|NIRVANA|SAMSARA|MOKSHA|ANATTA|ANICCA|DUKKHA|THE WHEEL OF LIFE|BHAVACAKRA|ALL CONDITIONED THINGS ARE IMPERMANENT|
NUNC DIMITTIS|DIES IRAE|ARS MORIENDI|THE ART OF DYING|DANSE MACABRE|ET IN ARCADIA EGO|SIC TRANSIT GLORIA MUNDI|PER ASPERA AD ASTRA|
LUX IN TENEBRIS|POST TENEBRAS LUX|EX NIHILO|ORDO AB CHAO|IGNIS NATURA RENOVATUR INTEGRA|ROSY CROSS|ROSICRUCIAN|ROSAE CRUCIS|GOLGOTHA THE PLACE OF THE SKULL"""
KW = re.compile(r'\b(DEATH|DEAD|DIE|DIES|DIED|DYING|CROSS|TREE|TREES|ROOT|ROOTS|VINE|BODY|CORPSE|GRAVE|TOMB|SHROUD|WING|WINGS|RISE|RISEN|BORN|BIRTH|LIFE|'
                r'LIGHT|EMERGE|WITHIN|BURIED|EARTH|SEED|SHELL|SOUL|SPIRIT|ETERNAL|INFINITE|END|BEGINNING|DARK|DARKNESS|SLEEP)\b')
def build():
    S = {}
    for p in HAND.replace('\n', '').split('|'):
        p = p.strip()
        if p:
            for f in A.forms(p): S[f] = 'hand'
            S[A.rune_str(p)] = 'hand-runes'
    for f in glob.glob('/mnt/project-files/directions/sources/*.txt'):
        if 'clean' in f: continue
        t = re.sub(r'\s+', ' ', open(f, errors='ignore').read())
        for sent in re.split(r'(?<=[.!?;:])\s+', t):
            u = ' '.join(re.findall(r"[A-Z']+", sent.upper()))
            if 3 <= len(u.split()) <= 40 and KW.search(u):
                S.setdefault(u, os.path.basename(f)); S.setdefault(u.replace("'", ''), os.path.basename(f))
    old = json.load(open('/mnt/project-files/book-seeded-prng/results/seeds.json'))['strings']
    new = {k: v for k, v in S.items() if k not in old}
    json.dump(dict(strings=new, numbers={}), open(OUT + 'results/t182_seeds.json', 'w'), ensure_ascii=False, indent=0)
    import collections; print('strings', len(S), 'new', len(new), collections.Counter(v for v in new.values()).most_common(12))
def seeds(): return list(json.load(open(OUT + 'results/t182_seeds.json'))['strings']), []
def t120():
    sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts'); os.chdir('/mnt/project-files/book-seeded-prng/scripts'); import run as R
    R.STRS, R.NUMS = seeds(); r = R.search(R.B.REAL, fams=['py3', 'py2']); r['top'] = r['top'][:20]
    json.dump(r, open(OUT + 'results/t182_t120_real.json', 'w'), indent=1)
    print('T120 engine (py3/py2 string seeds): best %.3f candidates %d hits %d %ds' % (r['best'], r['n_candidates'], r['n_hits'], r['seconds']))
def t130():
    keys = seeds()[0]
    with Pool(4, initializer=A._init) as p: R = p.map(A._one, keys, chunksize=8)
    b = max(R, key=lambda r: r[1]); bi = max(R, key=lambda r: r[2]); hits = [dict(h, key=r[0]) for r in R for h in r[3]]
    json.dump(dict(n_keys=len(keys), best=b[1], best_key=b[0], bestioc=bi[2], bestioc_key=bi[0], hits=hits[:200]), open(OUT + 'results/t182_t130_real.json', 'w'), indent=1)
    print('T130 engine: keys %d best %.3f (%s) ioc %.3f (%s) hits %d' % (len(keys), b[1], b[0][:50], bi[2], bi[0][:50], len(hits)))
if __name__ == '__main__': {'build': build, 't120': t120, 't130': t130}[sys.argv[1]]()
