# Deep Workspace Content Analysis

This report analyzes the actual code, methodologies, and output logs found within the `cicada3301` and `cicada_2026_release` directories.

## 1. Targeted Page Focus
Based on script naming and internal variables, these pages received the most dedicated cryptographic attacks:
- **Page 02**: 8 dedicated attack scripts
- **Page 24**: 8 dedicated attack scripts
- **Page 21**: 7 dedicated attack scripts
- **Page 56**: 2 dedicated attack scripts
- **Page 20**: 2 dedicated attack scripts
- **Page 25**: 2 dedicated attack scripts
- **Page 49**: 1 dedicated attack scripts
- **Page 32**: 1 dedicated attack scripts
- **Page 14**: 1 dedicated attack scripts
- **Page 08**: 1 dedicated attack scripts
- **Page 43**: 1 dedicated attack scripts
- **Page 61**: 1 dedicated attack scripts

## 2. Cryptographic Methodologies Deployed
### Vigenere / Autokey (Deployed in 59 scripts)
- `cicada3301\analyze.py`
- `cicada3301\attack.py`
- `cicada3301\attack_phase12_dsp.py`
- `cicada3301\attack_phase16_magic_routing.py`
- `cicada3301\attack_phase18_multilingual.py`
- *...and 54 more.*
### Transposition (Deployed in 17 scripts)
- `cicada3301\analyze.py`
- `cicada3301\attack_phase16_magic_routing.py`
- `cicada3301\attack_phase24_spiral.py`
- `cicada3301\attack_phase7_genetic.py`
- `cicada3301\deep_workspace_analyzer.py`
- *...and 12 more.*
### Crib Dragging (Deployed in 43 scripts)
- `cicada3301\assault_runner.py`
- `cicada3301\attack.py`
- `cicada3301\attack_phase31_reverse_engineer.py`
- `cicada3301\deep_workspace_analyzer.py`
- `cicada3301\archive_krisyotam\tools\solvers\jbo-tools\experiments.py`
- *...and 38 more.*
### Hillclimbing / SA (Deployed in 34 scripts)
- `cicada3301\attack.py`
- `cicada3301\attack_phase11_bifid_sa.py`
- `cicada3301\attack_phase19_torus_vigenere.py`
- `cicada3301\attack_phase2.py`
- `cicada3301\attack_phase2_fast.py`
- *...and 29 more.*
### Linear Feedback Shift Register (LFSR) (Deployed in 10 scripts)
- `cicada3301\deep_workspace_analyzer.py`
- `cicada3301\raw_data\tools\advanced_cipher_solver.py`
- `cicada3301\raw_data\tools\analyze_verified_keys.py`
- `cicada3301\raw_data\tools\cipher_analysis.py`
- `cicada3301\raw_data\tools\lfsr4_fast.py`
- *...and 5 more.*
### Two-Time Pad (Deployed in 7 scripts)
- `cicada3301\deep_workspace_analyzer.py`
- `cicada3301\raw_data\tools\beaufort_crib.py`
- `cicada3301\raw_data\tools\gpu_hillclimber.py`
- `cicada3301\raw_data\tools\gpu_hillclimber_v2.py`
- `cicada3301\raw_data\tools\ttp_crib_drag.py`
- *...and 2 more.*

## 3. High-Value Intelligence (Logs & Text)
The following logs/text files contain keywords indicating cryptographic convergence, discovered keys, or plaintext:
### `cicada3301\archive_cicada_solvers\README.md`
- **Triggers:** solved
- **Snippet:** `<a href="https://www.youtube.com/watch?v=I2O7blSSzpI"> <img src="https://github.com/cijhho123/cicada3301/blob/main/2012/additional%20media/images/cicada%20(from%20the%20website).jpg" alt="cicada3301"> </a>  # What is Cicada3301? Cicada 3301 is a nickname given to an organization that, on three occas...`

### `cicada3301\archive_cicada_solvers\2012\README.md`
- **Triggers:** solved
- **Snippet:** `# The 2012 Puzzle  ## this folder contains: 	-What happend articles (2 parts) 	-The winners email leak 	-MIDI puzzle    ### Websites: 		+The subreddit (old & new reddit view) and complete reddit posts 		+The GPS coordinates website 		+Cicada MIT keyserver      ### additional videos: 		+the phone cal...`

### `cicada3301\archive_cicada_solvers\2012\additional docs\the unsolved book code\Encyclopaedia Britannica, 11th Edition - the book from the book code.txt`
- **Triggers:** solved, success
- **Snippet:** `The Project Gutenberg EBook of Encyclopaedia Britannica, 11th Edition, Volume 6, Slice 3, by Various  This eBook is for the use of anyone anywhere at no cost and with almost no restrictions whatsoever.  You may copy it, give it away or re-use it under the terms of the Project Gutenberg License inclu...`

### `cicada3301\archive_cicada_solvers\2012\additional media\Unverified and Leaked information\logs on zerobin.txt`
- **Triggers:** solved
- **Snippet:** `2013-05-06 22:20:12	guy1	not rly ;) 2013-05-06 22:20:31	Zebra	You're trolling? 2013-05-06 22:20:49	guy1	A little bit ^^ 2013-05-06 22:20:58	Zebra	Lol, did you compete last year though? 2013-05-06 22:21:03	guy1	Actually I WAS a 3301 brood member 2013-05-06 22:21:12	Zebra	Whats the group like? 2013-05...`

### `cicada3301\archive_cicada_solvers\2012\additional media\xaxanon videos\00008 MTS\00008.MTS (Description).txt`
- **Triggers:** success
- **Snippet:** `Seoul locations for Cicada:3301.  Success!  I found it steps from the suwbay exit taped on the inside of a bicycle parking shelter....`

### `cicada3301\archive_cicada_solvers\2013\additional docs\CICADA 3301 2013 INFO.txt`
- **Triggers:** solved
- **Snippet:** `Subreddits that might be interested in this:  http://www.reddit.com/r/compsci http://www.reddit.com/r/crypto http://www.reddit.com/r/codes http://www.reddit.com/r/cryptography  ---------------------------------------------------------------------------------------------------------------------------...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\4chan threads\4chan thread from dec-2-13.txt`
- **Triggers:** solved
- **Snippet:** ` 4chan /b/ /v/ /co/ /s/ /x/ /r9k/ /a/ /mu/ /sp/ /fit/ /k/ /gif/ /vp/ /tv/ /tg/ /g/ /adv/ /hr/ /h/ /d/ /wg/ /sci/ /cgl/ /ck/ /e/ /o/ /m/ /pol/ /u/ /lit/ /c/ /an/ /toy/ /jp/ /hc/ /int/ /fa/ /mlp/ /ic/ /w/ /soc/ /new/ /p/ /y/ /trv/ /po/ /cm/ /n/ /wsg/ /diy/ /3/ /t/ /hm/ /vg/ /f/ /q/ more » register | l...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\4chan threads\cicada 3301 2013  4chan x thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\4chan threads\cicada 3301 2013 4chan first b thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\4chan threads\cicada 3301 2013 4chan second b thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\logs\all cosmos posts from 7th on the 761 song - full log.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\The infamous warnning\3301 Cicada Warning.txt`
- **Triggers:** solved
- **Snippet:** `I apologize for the sometimes improper language in this text.  English is not my first language, and I have also used software to mask authorship so 3301/Cicada does not know who publishes this.  Thank you.  I was part of what you call 3301/Cicada for more than a decade, and I'm here to warn you: st...`

### `cicada3301\archive_cicada_solvers\2013\additional docs\The infamous warnning\warnning thread on jan 4th.txt`
- **Triggers:** solved
- **Snippet:** ` 4chan /b/ /v/ /co/ /s/ /x/ /r9k/ /a/ /mu/ /sp/ /fit/ /k/ /gif/ /vp/ /tv/ /tg/ /g/ /adv/ /hr/ /h/ /d/ /wg/ /sci/ /cgl/ /ck/ /e/ /o/ /m/ /pol/ /u/ /lit/ /c/ /an/ /toy/ /jp/ /hc/ /int/ /fa/ /mlp/ /ic/ /w/ /soc/ /new/ /p/ /y/ /trv/ /po/ /cm/ /n/ /wsg/ /diy/ /3/ /t/ /hm/ /vg/ /f/ /q/ more » register | l...`

### `cicada3301\archive_cicada_solvers\2013\additional files\Winners leak\logs from IRC winners leak.txt`
- **Triggers:** solved
- **Snippet:** `2013-05-06 22:20:12	guy1	not rly ;) 2013-05-06 22:20:31	Zebra	You're trolling? 2013-05-06 22:20:49	guy1	A little bit ^^ 2013-05-06 22:20:58	Zebra	Lol, did you compete last year though? 2013-05-06 22:21:03	guy1	Actually I WAS a 3301 brood member 2013-05-06 22:21:12	Zebra	Whats the group like? 2013-05...`

### `cicada3301\archive_cicada_solvers\2014\additional docs\Cicada 3301 auqgnxjtvdbll3pv.onion JPeg.txt`
- **Triggers:** success
- **Snippet:** ` JPEGsnoop 1.5.2 by Calvin Hass   http://www.impulseadventure.com/photo/   -------------------------------------    Filename: [zN4h51m.jpg]   Filesize: [41731] Bytes  Start Offset: 0x00000000 *** Marker: SOI (xFFD8) ***   OFFSET: 0x00000000   *** Marker: DQT (xFFDB) ***   Define a Quantization Table...`

### `cicada3301\archive_cicada_solvers\2014\additional docs\4chan threads\Cicada 3301 2014 french trolls on 4chan.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / vr / w / wg] [i / ic] [r9k] [s4s] [cm / hm / lgbt / y] [3 / adv / an / asp / cgl / ck / co / diy / fa / fit / gd / hc / int / jp / lit / mlp / mu / n / out / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / ws...`

### `cicada3301\archive_cicada_solvers\2014\additional docs\scripts\Program to decrypt RSA message in perl.txt`
- **Triggers:** plaintext
- **Snippet:** `#!/usr/bin/env perl  use strict; use warnings;  use Crypt::RSA; use Crypt::RSA::Key;  sub main{      # This program operates under the premise that you have a file containing the content of the outguessed message, called "rsa_message" in the directory you execute this from     # It also implies that...`

### `cicada3301\archive_cicada_solvers\2014\additional docs\Titanpads from time of solving\2 - conatains also of factual data on onion 4 and 5.txt`
- **Triggers:** solved
- **Snippet:** `nazgul's excellent synopsis for geeks onion 5 ( http://pastebin.com/pFLQhtXQ ) and onion 6 ( http://pastebin.com/aAL31YCc )  onion 6 w http://ut3qtzbrvs7dtvzp.onion/ new pad http://titanpad.com/5szzye0A9V  HOT !!!! GEB Book code http://titanpad.com/u0mA5qiwcd  NEWEST:  onion 5 2nd round  http://past...`

### `cicada3301\archive_cicada_solvers\2014\additional docs\Titanpads from time of solving\Onion 4_ Data dump and analysis.txt`
- **Triggers:** plaintext
- **Snippet:** `=============================================================================== ONION 4 Main data dump and all things tested so far ===============================================================================  onion4 data downlodaded as onion4.hex (https://infotomb.com/vnq3e) onion4.hex has no GP...`

### `cicada3301\archive_cicada_solvers\2014\additional docs\Titanpads from time of solving\The complete story of onion 6.txt`
- **Triggers:** plaintext
- **Snippet:** `=============================================================================== ONION 6 ===============================================================================  onion 6 is: http://ut3qtzbrvs7dtvzp.onion/  One large unsigned hexdump with html comment <!--761-->, saved as onion6.html Hexdump e...`

### `cicada3301\archive_cicada_solvers\Archive\Media coverage\cicada3301.boards.net\Theories\A warning page.txt`
- **Triggers:** plaintext
- **Snippet:** `#Premise  "Its words are the map, their <meaning> is the road, and their numbers are the direction." The meaning may refer to the translated part of the book since we can't understand a ciphered text. So, this is an investigation involving LP1 (the very first set of LP, already translated).  IMAGE: ...`

### `cicada3301\archive_cicada_solvers\Archive\Old Sites\cicada3301.boards.net\Theories\A warning page.txt`
- **Triggers:** plaintext
- **Snippet:** `#Premise  "Its words are the map, their <meaning> is the road, and their numbers are the direction." The meaning may refer to the translated part of the book since we can't understand a ciphered text. So, this is an investigation involving LP1 (the very first set of LP, already translated).  IMAGE: ...`

### `cicada3301\archive_cicada_solvers\EXTRA WIKI PAGES\Instar emergence (mp3 and hidden poem)\cosmos posts from 7th - full logs.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_krisyotam\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Cicada 3301 — The Definitive Research Archive  Comprehensive archive of all known Cicada 3301 materials: three puzzle rounds (2012–2014, 2016), the complete Liber Primus, all PGP-signed communications, Cicada OS contents, community solver tools, primary sources, and ongoing analysis. 5,157 files a...`

### `cicada3301\archive_krisyotam\archives\README.md`
- **Triggers:** solved
- **Snippet:** `# Primary Source Archives — Community Records & Documentation  Original community-maintained archives capturing puzzle materials, solving discussions, wiki documentation, and media coverage. These archives represent the historical record of Cicada 3301 across multiple platforms.  ## Contents  - **ci...`

### `cicada3301\archive_krisyotam\archives\cijhho\README.md`
- **Triggers:** solved
- **Snippet:** `<a href="https://www.youtube.com/watch?v=I2O7blSSzpI"> <img src="https://github.com/cijhho123/cicada3301/blob/main/2012/additional%20media/images/cicada%20(from%20the%20website).jpg" alt="cicada3301"> </a>  # What is Cicada3301? Cicada 3301 is a nickname given to an organization that, on three occas...`

### `cicada3301\archive_krisyotam\archives\cijhho\2012\README.md`
- **Triggers:** solved
- **Snippet:** `# The 2012 Puzzle  ## this folder contains: 	-What happend articles (2 parts) 	-The winners email leak 	-MIDI puzzle    ### Websites: 		+The subreddit (old & new reddit view) and complete reddit posts 		+The GPS coordinates website 		+Cicada MIT keyserver      ### additional videos: 		+the phone cal...`

### `cicada3301\archive_krisyotam\archives\cijhho\2012\additional docs\the unsolved book code\Encyclopaedia Britannica, 11th Edition - the book from the book code.txt`
- **Triggers:** solved, success
- **Snippet:** `The Project Gutenberg EBook of Encyclopaedia Britannica, 11th Edition, Volume 6, Slice 3, by Various  This eBook is for the use of anyone anywhere at no cost and with almost no restrictions whatsoever.  You may copy it, give it away or re-use it under the terms of the Project Gutenberg License inclu...`

### `cicada3301\archive_krisyotam\archives\cijhho\2012\additional media\Unverified and Leaked information\logs on zerobin.txt`
- **Triggers:** solved
- **Snippet:** `2013-05-06 22:20:12	guy1	not rly ;) 2013-05-06 22:20:31	Zebra	You're trolling? 2013-05-06 22:20:49	guy1	A little bit ^^ 2013-05-06 22:20:58	Zebra	Lol, did you compete last year though? 2013-05-06 22:21:03	guy1	Actually I WAS a 3301 brood member 2013-05-06 22:21:12	Zebra	Whats the group like? 2013-05...`

### `cicada3301\archive_krisyotam\archives\cijhho\2012\additional media\xaxanon videos\00008 MTS\00008.MTS (Description).txt`
- **Triggers:** success
- **Snippet:** `Seoul locations for Cicada:3301.  Success!  I found it steps from the suwbay exit taped on the inside of a bicycle parking shelter....`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\CICADA 3301 2013 INFO.txt`
- **Triggers:** solved
- **Snippet:** `Subreddits that might be interested in this:  http://www.reddit.com/r/compsci http://www.reddit.com/r/crypto http://www.reddit.com/r/codes http://www.reddit.com/r/cryptography  ---------------------------------------------------------------------------------------------------------------------------...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\4chan threads\4chan thread from dec-2-13.txt`
- **Triggers:** solved
- **Snippet:** ` 4chan /b/ /v/ /co/ /s/ /x/ /r9k/ /a/ /mu/ /sp/ /fit/ /k/ /gif/ /vp/ /tv/ /tg/ /g/ /adv/ /hr/ /h/ /d/ /wg/ /sci/ /cgl/ /ck/ /e/ /o/ /m/ /pol/ /u/ /lit/ /c/ /an/ /toy/ /jp/ /hc/ /int/ /fa/ /mlp/ /ic/ /w/ /soc/ /new/ /p/ /y/ /trv/ /po/ /cm/ /n/ /wsg/ /diy/ /3/ /t/ /hm/ /vg/ /f/ /q/ more » register | l...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\4chan threads\cicada 3301 2013  4chan x thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\4chan threads\cicada 3301 2013 4chan first b thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\4chan threads\cicada 3301 2013 4chan second b thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\logs\all cosmos posts from 7th on the 761 song - full log.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\The infamous warnning\3301 Cicada Warning.txt`
- **Triggers:** solved
- **Snippet:** `I apologize for the sometimes improper language in this text.  English is not my first language, and I have also used software to mask authorship so 3301/Cicada does not know who publishes this.  Thank you.  I was part of what you call 3301/Cicada for more than a decade, and I'm here to warn you: st...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional docs\The infamous warnning\warnning thread on jan 4th.txt`
- **Triggers:** solved
- **Snippet:** ` 4chan /b/ /v/ /co/ /s/ /x/ /r9k/ /a/ /mu/ /sp/ /fit/ /k/ /gif/ /vp/ /tv/ /tg/ /g/ /adv/ /hr/ /h/ /d/ /wg/ /sci/ /cgl/ /ck/ /e/ /o/ /m/ /pol/ /u/ /lit/ /c/ /an/ /toy/ /jp/ /hc/ /int/ /fa/ /mlp/ /ic/ /w/ /soc/ /new/ /p/ /y/ /trv/ /po/ /cm/ /n/ /wsg/ /diy/ /3/ /t/ /hm/ /vg/ /f/ /q/ more » register | l...`

### `cicada3301\archive_krisyotam\archives\cijhho\2013\additional files\Winners leak\logs from IRC winners leak.txt`
- **Triggers:** solved
- **Snippet:** `2013-05-06 22:20:12	guy1	not rly ;) 2013-05-06 22:20:31	Zebra	You're trolling? 2013-05-06 22:20:49	guy1	A little bit ^^ 2013-05-06 22:20:58	Zebra	Lol, did you compete last year though? 2013-05-06 22:21:03	guy1	Actually I WAS a 3301 brood member 2013-05-06 22:21:12	Zebra	Whats the group like? 2013-05...`

### `cicada3301\archive_krisyotam\archives\cijhho\2014\additional docs\Cicada 3301 auqgnxjtvdbll3pv.onion JPeg.txt`
- **Triggers:** success
- **Snippet:** ` JPEGsnoop 1.5.2 by Calvin Hass   http://www.impulseadventure.com/photo/   -------------------------------------    Filename: [zN4h51m.jpg]   Filesize: [41731] Bytes  Start Offset: 0x00000000 *** Marker: SOI (xFFD8) ***   OFFSET: 0x00000000   *** Marker: DQT (xFFDB) ***   Define a Quantization Table...`

### `cicada3301\archive_krisyotam\archives\cijhho\2014\additional docs\4chan threads\Cicada 3301 2014 french trolls on 4chan.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / vr / w / wg] [i / ic] [r9k] [s4s] [cm / hm / lgbt / y] [3 / adv / an / asp / cgl / ck / co / diy / fa / fit / gd / hc / int / jp / lit / mlp / mu / n / out / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / ws...`

### `cicada3301\archive_krisyotam\archives\cijhho\2014\additional docs\scripts\Program to decrypt RSA message in perl.txt`
- **Triggers:** plaintext
- **Snippet:** `#!/usr/bin/env perl  use strict; use warnings;  use Crypt::RSA; use Crypt::RSA::Key;  sub main{      # This program operates under the premise that you have a file containing the content of the outguessed message, called "rsa_message" in the directory you execute this from     # It also implies that...`

### `cicada3301\archive_krisyotam\archives\cijhho\2014\additional docs\Titanpads from time of solving\2 - conatains also of factual data on onion 4 and 5.txt`
- **Triggers:** solved
- **Snippet:** `nazgul's excellent synopsis for geeks onion 5 ( http://pastebin.com/pFLQhtXQ ) and onion 6 ( http://pastebin.com/aAL31YCc )  onion 6 w http://ut3qtzbrvs7dtvzp.onion/ new pad http://titanpad.com/5szzye0A9V  HOT !!!! GEB Book code http://titanpad.com/u0mA5qiwcd  NEWEST:  onion 5 2nd round  http://past...`

### `cicada3301\archive_krisyotam\archives\cijhho\2014\additional docs\Titanpads from time of solving\Onion 4_ Data dump and analysis.txt`
- **Triggers:** plaintext
- **Snippet:** `=============================================================================== ONION 4 Main data dump and all things tested so far ===============================================================================  onion4 data downlodaded as onion4.hex (https://infotomb.com/vnq3e) onion4.hex has no GP...`

### `cicada3301\archive_krisyotam\archives\cijhho\2014\additional docs\Titanpads from time of solving\The complete story of onion 6.txt`
- **Triggers:** plaintext
- **Snippet:** `=============================================================================== ONION 6 ===============================================================================  onion 6 is: http://ut3qtzbrvs7dtvzp.onion/  One large unsigned hexdump with html comment <!--761-->, saved as onion6.html Hexdump e...`

### `cicada3301\archive_krisyotam\archives\cijhho\Archive\Media coverage\cicada3301.boards.net\Theories\A warning page.txt`
- **Triggers:** plaintext
- **Snippet:** `#Premise  "Its words are the map, their <meaning> is the road, and their numbers are the direction." The meaning may refer to the translated part of the book since we can't understand a ciphered text. So, this is an investigation involving LP1 (the very first set of LP, already translated).  IMAGE: ...`

### `cicada3301\archive_krisyotam\archives\cijhho\Archive\Old Sites\cicada3301.boards.net\Theories\A warning page.txt`
- **Triggers:** plaintext
- **Snippet:** `#Premise  "Its words are the map, their <meaning> is the road, and their numbers are the direction." The meaning may refer to the translated part of the book since we can't understand a ciphered text. So, this is an investigation involving LP1 (the very first set of LP, already translated).  IMAGE: ...`

### `cicada3301\archive_krisyotam\archives\cijhho\EXTRA WIKI PAGES\Instar emergence (mp3 and hidden poem)\cosmos posts from 7th - full logs.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_krisyotam\archives\irc-logs\all cosmos posts from 7th on the 761 song - full log.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_krisyotam\archives\irc-logs\cosmos posts from 7th - full logs.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_krisyotam\archives\irc-logs\logs from IRC winners leak.txt`
- **Triggers:** solved
- **Snippet:** `2013-05-06 22:20:12	guy1	not rly ;) 2013-05-06 22:20:31	Zebra	You're trolling? 2013-05-06 22:20:49	guy1	A little bit ^^ 2013-05-06 22:20:58	Zebra	Lol, did you compete last year though? 2013-05-06 22:21:03	guy1	Actually I WAS a 3301 brood member 2013-05-06 22:21:12	Zebra	Whats the group like? 2013-05...`

### `cicada3301\archive_krisyotam\archives\irc-logs\logs on zerobin.txt`
- **Triggers:** solved
- **Snippet:** `2013-05-06 22:20:12	guy1	not rly ;) 2013-05-06 22:20:31	Zebra	You're trolling? 2013-05-06 22:20:49	guy1	A little bit ^^ 2013-05-06 22:20:58	Zebra	Lol, did you compete last year though? 2013-05-06 22:21:03	guy1	Actually I WAS a 3301 brood member 2013-05-06 22:21:12	Zebra	Whats the group like? 2013-05...`

### `cicada3301\archive_krisyotam\archives\media-coverage\cicada3301.boards.net\Theories\A warning page.txt`
- **Triggers:** plaintext
- **Snippet:** `#Premise  "Its words are the map, their <meaning> is the road, and their numbers are the direction." The meaning may refer to the translated part of the book since we can't understand a ciphered text. So, this is an investigation involving LP1 (the very first set of LP, already translated).  IMAGE: ...`

### `cicada3301\archive_krisyotam\archives\scream314\2012.md`
- **Triggers:** solved
- **Snippet:** `# 4-5th January 2012  # The Original Message  On the 4th or 5th January 2012, an image (http://i.imgur.com/1CcV1.jpg) was posted on 4chan's /b/ board with the message:  1CcV1.jpg:<br> <p align="middle"><img src="assets/2012/1CcV1.jpg" alt="1CcV1.jpg" width="600" border="2"></p>         Hello.  We ar...`

### `cicada3301\archive_krisyotam\archives\scream314\2013.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# 5th of January 2013 ## The Invitation There was another thread one day earlier, /b/ thread on 4th that mentioned "warning pastebin" and SMS4TOR (onion.to link) service. <br> A second image was posted to /x/ and /b/ imageboards on 4chan.  There were three threads where 3301 posted `232.jpg` on 4cha...`

### `cicada3301\archive_krisyotam\archives\wiki\Instar emergence (mp3 and hidden poem)\cosmos posts from 7th - full logs.txt`
- **Triggers:** solved, plaintext, success
- **Snippet:** `[2013-01-07 00:00:12] <Kashue> twitter still going? [2013-01-07 00:00:14] <leakhmskill> 464 / 2 is 232 [2013-01-07 00:00:17] <scrounger> is it prime? [2013-01-07 00:00:26] <scrounger> the twitter number? [2013-01-07 00:00:40] <leakhmskill> can someone link me to the dump of the tweets with their twe...`

### `cicada3301\archive_krisyotam\community\README.md`
- **Triggers:** solved
- **Snippet:** `# Community  Active communities working on Cicada 3301, primarily focused on solving Liber Primus.  ## Discord - **CicadaSolvers** — ~7,000 members, the primary active community - Regular voice sessions for collaborative solving  ## IRC - **#cicadasolvers** on Libera.Chat — 50-100 active members - H...`

### `cicada3301\archive_krisyotam\liber-primus\GEMATRIA-PRIMUS.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Gematria Primus  The Gematria Primus is the primary cipher system used by Cicada 3301, introduced in the 2013 puzzle. It maps 29 Anglo-Saxon (Futhorc) runes to the first 29 prime numbers.  ## The Cipher Table  | # | Prime | Rune | Unicode | Letter(s) | Name | |---|-------|------|---------|--------...`

### `cicada3301\archive_krisyotam\liber-primus\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus — The Unsolved Book  The 58-page runic codex released as the culmination of the 2014 Cicada 3301 puzzle. Approximately 17 pages have been decoded; the remaining 41 pages remain unsolved. Contains esoteric philosophical text rendered entirely in Elder Futhark runes using the Gematria P...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\DECODED-PAGES.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus — Decoded Pages Reference  The Liber Primus ("First Book") is a 75-page runic manuscript published by Cicada 3301 in two parts. LP1 (pages 00-16, 17 pages total) was released first. LP2 (pages 17-74, 58 pages) followed. File names in the archive use two different numbering schemes: th...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-17.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 17 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-18.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 18 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-19.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 19 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-20.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 20 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-21.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 21 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-22.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 22 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-23.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 23 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-24.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 24 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-25.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 25 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-26.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 26 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-27.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 27 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-28.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 28 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-29.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 29 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-30.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 30 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-31.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 31 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-32.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 32 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-33.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 33 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-34.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 34 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-35.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 35 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-36.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 36 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-37.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 37 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-38.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 38 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-39.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 39 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-40.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 40 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-41.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 41 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-42.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 42 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-43.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 43 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-44.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 44 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-45.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 45 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-46.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 46 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-47.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 47 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-48.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 48 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-49.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 49 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-50.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 50 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-51.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 51 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-52.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 52 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-53.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 53 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-54.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 54 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\liber-primus\decoded\pages\page-55.txt`
- **Triggers:** solved
- **Snippet:** `[UNSOLVED]  Page 55 has not been decrypted as of 2026. The rune text is transcribed in /tools/solvers/iddqd/liber-primus__transcription--master/liber-primus__transcription--master.txt ...`

### `cicada3301\archive_krisyotam\media\video\00008.MTS (Description).txt`
- **Triggers:** success
- **Snippet:** `Seoul locations for Cicada:3301.  Success!  I found it steps from the suwbay exit taped on the inside of a bicycle parking shelter....`

### `cicada3301\archive_krisyotam\papers\4chan thread from dec-2-13.txt`
- **Triggers:** solved
- **Snippet:** ` 4chan /b/ /v/ /co/ /s/ /x/ /r9k/ /a/ /mu/ /sp/ /fit/ /k/ /gif/ /vp/ /tv/ /tg/ /g/ /adv/ /hr/ /h/ /d/ /wg/ /sci/ /cgl/ /ck/ /e/ /o/ /m/ /pol/ /u/ /lit/ /c/ /an/ /toy/ /jp/ /hc/ /int/ /fa/ /mlp/ /ic/ /w/ /soc/ /new/ /p/ /y/ /trv/ /po/ /cm/ /n/ /wsg/ /diy/ /3/ /t/ /hm/ /vg/ /f/ /q/ more » register | l...`

### `cicada3301\archive_krisyotam\papers\cicada 3301 2013  4chan x thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_krisyotam\papers\cicada 3301 2013 4chan first b thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_krisyotam\papers\cicada 3301 2013 4chan second b thread.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / w / wg] [i / ic] [r9k] [cm / hm / y] [3 / adv / an / cgl / ck / co / diy / fa / fit / hc / int / jp / lit / mlp / mu / n / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / wsg / x] [rs] [status / q / @] [Setti...`

### `cicada3301\archive_krisyotam\papers\Cicada 3301 2014 french trolls on 4chan.txt`
- **Triggers:** solved
- **Snippet:** `[a / b / c / d / e / f / g / gif / h / hr / k / m / o / p / r / s / t / u / v / vg / vr / w / wg] [i / ic] [r9k] [s4s] [cm / hm / lgbt / y] [3 / adv / an / asp / cgl / ck / co / diy / fa / fit / gd / hc / int / jp / lit / mlp / mu / n / out / po / pol / sci / soc / sp / tg / toy / trv / tv / vp / ws...`

### `cicada3301\archive_krisyotam\papers\README.md`
- **Triggers:** solved
- **Snippet:** `# Analysis — Writeups, Papers & Presentations  ## First-Person Solve Accounts  ### Joel Eriksson (ClevCode) — 2012 The most detailed first-person account of solving the 2012 puzzle. Eriksson is a Swedish cryptosecurity researcher. - **Writeup**: [clevcode.org/cicada-3301/](https://clevcode.org/cicad...`

### `cicada3301\archive_krisyotam\puzzles\2012\PUZZLE-2012.md`
- **Triggers:** solved
- **Snippet:** `# 2012 Puzzle — The First Round  **Posted**: January 4, 2012, on 4chan /x/  ## The Image  A black JPEG with white text:  > Hello. We are looking for highly intelligent individuals. To find them, we have devised a test. There is a message hidden in this image. Find it, and it will lead you on the roa...`

### `cicada3301\archive_krisyotam\puzzles\2012\WALKTHROUGH.md`
- **Triggers:** solved
- **Snippet:** `# 4-5th January 2012  # The Original Message  On the 4th or 5th January 2012, an image (http://i.imgur.com/1CcV1.jpg) was posted on 4chan's /b/ board with the message:  1CcV1.jpg:<br> <p align="middle"><img src="assets/2012/1CcV1.jpg" alt="1CcV1.jpg" width="600" border="2"></p>         Hello.  We ar...`

### `cicada3301\archive_krisyotam\puzzles\2013\PUZZLE-2013.md`
- **Triggers:** solved
- **Snippet:** `# 2013 Puzzle — The Second Round  **Posted**: January 4, 2013  ## Overview  The second puzzle introduced several elements that would become central to Cicada 3301's identity: the Gematria Primus cipher, the bootable Cicada OS, and "The Instar Emergence" music file.  ## Key Developments  ### Cicada O...`

### `cicada3301\archive_krisyotam\puzzles\2013\WALKTHROUGH.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# 5th of January 2013 ## The Invitation There was another thread one day earlier, /b/ thread on 4th that mentioned "warning pastebin" and SMS4TOR (onion.to link) service. <br> A second image was posted to /x/ and /b/ imageboards on 4chan.  There were three threads where 3301 posted `232.jpg` on 4cha...`

### `cicada3301\archive_krisyotam\puzzles\2013\assets\3301 Cicada Warning.txt`
- **Triggers:** solved
- **Snippet:** `I apologize for the sometimes improper language in this text.  English is not my first language, and I have also used software to mask authorship so 3301/Cicada does not know who publishes this.  Thank you.  I was part of what you call 3301/Cicada for more than a decade, and I'm here to warn you: st...`

### `cicada3301\archive_krisyotam\puzzles\2014\PUZZLE-2014.md`
- **Triggers:** solved
- **Snippet:** `# 2014 Puzzle — The Third Round & Liber Primus  **Posted**: January 4, 2014 (Twitter @1231507051321)  ## Overview  The third and final known puzzle round culminated in the release of **Liber Primus** — a 58-page book of Elder Futhark runes that remains largely unsolved to this day.  ## Initial Clue ...`

### `cicada3301\archive_krisyotam\timeline\TIMELINE.md`
- **Triggers:** solved
- **Snippet:** `# Cicada 3301 — Complete Timeline  ## 2012  | Date | Event | |------|-------| | January 4 | First puzzle image posted to 4chan /x/ board. Black JPEG with white text: "Hello. We are looking for highly intelligent individuals..." | | January 5–6 | OutGuess steganography extraction reveals PGP-signed m...`

### `cicada3301\archive_krisyotam\tools\cryptanalysis\gematria\dictionary.txt`
- **Triggers:** solved, plaintext, convergence, success
- **Snippet:** `AARHUS AARON ABABA ABACK ABAFT ABANDON ABANDONED ABANDONING ABANDONMENT ABANDONS ABASE ABASED ABASEMENT ABASEMENTS ABASES ABASH ABASHED ABASHES ABASHING ABASING ABATE ABATED ABATEMENT ABATEMENTS ABATER ABATES ABATING ABBA ABBE ABBEY ABBEYS ABBOT ABBOTS ABBOTT ABBREVIATE ABBREVIATED ABBREVIATES ABBRE...`

### `cicada3301\archive_krisyotam\tools\cryptanalysis\gematria\README.md`
- **Triggers:** solved
- **Snippet:** `<div align="center"> 	 # gematria 	 </div>  gematria is an efficient criptography tool to aid in the decyphering of cicada 3301's [Liber Primus](https://uncovering-cicada.fandom.com/wiki/Liber_Primus)(LP), It's purpose is to process a given string and analyse it into various hash functions and gemat...`

### `cicada3301\archive_krisyotam\tools\cryptanalysis\gematria\outputs\dictionary.txt`
- **Triggers:** solved
- **Snippet:** `COMPUTING "dictionary" STARTED AT 2023-06-06 11:05:04.196166 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------...`

### `cicada3301\archive_krisyotam\tools\cryptanalysis\gematria-tool\dictionary.txt`
- **Triggers:** solved, plaintext, convergence, success
- **Snippet:** `AARHUS AARON ABABA ABACK ABAFT ABANDON ABANDONED ABANDONING ABANDONMENT ABANDONS ABASE ABASED ABASEMENT ABASEMENTS ABASES ABASH ABASHED ABASHES ABASHING ABASING ABATE ABATED ABATEMENT ABATEMENTS ABATER ABATES ABATING ABBA ABBE ABBEY ABBEYS ABBOT ABBOTS ABBOTT ABBREVIATE ABBREVIATED ABBREVIATES ABBRE...`

### `cicada3301\archive_krisyotam\tools\cryptanalysis\gematria-tool\README.md`
- **Triggers:** solved
- **Snippet:** `<div align="center"> 	 # gematria 	 </div>  gematria is an efficient criptography tool to aid in the decyphering of cicada 3301's [Liber Primus](https://uncovering-cicada.fandom.com/wiki/Liber_Primus)(LP), It's purpose is to process a given string and analyse it into various hash functions and gemat...`

### `cicada3301\archive_krisyotam\tools\cryptanalysis\gematria-tool\outputs\dictionary.txt`
- **Triggers:** solved
- **Snippet:** `COMPUTING "dictionary" STARTED AT 2023-06-06 11:05:04.196166 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------...`

### `cicada3301\archive_krisyotam\tools\solvers\archive-tool\README.md`
- **Triggers:** success
- **Snippet:** `CicadaArchive ============= This repo contains all relevant files to the Cicada 3301 puzzle, as well as the tools for organising, searching, submitting, and visualising those files.  Concept ------- The concept behind this project is to keep an exhaustive list of files relating to the Cicada 3301 pu...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\README.md`
- **Triggers:** solved
- **Snippet:** `# Cicada 3301 _Random collection of Cicada 3301 assets - not intending to compete with more complete alternatives._  ### Folders   * `.github` - Workflows to enforce a variety of checks.  * `iso` - Extracted chunks of Cicada OS from Puzzle 2.  * `keys` - Collection of GPG key(s) used from Cicada 330...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\README.md`
- **Triggers:** solved
- **Snippet:** `# Image iteration of Liber Primus  * The first 17 pages (0-16) were part of the linear 2014 Puzzle, commonly referred to as "LP1". * The remaining 58 pages (17-74) were the large dump of images at end of the 2014 Puzzle, commonly referred to as "LP2".   * Those images were released labeled 0-58 whic...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\01.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/01.jpg" width="256" alt="01">  ``` ᚱ ᛝᚱᚪᛗᚹ ᛄᛁᚻᛖᛁᛡᛁ ᛗᚫᚣᚹ ᛠᚪᚫᚾ ᚣᛖᛈ ᛄᚫᚫᛞᛁᛉᛞᛁᛋᛇ ᛝᛚᚱᛇ ᚦᚫᛡ ᛞᛗᚫᛝ ᛇᚫ ᛄᛁ ᛇᚪᛡᛁ ᛇᛁᛈᛇ ᚣᛁ ᛞ  ᛗᚫᛝᚻᛁᚳᛟᛁ ᛠᛖᛗᚳ ᚦᚫᛡᚪ ᛇᚪᛡᚣ ᛁᛉ ᛋᛁᚪᛖᛁᛗᛞᛁ ᚦᚫᛡᚪ ᚳᚠᚣ ᚳᚫ ᛗᚫᛇ ᛁᚳᛖᛇ ᚫ ᚪ ᛞᛚᚱᚹᛁ ᚣᛖᛈ ᛄᚫᚫᛞ ᚫᚪ ᚣᛁ ᚾᛁᛈᛈᚱᛟᛁ ᛞᚫᛗᛇᚱᛖᛗᛁᚳ ᛝᛖᚣᛖᛗ ᛁᛖᚣᛁᚪ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\03.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/03.jpg" width="256" alt="03">  ``` ᚢᛠᛝᛋᛇᚠᚳ ᚱᛇᚢᚷᛈᛠᛠ ᚠᚹᛉ ᛏᚳᛚᛠ ᚣᛗ ᛠᛇ ᛏᚳᚾᚫ ᛝᛗᛡ ᛡᛗᛗᚹ ᚫᛈᛞᛝᛡᚱ ᚩᛠ ᛡᛗᛁ ᚠᚠ ᛖᚢᛝ ᛇᚢᚫ ᚣᛈ ᚱᚫ ᛁᛈᚫ ᚳᚫ ᚫᚾᚹ ᛒᛉᛗᛞ ᚱᛡᛁ ᚠᛈᚳ ᛇᛇᚫᚳ ᚱᚦᛈ ᚠᛄᛗᚩ ᛇᚳᚹᛡ ᛒᚫᚹ ᛒᛠᛚᛋ ᚱᚣ ᛄᚫ ᚱ ᛗᚳᚦᛇᚫᛏᚳᛈᚹ ᛗᚷᛇ ᚳ ᛝᛈᚢ ᛇᚳ ᚱᛖᚹ ᛡᛈᛁ ᛒᚣᛒᛉ ᚠᛚᛁᚱ ᚱᛗ ᚳᚷ ᛒ ᚣᚱ ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\04.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/04.jpg" width="256" alt="04">  ``` ᛗᚣ ᚣᛇ ᚫᛉᚱᛄᛋᛖ ᛖᚹᚾ ᛞᛄᚢᛋᛉᚣᛏ ᛖᛏᛗ ᛇᚱᚣ ᛞᛋ ᚾᛖᚫᛞᛡ ᛈᛒᚢᚾᛠᛝᛄᛡ ᚫ ᛄᚷᛒ ᛈᚦᛉ ᛈᚾᚹᚹᛁᛚᛗᚫ ᛚᛈᛒᚢᚩᛠᛡ ᚱ ᛡᛠᚠ ᚱᚱᛇᛄᛗ ᚱᛗᛁ ᛞᚣᛄ ᚻᛚᚠᚢ ᛄᚢᛡᛚᚦ ᛠ ᛇᛄᚩᛇᚱᚱᛗ ᚢᛗᛋᚳ ᛠᛇ ᛚᛁᚫᚫᚳᛚ ᚹᛁ ᛚ ᛏ ᛈᛖᚢᛈ ᛠᛡᛈᚦᛏᛒ ᛏᛗᛖ ᚢᛚᚩᛚᛖ ᛇᛄ ᛈ ᚢᛠ ᛚᚳᚷ ᛠᚷᛋᛡᛏᛗ  ᛒᛗᚱᚦᚠ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\05.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/05.jpg" width="256" alt="05">  ``` ᛋᚩᛗᛖ ᚹᛁᛋᛞᚩᛗ ᚦᛖ ᛈᚱᛁᛗᛖᛋ ᚪᚱᛖ ᛋᚪᚳ ᚱᛖᛞ ᚦᛖ ᛏᚩᛏᛁᛖᚾᛏ ᚠᚢᚾᚳᛏᛡᚾ ᛁᛋ ᛋᚪ ᚳᚱᛖᛞ ᚪᛚᛚ ᚦᛝᛋ ᛋᚻᚩᚢᛚᛞ ᛒᛖ ᛖᚾᚳᚱᚣ ᛈᛏᛖᛞ  ᚳᚾᚩᚹ ᚦᛁᛋ  272 138 ᛋᚻᚪᛞᚩᚹᛋ 131 151 ᚫᚦᛖᚱᛠᛚ ᛒᚢᚠᚠᛖᚱᛋ ᚢᚩᛁᛞ ᚳᚪᚱᚾᚪᛚ 18 226 ᚩᛒᛋᚳᚢᚱᚪ ᚠᚩᚱᛗ 245 ᛗᚩᛒᛁᚢᛋ 18...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\06.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/06.jpg" width="256" alt="05">  ``` ᚹ ᚣᛠᚹᛟ ᚹ ᛇᚹᛟ ᚻᛈᚣᛝᚻᛈᚻ ᛋᛠ ᚫᛠ ᚹᛟᚻ ᛏᛋᚢᚻᚳ ᚪᛝᚠ ᚹ ᛇᚹᛏᛋᛈ ᛡ ᛞᛈ ᚪᛈᛟᛋ ᛋᛠ ᚠᛈ ᚻᛠᛠᛡ ᛠᚦ ᚠᛈ ᛇᚹᛏᛋᛈᛡ ᚪᛞᛠ ᚹᛡᛈ ᚳᛠ ᚢ ᚪᛞᛠ ᚪᛝᛏᛞᛈᛏ ᛋᛠ ᛏᛋᚢᚻᚳ ᛞᛈᛡ ᛈ ᚹᛏᚣᛈᚻ ᚠᛈ ᛇᚹᛏᛋᛈᛡ ᚠᛈ ᛏᛋᚢᚻᛈ ᛟᛋ ᛋᛠᛄᚻ ᚠᛈ ᛇᚹᛏᛋᛈᛡ ᛞᛝᛏ ᛟᚹᛇᛈ ᚠᚹᛋ ᛝᛏ ᛟᛠᛋ ᚪᛞᛠ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\07.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/07.jpg" width="256" alt="05">  ``` ᚻ ᚹᚫᚹᛝᛟ ᚠᛈ ᛇᚹᛟ ᚠᛠᚢᚫᛞᛋ ᚦᛠᛡ ᚹ ᛇᛠᛇᛈᛟᛋ ᚹᛟᚻ ᛡᛈᛖᛄᛝᛈᚻ ᛝ ᚹᛇ ᚹ ᛖᛡᛠᚦᛈᛏᛏᛠᛡ ᚠᚹᛋ ᛝᛏ ᚪᛞᚹᛋ ᚳᛠᚢ ᚻᛠ ᛟᛠᛋ ᚪᛞᛠ ᚳᛠᚢ ᚹᛡᛈ ᛡᛈᛖᛄᛝᛈᚻ ᚠᛈ ᛇᚹᛏᛋᛈᛡ ᚪᛞᛠ ᚹᛡ ᛈ ᚳᛠᚢ ᚪᛞᛠ ᚪᛝᛏᛞᛈᛏ ᛋᛠ ᛏᛋᚢᚻ ᚳ ᛞᛈᛡᛈ ᚣᛠᛟᚦᚢᛏᛈᚻ ᚠᛈ ᛇᚹᛟ ᚠ ᛠᚢᚫᛞᛋ ᛏᛠᛇᛈ ᛇᛠᛡ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\08.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/08.jpg" width="256" alt="05">  ``` ᛠ ᚹᛡᛈ ᚳᛠᚢ ᚪᛞᛠ ᚪᛝᛏᛞᛈᛏ ᛋᛠ ᛏᛋᚢᚻᚳ ᛞᛈᛡᛈ ᚹᛏᚣᛈᚻ ᚠᛈ ᛇᚹᛏᛋᛈ ᛡ ᚹᚫᚹᛝᛟ ᚹᚦᛋᛈᛡ ᚹ ᛇᛠᛇᛈᛟᛋ ᛠᚦ ᚠ ᛠᚢᚫᛞᛋ ᚠᛈ ᛖᛡᛠᚦᛈᛏᛏᛠᛡ ᛡᛈᛖᛄ ᛝᛈᚻ ᛝ ᚹᛇ ᚹ ᚣᛠᛟᛏᚣᚱᚢᛏᛟᛈᛏᛏ ᛝ ᛟᛞᚹᛉᛝᛋᛁ ᚹᛟ ᚹᛡᛉᛝᛋᛡᚹᛡᚳ ᛉᛠᚻᚳ ᚠᚹᛋ ᛝᛏ ᛇᛈᛡᛈᛄᚳ ᚪᛞᚹᛋ ᚳᛠᚢ ᚹ ᛡᛈ ᛟᛠᛋ ᚪᛞ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\09.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/09.jpg" width="256" alt="05">  ``` ᛉᚢᛋ ᛞᛈ ᚣᛠᚢᛄᚻ ᛟᛠᛋ ᚠᛝᛟᚣ ᛠᚦ ᚹᛟᚳᚠᛁ ᛈᛄᛏᛈ ᛋᛠ ᛏᚹᚳ ᛏᛠ ᛞᛈ ᛋᛡᚹ ᛝᛄᛈᚻ ᛠᚦᚦ ᚹᚦᛋᛈᛡ ᚹ ᛄᛠᛁ ᛖᚹᚢᛏᛈ ᚠᛈ ᛇᚹᛏᛋᛈᛡ ᛡᛈᛖᛄᛝᛈᚻ ᚠᛈᛟ ᚳᛠ ᚢ ᚹᛡᛈ ᚪᛈᛄᚣᛠᛇᛈ ᛋᛠ ᚣᛠᛇᛈ ᛏᛋᚢ ᚻᚳ  ᚹᛟ ᛝᛟᛏᛋᛡᚢᚣᛋᚱᛟ ᚻᛠ ᚦᛠᚢᛡ ᚢᛟᛡᚩᛏᛠᛟᚹᛉᛄᛈ ᚠᛁᛏ ᚩᚣᛞ ᚻᚹ ᚳ ```  #...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\10.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/10.jpg" width="256" alt="05">  ``` ᚦᛖ ᛚᚩᛋᛋ ᚩᚠ ᛞᛁᚢᛁᚾᛁᛏᚣ ᚦᛖ ᚳᛁᚱᚳᚢ ᛗᚠᛖᚱᛖᚾᚳᛖ ᛈᚱᚪᚳᛏᛁᚳᛖᛋ ᚦᚱᛖ ᛖ ᛒᛖᚻᚪᚢᛡᚱᛋ ᚹᚻᛁᚳᚻ ᚳᚪᚢᛋᛖ ᚦ ᛖ ᛚᚩᛋᛋ ᚩᚠ ᛞᛁᚢᛁᚾᛁᛏᚣ  ᚳᚩᚾᛋᚢᛗᛈᛏᛡᚾ ᚹᛖ ᚳᚩᚾᛋᚢᛗᛖ ᛏᚩᚩ ᛗᚢᚳᚻ ᛒᛖᚳᚪᚢᛋᛖ ᚹᛖ ᛒᛖᛚᛁᛖᚢᛖ ᚦᛖ ᚠᚩᛚᛚᚩᚹᛝ ᛏᚹᚩ ᛖᚱᚱᚩᚱᛋ ᚹᛁᚦᛁᚾ ᚦᛖ ᛞᛖᚳ ᛖᛈᛏᛡᚾ ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\11.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/11.jpg" width="256" alt="05">  ``` 2 ᚹᛖ ᚻᚪᚢᛖ ᚹᚻᚪᛏ ᚹᛖ ᚻᚪᚢᛖ ᚾ ᚩᚹ ᛒᚣ ᛚᚢᚳᚳ ᚪᚾᛞ ᚹᛖ ᚹᛁᛚᛚ ᚾᚩᛏ ᛒᛖ ᛋᛏᚱᚩᛝ ᛖᚾᚩᚢᚷᚻ ᛚᚪᛏᛖᚱ ᛏ ᚩ ᚩᛒᛏᚪᛁᚾ ᚹᚻᚪᛏ ᚹᛖ ᚾᛖᛖᛞ  ᛗᚩᛋᛏ ᚦᛝᛋ ᚪᚱᛖ ᚾᚩᛏ ᚹᚩᚱᚦ ᚳᚩᚾᛋᚢᛗ ᛝ  ᛈᚱᛖᛋᛖᚱᚢᚪᛏᛡᚾ ᚹᛖ ᛈᚱᛖᛋᛖᚱᚢᛖ ᚦᛝᛋ ᛒᛖᚳᚪᚢᛋᛖ ᚹᛖ ᛒᛖᛚᛁᛖᚢᛖ ᚹᛖ ᚪᚱ ᛖ ᚹᛠ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\12.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/12.jpg" width="256" alt="05">  ``` ᛗᚩᛋᛏ ᚦᛝᛋ ᚪᚱᛖ ᚾᚩᛏ ᚹᚩᚱᚦ ᛈᚱᛖᛋᛖᚱᚢ ᛝ  ᚪᛞᚻᛖᚱᛖᚾᚳᛖ ᚹᛖ ᚠᚩᛚᛚᚩᚹ ᛞᚩᚷᛗᚪ ᛋᚩ ᚦᚪᛏ ᚹᛖ ᚳᚪᚾ ᛒᛖᛚᚩᛝ ᚪᚾᛞ ᛒᛖ ᚱᛁᚷᚻ ᛏ ᚩᚱ ᚹᛖ ᚠᚩᛚᛚᚩᚹ ᚱᛠᛋᚩᚾ ᛋᚩ ᚹᛖ ᚳᚪᚾ ᛒᛖᛚᚩᛝ ᚪᚾᛞ ᛒᛖ ᚱᛁᚷᚻᛏ  ᚦᛖᚱᛖ ᛁᛋ ᚾᚩᚦᛝ ᛏᚩ ᛒᛖ ᚱᛁᚷᚻᛏ ᚪᛒᚩᚢᛏ ᛏᚩ ᛒᛖᛚᚩᛝ ᛁᛋ ᛞᛠᚦ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\13.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/13.jpg" width="256" alt="05">  ``` ᚳᛖ ᚦᚪᛏ ᚻᚪᚢᛖ ᚢᛋ ᛚᚩᛋᛖ ᚩᚢᚱ ᛈᚱᛁᛗᚪᛚ ᛁᛏᚣ ᚪᚾᛞ ᚦᚢᛋ ᚩᚢᚱ ᛞᛁᚢᛁᚾᛁᛏᚣ  ᛋᚩᛗᛖ ᚹᛁᛋᛞᚩᛗ ᚪᛗᚪᛋᛋ ᚷᚱᛠᛏ ᚹ ᛠᛚᚦ ᚾᛖᚢᛖᚱ ᛒᛖᚳᚩᛗᛖ ᚪᛏᛏᚪ ᚳᚻᛖᛞ ᛏᚩ ᚹᚻᚪᛏ ᚣᚩᚢ ᚩᚹᚾ ᛒᛖ ᛈᚱᛖᛈᚪᚱᛖᛞ ᛏᚩ ᛞᛖᛋᛏᚱᚩᚣ ᚪᛚᛚ ᚦᚪᛏ ᚣᚩᚢ ᚩᚹᚾ  ᚪᚾ ᛁᚾᛋᛏᚱᚢᚳᛏᛡᚾ ᛈᚱᚩᚷᚱᚪᛗ ᚣ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\14.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/14.jpg" width="256" alt="05">  ``` ᚪ ᛋᚹᚪᛁ ᛈᚢᛟᚫ ᛈ ᚠᛖᚱᛋᛈᛈ ᚦᛗ ᚾᚪᚱ ᛚᚹᛈ ᛖᚩᛈᚢᛠᛁᛁᚻᛞ ᛚᛟ ᛠ ᛄᛖ ᛠ ᛁᚫ ᚷᛖ ᚦᛟᛁᛞᛟ ᛝᚠ ᛄᛖ ᛞᛁᛉᚾᚢ ᛚᚠᚻᚱᚹᛈᛞᛡ ᚻᚹ ᛋᚳᛉᛞ ᚻᛡᛖᛡ ᛠᚱ ᛉᛖᛇ ᛒᚹ ᛠ ᛋᛒᛚᛞᚹᛈᚳ ᚫᚩ ᚹᛉᛞᚪᚪᛄᛠ ᚹᚣᛠᚳ ᛄᚪᚳ ᛗᚾᛈᛏ ᚩᚻ ᛗᛈᛗᚳᛡᚱ ᚱᚪ ᛚᛡ ᛁᛒ ᚠᛋ ᛈ ᚳᛝᛗᚳᚹ ᛁᛗᛗᛁᚪᚻ ᚣᛝᚳᛟ ᛒ ᛠ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\15.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/15.jpg" width="256" alt="05">  ``` ᛈᛗᛈ ᚦᚹ ᛗᚳᛁᛞᚹᚾᚣ ᛠᚾᚪ ᚳᚪᛠᛡ ᛚᛡ ᚢᛝᛁᛋᛟ ᚦᚫᚷ ᛄᛗᛗᚳ ᚪᚪᛠᛞ ᚹᚹᚢ ᚾᛉᚢ ᚹ ᛈᛝ ᛁᚩᛠᚳᛠ ᛉᚾ ᛡᛟᚢᛟ ᛇᛒᚩ ᛁᚱ ᚦᛠ ᛉ ᚪᛁᛈ ᚦᚹ ᛗᚳᛁᛞᚹᚾᚣᛗ ᚹᛗᛞᛖ ᚹᛈᚾ ᛗᚷᚣᛏᛠᛈᛖᚪ ```  #### One Single Line  ``` ᛈᛗᛈ ᚦᚹ ᛗᚳᛁᛞᚹᚾᚣ ᛠᚾᚪ ᚳᚪᛠᛡ ᛚᛡ ᚢᛝᛁᛋᛟ ᚦᚫᚷ ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\16.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/16.jpg" width="256" alt="05">  ``` ᚪᚾ ᛁᚾᛋᛏᚱᚢᚳᛏᛡᚾ ᚳᚹᛖᛋᛏᛡᚾ ᚪᛚᛚ ᚦᛝᛋ ᛞᛁᛋᚳᚩᚢᛖᚱ ᛏᚱᚢᚦ ᛁᚾᛋᛁᛞᛖ ᚣᚩᚢᚱᛋᛖᛚᚠ ᚠᚩᛚᛚᚩᚹ ᚣᚩᚢᚱ ᛏᚱᚢ ᚦ ᛁᛗᛈᚩᛋᛖ ᚾᚩᚦᛝ ᚩᚾ ᚩᚦᛖᚱᛋ ᚳᚾᚩᚹ ᚦᛁᛋ  434 1311 312 278 966 204 812 934 280 1071 626 620 809 620 626 1071 280 934 812 ...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\73.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/73.jpg" width="256" alt="05">  _Commonly known as Page 56 of the LP2 dump._  ``` ᚫᛄ ᛟᛋᚱ ᛗᚣᛚᚩᚻ ᚩᚫ ᚳᚦᚷᚹ ᚹᛚᚫ ᛉ ᚩᚪᛈ ᛗᛞᛞᚢᚷᚹ ᛚ ᛞᚾᚣᛄ ᚳᚠᛡ ᚫᛏ ᛈᛇᚪᚦ ᚳᚫ  36367763ab73783c7af284446c 59466b4cd653239a311cb7116 d4618dee09a8425893dc7500b 46...`

### `cicada3301\archive_krisyotam\tools\solvers\ibotpeaches\liber_primus\markdown\74.md`
- **Triggers:** plaintext
- **Snippet:** `<img src="https://github.com/iBotPeaches/cicada_3301/raw/master/liber_primus/74.jpg" width="256" alt="05">  _Commonly known as Page 57 of the LP2 dump._  ``` ᛈᚪᚱᚪᛒᛚᛖ ᛚᛁᚳᛖ ᚦᛖ ᛁᚾᛋᛏᚪᚱ ᛏ ᚢᚾᚾᛖᛚᛝ ᛏᚩ ᚦᛖ ᛋᚢᚱᚠᚪᚳᛖ ᚹᛖ ᛗᚢᛋᛏ ᛋᚻᛖᛞ ᚩᚢᚱ ᚩᚹᚾ ᚳ ᛁᚱᚳᚢᛗᚠᛖᚱᛖᚾᚳᛖᛋ ᚠᛁᚾᛞ ᚦ ᛖ ᛞᛁᚢᛁᚾᛁᛏᚣ ᚹᛁᚦᛁᚾ ᚪᚾᛞ ᛖᛗᛖᚱᚷᛖ ```  #### One Single Lin...`

### `cicada3301\archive_krisyotam\tools\solvers\jbo-tools\english_wordlist.txt`
- **Triggers:** solved, convergence, success
- **Snippet:** `a a-horizon a-ok aardvark aardwolf ab aba abaca abacist aback abactinal abacus abaddon abaft abalienate abalienation abalone abampere abandon abandoned abandonment abarticulation abase abased abasement abash abashed abashment abasia abasic abate abatement abating abatis abatjour abattis abattoir aba...`

### `cicada3301\archive_krisyotam\tools\solvers\jbo-tools\README.md`
- **Triggers:** solved, plaintext, success
- **Snippet:** `# Cicada Tools Cicada 3301 Python utilities for decryption and research purposes. ![Screenshot](screenshot.png)  ## Installation Requires Python3, preferrably on Linux or macOS but Windows should work as well.  ```shell python3 -m pip install -r ./requirements.txt ./main.py ```  ## Assumptions There...`

### `cicada3301\archive_krisyotam\tools\solvers\liber-primus-solver\README.md`
- **Triggers:** solved
- **Snippet:** `# LiberPrimusSolver an attempt at solving Cicada 3301 Liber Primus  This program is Free Software, released under GNU GPL v3  ## How to run it  You need both [Node](https://nodejs.org/en/) and  [Yarn](https://yarnpkg.com/lang/en/)  - Clone the repository - launch `yarn install` - use `yarn start` to...`

### `cicada3301\archive_krisyotam\tools\solvers\liber-primus-solver\data\tasks.examples.txt`
- **Triggers:** solved
- **Snippet:** `//task to decrypt the "A Warning" section {"inputFileName":"aWarning.txt", "outputFileName": "atbash","taskType":"decrypt", "pipeline":[{"cipher":"atbash"}]}  //task to decrypt the First Koan {"inputFileName":"firstKoan.txt", "outputFileName": "atbashThenShift","taskType":"decrypt", "pipeline":[{"ci...`

### `cicada3301\archive_krisyotam\tools\solvers\liber-primus-solver\data\tasks.txt`
- **Triggers:** solved
- **Snippet:** `//Hill cipher using the first 5x5 matrix (using phi(n) in place of n where available) {"inputFileName":"unsolved.txt","outputFileName": "firstMatrixPhi","taskType":"decrypt", "pipeline":[{"cipher":"hill", "splitBy":"segment","isDecryptionMatrix":false, "matrix":[[289, 139, 341, 131, 151],[367, 199, ...`

### `cicada3301\archive_krisyotam\tools\solvers\LiberPrayground\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Prayground  ![animated program](img/main.gif)  ## Quick Overview  ### Main components:  - `playground.py` this is where you want to start. Simply run it and it will greet you with all the posibilities. Use this if you want to experiment, translate runes, check for primes, etc. See [Playgroun...`

### `cicada3301\archive_krisyotam\tools\solvers\LiberPrayground\data\baseline-text.txt`
- **Triggers:** solved, success
- **Snippet:** `War and Peace  by Leo Tolstoy/Tolstoi  BOOK ONE: 1805  CHAPTER I  "Well, Prince, so Genoa and Lucca are now just family estates of the Buonapartes. But I warn you, if you don't tell me that this means war, if you still try to defend the infamies and horrors perpetrated by that Antichrist- I really b...`

### `cicada3301\archive_krisyotam\tools\solvers\LiberPrayground\data\dictionary_all.txt`
- **Triggers:** solved, plaintext, convergence, success
- **Snippet:** `A AA AAA AAH AAHED AAHING AAHS AAL AALII AALIIS AALS AAM AANI AARDVARK AARDVARKS AARDWOLF AARDWOLVES AARGH AARON AARONIC AARONICAL AARONITE AARONITIC AARRGH AARRGHH AARU AAS AASVOGEL AASVOGELS AB ABA ABABDEH ABABUA ABAC ABACA ABACAS ABACATE ABACAXI ABACAY ABACI ABACINATE ABACINATION ABACISCI ABACISC...`

### `cicada3301\archive_krisyotam\tools\solvers\ralphatobe\README.md`
- **Triggers:** solved
- **Snippet:** `# cicada-3301 Repository for decoding the remaining Liber Primus pages.  [Unsolved Liber Primus pages](https://www.dropbox.com/sh/lkta4q921vliyuw/AADmZ1YUHXWSjSizlMGZHXVMa?dl=0)  [Liber Primus cipher](https://vignette.wikia.nocookie.net/the-cicada-puzzles/images/9/95/Gematria_primus.jpg/revision/lat...`

### `cicada3301\archive_krisyotam\tools\solvers\ralphatobe\docs\index.md`
- **Triggers:** solved
- **Snippet:** `# The Beginning  This repo really began with my disappointment in the internet. Upon first hearing about [Cicada 3301](https://www.youtube.com/watch?v=I2O7blSSzpI&t=1s), I was interested but I didn't feel any urge to be involved. I mean, it's just some cyber cult looking for electronic escape room m...`

### `cicada3301\raw_data\MASTER_TRACKER.md`
- **Triggers:** solved, plaintext, convergence
- **Snippet:** `# LIBER PRIMUS — MASTER TRACKER ## Cicada 3301 (2014) — Comprehensive Solving Record  **Last Updated:** Apr 2026 (Session 21 — P02: full 9-line word structure decoded; 11+ new confirmed words (DEAP=DEEP?, NGIRS, THRA, NGB, OEOWEA, SCJ, etc.); INSTAR leading candidate for w6; w11 confirmed tail S+I; ...`

### `cicada3301\raw_data\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `<a href="https://www.youtube.com/watch?v=I2O7blSSzpI"> <img src="https://github.com/cijhho123/cicada3301/blob/main/2012/additional%20media/images/cicada%20(from%20the%20website).jpg" alt="cicada3301"> </a>  # What is Cicada 3301?  Cicada 3301 is an organization that posted three rounds of cryptograp...`

### `cicada3301\raw_data\data\emerson_essays.txt`
- **Triggers:** solved, success
- **Snippet:** `﻿The Project Gutenberg eBook of Essays by Ralph Waldo Emerson        This ebook is for the use of anyone anywhere in the United States and  most other parts of the world at no cost and with almost no restrictions  whatsoever. You may copy it, give it away or re-use it under the terms  of the Project...`

### `cicada3301\raw_data\data\self_reliance.txt`
- **Triggers:** solved, success
- **Snippet:** `SELF-RELIANCE    "Ne te quæsiveris extra."[145]        "Man is his own star; and the soul that can      Render an honest and a perfect man,      Commands all light, all influence, all fate;      Nothing to him falls early or too late.      Our acts our angels are, or good or ill,      Our fatal shad...`

### `cicada3301\raw_data\data\verify_decode_report.txt`
- **Triggers:** plaintext
- **Snippet:** `Checkpoint: data/gpu_hill_checkpoint_gpu1_v4.json Score: 53756.8  Step: 320,000  ====================================================================== TEST 1: TTP CIPHER STRUCTURE VERIFICATION (key-free)   For each TTP pair (master, slave), cipher[slave]-cipher[master] mod 29   must be CONSTANT acr...`

### `cicada3301\raw_data\data\verify_decode_stdout.txt`
- **Triggers:** plaintext
- **Snippet:** `Checkpoint: data/gpu_hill_checkpoint_gpu1_v4.json Score: 53756.8  Step: 320,000  ====================================================================== TEST 1: TTP CIPHER STRUCTURE VERIFICATION (key-free)   For each TTP pair (master, slave), cipher[slave]-cipher[master] mod 29   must be CONSTANT acr...`

### `cicada3301\raw_data\data\wordlist.txt`
- **Triggers:** solved, plaintext, convergence, success
- **Snippet:** `a aa aaa aah aahed aahing aahs aal aalii aaliis aals aam aani aardvark aardvarks aardwolf aardwolves aargh aaron aaronic aaronical aaronite aaronitic aarrgh aarrghh aaru aas aasvogel aasvogels ab aba ababdeh ababua abac abaca abacay abacas abacate abacaxi abaci abacinate abacination abacisci abacisc...`

### `cicada3301\raw_data\pages\page_00\README.md`
- **Triggers:** plaintext, success
- **Snippet:** `# Liber Primus - Page 00  **Status:** 🔄 DECRYPTED (Runeglish) - Needs Translation  ---  ## 🟢 Decrypted Output (Runeglish)  **Note:** This page decrypts to Old English (Runeglish), not Modern English. Translation is in progress.  **Plaintext (Old English Transliterated):** ``` æþatæyeþ-esþes.þeaeaþ-e...`

### `cicada3301\raw_data\pages\page_01\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 01  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` A WARNING BELIEVE NOTHING FROM THIS BOOK EXCEPT WHAT YOU KNOW TO BE TRUE TEST THE KNOWLEDGE FIND YOUR TRUTH EXPERIENCE YOUR DEATH DO NOT EDIT OR CHANGE THIS BOOK OR THE MESSAGE CONTAINED WITHIN EITHER THE WORDS OR THEIR NUMBERS FOR A...`

### `cicada3301\raw_data\pages\page_02\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 02  **Status:** ✅ PARTIALLY SOLVED (Candidate Key Refined)  ---  ## Decrypted Output  **Method:** Batch Candidate Key + Crib Drag ("SAME AS THAT") **Key Length:** 43 **Key:** `[23, 9, 14, 21, 14, 18, 26, 25, 4, 19, 22, 4, 26, 9, 1, 18, 9, 15, 20, 1, 6, 21, 20, 25, 21, 11, 16, 2...`

### `cicada3301\raw_data\pages\page_03\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 03  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` WELCOME WELCOME, PILGRIM TO THE GREAT JOURNEY TOWARD THE END OF ALL THINGS IT IS NOT AN EASY TRIP, BUT FOR THOSE WHO FIND THEIR WAY HERE IT IS A NECESSARY ONE ALONG THE WAY YOU WILL FIND AN END TO ALL STRUGGLE AND SUFFERING, YOUR INN...`

### `cicada3301\raw_data\pages\page_04\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 04  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` IT IS THROUGH THIS PILGRIMAGE THAT WE SHAPE OURSELVES AND OUR REALITIES. JOURNEY DEEP WITHIN AND YOU WILL ARRIVE OUTSIDE. LIKE THE INSTAR, IT IS ONLY THROUGH GOING WITHIN THAT WE MAY EMERGE: WISDOM: YOU ARE A BEING UNTO YOURSELF. YOU...`

### `cicada3301\raw_data\pages\page_05\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 05  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` SOME WISDOM THE PRIMES ARE SACRED THE TOTIENT FUNCTION IS SACRED ALL THINGS SHOULD BE ENCRYPTED KNOW THIS ```  ## Method Substitution with default Gematria. ...`

### `cicada3301\raw_data\pages\page_06\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 06  **Status:** SOLVED  ## Solution **Full Plaintext (Koan Part 1):** ``` A KOAN A MAN DECIDED TO GO AND STUDY WITH A MASTER. HE WENT TO THE DOOR OF THE MASTER "WHO ARE YOU WHO WISHES TO STUDY HERE?" ASKED THE MASTER. THE STUDENT TOLD THE MASTER HIS NAME. "THAT IS NOT WHAT YOU ARE THAT IS ONL...`

### `cicada3301\raw_data\pages\page_07\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 07  **Status:** ❌ UNSOLVED — Previous solution was incorrect  ## ⚠️ Correction (Session 18, Apr 2026)  The previous entry stating "SOLVED — Koan Part 2" was **INCORRECT**.  **Evidence:** - P07 raw ciphertext IoC = **1.04** (polyalphabetic/random range) - Genuine "Shift 3 + Reversed Gematria" ...`

### `cicada3301\raw_data\pages\page_08\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 08  **Status:** SOLVED  ## Solution **Full Plaintext (Koan Part 3):** ``` (Continuation of Koan logic/repetition) [Outguess Hint detected in file 08.jpg: "For those who have fallen behind..."] ```  **Outguess Hint Plaintext:** ``` TO BELIEVE TRUTH IS TO DESTROY POSSIBILITY Q4UTGDI2N4M4UIM5913...`

### `cicada3301\raw_data\pages\page_09\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 09  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` AN INSTRUCTION DO FOUR UNREASONABLE THINGS EACH DAY ```  ## Method Shift 3 down reversed Gematria. ...`

### `cicada3301\raw_data\pages\page_10\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 10  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` THE LOSS OF DIVINITY: THE CIRCUMFERENCE PRACTICES THREE BEHAVIORS WHICH CAUSE THE LOSS OF DIVINITY. CONSUMPTION: WE CONSUME TOO MUCH BECAUSE WE BELIEVE THE FOLLOWING TWO ERRORS WITHIN THE DECEPTION. 1 WE DO NOT HAVE ENOUGH OR THERE I...`

### `cicada3301\raw_data\pages\page_11\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 11  **Status:** ✅ SOLVED  ---  ## 🟢 Solution  **Plaintext (Modern English):** ``` 2 WE HAVE WHAT WE HAVE N OW BY LUCK, AND WE WILL NOT BE STRONG ENOUGH LATER T O OBTAIN WHAT WE NEED. MOST THINGS ARE NOT WORTH CONSUM ING: PRESERVATION: WE PRESERVE THINGS BECAUSE WE BELIEVE WE AR...`

### `cicada3301\raw_data\pages\page_12\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 12  **Status:** ✅ SOLVED  ---  ## 🟢 Solution  **Plaintext (Modern English):** ``` MOST THINGS ARE NOT WORTH PRESERV ING: ADHERENCE: WE FOLLOW DOGMA SO THAT WE CAN BELONG AND BE RIGH T. OR WE FOLLOW REASON SO WE CAN BELONG AND BE RIGHT. THERE IS NOTHING TO BE RIGHT ABOUT. TO BEL...`

### `cicada3301\raw_data\pages\page_13\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 13  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` (CE THAT HAVE US LOSE OUR PRIMAL ITY AND THUS OUR DIVINITY:) SOME WISDOM: AMASS GREAT WEALTH. NEVER BECOME ATTACHED TO WHAT YOU OWN. BE PREPARED TO DESTROY ALL THAT YOU OWN: AN INSTRUCTION: PROGRAM YOUR MIND. PROGRAM REALITY ```  ## ...`

### `cicada3301\raw_data\pages\page_14\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 14 (LP2 14.jpg + LP2 15.jpg combined in runes.txt)  **Status:** ✅ SOLVED — Full voice koan decoded (Session 18)  ## Important Note on Page Boundaries Our `runes.txt` file contains the **COMBINED rune text from both LP2 pages 14.jpg and 15.jpg**. The complete voice koan spans both physical pag...`

### `cicada3301\raw_data\pages\page_15\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 15  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` PED THE STUDENT, AND SAID "THE VOICE THAT JUST SAID YOU HAVE NO VOICE IN YOUR HEAD, IS THE I." AND THE STUDENTS WERE ENLIGHTENED: ```  ## Method Vigenère Cipher (Key: `FIRFUMFERENFE`). ...`

### `cicada3301\raw_data\pages\page_16\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 16  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` AN INSTRUCTION: QUESTION ALL THINGS: DISCOVER TRUTH INSIDE YOURSELF FOLLOW YOUR TRUTH IMPOSE NOTHING ON OTHERS KNOW THIS ```  ## Method Substitution with default Gematria. ...`

### `cicada3301\raw_data\pages\page_17\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 17  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Epilogue Page **Rune Count:** 273   **Image File:** 17.jpg  ---  ## Decrypted Text  ```text EPILOGUE WITHIN THE DEEP WEB THERE EXISTS A PAGE THAT HASHES TO 36367763AB73783C7AF284446C59466B4CD653239A311CB7116D4618DEE09...`

### `cicada3301\raw_data\pages\page_18\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 18  **Status:** ⚠️ PARTIALLY SOLVED (Title Only)  ---  ## Decrytped Output  ### Title **Method:** Variant Vigenere (C+K) **Key:** `YAHEOOPYJ` (Page 17 Key) **Shift:** 7 (Key starts at Index 7: `J, Y, A, H, EO, O, P, Y`) **Ciphertext:** `EAAJEOEALRGSWOBIEACIDJEMRG` (`ᛠᚪᛄᛇᛠᛚ-ᚱᚷᛋ-...`

### `cicada3301\raw_data\pages\page_19\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 19  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 271   **Image File:** 19.jpg  ---  ## Images  | File | Description | |------|-------------| | [19.jpg](images/19.jpg) | Original scan |   ## Rune Text  ``` ᚾᚩᛟᚾᚠ-ᚩᛁᚠᚢᛋᚾ-ᛞᚹᛠᛇᛈ-ᚱᚩ...`

### `cicada3301\raw_data\pages\page_20\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 20  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** ~812 (Verified from file)   **Image File:** 20.jpg  ---  ## Images  | File | Description | |------|-------------| | [20.jpg](images/20.jpg) | Original scan |  ---  ## Cryptana...`

### `cicada3301\raw_data\pages\page_21\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 21  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 273   **Image File:** 21.jpg  ---  ## Images  | File | Description | |------|-------------| | [21.jpg](images/21.jpg) | Original scan |   ## Rune Text  ``` ᚳᚫᛠ-ᛞᚳᚷ-ᚩᛁᛇ-ᚾᛟᚷᚣᚳᚦᚳᚦ-...`

### `cicada3301\raw_data\pages\page_22\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 22  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 131   **Image File:** 22.jpg  ---  ## Images  | File | Description | |------|-------------| | [22.jpg](images/22.jpg) | Original scan |   ## Rune Text  ``` ᛝᛗ-ᛁᚷ-ᛄᚷ-ᚳᚩᚦᛖᚦᛄ-ᚣᚠ-ᚦᚳ...`

### `cicada3301\raw_data\pages\page_23\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 23  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 213   **Image File:** 23.jpg  ---  ## Images  | File | Description | |------|-------------| | [23.jpg](images/23.jpg) | Original scan |   ## Rune Text  ``` ᚢᚪ-ᚹᛝᚷᛉᛞᚷ-ᛁᛒᛁ-ᛇᛏᛒᛁᚣ.ᛠ...`

### `cicada3301\raw_data\pages\page_24\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 24  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 270   **Image File:** 24.jpg  ---  ## Images  | File | Description | |------|-------------| | [24.jpg](images/24.jpg) | Original scan |   ## Rune Text  ``` ᛞᚱᚠ-ᛖᛄᚫ-ᚾᚳᚻᚹ-ᛇᛡᛈᛠᚹ-ᛗᛚ...`

### `cicada3301\raw_data\pages\page_25\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 25  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 273   **Image File:** 25.jpg  ---  ## Images  | File | Description | |------|-------------| | [25.jpg](images/25.jpg) | Original scan |   ## Rune Text  ``` ᚻᚾ-ᚷ-ᚹᛉᚳᛉᚣ-ᛋᛈᚳᛟᚱ-ᛒᚣᛄᛝ...`

### `cicada3301\raw_data\pages\page_26\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 26  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 265   **Image File:** 26.jpg  ---  ## Images  | File | Description | |------|-------------| | [26.jpg](images/26.jpg) | Original scan |   ## Rune Text  ``` ᛡ-ᚩᚾᛠᚩ-ᛄᚣᛇᛉᛠᚪᛡ-ᚾᛞᛝᚻ-ᛈ...`

### `cicada3301\raw_data\pages\page_27\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 27  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 234   **Image File:** 27.jpg  ---  ## Images  | File | Description | |------|-------------| | [27.jpg](images/27.jpg) | Original scan |   ## Rune Text  ``` ᛗᛈᚣ-ᛚᛋᚩᚪᚫᚻᛚᛖᛇᛁᛗᛚ-ᛚᛋᚳᛈ...`

### `cicada3301\raw_data\pages\page_28\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 28  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 269   **Image File:** 28.jpg  ---  ## Images  | File | Description | |------|-------------| | [28.jpg](images/28.jpg) | Original scan |   ## Rune Text  ``` ᛈᚳ-ᛄᚦᛒᛁᚹ-ᛞᚹᛝᛠᛡᚹᛚ-ᚹᛄᚾᚪ...`

### `cicada3301\raw_data\pages\page_29\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 29  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 277   **Image File:** 29.jpg  ---  ## Images  | File | Description | |------|-------------| | [29.jpg](images/29.jpg) | Original scan |   ## Rune Text  ``` ᚦᛞᚷ-ᚢᛏᛚᛏᚣ-ᚢᛝ-ᚷᛟᚪᛏ-ᛄᚦᚣ...`

### `cicada3301\raw_data\pages\page_30\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 30  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 263   **Image File:** 30.jpg  ---  ## Images  | File | Description | |------|-------------| | [30.jpg](images/30.jpg) | Original scan |   ## Rune Text  ``` ᛞᚪᛈᛖ-ᛗ-ᛉᚫᛒᛇᚱ-ᛖᚣᛟᚣ-ᚱᛠᛈ...`

### `cicada3301\raw_data\pages\page_31\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 31  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 269   **Image File:** 31.jpg  ---  ## Images  | File | Description | |------|-------------| | [31.jpg](images/31.jpg) | Original scan |   ## Rune Text  ``` ᚦᚳᛒᛝᛏᛉᛡᛞ-ᛋᛡ-ᚩᚠ.ᛈᛖᛞᛋᛁ-...`

### `cicada3301\raw_data\pages\page_32\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 32  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 121   **Image File:** 32.jpg  ---  ## Images  | File | Description | |------|-------------| | [32.jpg](images/32.jpg) | Original scan |   ## Rune Text  ``` ᛚ-ᚦᚫᚹ-ᚫᚢᛈᛡᚳ-ᚹᛝᚻᚹᛒᛗᛋᛟᛖ...`

### `cicada3301\raw_data\pages\page_33\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 33  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 214   **Image File:** 33.jpg  ---  ## Images  | File | Description | |------|-------------| | [33.jpg](images/33.jpg) | Original scan |   ## Rune Text  ``` ᛞᛇ-ᛉᚳᚠᛁᚪᚹᚻᚷ.ᛇᛟ-ᚠᛏᛖᛟᛠᚪ...`

### `cicada3301\raw_data\pages\page_34\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 34  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 261   **Image File:** 34.jpg  ---  ## Images  | File | Description | |------|-------------| | [34.jpg](images/34.jpg) | Original scan |   ## Rune Text  ``` ᛗᛒ-ᚾᚻ-ᛇᛞ-ᚻᛗᛚᛁ.ᛠᚾᛁ-ᚫᛖᚢ...`

### `cicada3301\raw_data\pages\page_35\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 35  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 271   **Image File:** 35.jpg  ---  ## Images  | File | Description | |------|-------------| | [35.jpg](images/35.jpg) | Original scan |   ## Rune Text  ``` ᛝᛏᚳᚪ-ᛠᚣᚷ-ᚳᚦᛖᚾᚢᛁᚫᛁᚢᛡ-ᚹ...`

### `cicada3301\raw_data\pages\page_36\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 36  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 239   **Image File:** 36.jpg  ---  ## Images  | File | Description | |------|-------------| | [36.jpg](images/36.jpg) | Original scan |   ## Rune Text  ``` ᚣᚾ-ᚢᚹᛝᚻ-ᚷᚣᚱ-ᚩᛁ-ᛚᚾᛉ-ᚾᚩ...`

### `cicada3301\raw_data\pages\page_37\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 37  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 231   **Image File:** 37.jpg  ---  ## Images  | File | Description | |------|-------------| | [37.jpg](images/37.jpg) | Original scan |   ## Rune Text  ``` 2-ᚾᚣᛖᛉ-ᚾᚢᛉᛁ-ᛝᛏᛈᚹᛋᚣ-ᛏᛠ...`

### `cicada3301\raw_data\pages\page_38\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 38  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 229   **Image File:** 38.jpg  ---  ## Images  | File | Description | |------|-------------| | [38.jpg](images/38.jpg) | Original scan |   ## Rune Text  ``` ᚢᚫᚳᛇᚳᚣ-ᛡᚫᛏᛖᚳᚠ-ᛋᚻ-ᛋᚱᚢᚦ...`

### `cicada3301\raw_data\pages\page_39\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 39  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 240   **Image File:** 39.jpg  ---  ## Images  | File | Description | |------|-------------| | [39.jpg](images/39.jpg) | Original scan |   ## Rune Text  ``` ᛋᚹ-ᚦ-ᚾᛋᛁᚻᛒ-ᛉᛠᛝ-ᛒᚢᛚᛟᚢᚾ...`

### `cicada3301\raw_data\pages\page_40\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 40  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 231   **Image File:** 40.jpg  ---  ## Images  | File | Description | |------|-------------| | [40.jpg](images/40.jpg) | Original scan |   ## Rune Text  ``` ᚠᚾᛗ-ᚣᚷᛞᚫᚻ.ᚪᛈᛉᚣᚻ-ᛇᛠᚩᛖ-...`

### `cicada3301\raw_data\pages\page_41\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 41  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 273   **Image File:** 41.jpg  ---  ## Images  | File | Description | |------|-------------| | [41.jpg](images/41.jpg) | Original scan |   ## Rune Text  ``` ᛠᛁᚪ-ᛋᚣᛗᛞᚣᛋ-ᛒᛞᛄᛞ.ᚩᚾᛏᛚ-...`

### `cicada3301\raw_data\pages\page_42\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 42  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 272   **Image File:** 42.jpg  ---  ## Images  | File | Description | |------|-------------| | [42.jpg](images/42.jpg) | Original scan |   ## Rune Text  ``` ᛞ-ᛉᚾᛗᚦ-ᛁᛄᚱ-ᛈᛉᚢᚫᚦᛒᚠᛄᚦ-...`

### `cicada3301\raw_data\pages\page_43\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 43  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 274   **Image File:** 43.jpg  ---  ## Images  | File | Description | |------|-------------| | [43.jpg](images/43.jpg) | Original scan |   ## Rune Text  ``` ᚻᛄ-ᛁᛖᛏᛡ-ᚷᛁᚩᚾ-ᚳᚢᚫᛗᛈᛋᚪᛡ...`

### `cicada3301\raw_data\pages\page_44\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 44  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 273   **Image File:** 44.jpg  ---  ## Images  | File | Description | |------|-------------| | [44.jpg](images/44.jpg) | Original scan |   ## Rune Text  ``` ᛠᚢ-ᚷᚦᚣ-ᚦᚾᛟᚣᚩᛖᚻ-ᛁᛋᛖᚣᚦᚪ...`

### `cicada3301\raw_data\pages\page_45\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 45  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 270   **Image File:** 45.jpg  ---  ## Images  | File | Description | |------|-------------| | [45.jpg](images/45.jpg) | Original scan |   ## Rune Text  ``` ᚳ-ᚦᛚᛟ-ᛝᛇᚢ-ᚻᚩ-ᛏ.ᚢᛁᚦᛄᚾᚠ...`

### `cicada3301\raw_data\pages\page_46\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 46  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 270   **Image File:** 46.jpg  ---  ## Images  | File | Description | |------|-------------| | [46.jpg](images/46.jpg) | Original scan |   ## Rune Text  ``` ᚻᛏᛉᚫᛁᛄᚢ-ᛞᚠᛡᚫ-ᛋᛁᚹᛝᛈ-ᛗᛉ...`

### `cicada3301\raw_data\pages\page_47\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 47  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 274   **Image File:** 47.jpg  ---  ## Images  | File | Description | |------|-------------| | [47.jpg](images/47.jpg) | Original scan |   ## Rune Text  ``` ᛠᛁᚦ-ᛒᛠᛚᚦᚳᛞᛁᛇ-ᚠᚢᛉᛋᛉᛁᚦᚫ...`

### `cicada3301\raw_data\pages\page_48\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 48  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 271   **Image File:** 48.jpg  ---  ## Images  | File | Description | |------|-------------| | [48.jpg](images/48.jpg) | Original scan |   ## Rune Text  ``` ᚻᚳᛁᚦ-ᛄᚷ.ᛝᛖᚢ-ᛡᛏᛁ-ᛚᚩᚱᛈ....`

### `cicada3301\raw_data\pages\page_49\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 49  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 66   **Image File:** 49.jpg  ---  ## Images  | File | Description | |------|-------------| | [49.jpg](images/49.jpg) | Original scan |   ## Rune Text  ``` ᛡ-ᛖᛄ-ᚠᛚᛟ-ᛁᚳ-ᛁᛝᚷᚦ-ᛗᛋᚫᚷᚪ...`

### `cicada3301\raw_data\pages\page_50\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 50  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 92   **Image File:** 50.jpg  ---  ## Images  | File | Description | |------|-------------| | [50.jpg](images/50.jpg) | Original scan |   ## Rune Text  ``` ᚹᚹᛈ-ᚠᛡᛚᛉᛒᚾ-ᚳᛗᚾᚱᛗ-ᚻᚦᚫᛞᛄ...`

### `cicada3301\raw_data\pages\page_51\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 51  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 263   **Image File:** 51.jpg  ---  ## Images  | File | Description | |------|-------------| | [51.jpg](images/51.jpg) | Original scan |   ## Rune Text  ``` ᛈ-ᚠᛗ-ᛝᚪᛇᚾᛟᚹᛇᛉ-ᚣᚫᛉᛞᛟᚱᛒ...`

### `cicada3301\raw_data\pages\page_52\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 52  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 179   **Image File:** 52.jpg  ---  ## Images  | File | Description | |------|-------------| | [52.jpg](images/52.jpg) | Original scan |   ## Rune Text  ``` ᛇᚫᛠᚫᚣ-ᚢᛗᛈ-ᛉᛁᚢᚾᚩᛟᚾ-ᚷᛞᚦ...`

### `cicada3301\raw_data\pages\page_53\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 53  **Status:** ✅ SOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 232   **Image File:** 53.jpg  ---  ## Images  | File | Description | |------|-------------| | [53.jpg](images/53.jpg) | Original scan |   ## Rune Text  ``` ᚪ-ᛗᛝᛞᛡᚦᛉᛁᛗ.ᛡᛞᛈᛝᚢᚹᚪᛗ-ᛏ...`

### `cicada3301\raw_data\pages\page_54\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 54  **Status:** ❌ UNSOLVED  > ⚠️ **WARNING (Jan 2026 Audit):** Previous "solution" of "theatheatheatheath..." was a **FALSE POSITIVE** from hill-climbing. This is gibberish, not English. Page 54 remains UNSOLVED.  ---  ## Overview  | Property | Value | |----------|-------| | **...`

### `cicada3301\raw_data\pages\page_55\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 55  **Status:** ✅ SOLVED (Verified 85/85 characters correct)  ---  ## Overview  | Property | Value | |----------|-------| | **Description** | "AN END" message - Deep web hash reference | | **Rune Count** | 85 | | **Image File** | 55.jpg | | **Related Pages** | 56-57 (Parable), ...`

### `cicada3301\raw_data\pages\page_56\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 56  **Status:** ✅ SOLVED  ---  ## Overview  | Property | Value | |----------|-------| | **Description** | "AN END" + "The Parable" - philosophical text | | **Rune Count** | 95 | | **Image File** | 56.jpg | | **100% IDENTICAL to** | Page 57 |  ---  ## ✅ SOLVED CONTENT  ### Engli...`

### `cicada3301\raw_data\pages\page_57\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 57  **Status:** ✅ SOLVED (Direct Plaintext)  ---  ## Overview  | Property | Value | |----------|-------| | **Description** | "The Parable" - unencrypted plaintext | | **Rune Count** | 95 | | **Image File** | 57.jpg | | **100% IDENTICAL to** | Page 56 |  ---  ## ✅ SOLVED CONTENT...`

### `cicada3301\raw_data\pages\page_58\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 58  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 58.jpg  ---  ## Images  | File | Description | |------|-------------| | [58.jpg](images/58.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_59\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 59  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 59.jpg  ---  ## Images  | File | Description | |------|-------------| | [59.jpg](images/59.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_60\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 60  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 60.jpg  ---  ## Images  | File | Description | |------|-------------| | [60.jpg](images/60.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_61\README.md`
- **Triggers:** solved
- **Snippet:** `# Page 61 - WELCOME PILGRIM (Reprise)  ## Status: [PARTIALLY SOLVED] **Cipher:** Vigenère (Variant) **Key:** DIVINITY **Method:** Phase-Shifted / Multi-Layered Vigenère  ## Analysis This page is unique in the *Liber Primus*. It appears to be a composite of text from other pages (Page 3, Page 4) and ...`

### `cicada3301\raw_data\pages\page_62\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 62  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 62.jpg  ---  ## Images  | File | Description | |------|-------------| | [62.jpg](images/62.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_63\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Liber Primus - Page 63  **Status:** ✅ SOLVED (Direct Gematria / CAESAR_0)  ---  ## Overview  | Property | Value | |----------|-------| | **Description** | "SOME WISDOM" - Hints about primes, totient, and mysterious terms | | **Rune Count** | 157 | | **Image File** | 63.jpg | | **Cipher** | CAESAR_...`

### `cicada3301\raw_data\pages\page_64\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 64  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 64.jpg  ---  ## Images  | File | Description | |------|-------------| | [64.jpg](images/64.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_65\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 65  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 65.jpg  ---  ## Images  | File | Description | |------|-------------| | [65.jpg](images/65.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_66\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 66  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 66.jpg  ---  ## Images  | File | Description | |------|-------------| | [66.jpg](images/66.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_67\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 67  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 67.jpg  ---  ## Images  | File | Description | |------|-------------| | [67.jpg](images/67.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_68\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 68  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 68.jpg  ---  ## Images  | File | Description | |------|-------------| | [68.jpg](images/68.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_69\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 69  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 69.jpg  ---  ## Images  | File | Description | |------|-------------| | [69.jpg](images/69.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_70\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 70  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 70.jpg  ---  ## Images  | File | Description | |------|-------------| | [70.jpg](images/70.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_71\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 71  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 71.jpg  ---  ## Images  | File | Description | |------|-------------| | [71.jpg](images/71.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_72\README.md`
- **Triggers:** solved
- **Snippet:** `# Liber Primus - Page 72  **Status:** ❌ UNSOLVED  ---  ## Overview  **Description:** Standard content page   **Rune Count:** 0   **Image File:** 72.jpg  ---  ## Images  | File | Description | |------|-------------| | [72.jpg](images/72.jpg) | Original scan |   ## Rune Text  ``` [No rune text extract...`

### `cicada3301\raw_data\pages\page_73\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 73  **Status:** SOLVED ✓ (Verified)  ## Solution  **Full Plaintext (85/85 characters verified):** ``` AN END. WITHIN THE DEEP WEB. THERE EXISTS A PAGE THAT HASHES TO. IT IS THE DUTY OF EUERY PILGRIM TO SEEC OUT THIS PAGE. ```  **Notes:** - EUERY = EVERY (no V in Gematria Primus, U substitutes...`

### `cicada3301\raw_data\pages\page_74\README.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Page 74  **Status:** SOLVED  ## Solution **Full Plaintext:** ``` Parable : like the instar tunneling to the surface. We must shed our own circumferences. Find the divinity within and emerge. ```  ## Method Substitution with default Gematria. ...`

### `cicada3301\raw_data\reference\community_research.md`
- **Triggers:** solved, plaintext
- **Snippet:** `# Community Research Report: Liber Primus Unsolved Pages ## Compiled from Wiki, Reddit, GitHub sources — February 2025  ---  ## STATUS SUMMARY  **56 out of 58 unsolved pages remain (0.jpg through 55.jpg).** The last verified progress was made in **2014**. As of the January 2022 r/cicada update, comm...`

### `cicada3301\raw_data\reference\echo446ghq_analysis.md`
- **Triggers:** solved
- **Snippet:** `# Echo446Ghq — "Cracked Cicada 3301 Third Puzzle" Repository Analysis  **Source:** https://github.com/Echo446Ghq/Cracked-Cicada-3301-Third-Puzzle-   **Retrieved:** April 2026 (Session 17)   **Status: DEBUNKED — AI-GENERATED APOPHENIA, NOT A VALID SOLUTION**  ---  ## Repository Contents  Files: `3d.p...`

### `cicada3301\raw_data\reference\liber_al_vel_legis.txt`
- **Triggers:** success
- **Snippet:** `Liber AL vel Legis - The Book of the Law sub figura CCXX as delivered by XCIII = 418 to DCLXVI  Chapter I  1. Had! The manifestation of Nuit. 2. The unveiling of the company of heaven. 3. Every man and every woman is a star. 4. Every number is infinite; there is no difference. 5. Help me, o warrior ...`

### `cicada_2026_release\README.md`
- **Triggers:** plaintext
- **Snippet:** `# Cicada 3301: The 2026 Novel Attack Vectors  For a decade, the cypherpunk community has attacked the *Liber Primus* using standard cryptographic playbooks (Book Ciphers, Vigenère, Hill, simulated annealing).   We hypothesized that standard cryptography is a dead end. We built three completely bespo...`

