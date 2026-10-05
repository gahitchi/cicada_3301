import subprocess, numpy as np
def gray(path):
    w,h=2400,3600
    out=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    a=np.frombuffer(out,np.uint8)
    return a.reshape(-1,2400) if a.size%2400==0 else a
def dqt(path):
    import jseg
    b,s,_=jseg.summary(path)
    t=[]
    for n,o,L,p in s:
        if n=='DB':
            i=0
            while i<len(p):
                pq=p[i]>>4; tq=p[i]&15; i+=1
                if pq==0: t.append((tq,list(p[i:i+64]))); i+=64
                else: t.append((tq,[int.from_bytes(p[i+2*k:i+2*k+2],'big') for k in range(64)])); i+=128
    return t
