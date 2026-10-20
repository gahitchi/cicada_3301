import sys; sys.path.insert(0,'/mnt/project-files/fourier/scripts')
from routes import *
# tag each cell with (page,line,index) to see which pairs make the lag-12 dip
for R in ['column','diag','antidiag']:
    seq=[]
    for p in PAGES:
        rows=page_grid(p,True)
        rows=[[(x[1],(p,i,j)) for j,x in enumerate(r)] for i,r in enumerate(rows)]
        seq+=route(rows,R)
    v=np.array([s[0] for s in seq]); pos=[s[1] for s in seq]
    for k in [11,12,13]:
        nb=[(pos[i][0]==pos[i+k][0] and pos[i][1]==pos[i+k][1] and abs(pos[i][2]-pos[i+k][2])==1) for i in range(len(v)-k)]
        nb=np.array(nb); same=(v[:-k]==v[k:])
        print(R,k,'pairs',len(nb),'reading-neighbour pairs',nb.sum(),'matches among them',same[nb].sum(),'matches among the rest',same[~nb].sum(),'rest expected',round((~nb).sum()/29,1))
