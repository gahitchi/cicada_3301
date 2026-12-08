"""Build the GitHub Pages site into docs/. Run: python3 site/build.py (from the repo root); docs/style.css is hand-written."""
import html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")
REPO = "https://github.com/gahitchi/cicada_3301"
def blob(p): return f"{REPO}/{'tree' if p.endswith('/') else 'blob'}/main/{p}"
E = html.escape

NAV = [("index.html", "Overview"), ("findings.html", "Findings"), ("closed.html", "Closed lanes"),
       ("open.html", "Open questions"), ("timeline.html", "Timeline")]

def page(fname, title, body, extra=""):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == fname else ""}>{n}</a>' for f, n in NAV)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} · Liber Primus structure research</title>
<link rel="stylesheet" href="style.css">
</head><body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><span class="rune">ᛚᛈ</span> Liber Primus, structure first</a>
<nav>{nav}</nav></div></header>
<main class="wrap">{body}</main>
<footer class="wrap"><p>Research by the repository owner with Claude (Anthropic), Sep-Dec 2026. Source, data and every report: <a href="{REPO}">github.com/gahitchi/cicada_3301</a>. Nothing here decrypts LP2.</p></footer>
{extra}</body></html>"""

def write(fname, title, body, extra=""):
    open(os.path.join(OUT, fname), "w").write(page(fname, title, body, extra))

LEGEND = """<div class="legend"><span class="tag own">Our measurement</span> counted by this project on LP2 itself
<span class="tag other">Others' numbers</span> from the community or earlier research, reproduced or not
<span class="tag inf">Inference</span> what we think it means; not a measurement</div>"""

# ---------- Overview ----------
overview = f"""
<section class="hero">
<h1>What is in the unsolved part of Liber Primus?</h1>
<p class="lead">Liber Primus is the runic book Cicada 3301 released in 2014. Its first part (LP1) was solved. The rest, <b>LP2</b> (page images 17-72, 12,956 runes), is still unsolved. This project did not guess keys. It asked a different question: <b>what in LP2 is not random, and what did its makers have to decide to produce it?</b></p>
</section>

<section class="grid3">
<div class="stat"><b>12,956</b><span>runes in LP2</span></div>
<div class="stat"><b>2,896</b><span>words</span></div>
<div class="stat"><b>604</b><span>lines on 56 page images</span></div>
<div class="stat"><b>9 + 2</b><span>red-opened sections, then AN END and PARABLE</span></div>
<div class="stat"><b>~440</b><span>tests logged, in date order</span></div>
<div class="stat"><b>0</b><span>decryptions</span></div>
</section>

<h2>The method</h2>
<ol class="steps">
<li><b>Structure first.</b> Look for patterns, numbers, schemes and layout rules in LP2. No key search, no brute force.</li>
<li><b>LP2 against itself.</b> Every count is compared with shuffles of LP2's own runes or words, not with outside yardsticks such as English letter statistics.</li>
<li><b>Planted controls.</b> Before a test reads LP2, it must find a pattern planted into a stand-in text of the same size. A test that cannot find a planted pattern cannot report a null.</li>
<li><b>Both halves.</b> A result counts only if it shows up in both halves of LP2 (img 17-44 and img 45-72).</li>
<li><b>Written down first.</b> Most tests have a pre-registration written before LP2 was looked at.</li>
<li><b>Three kinds of numbers, kept apart.</b> Our own measurements, other people's numbers and our inferences are labelled separately.</li>
</ol>

<h2>LP2 in one paragraph</h2>
<p><span class="tag own">Our measurement</span> The cipher is a random-looking shift mod 29 in reading order, with a rule that skips key values which would double a rune. Words are real English, but their order was changed before encryption: there is no sentence structure anywhere. Nine red openings split LP2 into sections of 729, 1,145, 1,729, 1,903, 1,021, 1,433, 1,680, 3,008 and 308 runes. Only sections 5 and 6 have prime counts. Odd sections hold every layout exception; even sections hold none.</p>
<p><span class="tag inf">Inference</span> The book was built with care. The best remaining leads are the order of the words (step 12) and the choices visible in the layout. The key itself shows no structure at the sizes we can test.</p>

<h2>Reading guide</h2>
<ul class="cards">
<li><a href="findings.html"><b>Findings</b><span>What is real, with counts and reports</span></a></li>
<li><a href="closed.html"><b>Closed lanes</b><span>What was tested and found nothing</span></a></li>
<li><a href="open.html"><b>Open questions</b><span>Where the work stands</span></a></li>
<li><a href="timeline.html"><b>Timeline</b><span>Every test in date order</span></a></li>
</ul>

<h2>Words used on this site</h2>
<dl class="gloss">
<dt>img n</dt><dd>The n-th LP page image, 0-74. LP2 is img 17-72. Community "page n" of LP2 = img n+17.</dd>
<dt>s1-s9</dt><dd>The nine LP2 sections, each opened by red ink. s10 = AN END, s11 = PARABLE.</dd>
<dt>half A / half B</dt><dd>img 17-44 and img 45-72.</dd>
<dt>lag k</dt><dd>Two runes (or words) k positions apart.</dd>
<dt>NULL</dt><dd>Nothing beyond what LP2's own shuffles give.</dd>
</dl>
"""

# ---------- Findings ----------
F = [
("Step 12: a word-length peak 12 words apart", "dukotah-check/REPORT_T393_step12_section_grid_2026-12-08.md",
 [("own", "Word lengths repeat best at 12 words apart in sections s2, s3, s4 and s6. None of 500 word shuffles reaches LP2's value. Sections s7-s9 have no such peak."),
  ("own", "The same peak is in LP1's solved plaintext (0.161; no shuffle reaches it). It is absent from Cicada's 10 signed plain messages (1,396 words), from five hermetic texts (T383) and from 59 weave orders (T388)."),
  ("own", "Only one kind of reorder tried on LP1's plaintext keeps the peak: a fixed order inside blocks of 2, 3, 4, 6 or 12 words (T374). The 12-cycle does not restart at the s2 and s3 starts (T393)."),
  ("inf", "LP2's word order in s1-s6 may be a local scramble rather than a book-wide random one. Word lengths alone cannot decide this at LP2's size (T375, T403).")],
 ["lab-architecture/tests/T290/REPORT.md", "fabric-check/REPORT_T388_fabric_2026-12-04.md", "lab-architecture/tests/T403/REPORT.md"]),
("Section titles kept their word order", "dukotah-check/REPORT_T392_title_order_2026-12-08.md",
 [("other", "Idea from Dukotah's notes: the first words of each section look different."),
  ("own", "In the nine section titles, word 2 is longer than word 1 by 4.1 runes on average. That happens in 9 of 100,000 shuffles, on both halves (T391)."),
  ("own", "With the measure fixed before the run: 22 of 100,000 shuffles against pairs from each title's own section (T392)."),
  ("inf", "The titles probably were not scrambled with the rest of the text, so they are the best crib positions in LP2.")],
 ["dukotah-check/REPORT_T391_section_openings_2026-12-07.md"]),
("The cipher's fingerprint", "cipher-fingerprint/REPORT_T91_cipher_fingerprint_2026-09-30.md",
 [("own", "109 cipher constructions were each simulated 100 times and compared with LP2 on 44 features. Excluded: keyless ciphers, the book's own key words, periodic keys up to 97, running keys, plaintext and ciphertext autokeys, Fibonacci, square and triangular keys, and literal F."),
  ("own", "What survives: a key with no visible structure, plus a rule that throws away a key value when it would double the previous rune. Doublets: 86 in LP2, about 447 expected from a plain random key."),
  ("inf", "The key is either truly random or made by something we cannot see at this size. Key search was dropped as a lane.")],
 ["cipher-design/REPORT_T130_crypto_streams_skip_rule_2026-09-30.md"]),
("An in-word echo 5 runes apart", "lab-architecture/tests/T290/REPORT.md",
 [("own", "Inside words, runes 5 apart are equal more often than shuffles allow: 104 against a shuffle median of 78 (T354). Runes 6 apart are equal less often: 32 against 42."),
  ("own", "The echo is blind to which rune it is (the S-rune idea fails: 4 in half A, 7 in half B, T396). Line breaks and the page grid do not explain it (T369)."),
  ("other", "An affine rule 6 apart, c' = (24 - 2c) mod 29, from the owner's earlier archive: 77 of 1,267 pairs; checked in lag6-affine/."),
  ("inf", "The lag-6 shortfall is still unexplained.")],
 ["archy-import-review/REPORT_T396_2026-12-08.md", "lag6-affine/REPORT_lag6_affine_2026-12-04.md"]),
("Layout rules with exceptions only in odd sections", "lab-architecture/LAYOUT_RULES_2026-10-19.md",
 [("own", "14 layout rules hold across LP2. The exceptions are on img 17, 31, 40, 43, 56 and 71, all in odd sections. No even section has one."),
  ("own", "Drawings use only five operations: copy, left-right mirror, top-bottom flip, half turn and resize. They have 16 links, and none joins s1-s5 with s7-s9. s5 holds LP2's only top-bottom flips."),
  ("own", "Grey ink appears only on the last pages of s3-s6 and s9. Only 2 of 604 lines are centred (img 24 line 9, img 32 line 0)."),
  ("inf", "The page design follows rules; the odd/even split looks chosen.")],
 ["lab-architecture/OPERATIONS_catalogue_2026-10-15.md", "solved-template/sections/SECTION_TABLE_2026-10-20.md"]),
("Separators and ornaments", "decoded-pages-inventory/README.md",
 [("own", "Word dot; a 3-dot comma (5 in LP2: img 22, 28, 37, 55, 63); a 4-dot sentence mark."),
  ("own", "Ornaments are built from three stamps, a = 5, b = 4 and c = 3 dots. LP1's 11-dot ornament is c a c. LP2's are 13 = b a b, 10 = c b c and 23 = b a a a b. The 10-dot ornaments appear only beside number blocks.")],
 []),
("The number block on img 32", "reviews/R40_review_2026-10-20.md",
 [("other", "Owner's parallel research (R40): row 4 of the block 'breaks'."),
  ("own", "The break is a reading artefact: the values |3301 - p(F(n)+1)| follow an outward spiral covering all 16 cells. There is about 17 px of real extra space before row 4; no other number block in either book has that."),
  ("own", "The base-60 page split (10 / 13 / 9) is forced by the space available. As bytes, the block reads as 256 random-like bytes (47 variants NULL, T402).")],
 ["math-coverage/REPORT_T402.md"]),
("The 2013 Cicada OS disc", "cicada-official/ISO_PATTERNS_2026-10-19.md",
 [("own", "TinyCore 4.7.2. Against stock TinyCore 4.7.7, only 2 lines in tc-config, root's shell and 6 added files differ. prime_echo prints all 464 primes up to 3301 and pauses at 1033 and 3301."),
  ("own", "Palindromic primes in sizes: 560.13 is 118,818,811 bytes and 560.17 is 1,183,811; the disc has 66,601 sectors. Bytes 0-64,166 of 560.13 = b64.txt XOR gematria.jpg."),
  ("own", "Consecutive-prime image sizes 2012-2016 cover 503-577 except 541. The 2014 space runs cover 2-37 except 19. Both skips are real, share no property, and point nowhere we found (T407).")],
 ["cicada-official/README.md"]),
("Vine flowers on img 57-72", "dukotah-check/REPORT_T389_vine_flowers_2026-12-07.md",
 [("other", "Dukotah #33: the vine drawing hides flowers."),
  ("own", "Confirmed. The left vine is a left-right mirror of the right vine. The left flower has 3 filled dots and 2 faint rings at the mirrored dot spots; only ghost rings in LP2."),
  ("own", "s9's vines are s8's pixel for pixel (T371).")],
 []),
]
fb = [f"<h1>Findings</h1><p class=lead>What held up under LP2's own shuffles and, where it applies, on both halves. Each card links its report.</p>{LEGEND}"]
for title, rep, items, more in F:
    li = "".join(f'<li><span class="tag {k}">{ {"own":"Our measurement","other":"Others' numbers","inf":"Inference"}[k] }</span> {E(t)}</li>' for k, t in items)
    links = [f'<a href="{blob(rep)}">Main report</a>'] + [f'<a href="{blob(m)}">{E(os.path.basename(m.rstrip("/")))}</a>' for m in more]
    fb.append(f'<article class="finding"><h2>{E(title)}</h2><ul>{li}</ul><p class="links">{" · ".join(links)}</p></article>')

# ---------- Closed ----------
closed = [
("Key and generator classes", "Periodic keys up to 97; running keys and autokeys; hash chains; constants, OEIS sequences, primes, totients and other math streams; PRNG seeds and generators, including full 2^32 seed sweeps of common generators; book-seeded PRNGs (T120); keyed rune alphabets (T190).", "cipher-fingerprint/"),
("Plaintext guesses", "Known-plaintext and crib scans; short-word cribs (T100-T103); non-English plaintext; quote scan of LP2's long quotes against Gutenberg.", "short-word-cribs/"),
("Word order", "Whole-sentence and section reorders; weave orders (T388); word-length drift (T403); recovering a 12-block order from word lengths (T375); sentence marks mod 12 (T376).", "fabric-check/"),
("Pads from Cicada material", "Cicada files and drawings as pads; OutGuess; the 2013 ISO and VM; the 2013 Twitter hex lines; 560.13 bytes; the AN END value as a reversible encoding, 158 decoders (T404); AES, Blowfish and 3DES with 563 Cicada passphrases (T405).", "anend-reversible/"),
("Numbers and geometry", "Page numerology; sacred numbers; mirrors, geometry and the 27x27 grid; sacred-geometry figures; the rune lattice; Fourier views; elliptic curves (T387); Riemann objects; occult and cicada/mayfly cycle numbers (T398); the math coverage grid, 17 number objects by 11 LP2 features (T399-T402).", "math-coverage/COVERAGE_GRID_2026-12-08.md"),
("Layout and pictures", "Cheap layout, picture and dot checks; centred lines; the img 32 sideways offset; the base-60 page split; line ends; word dots; the hotspot overlay; drawings as keys (T180).", "image-key/"),
("Outside claims", "About 85 public partial-decoding claims (14 tests); community LP2 attempts; the 541 and 19 skips as pointers (T407); death-journey maps: Amduat, Bardo, Mictlan (T408); audio files (T384-T386).", "web-sweep/partial-claims/"),
]
cb = ["<h1>Closed lanes</h1><p class=lead>Each was tested with controls and found nothing beyond LP2's own shuffles. The full list with reasons is in the research map and the timeline.</p>"]
for t, d, l in closed:
    cb.append(f'<article class="finding"><h2>{E(t)}</h2><p>{E(d)}</p><p class="links"><a href="{blob(l)}">Reports</a></p></article>')
cb.append(f'<p><a class="btn" href="{blob("research-map/")}">Research map of closed lanes</a></p>')

# ---------- Open ----------
openq = [
("Local or random scramble?", "Step 12 survives only a fixed order inside blocks of 2, 3, 4, 6 or 12 words. That clashes with the evidence for a book-wide random scramble (T359). We need an observation other than word lengths that can tell the two apart in s1-s6, and an explanation for why s5 and s7-s9 lack the peak."),
("The lag-6 shortfall", "In-word runes 6 apart are equal 32 times against a shuffle median of 42. Half A carries most of it (T397). No construction tested explains it."),
("Design choices", "Copy versus mirror in the drawings; the swapped 13-dot ornament; base 60 instead of hex; why the top-bottom flip; why nine sections; which sections are marked; the row-4 gap on img 32."),
("The 541 and 19 skips", "Both are real gaps in Cicada's own prime sequences and share no property. What they point to is unknown."),
("A weak mirror about s5", "Pairing sections 1-9, 2-8, 3-7, 4-6 ranks 6th-27th of 945 pairings on coding fixed in advance, but rests on one column (frame moves). Weak hint only."),
("Not decidable with the data we have", "A cyclic pad longer than 97; an arbitrary rune alphabet; a sentence-level reorder; a plaintext checksum."),
]
ob = ["<h1>Open questions</h1><p class=lead>Where the work stands as of 8 December 2026.</p>"]
for t, d in openq:
    ob.append(f'<article class="finding"><h2>{E(t)}</h2><p><span class="tag inf">Inference</span> {E(d)}</p></article>')

# ---------- Timeline ----------
rows = []
for line in open(os.path.join(ROOT, "INDEX_tests.md")):
    if not line.startswith("| 20") and not line.startswith("| undated"): continue
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) < 5: continue
    d, i, t, r, rep = c[:5]
    rep = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{blob(m.group(2))}">{E(m.group(1))}</a>', rep)
    rc = r.split()[0].strip("(").upper() if r else ""
    rows.append((d, i, t, r, rc, rep))
results = sorted({x[4] for x in rows if x[4]})
opts = "".join(f'<option value="{E(x)}">{E(x)}</option>' for x in results)
tb = [f"""<h1>Timeline</h1><p class=lead>{len(rows)} tests from late August to 8 December 2026, in date order. Records back-filled from earlier research are included and say so in the full index.</p>
<div class="filters"><input id="q" type="search" placeholder="Search tests (e.g. lag-5, T373, prime)" aria-label="Search">
<select id="r" aria-label="Result"><option value="">All results</option>{opts}</select></div>
<p id="count" class="muted"></p><ol class="timeline" id="tl">"""]
month = None
for d, i, t, r, rc, rep in rows:
    m = d[:7]
    if m != month:
        month = m; tb.append(f'<li class="month" data-m>{E(m)}</li>')
    tb.append(f'<li class="ev" data-r="{E(rc)}"><div class="meta"><time>{E(d)}</time> <b>{E(i)}</b> <span class="res r-{E(rc.lower())}">{E(r)}</span></div><div class="t">{E(t)}</div><div class="rep">{rep}</div></li>')
tb.append("</ol>")
js = """<script>
const q=document.getElementById('q'),r=document.getElementById('r'),ev=[...document.querySelectorAll('#tl .ev')],cnt=document.getElementById('count');
function f(){const s=q.value.toLowerCase(),rv=r.value;let n=0;ev.forEach(e=>{const ok=(!rv||e.dataset.r===rv)&&(!s||e.textContent.toLowerCase().includes(s));e.hidden=!ok;if(ok)n++});
document.querySelectorAll('#tl .month').forEach(m=>{let x=m.nextElementSibling,any=false;while(x&&!x.classList.contains('month')){if(!x.hidden)any=true;x=x.nextElementSibling}m.hidden=!any});cnt.textContent=n+' shown';}
q.addEventListener('input',f);r.addEventListener('change',f);f();
</script>"""

os.makedirs(OUT, exist_ok=True)
write("index.html", "Overview", overview)
write("findings.html", "Findings", "".join(fb))
write("closed.html", "Closed lanes", "".join(cb))
write("open.html", "Open questions", "".join(ob))
write("timeline.html", "Timeline", "".join(tb), js)
open(os.path.join(OUT, ".nojekyll"), "w").close()
print("built", len(rows), "timeline rows")
