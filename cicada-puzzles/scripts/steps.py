"""Every Cicada 3301 puzzle step 2012-2017 as data. Writes results/steps.csv and results/steps.json.
Sources (all under /mnt/project-files/external/): W = community/dukotah-C/wikis/uncovering-cicada (MediaWiki export),
S = primary/signed-messages + primary/ibotpeaches (PGP messages, key 7A35090F), R = research-map/LP_release_2014.md,
D = decryption-schema/. Technique tags are used by the comparison."""
import csv, json

# year, step, published, technique tags, key or trick, how solvers found it, source
STEPS = [
# ---------------- 2012 ----------------
(2012,"4chan image","final.jpg on 4chan /x/, 4 Jan 2012, 509x503 px: 'There is a message hidden in this image'","stego-append; caesar",
 "Text appended after the JPEG: 'TIBERIVS CLAVDIVS CAESAR says ...' = Caesar shift 4 -> imgur URL of a decoy image",
 "Hex editor; the Caesar name named the cipher; the decoy's words 'guess' + 'out' named OutGuess","W: What Happened (2012)"),
(2012,"OutGuess 1","OutGuess payload of final.jpg","stego-outguess; book-code",
 "Book code line:char, 76 pairs, and a subreddit r/a2e7j6ic78h0j","Running outguess -r on the original image","W; S 2012"),
(2012,"Subreddit","Posts in an unknown script (Mayan numerals header) by CageThrottleUs / ImagoOnNib (anagrams of Charlotte Guest / Mabinogion)","base-conversion; vigenere; self-key",
 "Subreddit name + description read as base-36 digits (a=10...) -> letters (A=0) = key 'kcohtgsmhirathosotnabca'; Vigenere per post. The key also equals the first letters of the plaintext lines",
 "Header Mayan numerals equalled the name's digits; 'The key has always been right in front of your eyes' (signed hint)","W; S the-key-has-always-been"),
(2012,"Mabinogion book code","Decrypted posts = The Lady of the Fountain (Mabinogion, Guest translation)","book-code",
 "The first book code over the 65 posted lines (full stops removed) -> 'call us at us telephone number two one four three nine oh nine six oh eight'","Applying line:char to the posts","W"),
(2012,"Phone","(214) 390-9608 voicemail: three primes associated with final.jpg","number-theory; own-material",
 "Image size 509 x 503 (consecutive primes) x 3301 = 845145127 -> 845145127.com (also the PGP key's name)","Reading the image dimensions","W; checks.txt"),
(2012,"Countdown site","845145127.com: cicada image + countdown","stego-outguess",
 "OutGuess: 'Patience is a virtue. Check back at 17:00 on 9 January'","OutGuess on the site image","W; S you-have-done-well"),
(2012,"Coordinates","Site lists 14 GPS points in 5 countries (US, Poland, France, Korea, Australia)","physical",
 "Posters with QR codes on poles -> 12-digit image names on 845145127.com","Solvers visiting the sites","W; S 52.216802"),
(2012,"Poster images","Images 'everywhere' with OutGuess payloads","stego-outguess; book-code; riddle",
 "Two riddled book codes. 'A poem of fading death, named for a king' = Agrippa (William Gibson) -> sq6wmgv2zcsrix6t.onion. 'In twenty-nine volumes' = Britannica 11th edition, 'Cicada' article (0-based lines) -> eq6emgv2ehsrix6t.onion. The edition number 11 = lines of the subreddit code left when the Mabinogion paused",
 "Web search of riddle keywords; counting the unused code lines","W; S a-poem-of-fading-death, in-twenty-nine-volumes"),
(2012,"Second chance","845145127.com whitespace; 1853143003544.tk; 33091839349.tk; The Lady of Shalott image","stego-whitespace; number-theory; stego-outguess; book-code",
 "Tabs/spaces as binary -> 10 image numbers; sum of the largest ones -> .tk; DNS TXT 'go to my largest part' = largest prime factor 33091839349 -> imgur -> OutGuess -> book code in Blake's Marriage of Heaven and Hell -> cginiziglyaobyph.onion",
 "Binary whitespace; factoring; DNS records","W: The second chance (2012); S 162667212858, miss-round-1"),
(2012,"RSA","Per-person email number -> onion page with an RSA ciphertext (Crypt::RSA OAEP) and a 372-bit n","rsa-factoring; individual",
 "Factor the small modulus (hours with msieve), decrypt with Perl Crypt::RSA; unique key per solver, sharing = disqualified",
 "Factoring software","W; S this-message-will-only-be-displayed"),
(2012,"MIDI","Per-person PGP-encrypted Cicada.mid + Blake's 'Chorus' (A Song of Liberty: 'For every thing that lives is Holy')","substitution; known-plaintext; individual",
 "Track 2 plays the Chorus: (note, duration) -> letter table; shift one octave ('to the depths') and read track 1 -> instructions + 50 personal words",
 "Known-plaintext alignment with the given poem","W; S the-song-is-your-own-path"),
(2012,"End","Encrypted, signed word list sent back; invitation; 'Valete' message","pgp; individual",
 "Final message has whitespace padding 2,3,5,7,11,13 then 11,7,5,3,2 and a P.S. 432-bit number that factors into two primes (never used)",
 "(never explained)","W; S 2012-01-end-of-puzzle (measured here)"),
# ---------------- 2013 ----------------
(2013,"4chan image","Image on 4chan /b/ and /x/, 5 Jan 2013 (366 days after 2012)","stego-outguess; book-code; riddle",
 "OutGuess -> book code chapter:line:char; riddle 'a book whose study is forbidden, once dictated to a beast' = Crowley, Liber AL vel Legis -> dropbox URL",
 "Riddle -> Crowley; spaces not counted, punctuation counted","W: What Happened Part 1 (2013); S welcome-again"),
(2013,"Cicada OS","130 MB bootable ISO: prints primes to 3301, 2 s pauses at 1033 and 3301; audio/761.mp3; data files 560.00-560.17; tmp/folly = tmp/wisdom","primes; own-material",
 "Boot screen '@1231507051321 The key is all around you'. 761.mp3 ID3: 'The Instar Emergence' + poem 'Parable 1,595,277,641' (= 1259 x 1031 x 1229, the GP sums of the poem's three lines)",
 "Booting; hexdump of the MP3","W; checks.txt"),
(2013,"Twitter","@1231507051321 (a prime) tweets 65-byte hex chunks with offsets","xor; own-material",
 "Assemble the tweets and XOR with 761.mp3 -> JPEG: the Gematria Primus table (29 runes, values = first 29 primes)",
 "An IRC solver tried the mp3 as the XOR pad","W"),
(2013,"Gematria Primus image","OutGuess payload of the rune table","stego-outguess; stego-whitespace",
 "Tabs/spaces as binary -> 'Come to emiwp4muu2ktwknf.onion'","OutGuess, then binary whitespace","W"),
(2013,"Telnet onion","Onion 1: 'Web browsers are useless here' (ASCII-art); telnet shell: factor numbers, count primes, 'hello', 'hint', 'primes'","xor; primes",
 "'hello' hex -> signed msg -> xsxnaksict6egxkq.onion; 'hint' XOR 560.00 -> 'You can't see the forest when you're looking at the trees'",
 "Telnet over Tor; XOR with the ISO data file","W; S very-good, you-cant-see-the-forest"),
(2013,"Ping","Onion 2: 'Patience is a virtue', then 'knock on the sky and listen to the sound'","network-covert",
 "Ping the host; the echo payload bytes spell a signed message -> pklmx2eeh6fjt7zf.onion","Reading ICMP payloads","W; S you-already-have-everything, well-done-you-have-come-far"),
(2013,"Posters","Onion 3: 'standby for coordinates' -> 7 posters (Dallas, Okinawa, Moscow, Little Rock, Annapolis, Portland, Columbus); phone numbers end in 3301 or 1033","physical; gematria; xor",
 "Access code converted with the Gematria Primus -> voice gives dataset/offset/hex; XOR with ISO file 560.13 or 560.17 -> per-city onion -> one SSSS share each",
 "Visiting, wardialling numbers ending in 1033","W; S coordinates, ssss-*"),
(2013,"SSSS","Shares 02-10 of Shamir secret sharing","secret-sharing",
 "5 of 10 shares combine -> p7amjopgric7dfdi.onion (cookies named 167 and 761 with 256-bit values, never used)","ssss-combine demo","W"),
(2013,"Test","Onion 5: 19 questions (True/False/Strange Loop/Self-referential...; 'I am the voice inside my head'; SSSS security; 'it' in 'it is dark')","philosophy; individual",
 "Answers submitted individually","-","W: What Happened Part 2 (2013)"),
(2013,"TCP server","Email: build a Tor TCP service with RAND, QUINE, BASE29, CODE, KOAN, DH, NEXT, GOODBYE","programming; individual",
 "Spec example 'BASE29 3301 -> 3QO'; the servers were probed ~2 weeks later","-","W; S tcp-server"),
(2013,"End","'DO NOT SHARE THIS INFORMATION' invitation (same text as 2012, signature dated 2013)","pgp","-","-","W; S do-not-share-this-information"),
# ---------------- 2014 ----------------
(2014,"Twitter image","@1231507051321 posts an imgur image, 6 Jan 2014","stego-outguess; book-code; riddle",
 "OutGuess -> 'The work of a private man who wished to transcend, He trusted himself, to produce from within' = Emerson, Self-Reliance; code paragraph:sentence:word:letter -> auqgnxjtvdbll3pv.onion",
 "Riddle words -> Self-Reliance","W: What Happened Part 1 (2014); R"),
(2014,"Onion 1","Blake collage 1033.jpg, page 'For every thing that lives is holy'","stego-outguess; rsa-factoring",
 "OutGuess -> RSA OAEP ciphertext with a 432-bit n; community factored it with distributed GNFS -> cu343l33nqaekrnw.onion",
 "Distributed factoring over days","W; R"),
(2014,"Onion 2","Hex string that grows one byte at a time; comment <!--Patience is a virtue--> changes to <!--761-->","gematria; bit-inversion; byte-reversal; own-material; atbash; transposition",
 "761 = GP('Patience is a virtue'). Invert all bits -> 3 JPEGs (third byte-reversed): LP 00-02 (title, A WARNING, INTUS). Warning = Atbash on the Gematria Primus; each warning line's GP sum is prime. XOR of the three OutGuess hexes -> 5-letter groups; 14-column transposition -> 'GOOD WORK ULTIMATE TRUTH... JOIN US AT fv7lyucmeozzd5j4.onion'",
 "Recognising FF D8 after inversion; rearranged rune table; column transposition by trial","W; R; D; checks.txt"),
(2014,"Onion 3","<!--1033--> growing hex; leaked Apache server-status carried JPEGs","byte-reversal; own-material; vigenere; self-key",
 "Reversed JPEG copy differs by out-of-band bytes = the 1033 magic square, in which words stand for their GP sums. LP 05 (SOME WISDOM, primes and totient are sacred), LP 03-04 (WELCOME, Vigenere DIVINITY, F left bare). A small hidden image: Vigenere with key 'welcome pilgrim to the' (the book's own plaintext) -> avowyfgl5lkzfj3n.onion",
 "cmp of the two copies; key words from the 2013 Instar poem","W; R; D; checks.txt"),
(2014,"Onion 4","<!--3301-->; later a gzip of 4 JPEGs","atbash; transposition",
 "LP 06-09 A KOAN (Atbash + 3). OutGuess of one: columnar transposition, period 7, key 1736254 -> 'TO BELIEVE TRUTH IS TO DESTROY POSSIBILITY q4utgdi2n4m4uim5' (+ unexplained 9133)",
 "Transposition by trial","W; R; D"),
(2014,"Onion 5","MP3 'Interconnectedness' (GP 772); then Goya portrait with Rasputin overlay","stego-openpuff; stego-outguess; book-code",
 "Portrait OutGuess -> bzip -> hex -> Goedel image, Escher 'Eye', Bach trio sonata = Goedel, Escher, Bach; chapter-acronym:paragraph:line:letter book code -> ut3qtzbrvs7dtvzp.onion. The MP3 hides (OpenPuff) magicsquares.txt: squares summing to 3301 and 1033",
 "Recognising G-E-B from the three media","W; R"),
(2014,"Onion 6","LP 10-13 THE LOSS OF DIVINITY (plain); OutGuess in each page: 'create a Tor hidden service with CGI upload; post three magic squares; work alone' with border digits 3,3,0,1","magic-squares; individual",
 "Submit order-5 square summing to 3301 etc. -> LP 14-16 served as 107.jpg, 167.jpg, 229.jpg (28th, 39th, 50th primes): KOAN 2 (Vigenere FIRFUMFERENFE), AN INSTRUCTION + 3301 square",
 "Constructing magic squares; running a hidden service","W; R; D"),
(2014,"Onion 7 / LP2","message.txt.asc uploaded into each solver's own service (signed 2 Apr, delivered 2 May 2014): 'Your enlightenment awaits you. ky2khlqdf7qdznac.onion'","individual; stego-whitespace",
 "Onion 7 (title 133, div 331) serves 0.jpg-57.jpg = LP2. Two pages solved later: AN END (totient of the primes stream), PARABLE (plain = the 2013 Instar poem). 56 pages unsolved",
 "(open)","R; D; S 2014 final message"),
# ---------------- later ----------------
(2015,"Denial","Twitter -> pastebin: not linked to attacks on Planned Parenthood","pgp; stego-whitespace",
 "Community copies show whitespace runs 5,3,2,5,7 (not in our mirror copy, which is stripped)","-","W: 2015 Twitter Message; S 2015"),
(2016,"Hint","Twitter image 4gq25.jpg, 563x569 px (consecutive primes, 103rd/104th), signed 31 Dec 2015 / posted 4-5 Jan 2016","stego-outguess",
 "OutGuess: 'The path lies empty; epiphany seeks the devoted. Liber Primus is the way. Its words are the map, their meaning is the road, and their numbers are the direction. Seek and you will be found.' GP sums: sentences 1-3 = 2999 (prime), sentence 4 = 2819 (prime, 59 runes)",
 "OutGuess; no new step","W: 2016 Message; checks.txt"),
(2017,"Warning","Pastebin found by searching the key id, signed 4 Apr 2017","pgp",
 "'Beware false paths. Always verify PGP signature from 7A35090F.' GP sum 2131 (prime). Last authenticated message","-","W; S 2017"),
]

COLS=["year","step","published","technique","key_or_trick","how_found","source"]
if __name__=="__main__":
    base="/mnt/project-files/cicada-puzzles/results/"
    with open(base+"steps.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(COLS); w.writerows(STEPS)
    json.dump([dict(zip(COLS,s)) for s in STEPS],open(base+"steps.json","w"),indent=1)
    from collections import Counter
    c=Counter(t.strip() for s in STEPS for t in s[3].split(';'))
    yrs={}
    for s in STEPS:
        for t in s[3].split(';'): yrs.setdefault(t.strip(),set()).add(s[0])
    with open(base+"technique_counts.txt","w") as f:
        for t,n in c.most_common(): f.write(f"{t:18s} {n:2d}  years {sorted(yrs[t])}\n")
    print(open(base+"technique_counts.txt").read())
