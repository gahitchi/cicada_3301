# Patterns in the 2013 Cicada OS disc (3301.iso), 2026-10-19

> **Correction, 30 Dec 2026:** the statement here that LP2 has no 3301 / 1033 pair covers digits only. The cuneiform on img 50-56 (LP2 pages 33-39) reads 17,13 and 55,1 in base 60, which is 1033 and 3301. See `page-by-page-reading/READING_every_page_2026-12-30.md`.

The disc is `3301.iso`, 136,398,848 B, md5 74062dee…, sha256 78464355…6b7f. It was taken from
gitlab.com/DeveloperMos/cicada3301 and both hashes match the published values. Every pass ran on
a byte-exact copy outside the shared folder, and no file was used against the LP. The passes
took about 3 minutes in total.

This report gives raw counts and positions only. Each finding is tagged **[NEW]** if it is not in
the research map, the registry or the 2013 write-ups we hold, and **[KNOWN]** otherwise.
Scripts: `tools/iso/` (see the end).

## 1. Layout

| Item | Value |
|---|---|
| Volume descriptors | Primary at sector 16, El Torito boot record at 17 (boot catalog at sector 29), terminator at 18 |
| System id / volume id | `LINUX` / `CDROM` |
| Application id | mkisofs/cdrecord default string |
| Publisher, preparer, copyright, abstract and bibliographic ids | All empty. The application-use area is all zeros |
| Volume created / modified / effective | 2013-01-03 23:19:55.00, time zone byte 236 = UTC−5 (2013-01-04 04:19:55 UTC) |
| Extensions | No Rock Ridge or Joliet (names are ISO level 1 upper case, `;1`) |
| Volume size | 66,601 sectors × 2,048 B |
| System area (sectors 0–15) | All zeros |

Files in on-disc order (start sector, size in bytes, end sector, date in UTC−5):

| LBA | Size | Sectors | File | Date (UTC−5) |
|---|---|---|---|---|
| 29 | 2,048 | 1 | BOOT/ISOLINUX/BOOT.CAT | 2013-01-03 23:19:55 |
| 30 | 14,336 | 7 | BOOT/ISOLINUX/ISOLINUX.BIN | 2013-01-03 23:18:40 |
| 37 | 4,010,732 | 1,959 | AUDIO/761.MP3 | 2013-01-03 22:29:26 |
| 1,996 | 118,818,811 | 58,017 | DATA/560.13 | 2013-01-03 23:14:57 |
| 60,013 | 1,183,811 | 579 | DATA/560.17 | 2013-01-02 20:22:10 |
| 60,592 | 3,992,970 | 1,950 | DATA/_560.00 | 2013-01-03 23:19:32 |
| 62,542 | 5,494,774 | 2,683 | BOOT/3301.IMG | 2013-01-03 23:18:37 |
| 65,225 | 2,491,968 | 1,217 | BOOT/VMLINUZ | 2012-12-24 01:31:49 |
| 66,442 | 214 | 1 | BOOT/ISOLINUX/ISOLINUX.CFG | 2012-12-24 01:31:49 |
| 66,443 | 12 | 1 | BOOT/ISOLINUX/ISOLINUX.TXT | 2012-12-24 01:31:49 |
| 66,444 | 14,120 | 7 | BOOT/ISOLINUX/SPLASH.RLE | 2013-01-02 18:13:18 |

- **Contiguous packing [NEW as a check]:** the files sit back to back with no gap sectors between them. The slack after each file's last byte, up to its sector end, is all zeros in all 11 files.
- **Padding:** sectors 66,451–66,600 (150 sectors) are all zeros. That is mkisofs's default padding. Nothing is stored outside the files.
- **File order [NEW as an observation]:** after the boot files, the order is AUDIO, DATA, BOOT. That is not alphabetical. Within DATA the order is 560.13, 560.17, _560.00, which is ISO name order (`5` < `_`).
- **Slack bytes per file:** 560.13 has 5, 560.17 has 1,981, _560.00 has 630 and 761.MP3 has 1,300.

## 2. Numbers

Sizes are factored and reduced mod 29, 1033 and 3301:

| Number | Factors | mod 29 | mod 1033 | mod 3301 |
|---|---|---|---|---|
| 560.13 size 118,818,811 | **prime**, and its decimal digits read the same backwards **[NEW]**; it is prime number 6,778,258 | 11 | 52 | 2617 |
| 560.17 size 1,183,811 | **prime**, and its digits read the same backwards **[KNOWN, map R12]**; it is prime number 91,774 | 2 | 1026 | 2053 |
| _560.00 size 3,992,970 | 2·3·5·167·797 | 18 | 425 | 2061 |
| 761.MP3 size 4,010,732 | 2²·11·91153 | 3 | 626 | 17 |
| 3301.IMG size 5,494,774 | 2·17·161611 | 28 | 247 | 1910 |
| VMLINUZ size 2,491,968 | 2⁶·3·12979 | 27 | 372 | 3014 |
| Volume 66,601 sectors | **prime** [NEW] (prime number 6,641) | 17 | 489 | 581 |
| Start sectors | 37 prime, 60,013 prime; 1,996 = 2²·499; 60,592 = 2⁴·7·541; 62,542 = 2·31271; 65,225 = 5²·2609 | | | |
| Sector counts | 3301.IMG 2,683 prime, VMLINUZ 1,217 prime; 560.13 58,017 = 3·83·233; 560.17 579 = 3·193; _560.00 1,950 = 2·3·5²·13; 761.MP3 1,959 = 3·653 | | | |
| Name numbers | 560 = 2⁴·5·7; 13, 17, 761 and 3301 prime | | | |

- **Two palindromic primes:** both 560.13 and 560.17 have sizes that are primes whose digits read the same backwards. The project already recorded this for 560.17. That 560.13 has the same property is new: its size was known, but this was never noted.
- **No shared factors:** the five data and boot sizes share no prime factor other than 2, 3, 5 and 17 (17 appears only in 3301.IMG).

Timestamps converted to UTC (disc dates are UTC−5; dates inside the boot image are UTC):

| UTC | Event |
|---|---|
| 2012-12-24 06:31:49 | VMLINUZ, ISOLINUX.CFG and ISOLINUX.TXT. The kernel reports `3.0.21-tinycore #3021 SMP Sat Feb 18 2012`; it is not checked against stock TinyCore |
| 2012-12-27 08:37:53 | 1,188 of the 1,201 boot-image entries (the stock TinyCore base) |
| 2012-12-27 09:17–09:19 | `etc/init.d/tc-config` and `etc/passwd` |
| 2012-12-30 00:31:01 | prime_echo |
| 2013-01-02 12:02:16 | `cicada` script |
| 2013-01-02 23:13:18 | SPLASH.RLE |
| 2013-01-03 00:08:11 | Signature on the OS message (SIGNATURES.csv) |
| 2013-01-03 00:08:46 / 00:08:57 | message.txt.asc / message.txt |
| 2013-01-03 01:22:10 | 560.17 |
| 2013-01-03 01:23:42 / 01:25:10 | wisdom / folly. These are 92 s and 180 s after 560.17 **[KNOWN, map R12 "3 min"]** |
| 2013-01-04 03:29:26 | 761.MP3 |
| 2013-01-04 03:47:31 | gematria.jpg signature (the image that is twitter.bin ⊕ 761.mp3) |
| 2013-01-04 04:14:57 | 560.13. This is 27 min after the gematria signature **[NEW as an ordering]** |
| 2013-01-04 04:18:33 / 04:18:37 | 3301.IMG gzip header / file date |
| 2013-01-04 04:19:32 | _560.00 |
| 2013-01-04 04:19:55 | ISO created |

## 3. Contents

### The boot chain [NEW, the mechanism]

- `ISOLINUX.CFG`: `default 3301`, which loads `/boot/vmlinuz` with `initrd=/boot/3301.img loglevel=3`. There is a second identical label, `mc`. `ISOLINUX.TXT` is `\x18splash.rle`.
- `etc/passwd` in the boot image sets root's login shell to `/usr/local/bin/cicada`. That is how the script runs at boot. Init autologs in on tty1 (stock inittab).
- `tc-config` matches stock behaviour as far as a keyword scan shows; it has no Cicada references.
- `bootlocal.sh` and `bootsync.sh` are stock.

### Files Cicada added to the boot image

Thirteen of the 1,201 entries have non-base dates: `usr/local/bin/{cicada, prime_echo, message.txt, message.txt.asc}`, `tmp/{folly, wisdom}`, `etc/passwd`, `etc/init.d/tc-config` and their directories.

- The cpio trailer is followed by 140 zero bytes.
- The gzip stream has no trailing data.

### prime_echo [KNOWN in outline, details NEW]

- It is a 12,248-byte ash script, not a binary: 464 `echo` lines, one per prime.
- **Operation: it lists the primes.** There are 464 entries, exactly the primes from 2 to 3301, with none missing and no extras.
- **Layout:** 10 per row, tab-separated (46 full rows and a final row of 4).
- **Timing pattern:** each prime has `sleep .05`, except 1033 (the 174th prime) and 3301 (the 464th) with `sleep 2`. The neuroretransmit README says ".5 s"; the script says .05.

### The cicada script

It runs `clear`, `prime_echo` and `clear`, then `cat message.txt` (`@1231507051321 / The key is all around you. / Good luck. / 3301`), then `sleep 10` and `/sbin/reboot`. The script is 106 bytes.

### Random-looking files

| File | Entropy (bits/B) | chi² (255 df) | Lowest 1 MB block entropy | Lag-1 correlation |
|---|---|---|---|---|
| 560.13 | 8.00000 | 268.0 | 7.99909 | −0.00075 |
| 560.17 | 7.99983 | 279.6 | 7.99981 | −0.00026 |
| _560.00 | 7.99995 | 277.7 | 7.99980 | 0.00011 |
| folly (= wisdom) | 7.93767 | 277.6 | — | 0.00574 |

The coordinator called _560.00 "README-like", but it is not: it is as random as the others.

### Repeats

The repeat search took every 8-byte window of 560.13, 560.17, _560.00 and folly (124 million windows) and extended each match.

- **No repeats between files:** there are 0 runs of 8 bytes or more shared between any two of these files.
- **No repeats inside 560.17, _560.00 or folly.**
- **All 1,197 repeated runs inside 560.13 lie between bytes ~20,000 and 64,167** (longest 44 bytes; the commonest distances between copies are 35, 76, 36, 20 and 71). Past byte 64,167 there are none. **[KNOWN region]** Bytes 0–64,166 are the part the 2013 Twitter stage uses: 560.13 ⊕ 761.MP3 ⊕ twitter.bin = b64.txt (checked byte for byte). This is also why the first ~2.5 KB is 85% printable.
- **Aligned blocks:** in 512, 2,048 and 4,096-byte blocks, 0 repeat. In 16-byte blocks, 3 repeat, all in the known region.
- **Mirrors:** no file reads the same backwards, byte for byte.
- **Shared starts and ends:** none between 560.13, 560.17 and _560.00.

XOR of every pair of disc objects at offset 0 and the decimations were already run (map E3/E4, null), so they are not repeated here.

## 4. Links to numbers the LP uses

- **3301:** the boot label and image name (`3301`, `3301.IMG`), the last prime printed, and the signature line of the message.
- **1033:** the only other prime given a 2 s pause.
- **29:** no disc number is 0 mod 29. Residues are listed above.
- **No section run lengths found:** none of the sizes, sector numbers or counts above equals an LP2 section length. Only the numbers listed here were compared.

## 5. Not done (would take longer)

- Comparing VMLINUZ and the stock boot-image files byte for byte with TinyCore 4.x originals, to prove nothing else was changed. That needs the TinyCore 4.7 release files. They are reachable only if a GitHub or GitLab mirror holds them, which would take some searching.
- Any statistical test past the counts above.

## Scripts

These are in `tools/iso/` and run against the local copy:

- `isolayout.py`: descriptors, tree, extents and slack.
- `nums.py`: factors and residues.
- `cpio.py`: boot-image listing and the files Cicada added.
- `rep.c`: cross-file and within-file repeated runs.
- `iso_extract.py`: ISO 9660 reader.

## 6. Comparison with stock TinyCore (added 2026-10-19, about 20 minutes)

**Release:** the boot image says `usr/share/doc/tc/release.txt` = **4.7.2**. The kernel string is
`3.0.21-tinycore #3021 SMP Sat Feb 18 11:54:11 EET 2012`, which is the 4.x series kernel. The
boot loader is `ISOLINUX 3.82 2009-06-09`. Its bytes 8–19 hold the mkisofs boot-info table
(volume descriptor LBA 16, file LBA 30, length 14,336), so it never matches a stock file byte for byte.

**Stock binaries could not be fetched.** Every TinyCore mirror tried refused this session:
- tinycorelinux.net and repo.tinycorelinux.net: proxy 403 / no DNS.
- distro.ibiblio.org, mirrors.dotsrc.org, ftp.nluug.nl, ftp.nl.freebsd.org, mirror.math.princeton.edu, mirrors.163.com, mirror.yandex.ru, ftp.vim.org: proxy 403. The web fetcher got a robots block or a client error.

No GitHub or GitLab repository holding the 4.7.x `vmlinuz` or `core.gz` was found. **So `VMLINUZ` and the binary
parts of `3301.IMG` are NOT verified against stock.** The kernel's build string and module
directory are consistent with the stock 4.x kernel; that is a consistency check, not a byte match.

**Scripts compared with TinyCore's own git history:** github.com/tinycorelinux/Core-scripts.
Its first commit (3a64168, 2013-07-04, Core 5.0) is the oldest available. 61 of its files also exist in the disc's boot image:
- 21 are byte-identical.
- 40 differ. Almost all of these are 4.7.2 → 5.0 drift: `#!/bin/sh` became `#!/bin/busybox ash` with `useBusybox`, plus zram and `scsi_wait_scan` lines and similar. These files carry the base date (2012-12-27 08:37:53 UTC).

**Cicada's changes to stock files.** These are the only two stock files with non-base dates:

| File | Date (UTC) | Change |
|---|---|---|
| `etc/init.d/tc-config` (16,062 B) | 2012-12-27 09:17:49 | Lines 249 and 251 are commented out: `#if [ -n "$SUPERUSER" ]; then` … `#fi`. So `touch /etc/sysconfig/superuser` always runs. In TinyCore's own script these lines are active (the `superuser` boot option). |
| `etc/passwd` (175 B) | 2012-12-27 09:19:16 | `root:x:0:0:root:/root:/usr/local/bin/cicada`. Root's login shell is the Cicada script. The other lines (lp, nobody, tc) are ordinary. |

- **Operation: forced root autologin into the script.** The `superuser` flag makes `/root/.profile` skip its switch to user `tc`, so the console logs in as root, and root's shell is `cicada`. Together, these two edits are the whole launch mechanism. No other base script names cicada, prime_echo, folly or wisdom.
- **When:** the two edits were made 40 and 41 minutes after the base image date, and 3 days before prime_echo (2012-12-30).

**Numbers in the comparison:** the edited lines are lines 249–251 of a 587-line file (249 = 3·83, 251 prime, 587 prime). tc-config is 16,062 B = 2·3·2677 and passwd is 175 B = 5²·7. No 1033 or 3301 appears, and no number reads the same backwards. Positions are given for completeness; nothing here was chosen to fit a pattern.

## 7. The disc run in a virtual machine (added 2026-10-19, about 20 minutes)

**Setup:** QEMU 8.2.2 `qemu-system-i386`, software emulation (TCG), 256 MB RAM. The byte-exact
`3301.iso` was attached as an IDE CD and booted through its own ISOLINUX with no option
changed. `-no-reboot` was set, and an e1000 network card with user-mode NAT was captured to pcap.

**What was recorded:**
- The full 32 KB VGA text buffer (characters and colour attributes), saved whenever it changed, polled every 0.1 s: 311 changes.
- A screen image every 1 s, plus one at the message.
- Every CD sector read (QEMU trace).
- Disc read counters, and a full RAM snapshot taken while the final message was on screen.

Two runs gave the same result; run 2 is saved. The kernel sends nothing to the serial port, so
the screen buffer stands in for the output stream. Files are in `vm-run-2026-10-19/`:
`vga_timeline.log`, `cdtrace.log`, `net.pcap`, `blockstats_at_message.json`, `qmp_events.log`, and
the frames in `screen_frames_ppm.tar` and `vga_text_buffer_frames.tar`. The 285 MB RAM snapshot is kept outside the shared folder.

**Timeline (seconds after power-on, under emulation):**

| t | Event |
|---|---|
| 2.1 | Kernel boots |
| 4.9–11.7 | Stock TinyCore 4.7.2 messages ("Booting Core 4.7.2", udev, fstab, extensions, hostname `box`) |
| 9.8 | First prime |
| 41.5 | 3301 (the 464th prime), after 1.96 s on 1033 |
| 43.4 | The screen is cleared and the message appears |
| 54.3 | Shutdown messages ("Syncing all filesystems", SIGTERM/SIGKILL); QEMU exits at the reboot |

`login[344]: root login on 'tty1'` appears, which confirms the forced root autologin from §6.

**Checks:**
- **Screen output:** exactly the 464 primes from 2 to 3301, with no other number ever shown. The only words are stock TinyCore boot and shutdown text plus the four message lines.
- **Pauses:** the only long gap is after 1033 (1.96 s). The next-longest are 0.21 s and 0.11 s, which is emulation jitter. 3301's 2 s pause runs straight into the `clear`.
- **Hidden text:** no character was ever drawn in the same colour as its background. Script output uses only attribute 0x07 (grey on black). The colours 0x09/0x0a/0x0c/0x0d/0x0e are TinyCore's own coloured boot and shutdown text.
- **Brief or off-screen text:** every word that ever appeared anywhere in the 32 KB buffer, including scrolled-off and later-cleared areas, is listed in the timeline log. Nothing appears there that the scripts don't print.
- **Disc reads:** the system read 3,931 times, 8,048,670 B in all. All of it is the descriptors and directories (13 sectors), BOOT.CAT, ISOLINUX.BIN/CFG/TXT, SPLASH.RLE, all of VMLINUZ (1,217 sectors) and all of 3301.IMG (2,683 sectors). **Not one sector of DATA/ (560.13, 560.17, _560.00) or AUDIO/761.MP3 was read at runtime.** The CD is listed in `/etc/fstab` as `noauto` and is never mounted.
- **RAM at the message:** no file name 560.x or 761 is present, and neither are the first 32 bytes, or the bytes at 1 MB, of any DATA file. folly and wisdom are present (they are in the boot image), along with the cicada and prime_echo text.
- **Network:** 4 packets, all a stock DHCP exchange (client to 255.255.255.255:67 and the emulator's reply). No other connection was attempted.

**Compared with the static reading:** everything seen at runtime only confirms the scripts:
- §6: forced root login into `cicada`.
- §3: prime_echo's list, layout and the 1033/3301 pauses.
- The message and the 10 s wait before reboot.

**Nothing new appeared at runtime.** The running system never touches the DATA files or the MP3. They are on the disc only to be read by people, not by the OS.

**Addendum (2026-10-19):** `@1231507051321`, the Cicada Twitter handle shown in the message, is a palindromic prime, the third on the disc after the sizes of 560.13 and 560.17. It shares no factor with 118,818,811, 1,183,811, 66,601, 1033, 3301 or 761. Residues: mod 1033 = 983, mod 3301 = 518, mod 29 = 11.

## 8. VM tests, 19 Oct 2026 (logs: vm-run-2026-10-19/vm_tests_t1_t3.tar, runtime_vs_image_diff.txt, t3b_cd_check_serial.txt)

Same QEMU setup as section 7 (i386, TCG, 256 MB), network card removed, serial port logged.

**Boot entries.** isolinux.cfg (214 bytes, read in full) has exactly two labels, `3301` and `mc`, with identical kernel and append lines; no hidden label, no `menu hide`, no extra config file. The prompt is drawn over splash.rle and times out after 1 s. Booting `mc`, `3301` and an undefined name (`linux`) all gave the same run (primes, 1033 pause, message, reboot at ~59 s). Confirms the config; nothing new.

**Dates and input.** Clock set to 4 Jan 2013, 1 Jan 2014, 2 May 2014 and today; at each: typed "abc 3301"+Enter, Enter alone, or Ctrl-C at four stages (kernel boot, primes, 1033 pause, final message). 12 runs.
- Dates: no change in output or timing (message at 44-46 s in every run; Enter runs give byte-identical final screens across all four dates).
- Typed keys and Enter: only echoed by the terminal onto the screen; the script never reads input, the primes and message are unchanged.
- Ctrl-C during the primes (KNOWN since 2013: the Tiny Core forum thread on the disc quotes "It is possible to interrupt the boot sequence by pressing CTRL+C" and notes user tc without password and with sudo; corrected 19 Oct night): kills /usr/local/bin/cicada; the message is never shown, the machine does not reboot, and getty shows a normal `box login:` prompt (autologin works only once per boot). Ctrl-C at kernel boot did nothing.

**Shell and live inventory.** From that prompt, user `tc` logs in with no password (shadow `tc::`, stock) and has passwordless sudo (`tc ALL=NOPASSWD: ALL`, stock). So the stock disc gives a full root shell with no boot option needed.
- Kernel 3.0.21-tinycore #3021 SMP Sat Feb 18 11:54:11 EET 2012; cmdline `initrd=/boot/3301.img loglevel=3 BOOT_IMAGE=/boot/vmlinuz`.
- Processes: init, kernel threads, three udevd, the tc shell. No crond, no dhcp client (no NIC), no tftpd, no other daemon. No crontabs. Only sockets: udev's.
- Modules: cpufreq x5, mperf, squashfs, ppdev, parport(_pc), scsi_wait_scan, floppy, pcspkr, zcache, zram, loop. Kernel flagged "Tainted: P" because zcache has license "unspecified" (dmesg says so); zcache/zram are TinyCore 4.x staging modules.
- Users/groups as in the image: root (shell = cicada script, password locked `*`), lp, nobody, tc.
- Files: 1,599 paths at runtime vs 1,201 in 3301.img. All 401 new paths are boot-time products: 220 device nodes, /run/udev state, /etc/sysconfig/{backup,cdroms,keymap,language,mydata,superuser,tcedir,tcuser}, /home/tc from /etc/skel, /mnt/sr0, /mnt/fd0, /tmp/tce, /tmp/tcloop, /tmp/k5_skip, /var/log/autologin, one libsudo symlink. Changed: /etc/fstab, /etc/hosts, ld.so.cache, wtmp, utmp. Gone: /tmp/98-tc.rules (moved to /etc/udev/rules.d). Nothing outside tc-config's normal work.
- Tools on the system that could read data: only od, hexdump, dd, md5sum. No player/decoder/crypto tool (no mpg123, madplay, mplayer, ffmpeg, sox, aplay, gpg, openssl, outguess, steghide, python, perl).

**CD mounted.** /dev/sr0 mounts as iso9660 with lowercase names (audio/761.mp3, data/560.13, data/560.17, data/_560.00, boot/...). Mount + full listing read 16,404 bytes (directories). Then 60 s idle: 0 bytes read, no process holds a file on the CD. Positive control: md5sum of all files then read 135,997,440 bytes, so reads are counted. Runtime md5s equal the extracted files (560.13 9e8fa7bb..., 560.17 69416398..., _560.00 914936255..., 761.mp3 946a3ba9...).

**New vs confirmed.** Known since 2013 (correction): Ctrl-C during the primes gives a login prompt, and `tc` (no password, sudo) gives root. New: the runtime inventory is fully explained by tc-config; directory dates on the CD (root 2 Jan 2013, data and audio 4 Jan 2013, boot 24 Dec 2012, isolinux 29 Dec 2012). Confirmed from the scripts: no hidden boot entry, no date or input trigger, nothing on the system reads DATA or the MP3, and the system has no program that could decode them.

## 9. The Twitter account @1231507051321, 19 Oct 2026 (table: twitter_1231507051321_all_992_tweets.csv)

**Live account: not reachable from here.** x.com, twitter.com, nitter, xcancel, archive.ph, Twitter syndication endpoints and archive.org are all refused by the proxy (x.com also refuses fetchers via robots.txt). Web search turns up nothing on its current state. Its current state is unchecked.

**What we hold** (all in archives/2013.tar and 2014.tar from 4 Oct; nothing new fetched):
- optimisticninja `2014/01.twitter/twitter_posts.json`: API v1.1 dump of **all 992 tweets** with user object. 1231507051321_user_tweets.xlsx (Complete Archive) has the same 992 rows. neuroretransmit `tweets/*.json` (API v2) holds only 600 of them (from 6 Jan 17:25 on).
- Profile (as captured, after Jan 2016): user id 1051406972; name = screen name = 1231507051321; bio, location, url empty; joined **31 Dec 2012 23:32:20 UTC**; 24,717 followers, 0 following, 992 statuses, 85 lists, 0 likes. Colours 131516 / 009999 / EFEFEF / 333333 = one of Twitter's preset themes, not custom.
- Avatar 34a87d4d...png: 2013 copy 256x256 greyscale, 3,054 B; 2014 copy = same + 781 trailing spaces (noted in the archive); 400x400 RGB 13,360 B. Pixels use only grey levels 0-7: a near-black cicada on black (level 0: 61,167 px; 1-7: 603, 530, 456, 453, 646, 1,671, 10). No text chunks, nothing after IEND. NEW as a count (the dark picture itself is known).

**The tweets as data**
- 989 posted by client "1033" (source link http://nowhere.com), 5 Jan 08:45:02 to 8 Jan 05:45:31 2013 UTC; 3 later from Twitter Web Client: 6 Jan 2014 (imgur zN4h51m.jpg, the 2014 start), 28 Jul 2015 (pastebin smRatr3D), 6 Jan 2016 (infotomb 4gq25.jpg). All known.
- 988 data tweets, format `xxxxxxx: hex` (7-digit hex offset, then hex bytes). 987 carry 65 bytes, the last 12 bytes. Offsets run 0, 65, 130 ... 0xfa9b (64,155) in posting order, no gaps or repeats. Total 64,167 bytes = 3 x 73 x 293. Then one hint tweet: `Offset: 0, Skip: 0, Col: 65, Line: 988`. All known 2013.
- Timing (NEW as a full description): 983 of 989 tweets land 1-2 s after a minute that is a multiple of N (the rest at :03, :03, :07, :15, :26 s and the hint at :31), so the bot ran on a clock schedule. N changed five times: every 5 min (tweets 1-470, to 6 Jan 23:50), every 4 min (to 7 Jan 18:48), every 8 min (19:00-19:32), every 7 min (19:42-21:56, restarting at each full hour), every 2 min (22:04 to 8 Jan 04:54); hint 51.5 min after the last data tweet. (The 2-second interval in the neuroretransmit README is wrong.)
- Numbers: 988 = 4 x 13 x 19; 987 full lines (987 is a Fibonacci number, F16); 989 bot tweets; 65 = 5 x 13. No 3301, 1033 or 1231507051321 in the counts; the only "1033" is the client name. Raw, no meaning claimed.

**What the 2013 solve used**
- Used: all 988 data tweets (64,167 bytes, twitter.bin); the hint (line/column format). twitter.bin XOR 761.mp3 = gematria.jpg (64,167 B; OutGuess -> signed whitespace message pointing to emiwp4muu2ktwknf.onion). Alternative route: 560.13 XOR 761.mp3 XOR twitter.bin = b64.txt.
- b64.txt (64,167 B, 834 lines) = 20,709 B base64 (269 lines) -> decoded.png (521x523 grey+alpha, 15,330 B), one line of dashes, then 42,818 digits that are "33010" repeated (8,563.6 times). The digit block is filler; nothing was ever derived from it, nor from decoded.png beyond its XOR role, nor from the avatar, the account dates, or the posting schedule.

## 10. Twitter follow-ups, 19 Oct 2026

**Avatar** (byte-exact from archives/2013.tar; stretched copies in twitter-avatar/, byte-exact inside stretched_bytes_exact.tar)
- Stretched x36, the grey levels 0-7 show the usual Cicada cicada drawing (wings spread, seen from above), centred: 256 px copy bbox x 20-238, y 94-170; 400 px copy x 31-373, y 147-267. No text, digits or second figure.
- Level counts, 256 px greyscale: 0: 61,167; 1: 603; 2: 530; 3: 456; 4: 453; 5: 646; 6: 1,671; 7: 10 (4,369 non-black px). 400 px RGB copy (all pixels grey): 0: 149,060; 1: 1,943; 2: 1,819; 3: 1,625; 4: 1,509; 5: 2,200; 6: 1,841; 7: 3. It is a resample of the 256 copy (different counts, same picture).
- Low bit: in the 256 copy the non-black pixels split 2,654 even / 1,715 odd levels; even/odd columns 2,203 / 2,166, rows 2,208 / 2,161. No row, column or parity layout seen. Left-right mirror: 854 of 6,082 pixel pairs equal, so the drawing is hand-made, not mirrored.
- 2014 copy = the 2013 PNG byte for byte + 781 spaces (0x20) after IEND (781 = 11 x 71). Confirms the archive note.

**Posting clock** (tweet numbers = posting order 1-989)
- 5-min slots: tweets 1-470 (5 Jan 08:45 to 6 Jan 23:50). 6 Jan alone had 288 tweets = every 5-min slot of the day.
- Switch to 4 min after #470: next tweet 23:56 (the 23:52 slot was skipped, so the change was made between 23:50 and 23:56). Runs to #754 (7 Jan 18:48).
- 8 min: #755 18:56 to #760 19:32. 7 min: #761 19:42 to #783 22:00, restarting at each full hour (gaps 4 min at :56 -> :00), exactly how cron `*/7` behaves. 2 min: #784 22:04 to #988 8 Jan 04:54. Hint #989 51.5 min later.
- Mechanism: a cron job whose interval was edited by hand four times. No pause, burst or missing slot anywhere except at the switches; six tweets arrived 3-26 s late (#266, 267, 362, 620, 755, 989), ordinary posting delay. Rates (288, 360, 180, 206, 720 a day) are all far below Twitter's 2013 daily cap, so rate limits don't explain the switches. The switch points (after hex lines 470, 754, 760, 783; offsets 0x7756, 0xbf72, 0xc0f8, 0xc6cf) are not round numbers and have no tie to the content. Divisor order 5, 4, 8, 7, 2: no structure found; it looks like the operators speeding up and slowing down the release.

**The "33010" half of b64.txt**
- Starts at byte 20,786 (line 271; after 268 base64 lines of 76 + one of 72, then a line of 76 dashes). 563 lines of 76 digits + one of 30; 42,818 digits, 43,381 bytes with newlines; file ends with no newline.
- 8,563 full repeats of "33010" + "330"; no break anywhere. 8,563 is prime; 42,818 = 2 x 79 x 271; 43,381 = 13 x 47 x 71; none palindromic, none tied to 1033/3301 by arithmetic.
- Mechanism for the length: b64.txt must be 64,167 bytes (the tweet data size), so the filler simply runs to that length; its length is forced, not chosen.
- The cycle itself: "33010" contains 3301 and, read on, 1033 (…3301 0 3301…). Reversed, "33010" becomes "01033", which is a rotation of the same cycle, so the endless digit stream reads the same backwards. NEW as an observation; it follows from 1033 being 3301 reversed.

## 11. Byte pattern search through DATA/560.13, 19 Oct 2026 (scan code and raw output: 560.13-scan/)

Run on a local copy (md5 9e8fa7bb..., same as the disc and the tar), never inside the shared folder. One C pass, 4 min 20 s; signature scan and compression a few minutes more. Head = bytes 0-64,166 (the part the 2013 Twitter stage uses); rest = bytes 64,167-118,818,810 (118,754,644 bytes).

**The head is fully explained.** 560.13 bytes 0-64,166 = b64.txt XOR gematria.jpg, byte for byte (761.mp3 cancels out of the 2013 equations). This follows from the 2013 solve; written out directly here. It is why the head has 24,336 printable bytes, byte mean 129.10, entropy 7.858 bits/byte, compresses to 54,440 bytes, and holds all 1,197 repeats found in section 3.

**The rest, measured on its own terms:**
- Byte counts: every value 0-255 occurs, 462,094 to 465,845 times each; mean byte 127.495; entropy 8.00000.
- Along the file in 1 MiB blocks (114 blocks): chi-square of the byte counts 200.2 to 305.8 in blocks 1-113; block 0 (which holds the head) 1,389.8. Mean byte per block 127.29 to 127.64. Longest run of one byte value anywhere: 4. No boundary, no change of character anywhere after the head.
- Bits: 475,292,514 ones of 950,550,488 bits; longest run of 0-bits 30 (ends byte 115,426,307), of 1-bits 27 (ends byte 61,966,196).
- Compression: xz turns the rest into 118,760,380 bytes, 5,736 more than it started with. Nothing in it can be compressed.
- Repeats at a distance: equal-byte pairs at every lag 1-4,096 and at 761, 1,033, 3,301, 58,017, 64,167, 1,183,811, 3,992,970: 462,493 to 465,313 per lag (lag 1,033: 465,313; lag 3,301: 462,848). Across all lags 1-4,096 the counts run from 461,415 (lag 3,104) to 466,673 (lag 3,830); the named lags sit inside that spread. No lag stands out from the others. No 8-byte or longer repeat (section 3).
- Columns (byte offset mod k for k = 2, 3, 4, 5, 8, 13, 16, 29, 32, 64, 65, 128, 256, 512, 1,024, 2,048, 4,096, 1,033, 3,301): each table's chi-square sits at its own cell count (for example k = 2,048: 522,364 for 524,288 cells; k = 1,033: 264,800 for 264,448; k = 3,301: 839,156 for 845,056). No record length, sector or block structure.
- Palindromes (whole file): longest byte palindrome 7 bytes (9 of them, the first at byte 11,804,280); length 6: 5; length 5: 1,867; length 4: 1,815; length 3: 463,155; length 2: 462,682. Each step of two in length divides the count by about 256, the file's own byte alphabet. No long palindrome anywhere.
- Prime positions: the 6,771,830 bytes at prime offsets past the head have chi-square 269.5 (counting from 1: 267.3), against 248.1 for the bytes one place after each prime. Ones 27,084,922 of 54,174,640 bits. Bytes at prime offsets look like all the others.
- Embedded files: no PNG, GIF, ZIP, PDF, Ogg, RIFF, 7z, xz, bzip2, ELF, MZ, tar, cpio, ISO, PGP armour or v4 key header, LAME/Xing, JFIF/Exif. Three-byte magics appear only by chance and fail on the next byte: FF D8 FF ×4 (none followed by a JPEG marker), 1F 8B 08 ×9 (none decompress), "ID3" ×13 (none with a valid version), "IHDR" ×1 at 14,622,654 (length field 3,868,773,099, CRC wrong). ASCII "3301", "1033" and "cicada" do not occur; 3301, 1033 and 118,818,811 as 4-byte integers (either byte order) do not occur. Longest printable run past the head: 17 bytes (`s(cG,qc1d.\`ycox[` at 24,509,866).

**Reading.** (See 13.6: one 23-byte window at 1,111,111 was used by the 2013 phone stage.) Past byte 64,166, 560.13 has no detectable structure of any kind tested: no boundaries, headers, repeats, record layout, palindromes or prime-position bias, and it does not compress. Its only patterns are outside the bytes: its size is a palindromic prime (section 2), and its head is b64.txt XOR gematria.jpg. Community status: the 2013 solve used only the head; I know of no published structure in the rest.

## 12. Byte match against stock TinyCore, 19-20 Oct 2026 night (maps and diffs: stock-compare/)

**What was reachable.** No stock TinyCore 4.7.2 copy: tinycorelinux.net, ibiblio, dotsrc, nluug, kernel.org, SourceForge (403), distrowatch and archive.org are all refused here; GitHub/GitLab hold build scripts, not 4.7.x binaries. Reachable instead: Docker Hub image `chazzam/tinycore:4.7.7-x86` (built 21 Nov 2016 by ADDing the stock TinyCore 4.7.7 root file system; layer sha256 d29cc8a3...). 4.7.7 is a later point release of the same series (same kernel 3.0.21, same busybox). The Tiny Core forum thread on the Cicada disc confirms it is "a remaster of core 4.7.2" (forum.tinycorelinux.net topic 16483). The release note for 4.7.2 is topic 14560 (no md5 given). Only one stock source, so "stock" here means "as TinyCore shipped it in 4.7.7".

**3301.img (boot image) vs stock 4.7.7 root file system:**
- 612 regular files on the disc. 558 byte-identical to stock, including busybox, sudo, udevd, glibc 2.13, ldconfig and all 401 kernel-module files of 3.0.21-tinycore.
- 7 paths only on the disc: /usr/local/bin/cicada, prime_echo, message.txt, message.txt.asc, /tmp/folly and /tmp/wisdom (identical twins, 3,368 B each), and the root entry. Nothing on stock is missing from the disc.
- 48 files differ. After removing TinyCore's own 4.7.2 -> 4.7.7 churn (shebang `#!/bin/sh` -> `#!/bin/busybox ash`, `useBusybox`, busybox aliases), 26 have no remaining difference. The rest are upstream script changes between the two releases (tce-load, tce-setup, select, filetool.sh, scm/tce-fetch wget calls, tc-terminal-server, rebuildfstab, skel .ashrc/.profile EDITOR lines, autologin `exec login` vs `getty`, tc-functions MIRROR/BUILD, release.txt 4.7.2 vs 4.7.7).
- Only two differences are not release churn, the same two found before against the Core-scripts repository: **tc-config** lines 249 and 251, `if [ -n "$SUPERUSER" ]; then` / `fi` commented out with `#` (2 bytes added), and **/etc/passwd** root shell `/bin/sh` -> `/usr/local/bin/cicada`. **CONFIRMED**: Cicada changed only tc-config and passwd, and added cicada, prime_echo, message.txt(.asc), folly and wisdom.

**vmlinuz:** no stock copy reachable, so no byte match. Indirect checks only: build string `3.0.21-tinycore (root@box) #3021 SMP Sat Feb 18 11:54:11 EET 2012` = TinyCore's 4.x kernel, and all 401 module files match stock byte for byte (a changed kernel would still load them, so this is supporting, not proof).

**isolinux.bin:** `ISOLINUX 3.82 2009-06-09`, 14,336 B; no stock 3.82 binary reachable (old Ubuntu archive has 3.63 and 4.x only). Bytes 8-23 are the boot-info table mkisofs writes on every disc (PVD 16, file LBA 30, length 14,336, checksum 1,633,136,854), so they would differ from any stock copy anyway. isolinux.cfg and isolinux.txt are TinyCore-style but written for this disc (labels 3301 and mc, splash.rle).

Still open: a byte match of vmlinuz and isolinux.bin needs stock 4.7.2 files (user's machine, or a mirror reachable from it).

## 13. Primes across all official Cicada material, 2012-2017 (night 19-20 Oct)

Method: three readers went through every stage folder of neuroretransmit-cicada (2012 001-012, 2013 001-008, 2014 001-011, 2015, 2016, 2017), measured sizes and image headers from the files, and tested every number for primality; I re-checked the load-bearing ones (image headers, 33091839349, the Fibonacci prime, the Parable product, the telnet list, the key ID). Official = released by Cicada; solver = a value solvers derived. File sizes of re-hosted copies (imgur etc.) are weak and left out below. The disc and Twitter (sections 1-11) are not repeated.

### 13.1 What primes do, by role (official material only)
| role | where (value) |
|---|---|
| **Image sides** | final.jpg 509x503 (2012); Valete vjuNp.jpg 503x509 (2012, same pair turned); 232.jpg 571x577 (2013); decoded.png 521x523 (2013); zN4h51m.jpg 547x557 (2014 opener); 1033.jpg 1327x1427 (2014); 03.jpg.asc.jpg 587x109, Goedel 163x79, Escher eye 197x173 (2014); 4gq25.jpg 563x569 (2016). LP pages themselves are 2400x3600 (107.jpg 1000x1500), never prime. |
| **Product of primes as a name** | 845145127 = 503 x 509 x 3301 (2012 site; the phone message says to multiply "3 prime numbers associated with final.jpg"). Parable 1,595,277,641 = 1031 x 1229 x 1259, the gematria of the three poem lines (2013 mp3 tag). |
| **Largest prime factor as an address** | 2012 second chance: "Go to my largest part" -> 33091839349 (prime) of 1853143003544. |
| **Handles that are primes** | 3301 (every signature, 2017 "CicadaPG v.3301"), 1033 (2014 1033.jpg, X-Cicada: 1033, server commands), 1231507051321 (palindromic prime: Twitter, c1231507051321@gmail), 99194853094755497 (2012 RSA sender; the 83rd Fibonacci number and prime), 761/167 (2013 mp3, 2014 HTML comment, 2013 cookie names), 107/167/229 (2014 LP page names, 28th/39th/50th primes), 331 (2014 div id; centre of the 1033 square). Composite handles: 845145127, 991948530947554, 3409933, 133 (title), 53301/71033/51033 (form fields). |
| **Prime / reversal pairs (emirps)** | 3301/1033 (2013 pauses, commands, phone suffixes; 2014 squares, HTML comments 1033 then 3301, headers), 761/167, 283/382 (server example). Never in 2012. |
| **Palindromic primes** | 560.13 and 560.17 sizes; handle 1231507051321; 2013 phone offsets 12821, 13831, 77977. No other official file size of 655 checked is a palindromic prime. |
| **Offsets / indices** | 2013 phone stage: offsets 617, 12821, 13831, 33461, 37861, 77977 (all prime) and 1111111 (composite) into dataset 13 or 17 (560.13 / 560.17); share ids 02,03,05,07 + 08,09,10, threshold 5 of 7. 2013 server hint "Offset: 3301". |
| **Prime lists** | 2013 disc prime_echo 2..3301 with pauses at 1033 and 3301; 2013 server list: 283 primes = 2..71 then 1229..3299 (73-1223 and 3301 left out; restarts at 1229, one of the Parable factors). 2014 LP AN END totients. |
| **Gematria by primes** | 2013 Gematria Primus: 29 runes = first 29 primes 2..109; 2013 server: "the instar emergence" = 761, access codes = two rune primes side by side (GH 1723 prime, others composite); 2013 BASE29 command (29 = number of runes). |
| **Magic squares** | 2014: order-5 square, line sum 3301 (centre 809, prime); order-7 and order-5 squares, line sum 1033 (7x7 centre 331). LP1 (known) 1033 and 3301 squares. |
| **Whitespace counts** | 2012 Valete: trailing spaces 2,3,5,7,11,13 then 11,7,5,3,2 (with zeros between). 2014 hidden-service reply: 2,3,(5 leading),7,11,13,17,23,29,31,37, all prime (corrected in 13.5: the 6 and 22 came from an altered copy). 2015 message: whitespace-only lines 5,3,2,5,7. Never decoded. |
| **Keys** | RSA e = 65537 (2012, 2014); RSA moduli of two 56-digit (2012) and two 65-digit (2014) primes, Valete N = 65- x 66-digit primes (factors are solver results). 2013 Diffie-Hellman spec p = 23, g = 5; Cicada tested DH 3301 and BASE29 1033. Cicada's 64-bit key ID 0x181F01E57A35090F = 1,738,110,066,297,735,439 is prime (NEW measurement; a key ID comes from a hash of the key, so not chosen unless forced); the short ID 7A35090F and the full fingerprint are composite. |
| **Counts and timing** | 2012: 3 primes named, 29 volumes, Vigenere key length 23, MIDI 3 tracks, time signature 7/2. 2013: 7 locations, threshold 5, 19 question images, cron schedule (section 9). 2014 hex grew in 180/360/540/720 s steps (composite). |
| **Sizes that are prime (official, not re-hosted)** | 560.13, 560.17 (palindromic); 2014 decoded hex 3,010,703 B, outguess payloads 991 B (x3), Content-Length 8,623,291; in the unmodified onion-7 drop (60 files) only 50.jpg, 581,983 B. (Corrected: the prime sizes 541,361 and 563,327 reported for 39.jpg and 50.jpg belong to re-saved copies; the originals are 541,379 and 581,983 B. 05.jpg 336,353 B is a solver cut, not a file.) No rule ties them together. |

### 13.2 One pattern across the years: images sized by consecutive primes (partly NEW)
Five Cicada images measure exactly two consecutive primes: 503x509 (2012 final.jpg, and Valete turned), 521x523 (2013 decoded.png), 547x557 (2014 opener), 563x569 (2016), 571x577 (2013 232.jpg). These are primes no. 96-97, 98-99, 101-102, 103-104 and 105-106: five non-overlapping pairs from the single run of eleven primes 503..577. The only prime of that run not used is 541, the 100th prime. Known before: 509x503 and 563x569 (team memory); 107+167+229 = 503 (R27). New: the other three, and that all five pairs tile the 503-577 run except 541 (the 100th prime), which sits in the middle. Other prime-sided images (1327x1427, 587x109, 163x79, 197x173) are not consecutive pairs.

### 13.3 Compared with LP2's primes map (connected/PRIMES_map_2026-10-19.md)
- Used by Cicada outside LP and also in LP2: selection from the prime list (2013 prime_echo, server list; LP2 img 32 Fibonacci-index primes); 3301 as the anchor (2013-2017 everywhere; LP2 img 32 "3301 minus").
- Used outside LP, absent from LP2 so far: prime image sides (LP2 pages 2400x3600); prime-sum magic squares (2014; LP1 has them, LP2 not); emirp pairs 3301/1033 (2013-2014; LP1 squares; LP2 none); palindromic primes (disc, Twitter, 2013 offsets; LP2 none, only 131 and 151 in base-60); prime offsets into data (2013); whitespace prime counts (2012, 2014, 2015); gematria products and side-by-side rune primes (2013); totients (AN END only).
- 2012 uses primes only as sizes, products, factors, keys and whitespace; reversal (1033) appears from 2013 on. 
- Both halves of LP2 vs the outside: the outside material's prime operations act on numbers Cicada shows (sizes, names, offsets, lists); LP2 half A's operations (img 32) are of the same "shown number" kind, half B's are not.

### 13.4 Follow-ups on the consecutive-prime images (coordinator, night)
**Every official image with both sides prime** (header census of every JPEG/PNG/GIF in all cloned archives, solver folders excluded):
| image | sides | prime index | consecutive? | year, date | what it shows |
|---|---|---|---|---|---|
| final.jpg | 509 x 503 | #97 / #96 | yes | 2012 opener, Jan 2012 (4chan /x/; repo README gives 14 Jan) | white text "Hello. We are looking for highly intelligent individuals..." |
| vjuNp.jpg (Valete) | 503 x 509 | #96 / #97 | yes (same pair, turned) | 2012 close, 6 Feb 2012 23:27 (subreddit) | end-of-puzzle message image |
| 232.jpg (also re-posted as gqvvmk.jpg, same sides) | 571 x 577 | #105 / #106 | yes | 2013 opener, 4-5 Jan 2013 (4chan /b/ twice, /x/ once) | "Hello again. Our search for intelligent individuals..." |
| decoded.png | 521 x 523 | #98 / #99 (twin primes) | yes | 2013 Twitter stage; data tweeted 5-8 Jan 2013 (gematria signed 4 Jan 03:47) | the cicada drawing, black on black (grey levels 0-7, like the avatar) |
| zN4h51m.jpg | 547 x 557 | #101 / #102 | yes | 2014 opener, tweeted 6 Jan 2014 06:59 UTC | "Hello. Epiphany is upon you. Your pilgrimage has begun. Enlightenment awaits. Good luck. 3301" over a faint cicada |
| 4gq25.jpg | 563 x 569 | #103 / #104 | yes | 2016, tweeted 6 Jan 2016 04:44 UTC | "Hello. The path lies empty; epiphany seeks the devoted. Liber Primus is the way..." over a faint tree; "Verify OpenPGP 7A35090F" |
| 1033.jpg | 1327 x 1427 | #217 / #225 | no | 2014 first onion | (page image; name 1033) |
| 03.jpg.asc.jpg | 587 x 109 | #107 / #29 | no | 2014 third onion (small rune image in signed hex) | rune image |
| 01.jpg (Goedel) | 163 x 79 | #38 / #22 | no | 2014 fifth onion | Goedel portrait |
| 02.jpg (Escher eye) | 197 x 173 | #45 / #40 | no | 2014 fifth onion | Escher eye |
- Not official and left out: Magicsquare.jpg 521 x 523 (2014 "additional images", a community illustration of LP1's 1033 square drawn on the decoded.png cicada; it takes its size from that canvas); screencap.gif 661 x 593 (solver screen capture).
- So the consecutive-pair images are exactly the year openers (2012, 2013, 2014, 2016) plus two more from the same years (2012 Valete, 2013 decoded.png). The four non-consecutive prime-sided images are all 2014 stage images. Every other official image (LP pages 2400 x 3600, 107.jpg 1000 x 1500, posters, 2012 KXLOP/8D7hN etc.) has at least one composite side.

**Order.** Pairs by release: 2012 #96-97 (opener and Valete), 2013 #105-106 (opener, 4 Jan) then #98-99 (decoded.png, 5-8 Jan), 2014 #101-102, 2016 #103-104. Index order is not release order: 2013 opens at the top of the run, then drops to #98. 2014 -> 2016 continue upward (#101 -> #103). The pairs never overlap and together cover #96-#106 except #100.

**541 (the 100th prime, the gap in the run).** No image side 541 anywhere. No 541 in any official signed or unsigned text (only in solver files and the Britannica/GEB book texts). One official file is 541 bytes: the 2014 second-onion page cu343l33nqaekrnw index.html as captured = "<!--Patience is a virtue-->" + 512 hex characters + line ends. Its length is set by the 256-byte hex payload plus the comment, so it is weak (a capture's line endings change it). The original 39.jpg is 541,379 B (composite). 2015 and 2017 messages: no 541; neither year released an image.

Known before: 509 x 503 and 563 x 569 (team memory), 107 + 167 + 229 = 503 (R27). New tonight: the full list above, the 521 x 523 / 547 x 557 / 571 x 577 members, the tiling of #96-#106, and the empty #100.

### 13.5 Spaces in Cicada's signed messages (night follow-up)
Census: 69 distinct signed messages across all cloned archives; trailing spaces counted per line between the armour header and the signature. (OpenPGP clear-signing ignores trailing spaces, so they can carry a layer without breaking the signature.) Most messages have none, or a stray single space. Four official messages carry deliberate counts on otherwise empty lines:

| message | lines (count of spaces, in order) | shape |
|---|---|---|
| 2012 Valete (vjuNp.jpg, signed; two copies identical) | 2, 3, 5, 7, 11, 13 on lines 5-10; then 1, 1, 2 on three wrapped text lines; then 11, 7, 5, 3, 2 on the blank lines 14, 16, 18, 20, 21 | primes up to 13 and back down: a mirror around 13 |
| 2013 first onion hello.txt.asc (server output, signed) | 5, 3, 2, 2, 3, 5 on the six blank lines | a mirror: 5 3 2 / 2 3 5 |
| 2014 hidden-service reply (message.txt.asc, signed 2 Apr 2014; byte-exact onion-7 original sha256 d5473236...) | 2, 3, then the onion line with 5 leading and 7 trailing, then 11, 13, 17, 23, 29, 31, 37 | the primes 2..37 in rising order with 19 missing |
| 2015 statement (planned-parenthood.txt.asc, signed) | 5, 3, (1 on a text line), 2, 5, 7 | 5 3 2 falling, then 5 7 rising |

- Copy problem found: the neuroretransmit copy of the 2014 reply (1,182 B) differs from the four other copies (1,183 B, including the "unmodified" onion-7 drop): a space moved onto the header separator line and lines 6 and 11 lose one space each, turning 7 and 23 into 6 and 22. The signature verifies on both, because trailing spaces are ignored. The original is all prime.
- The Valete mirror peaks at 13; the 2013 mirror is 5 3 2 2 3 5; the 2014 run stops at 37 = the 12th prime and skips 19 (the 8th prime). The 2015 line uses only 2, 3, 5, 7.
- In 2016 (4gq25.jpg message) and 2017 there are no counted spaces.
- Known: solver READMEs mark these lines with "]n" counts, so the prime counts themselves are known. Not found in our files: the two mirrors (2012, 2013) and the missing 19 in 2014.
- Compared with LP2: LP2 is printed runes; whitespace counts cannot exist there. Its nearest relative is the dot counts of the ornaments (5, 4, 3, 13, 11), which are also small primes or near them (SG2).

### 13.6 Correction to section 11 and to "560.13 unused past 64 KB" (KNOWN since 2013)
The 2013 phone stage read 23-byte keys from the disc's data files: "Dataset: 13/17, Offset: n, Data: hex"; hex XOR the file bytes at n = an onion address (verified tonight on the byte-exact files):
| dataset | offset | result |
|---|---|---|
| 560.13 | 12,821 | gbyh7znm6c7ezsmr.onion (Portland) |
| 560.13 | 13,831 | 4l6uipnstbggwjyv.onion (Little Rock) |
| 560.13 | 37,861 | wzwmcwmsk5cb7gjn.onion (Okinawa) |
| 560.13 | 1,111,111 | qw7mhchzvuq6f2mf.onion (Moscow) |
| 560.17 | 617 | ll5afyskb6v6g7ga.onion (Columbus) |
| 560.17 | 33,461 | y2wyuvrqraowagc5.onion (Dallas) |
| 560.17 | 77,977 | erwfcsdvx6p + garbage (Annapolis; the recorded hex is one byte short and partly wrong) |
- So 560.13 bytes 1,111,111-1,111,133 were used by a known stage; section 11's "the rest" contains these 23 bytes. Three offsets (12,821, 13,831, 37,861) fall inside the Twitter head, so those bytes serve two stages. Section 11's measurements are unchanged (23 bytes do not move any count), but "no known stage used the rest" was wrong: one 23-byte window was used. All offsets except 1,111,111 are prime; 12,821, 13,831, 77,977 and 1,111,111 read the same backwards.
- 560.17 was also used (three windows).

### 13.7 Gaps in Cicada's printed prime sequences (night follow-up)
**Where 19 would sit in the 2014 reply** (byte-exact onion-7 copy; line: total length / text length / trailing spaces):
4: 40 / 38 / 2 "Hello.  Your enlightenment awaits you." - 5: 3 / 0 / 3 - 6: 34 / 27 / 7 ("     ky2khlqdf7qdznac.onion", 5 leading) - 7: 11 / 0 / 11 - 8: 36 / 36 / 0 "We look forward to hearing from you." - 9: 13 / 0 / 13 - 10: 17 / 0 / 17 - **11: 33 / 10 / 23 "Good luck."** - 12: 29 / 0 / 29 - 13: 4 / 4 / 0 "3301" - 14: 31 / 0 / 31 - 15: 37 / 0 / 37.
- 19 would come between line 10 (17) and line 11 (23). There is no line between them: the run goes straight from the blank line with 17 to "Good luck." with 23. No line has 19 spaces, and no line is 19 long in total. The two text lines without spaces (8 and 13) sit between 11 and 13 and between 29 and 31, where nothing is missing.

**Other printed prime sequences:**
| sequence | complete? | gap |
|---|---|---|
| 2013 disc prime_echo, 2..3301 | all 464 primes printed (checked against every screen of the VM run) | none; the only irregularity is the line break and 2 s pause after 1033 and the pause at 3301 (section 7) |
| 2013 first-onion server list | 283 primes: 2..71, then 1229..3299 | 73..1223 (180 primes) and 3301 left out; KNOWN (R18) |
| 2012 Valete spaces | 2, 3, 5, 7, 11, 13 and back | none inside 2..13 |
| 2013 hello.txt spaces | 5, 3, 2, 2, 3, 5 | none inside 2..5 |
| 2014 reply spaces | 2..37 | 19 only (this section) |
| 2015 statement spaces | 5, 3, 2, 5, 7 | none inside 2..7 |
| Images by consecutive primes | primes #96..#106 | #100 = 541 only (13.4) |
| 2014 LP1 page names 107, 167, 229 | 28th, 39th, 50th primes (step 11) | not a run; KNOWN (R27) |
| LP1/AN END prime and totient streams | used as keys in solved pages | the F-rule skip in solved pages is KNOWN; no stream is printed as a list |
- So two sequences each miss exactly one prime: the 2014 space run (19, the 8th prime) and the image run (541, the 100th prime). The 2013 server list misses a block, not a single prime. Raw positions only; no link between 19 and 541 found.

### 13.8 The 2013 dark cicada appears twice (night follow-up)
decoded.png (521 x 523, the PNG at the heart of the 2013 Twitter stage) uses the same 3-bit trick as the 2013 Twitter avatar: grey levels 0-7 only, fully opaque. Counts: 0: 253,959; 1: 2,826; 2: 1,533; 3: 1,454; 4: 1,396; 5: 1,533; 6: 7,176; 7: 2,606 (18,524 non-black pixels). The cicada spans x 38-486, y 189-352 (449 x 164). The avatar (256 px) spans 219 x 77, and its 400 px copy 343 x 121. Width-to-height 2.74 against 2.84, so it is the same drawing at a different size, not an exact scaled copy. Known: the image is "nothing special" per the solve notes; its 0-7 levels were not noted in our files. Operation: the same near-black drawing placed in the account picture and in the stage image (a copy at two scales).

### 13.9 Build footprints in the boot image's file headers (night follow-up, about 15 minutes)
Read straight from the cpio headers of BOOT/3301.IMG (owner, group, inode, mtime). Observation only.
- **Ownership marks Cicada's additions.** 1,176 of 1,201 entries are root:staff (gid 50). Exactly 9 are root:root (gid 0): the six files Cicada added (cicada, prime_echo, message.txt, message.txt.asc, folly, wisdom), the tree root `.`, and two stock files (sudoers, release.txt). The two files Cicada edited (tc-config, passwd) kept gid 50. **[NEW as a list]**
- **folly and wisdom are two separate copies, not one file with two names.** Different inodes (wisdom 142199, folly 175906), link count 1 each. wisdom was written first (01:23:42), folly 88 s later (01:25:10), and folly is the last change to /tmp (the /tmp folder's time equals folly's). **[NEW]**
- **A hidden edit on 30 Dec.** The folder etc/init.d has mtime 2012-12-30 00:00:02, while every file inside it keeps its 27 Dec date and its names match stock 4.7.7 one for one. A folder's time changes only when a name inside it is created, removed or renamed, so something was created and deleted there 31 minutes before prime_echo (00:31:01) and left no file. A text editor's temporary file is one ordinary cause (inferred, not checked). **[NEW]** This date was missing from section 3's table.
- **Signature older than its text.** message.txt.asc is dated 00:08:46, message.txt 00:08:57 (11 s later), and the signature itself says 00:08:11. So message.txt was rewritten after signing; its 65 bytes still verify (whitespace-insensitive clear-signing, section 13.5). Dates already in section 3; the order is the point here.
- **Inode order (inferred).** cicada, prime_echo, message.txt and message.txt.asc have inodes 134034-134079, right after the tree root (134033) and far below their own folder usr/local/bin (180272). That fits files made first at the top of the build tree and moved into place later; inode numbering depends on the builder's file system, so this is a reading, not a fact.
- No hard links anywhere among Cicada's files; no number in these headers is 1033, 3301 or a palindrome.
- **Check on 13.5 (copies compared).** Four archive copies of the 2014 reply (micheloosterhof, scream314 x2, Complete-Cicada3301-Archive) all give, line by line: 2 trailing (Hello line), 3 (blank), the onion line with 5 leading and 7 trailing, 11 (blank), 0 (text), 13, 17 (blanks), 23 trailing (Good luck.), 29 (blank), 0 (3301), 31, 37 (blanks); 1,183 B. Read in order that is 2, 3, 5, 7, 11, 13, 17, 23, 29, 31, 37, with only 19 missing, as 13.5 says. (An earlier draft of this line listed trailing spaces only and so dropped the leading 5.) Only the neuroretransmit copy differs (1,182 B; 7 and 23 become 6 and 22), so the corrected row in 13.1 stands.

### 13.10 Were the counted spaces added after signing? (coordinator follow-up, night)
Verified with Cicada's key 6D854CD7 ... 7A35090F (from the archives' cicada.asc), GnuPG, local only.
- **Disc message (2013).** message.txt.asc verifies (signature made 2013-01-03 00:08:11 UTC) and has no trailing spaces at all. The printed message.txt (65 B, file dated 00:08:57) is **not** the signed text: it has one extra blank line at the top. As saved, it fails the signature (BAD); removing that one leading blank line makes it verify (Good). Removing a trailing newline instead does not. So the change after signing is exactly one blank line added at the top, a layout change for the screen, no whitespace counts. **[NEW]** (The .asc file's own date, 00:08:46, is 35 s after its signature time and 11 s before message.txt.)
- **The four messages with counted spaces** (2012 Valete in vjuNp.jpg, 2013 hello.txt, 2014 onion-7 reply, 2015 statement) all verify as published, and all still verify with every trailing space removed. Clear-signing strips trailing spaces before hashing, so a signature cannot tell whether trailing counts were there at signing or added after. None of these originals keeps a file date, so the order cannot be read from timestamps either. **Undecidable** for trailing counts.
- **One exception, 2014:** the onion line's 5 spaces are **leading**, and leading spaces are hashed. Removing them breaks the signature (BAD). So at least that 5 was in the text when Cicada signed it (2 Apr 2014 08:49:51 UTC). **[NEW]** The 2012, 2013 and 2015 messages have no leading spaces.
- Reading: on the disc the only post-signing edit is cosmetic; in 2014 one count is provably part of the signed text, the rest are invisible to the signature by design.
- **Census of leading spaces (105 distinct signed blocks in the archives).** Among blocks that verify with Cicada's key, leading spaces occur in only four: the 2014 reply (the onion line, 5), a 2014 first-onion number line indented 4, the 2012 RSA e-mail's Perl key dump (indent 15/17) and two wrapped lines of the 2013 invitation questions (indent 2). The last three are ordinary layout. So the 2014 onion line is the only signed, hashed space count in the whole collection. The other hits are unsigned copies, Markdown indentation, or the PM2012 troll files (not Cicada's key).

### 13.11 Every verified Cicada signature, 2012-2017 (night follow-up; list: signature_census_2012-2017.txt)
All clear-signed blocks in the cloned archives were checked against key 7A35090F and grouped by signature time: **44 distinct signatures** verify (2012: 14, 2013: 13, 2014: 14, 2015: 1, 2016: 1, 2017: 1).
- **Tools:** "GnuPG v1.4.11 (GNU/Linux)" with SHA1 from Jan 2012 to Apr 2014 (one unchanged tool for 27 months, including the disc message); "GnuPG v1" with SHA1 in 2015 and 2016; SHA512 with the custom header "CicadaPG v.3301" in 2017. **[KNOWN]**
- **Batches:** three images signed within 7 s (2014-01-07 03:16:41/44/48) and four within 25 s (2014-01-19 07:39:32/42/50/57); the 2016 message was signed at 2016-01-01 00:01:07 UTC.
- **Hour of day (UTC), raw counts:** 0:2, 1:2, 3:7, 4:2, 5:5, 6:1, 7:9, 8:2, 10:1, 12:1, 17:2, 19:1, 20:4, 22:2, 23:3; none at 2, 9, 11, 13-16, 18, 21. Hours 03-08 hold 26 of the 44 (7 of them inside the two batches). In the disc's own zone (UTC-5, section 1) that is 22:00-03:00. Time-zone readings of Cicada's posts are a known community topic, so treat the hour pattern as **likely KNOWN**; the counts are ours.
- The disc signature (2013-01-03 00:08:11) is the earliest of 2013 and is 4 h 25 min before the signature on the 232.jpg post (04:33:29), the first public image of 2013. So the disc text was signed before the opening image.

## 14. The LP2 page files themselves vs the book's cuts (night 20 Oct; table: lp-page-files/lp_page_jpeg_table.csv, scripts beside it)
Source: the 75 byte-exact page JPEGs from archives/2014.tar (sha256 checked against MANIFEST, 0 mismatches), read outside the shared folder. Builds on [[lp-images-forensics]] and [[lp-pdf-provenance]] (Q92, 400 dpi, Artifex sRGB ICC, re-optimized Huffman, 23 greyscale pages are already known there); new here is the per-page check against the cuts. Cuts tested: s5|s6 (img 43|44), halves (44|45), plain/marked.

**14.1 Identical on all 58 LP2 pages (no cut of any kind):** 2400 x 3600 px; baseline (SOF0), one scan, no restart interval; JFIF 1.01 at 400 x 400 dpi; the same 2,592-byte ICC segment (one md5); the same luma quantization table (md5 26def71a) and, on colour pages, the same chroma table (154037fa); colour pages all 4:2:0 (Y 2x2, Cb/Cr 1x1); no EXIF, no comment, no XMP; 0 bytes after the end marker; segment order always JFIF, ICC, DQT, SOF, DHT, scan. File names are the plain numbers 17-74; all 58 came in one release (onion 7), so file order adds nothing beyond page order.

**14.2 What varies, and why.** Only three things differ between pages: colour vs greyscale storage, the Huffman tables, and the file size. All three follow page content.
- **Greyscale pages (23):** 33-38 (s4), 41-42 (s5), 45-48 (s6), 58-65 and 67-69 (s8). None in s1, s2, s3, s7, s9, s10, s11. They sit on both sides of s5|s6, both halves, plain and marked, so the split follows none of the three cuts.
- **The rule they follow (checked per pixel):** every greyscale page is exactly neutral. Every colour page except one has some chroma: red (17, 19, 20, 23-25, 31, 32, 39, 40, 43, 44, 49, 50, 53-57, 66, 70-74) or a faint tint of 1-3 levels inside a frame drawing. The faint tints are on the scroll frame of 21-24 (one 16 x 16 block at x 352, y 2448), the tree frames of 26-30 (right side on 26/28/30, left on 27/29), and the row frame top on 51-52. So frames drawn with a trace of colour (scrolls s2, trees s3, rows s7, all marked sections) kept their pages in colour, while the exactly neutral frames (insects s5, vines s8-s9) and frameless text pages went to greyscale.
- **The one exception: img 18 (s1, plain, half A).** It is stored in colour, yet it has zero chroma on every pixel, and its chroma Huffman tables hold a single symbol each, so the colour planes are flat. It is the only colour-stored page with no colour at all. **[NEW]** img 17 is already one of the six layout exceptions; img 18 is not. Cause unknown; a faint tint lost in 4:2:0 averaging is an ordinary explanation (inferred).
- **Huffman tables** are re-optimized per file, so they follow content. Pages with identical luma DC tables group by frame family: 20-24 (scrolls), 25 and 27-30 (trees), 41-43 (insects), the 10 frameless grey text pages 33-38 + 45-48, 52-56 together with 44, and 18 together with 50, 57-65, 69 and 71. Red pages split into two chroma-DC groups, {17, 24, 32} and {20, 23, 40, 50, 57, 71, 73, 74}. No group follows s5|s6, the halves or plain/marked as such.
- **File sizes** (bytes, min-max per section): s1 595,338-695,525; s2 556,991-676,634; s3 436,699-639,920; s4 512,143-550,964; s5 484,095-677,224; s6 362,637-580,041; s7 503,830-574,580; s8 581,983-803,285; s9 614,928-774,295; s10 389,813; s11 318,076. The largest are the vine pages (s8-s9); sizes track ink and frame area.

**14.3 Reading.** The files carry no layer of their own. Nothing in the encoding marks s5|s6, the half boundary or plain/marked. The one encoding fact that is not content-driven is img 18's colour storage. One fact that does touch the book's split: the frame drawings with a trace of colour (scrolls, trees, rows) are all in marked sections. The exactly neutral frames are insects (plain s5) and vines (s8 marked, s9 plain), and the crosses (s1, plain) are neutral on 18. This holds per frame family, not per section kind (s8 is marked and neutral).

**14.4 img 18's colour planes, read from the coded data (coordinator follow-up).** No decoding needed: the file's own Huffman tables list every symbol the scan uses. In img 18 the chroma DC table holds one symbol, 0 (a DC difference of 0), and the chroma AC table holds one symbol, 0x00 (end of block). The DC predictor starts at 0, so every Cb and Cr block of the page has DC 0 (exactly neutral, level 128) and no AC coefficient at all. **The colour planes are exactly flat; nothing rounds away.**
- For comparison: img 33 (greyscale neighbour in half A) has no chroma planes at all. img 21 (faint scroll tint) has chroma AC symbols 0x00 and 0x01 (end of block, and single +-1 coefficients). img 17 (red heading) has 9 chroma DC categories and 62 chroma AC symbols; img 19 (red ornament) has 8 and 29.
- **Where red would be expected on img 18: nowhere.** Red in LP2 sits on section openings, extra titles, the digits of the numbered pages and the dot ornaments that close a section or paragraph. The single red patches of about 1,000 px on 19, 31, 39, 43, 49, 66 and 72 are those dot ornaments. img 18 is a middle page of s1 with no opening, title, digits or ornament, so no red is missing from it.
- Side fact: the faint tints on the scroll, tree and row frames are the same tint, R+1 G+1 B-1 (a trace of yellow), on all three families (21, 26, 27, 51). So they look like one drawing source, not three. **[NEW]**
- Reading: img 18 is simply stored in colour with empty colour planes. Why it, alone of the 24 neutral pages, was not stored greyscale stays open; the file holds no answer.

### 13.12 Mechanism check on the two prime gaps (20 Oct afternoon, files already held, no web)
**Gap 19 (2014 signed reply).** Observed, line by line in the signed text (spaces trailing unless noted): Hello line 2 · blank 3 · onion line 5 leading, 7 trailing · blank 11 · "We look forward..." 0 · blank 13 · blank 17 · "Good luck." 23 · blank 29 · "3301" 0 · blank 31 · blank 37 · signature.
- 19 would fall on "Good luck.", the line straight after the 17 blank. That line exists, is a text line (not blank), is not dash-escaped (no line in the message starts with "-") and is not the last line before the signature (that is the 37 blank). It carries 23. No line is missing: the 19 is skipped in value, not lost with a line.
- Copies: five held copies. Four (micheloosterhof, scream314 x2, Complete-Cicada3301-Archive; 1,183 B) agree exactly, including the 23. Only neuroretransmit differs (1,182 B: 7 and 23 turned into 6 and 22, one space moved to the header line). All five come from git repositories, which store bytes as given; none passed through a web page or paste site in our chain. The signature verifies on all five and on a copy with every trailing space removed, so the signature cannot tell which copy kept Cicada's spaces (section 13.10).
- Inference: four independent copies giving the same counts makes copy loss unlikely for the 23 on that line. We cannot exclude that 19 was present and lost before every archive copied it, because no copy older than these exists in our set.

**Gap 541 (consecutive-prime image sizes).** Observed: dimensions read from every official image file we hold: 191 byte-exact images in archives/*.tar (2012: 27, 2013: 33 + 1 solver-derived, 2014: 124, 2016: 1, undated: 4) plus 84 held in the project (75 LP pages, all 2400 x 3600, and 9 others). 2015 and 2017 have no images (text only).
- **541 appears as a width or height in none of them**, the LP pages included.
- Missing from our set: the MANIFEST lists no official image as lost (no image is among the 9 LFS stubs; the 36 excluded files are reddit web-save assets and a scanned book page). Whether an official image exists that no archive kept cannot be checked without the web.
- Side fact from the same census, already in 13.4's scope: other images with both sides prime that are not in the 503-577 run: 1033.jpg 1327 x 1427 (2014 first onion), 03.jpg.asc.jpg 587 x 109, fifth-onion 01.jpg 163 x 79 and 02.jpg 197 x 173.
- Inference: within what survives, 541 is absent; nothing shows a lost image that had it.
