import sys; sys.path.insert(0,'/mnt/project-files/fourier/scripts')
exec(open('/mnt/project-files/fourier/scripts/t287c.py').read().split('NS=200')[0])
NS=200
HALF={'all':PAGES,'A':[p for p in PAGES if p<=42],'B':[p for p in PAGES if p>=43]}
null=[{p:shuffled(cg[p]) for p in PAGES} for _ in range(NS)]
def stats(grids,pp):
    end=start=0; vert_end=vert_mid=0; one=0; one_ls=0
    for p in pp:
        rows=grids[p]
        for i,r in enumerate(rows):
            if not r: continue
            end+=r[-1][0]; start+=r[0][0]
            if i+1<len(rows):
                b=rows[i+1]
                for j in range(min(len(r),len(b))):
                    if r[j][0] and b[j][0]:
                        if j>=min(len(r),len(b))-2: vert_end+=1
                        else: vert_mid+=1
        s=[x for r in rows for x in r]
        for k in range(len(s)-2): one+= s[k][0] and s[k+2][0]
    return np.array([end,start,vert_end,vert_mid,one])
names=['lines ending in separator','lines starting with separator','vertical sep pairs in last 2 cols','vertical sep pairs elsewhere','sep-x-sep in page stream']
for h,pp in []:
    r=stats(cg,pp); n=np.array([stats(g,pp) for g in null])
    print(h); [print('  ',nm,int(r[i]),'shuffles mean',round(n[:,i].mean(),1),'range',n[:,i].min(),n[:,i].max()) for i,nm in enumerate(names)]
print('per page: vertical sep pairs elsewhere, real vs shuffles mean')
rows_out=[]
for p in PAGES:
    r=stats(cg,[p])[3]; n=np.array([stats(g,[p])[3] for g in null[:100]])
    rows_out.append((p,p+2,int(r),round(n.mean(),1),int((n>=r).sum())))
for x in sorted(rows_out,key=lambda x:x[3]-x[2])[:12]: print('page',x[0],'img',x[1],'real',x[2],'mean',x[3],'shuffles>=real',x[4])
