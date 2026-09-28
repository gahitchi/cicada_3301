import sys
from PIL import Image
D='/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
S='/tmp/claude-0/-home-claude/7c7f1365-b450-5a94-af8c-f66eaaaf8273/scratchpad/c/'
i,x0,y0,x1,y1=sys.argv[1:6]; name=sys.argv[6]
src=D+i+'.jpg' if i!='h' else '/mnt/project-files/pdf-provenance/05_hidden.jpg'
im=Image.open(src).convert('RGB').crop((int(x0),int(y0),int(x1),int(y1)))
m=max(im.size); 
if m>1400: im=im.resize((im.size[0]*1400//m, im.size[1]*1400//m),Image.LANCZOS)
im.save(S+name+'.png'); print(S+name+'.png', im.size)
