from PIL import Image
import numpy as np
from scipy import ndimage
ink={}
for i in range(75):
    a=np.asarray(Image.open('gh/%02d.jpg'%i).convert('L').resize((400,600),Image.BILINEAR))<200
    ink[i]=a.astype(np.float32)
# square canvas 600x600 centred
def canvas(a):
    c=np.zeros((600,600),np.float32); c[:,100:500]=a; return c
out=[]
for k in range(4):
    s=sum(np.rot90(canvas(ink[i]),k) for i in range(75))
    out.append(s)
tot=out[0]+out[1]+out[2]+out[3]
img=1-(tot/tot.max())**0.5
Image.fromarray((img*255).astype(np.uint8)).save('ov/rot_stack_0_90_180_270.png')
s2=sum(canvas(ink[i])+np.rot90(canvas(ink[i]),2) for i in range(75))
Image.fromarray(((1-(s2/s2.max())**0.5)*255).astype(np.uint8)).save('ov/rot_stack_0_180.png')
# angle sweep: text-page pairs, correlation vs angle
def corr(a,b): a=a-a.mean(); b=b-b.mean(); return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
angles=np.arange(-45,46,1)
res=np.zeros(len(angles)); pairs=[(i,i+1) for i in range(17,72)]+[(i,i+1) for i in range(3,16)]
for i,j in pairs:
    A=canvas(ink[i]); B=canvas(ink[j])
    for k,t in enumerate(angles):
        res[k]+=corr(A,ndimage.rotate(B,t,reshape=False,order=1))
res/=len(pairs)
for t,r in zip(angles,res):
    if t%5==0 or r>res[len(angles)//2]*0.5: print(t,round(r,3))
