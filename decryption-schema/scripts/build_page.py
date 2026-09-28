"""Build the schema page from results/sections.json (run decrypt_solved.py first)."""
import json, os, html
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
S = {s['id']: s for s in json.load(open(os.path.join(D, 'results', 'sections.json'))) }
def pt(sid):
    t = S[sid]['plaintext']
    t = t.replace('THNG', 'THING').replace('BENG', 'BEING').replace('WARNNG', 'WARNING').replace('IAN', 'ION')
    return html.escape(t)

# page strip: transcription pages 0..72
meth = {}
for sid, cls in [('warning','atb'),('welcome','vig'),('wisdom1','pln'),('koan1','atb'),('loss','pln'),('koan2','vig'),('instr','pln'),('anend','tot'),('parable','pln')]:
    for p in S[sid]['pages']: meth[p] = cls
cells = []
for p in range(73):
    c = meth.get(p, 'uns')
    img = p + 1 if p == 0 else p + 2
    lab = f'page {p}, image {img:02d}' + (f', LP2 file {p-15}.jpg' if p >= 15 else '')
    cells.append(f'<span class="cell {c}" title="{lab}"></span>' + ('<span class="gap" aria-hidden="true"></span>' if p == 14 else ''))
strip = ''.join(cells)

def sec(sid, n, title, where, method, key, quirks, check, summary):
    s = S[sid]
    m = s['check_vs_reference']
    ok = f'{m[0]}/{m[1]} runes match' if m else ''
    return f'''
<article class="sec" id="{sid}">
  <div class="sec-head">
    <span class="num">{n}</span>
    <div>
      <h3>{title}</h3>
      <p class="where">{where}</p>
    </div>
    <span class="tag {s_cls[sid]}">{method}</span>
  </div>
  <dl class="facts">
    <dt>Key</dt><dd>{key}</dd>
    <dt>Quirks</dt><dd>{quirks}</dd>
    <dt>Re-run</dt><dd><span class="ok">Reproduced, {ok}</span> {check}</dd>
  </dl>
  <p class="summary">{summary}</p>
  <details><summary>Full plaintext ({s['n_runes']} runes)</summary><p class="plain">{pt(sid)}</p></details>
</article>'''
s_cls = {'warning':'atb','welcome':'vig','wisdom1':'pln','koan1':'atb','loss':'pln','koan2':'vig','instr':'pln','anend':'tot','parable':'pln'}

W = S['welcome']; K2 = S['koan2']; AE = S['anend']
sections = ''.join([
 sec('warning', 1, 'A Warning', 'Transcription page 0 · image 01 · LP1', 'Atbash',
     '<code>none</code>. Each rune is replaced by its mirror in the 29-rune row: <code>p = 28 − c</code> (ᚠ↔ᛠ, ᚢ↔ᛡ …).',
     'None. The simplest page is placed first, so the reader learns the rune alphabet and the idea of a reversed Gematria.',
     '', 'The book introduces itself as sacred and tamper-proof: believe nothing from it except what you know to be true, test the knowledge, find your truth, experience your death, and do not change the book or its message, "either the words or their numbers".'),
 sec('welcome', 2, 'Welcome · Wisdom · An Instruction', 'Pages 1–2 · images 03–04 · LP1 (one continuous stream)', 'Vigenère',
     '<code>DIVINITY</code> = ᛞᛁᚢᛁᚾᛁᛏᚣ = 23 10 1 10 9 10 16 26 (period 8). Decrypt <code>p = c − k</code> mod 29. The key runs straight across the page break; page 2 is "offset 4" only because page 1 ended mid-key.',
     f'<b>F interrupter.</b> Every plaintext F is written as a bare ᚠ and does not use up a key position. 25 ᚠ appear in the cipher; 11 are literal (indices {", ".join(map(str, W["literal_F_index"]))}), the other 14 are enciphered letters. The plaintext also misspells WISDOM as WIDSOM.',
     f'I found the 11 literal F positions blind, with a beam search scored on English rune bigrams, without using the answer. They match the Uncovering Cicada wiki list exactly. The key used {W["key_positions_used"]} positions, exactly 63 full turns of DIVINITY.',
     'The pilgrim is welcomed to a journey "toward the end of all things": an end to struggle, suffering, innocence, illusions, certainty and reality, and finally an end to self. "Journey deep within and you will arrive outside. Like the instar, it is only through going within that we may emerge." Then: you are a being and a law unto yourself, each intelligence is holy. Instruction: command your own self.'),
 sec('wisdom1', 3, 'Some Wisdom · Know This', 'Page 3 · image 05 · LP1', 'Plaintext',
     '<code>none</code>. The runes are the plaintext.',
     'A 5×5 square mixes numbers and words. Read each word as the sum of its rune primes and every row, column and both diagonals sum to <b>1033</b> (3301 reversed). The square is symmetric under a half turn. SHADOWS = CABAL = 341, AETHEREAL = 366, BUFFERS = MOURNFUL = 199, VOID = 130, CARNAL = ANALOG = 320, OBSCURA = 245, FORM = 91, MOBIUS = 226.',
     '', '"The primes are sacred. The totient function is sacred. All things should be encrypted." This short page names, in plain text, the key that decrypts An End at the far end of the book.'),
 sec('koan1', 4, 'A Koan · An Instruction', 'Pages 4–7 · images 06–09 · LP1', 'Atbash + 3',
     '<code>none</code>. Atbash, then a shift of 3: <code>p = (28 − c + 3) mod 29</code>.',
     'None. The Warning\'s method with one extra step.',
     '', 'A man asks a master to teach him. "Who are you who wishes to study here?" His name, his profession (a professor), his species, "a consciousness inhabiting an arbitrary body" are all rejected. When he finally cannot answer, the master says he is welcome to study. Instruction: do four unreasonable things each day.'),
 sec('loss', 5, 'The Loss of Divinity · Some Wisdom · An Instruction', 'Pages 8–11 · images 10–13 · LP1', 'Plaintext',
     '<code>none</code>.',
     'Contains the words CIRCUMFERENCE and DIVINITY, the two Vigenère keys of the book, in plain runes.',
     '', 'The "circumference" loses its divinity through three behaviours: consumption, preservation and adherence (following dogma or reason to belong and be right: "to belong is death"). These make us "lose our primality and thus our divinity". Wisdom: amass great wealth, never become attached to it, be prepared to destroy it. Instruction: program your mind, program reality.'),
 sec('koan2', 6, 'A Koan (the I)', 'Pages 12–13 · images 14–15 · LP1', 'Vigenère',
     '<code>FIRFUMFERENFE</code> = CIRCUMFERENCE with every C turned into F (period 13): 0 10 4 0 1 19 0 18 4 18 9 0 18. Decrypt <code>p = c − k</code>, continuous across the page break (page 13 is "offset 3").',
     f'<b>F interrupter</b> again: 5 ᚠ in the cipher, 2 literal (indices {", ".join(map(str, K2["literal_F_index"]))}). Four of the 13 key runes are F, so a quarter of the key shifts by zero and leaves the rune unchanged.',
     f'Found blind as above. The wiki gives the second skip as 56; index 56 is not an F in the transcription and only 58 decrypts, so the wiki figure is a typo. {K2["key_positions_used"]} key positions used.',
     'A master explains that "the I is the voice of the circumference". A student who thinks he hears no voice in his head raises his hand; the master stops him: the voice that just said you have no voice is the I. The students are enlightened.'),
 sec('instr', 7, 'An Instruction · Know This', 'Page 14 · image 16 · last page of LP1', 'Plaintext',
     '<code>none</code>.',
     'A second 5×5 square, all numbers, whose rows, columns and diagonals sum to <b>3301</b>. Also symmetric under a half turn. With page 3 it frames LP1 as 1033 … 3301.',
     '', 'Question all things. Discover truth inside yourself. Follow your truth. Impose nothing on others.'),
 sec('anend', 8, 'An End', 'Page 71 · image 73 · LP2 file 56.jpg', 'Totient stream',
     '<code>k<sub>j</sub> = φ(p<sub>j</sub>) = p<sub>j</sub> − 1</code> over the primes 2, 3, 5, 7, 11 …, taken mod 29: 1, 2, 4, 6, 10, 12, 16, 18, 22, 28, 1, 7 … Decrypt <code>p = c − k</code>. No repeating period.',
     f'<b>F interrupter</b>: 5 ᚠ in the cipher, 1 literal, at index {AE["literal_F_index"][0]} (on the page filed as 56.jpg). The key runs across the hexadecimal block without restarting, and the hex itself is not enciphered. The stream uses {AE["key_positions_used"]} primes, ending at {AE["last_prime"]}.',
     'Found blind as above.',
     '"Within the deep web there exists a page that hashes to" a 512-bit value (128 hex digits), and "it is the duty of every pilgrim to seek out this page". The page has never been found publicly.'),
 sec('parable', 9, 'Parable', 'Page 72 · image 74 · LP2 file 57.jpg, the last page of the book', 'Plaintext',
     '<code>none</code>.',
     'None. The book closes in clear text, like LP1.',
     '', '"Like the instar tunneling to the surface, we must shed our own circumferences. Find the divinity within and emerge." It closes the loop with both key words, CIRCUMFERENCE and DIVINITY, and the instar image from the Welcome.'),
])

page = open(os.path.join(D, 'page', 'template.html'), encoding='utf-8').read()
page = page.replace('{{STRIP}}', strip).replace('{{SECTIONS}}', sections)
open(os.path.join(D, 'page', 'decryption-schema.html'), 'w', encoding='utf-8').write(page)
print('ok', len(page))
