import json, html
S=json.load(open('/mnt/project-files/cicada-puzzles/results/steps.json'))
e=html.escape
def tags(t): return ' '.join(f'<span class="tag">{e(x.strip())}</span>' for x in t.split(';'))
years={}
for s in S: years.setdefault(s['year'],[]).append(s)
intro={2012:"4 Jan to Feb 2012. Image on 4chan, then Reddit, a phone line, posters in five countries, Tor, per-person RSA and a MIDI file.",
2013:"5 Jan to Mar 2013. A bootable Linux ISO, Twitter, telnet over Tor, ping payloads, posters in seven cities, secret sharing, a written test and a TCP server.",
2014:"6 Jan to 2 May 2014. Seven onions, each hiding the next address and releasing a batch of Liber Primus. LP2 arrived last, as one block.",
2015:"One signed denial. No puzzle.",2016:"One signed hint pointing back to Liber Primus.",2017:"One signed warning. The last authenticated message."}
yrs=''
for y,rows in years.items():
    tr=''.join(f"<tr><td class='st'>{e(r['step'])}</td><td>{e(r['published'])}</td><td>{e(r['key_or_trick'])}<div class='tags'>{tags(r['technique'])}</div></td><td class='hf'>{e(r['how_found'])}</td></tr>" for r in rows)
    yrs+=f"""<section class="year" id="y{y}"><h3><span class="yr">{y}</span> {e(intro[y])}</h3>
<div class="tw"><table><thead><tr><th>Step</th><th>What was published</th><th>Technique and key</th><th>How solvers got it</th></tr></thead><tbody>{tr}</tbody></table></div></section>"""
checks=open('/mnt/project-files/cicada-puzzles/results/checks.txt').read()
page=open('/mnt/project-files/cicada-puzzles/scripts/tpl.html').read().replace('%%YEARS%%',yrs).replace('%%CHECKS%%',e(checks))
open('/mnt/project-files/cicada-puzzles/page/cicada-puzzles.html','w').write(page)
print(len(page))
