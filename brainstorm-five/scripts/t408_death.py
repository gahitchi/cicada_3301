import itertools, json
sec=[729,1145,1729,1903,1021,1433,1680,3008,308]; T=sum(sec)
mid=[]; c=0
for s in sec: mid.append((c+s/2)/T); c+=s
marked=[0,1,1,1,0,0,1,1,0]; grey=[0,0,1,1,1,1,0,0,1]
def amduat(f):
    h=int(f*12)+1; return h
A_trial={4,5,7,8,10,11}
def slots_amduat():
    out=[]
    for f in mid:
        h=amduat(f); out.append(dict(stage=f"hour {h}",trial=int(h in A_trial),turn=int(h==6),reb=int(h==12)))
    return out
def slots_bardo():
    out=[]
    for f in mid:
        d=f*49
        st='chikhai' if d<4 else 'chonyid-peaceful' if d<11 else 'chonyid-wrathful' if d<18 else 'sidpa'
        out.append(dict(stage=f"day {d:.1f} {st}",trial=int(st in('chonyid-wrathful','sidpa')),turn=0,reb=0))
    # turning = section holding day 18, rebirth = section holding day 49 (book end)
    c=0
    for k,s in enumerate(sec):
        a,b=c/T*49,(c+s)/T*49
        if a<=18<b: out[k]['turn']=1
        if a<49<=b: out[k]['reb']=1
        c+=s
    return out
def slots_mictlan():
    return [dict(stage=f"level {k+1}",trial=int(k<8),turn=0,reb=0) for k in range(9)]
def score(sl):
    h1=sum(s['trial']==m for s,m in zip(sl,marked)); h2=sl[4]['turn']; h3=sl[8]['reb']; h4=sum(s['trial']==g for s,g in zip(sl,grey))
    return h1,h2,h3,h4
res={}
for nm,sl in (('amduat',slots_amduat()),('bardo',slots_bardo()),('mictlan',slots_mictlan())):
    r=score(sl); tot=r[0]+r[1]+r[2]
    ge=0; ge4=0; n=0
    for perm in itertools.permutations(range(9)):
        p=[sl[i] for i in perm]; s=score(p); n+=1
        ge+= (s[0]+s[1]+s[2])>=tot; ge4+= s[3]>=r[3]
    res[nm]=dict(slots=[s['stage']+(' T' if s['trial'] else ' c')+(' TURN' if s['turn'] else '')+(' REBIRTH' if s['reb'] else '') for s in sl],
        H1_trial_eq_marked=r[0],H2_turn_s5=r[1],H3_rebirth_s9=r[2],score=tot,orders_at_least=ge,orders=n,H4_trial_eq_grey=r[3],H4_orders_at_least=ge4)
print(json.dumps(res,indent=1)); json.dump(res,open('/mnt/project-files/brainstorm-five/T408_output.json','w'),indent=1)
