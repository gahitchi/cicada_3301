from PIL import Image
import numpy as np
G='gh/'
def ink(i,red=False):
    a=np.asarray(Image.open(G+'%02d.jpg'%i).convert('RGB')).astype(int)
    if red: return ((a[...,0]>140)&(a[...,1]<90)).astype(np.float32)
    return (a.mean(-1)<128).astype(np.float32)
def save(arr,name,gamma=0.5):
    x=arr/arr.max() if arr.max()>0 else arr
    x=1-x**gamma
    Image.fromarray((x*255).astype(np.uint8)).resize((800,1200),Image.LANCZOS).save('ov/'+name+'.png')
sets={'all':range(75),'lp1':[1]+list(range(3,17)),'lp2':range(17,75),'lp2unsolved':range(17,73)}
cache={i:ink(i) for i in range(75)}
for k,s in sets.items():
    save(sum(cache[i] for i in s),'stack_'+k)
save(sum(ink(i,True) for i in range(75)),'stack_red_all',0.4)
# XOR of consecutive pages accumulated: count how many consecutive pairs differ at each pixel
x=sum(np.abs(cache[i]-cache[i+1]) for i in range(74)); save(x,'xor_consecutive')
# batch stacks
for n,b in {'b2':[0,1,2],'b3':[5,3,4],'b4':[6,7,8,9],'b6':[10,11,12,13],'b6b':[14,15,16]}.items():
    s=sum(cache[i] for i in b); save(s,'batch_'+n,1.0)
    # pixels inked on every page of the batch
    allb=np.prod([cache[i] for i in b],0); print(n,'pixels inked on all pages of batch',int(allb.sum()))
