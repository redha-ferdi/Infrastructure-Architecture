# Redha Ferdi | pinkred
"""Reference calculations, no infrastructure access."""
import json
from pathlib import Path
DEFAULT=Path(__file__).resolve().parents[1]/"data"/"case.json"
def load():
    return json.loads(DEFAULT.read_text(encoding="utf-8"))
def capacity(c,growth=None,failed=1):
    g=c["growth_pct"] if growth is None else growth
    if not 0<=g<=100 or not 0<=failed<c["hosts"]:
        raise ValueError("Invalid growth or failed hosts")
    n=c["hosts"]-failed
    factor=1+g/100
    cores=n*c["cores_per_host"]
    ram=n*(c["ram_per_host_gib"]-c["ram_reserve_per_host_gib"])
    cpu=c["vcpu_demand"]*factor/cores
    memory=c["ram_demand_gib"]*factor/ram*100
    storage=c["storage_used_tib"]*factor/c["storage_usable_tib"]*100
    return dict(cpu_ratio=cpu,ram_pct=memory,storage_pct=storage,cores=cores,ram_gib=ram,passes=cpu<=c["cpu_ratio_limit"] and memory<=100 and storage<=c["storage_limit_pct"])
def compare(d,years=3,uplift=0):
    if not 1<=years<=5 or not -20<=uplift<=50: raise ValueError("Invalid assumptions")
    return [dict(id=o["id"],tco=o["capex"]+years*o["annual_opex"]*(1+uplift/100 if o["id"]=="B" else 1),score=sum(w["weight"]*s for w,s in zip(d["weights"],o["scores"]))/100) for o in d["options"]]
def readiness(d,checked):
    ids={g["id"] for g in d["gates"]}
    if not set(checked)<=ids: raise ValueError("Unknown gate")
    return ids<=set(checked)
if __name__=="__main__":
    d=load()
    print(json.dumps({"capacity":capacity(d["capacity"]),"options":compare(d),"ready":readiness(d,[])},indent=2))
