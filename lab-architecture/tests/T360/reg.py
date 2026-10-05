import json,sys,subprocess
def rec(id,title,q,result,best,null,script,origin="user via coordinator 10 Nov 21:56: six ranked traces (ledger s12)"):
    r=json.load(open('registry/records/T359.json'))
    d=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],env={'TZ':'Etc/GMT-2'}).decode().strip()
    r.update(id=id,title=title,question=q,result=result,best=best,null=null,origin=origin,date_local=d,
             files={"report":f"lab-architecture/tests/T290/REPORT.md ({id})","scripts":script})
    json.dump(r,open(f'registry/records/{id}.json','w'),indent=1)
