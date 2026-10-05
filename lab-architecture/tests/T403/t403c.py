import numpy as np
exec(open('/mnt/project-files/lab-architecture/tests/T403/drift.py').read().split("mode=sys.argv")[0])
x,s=words(lambda g:50<=g<=72); print('s7-s9 sections',[(int(u),int((s==u).sum())) for u in np.unique(s)])
o=test(x,s,2000,(6,8,10,12,16,20,24,30,36)); show('s7-s9',o)
for u in np.unique(s):
    m=s==u; show(f'seg {u}',test(x[m],s[m],2000,(12,24,48)))
x1,s1=words(lambda g:g<=16 or g>=73, plain=True); show('LP1 plain',test(x1,s1,2000,(12,24)))
x6,s6=words(lambda g:17<=g<=49); show('s1-s6',test(x6,s6,2000,(12,16,20)))
