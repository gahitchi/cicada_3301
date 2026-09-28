RUNES="ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LAT=["F","U","TH","O","R","C","G","W","H","N","I","J","EO","P","X","S","T","B","E","M","L","NG","OE","D","A","AE","Y","IA","EA"]
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109]
IDX={r:i for i,r in enumerate(RUNES)}
def body():
    t=open('/tmp/claude-0/-home-claude/5f1d357c-b60a-5b04-9d89-49497ff07530/scratchpad/at/master.txt',encoding='utf-8').read()
    return t.split('\n',8)[8]
def pages():
    return body().split('%')[:73]
def img_of(p): return p+1 if p==0 else p+2
def tlines(ptxt):
    """transcription lines of a page: list of strings (without '/'), structural lines skipped"""
    out=[]
    for l in ptxt.split('\n'):
        if l.strip() in ('','&','$','§'): continue
        out.append(l.rstrip('/'))
    return out
