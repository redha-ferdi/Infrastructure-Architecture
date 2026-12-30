// Redha Ferdi | pinkred
"use strict";
function capacity(c,growth=c.growth_pct,failed=1){
 const n=c.hosts-failed;
 if(growth<0||growth>100||n<=0||failed<0)throw Error("Invalid assumptions");
 const f=1+growth/100, cores=n*c.cores_per_host,ram=n*(c.ram_per_host_gib-c.ram_reserve_per_host_gib);
 const cpu=c.vcpu_demand*f/cores,memory=100*c.ram_demand_gib*f/ram,storage=100*c.storage_used_tib*f/c.storage_usable_tib;
 return {cpu_ratio:cpu,ram_pct:memory,storage_pct:storage,cores,ram_gib:ram,passes:cpu<=c.cpu_ratio_limit&&memory<=100&&storage<=c.storage_limit_pct};
}
function compare(d,years=3,uplift=0){
 if(years<1||years>5||uplift< -20||uplift>50)throw Error("Invalid assumptions");
 return d.options.map(o=>({id:o.id,tco:o.capex+years*o.annual_opex*(o.id==="B"?1+uplift/100:1),score:o.scores.reduce((a,s,i)=>a+s*d.weights[i].weight,0)/100}));
}
function readiness(d,checked){const ids=d.gates.map(g=>g.id);if(checked.some(i=>!ids.includes(i)))throw Error("Unknown gate");return ids.every(i=>checked.includes(i));}
if(typeof module!=="undefined")module.exports={capacity,compare,readiness};
