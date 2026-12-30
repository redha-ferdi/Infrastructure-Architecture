// Redha Ferdi | pinkred
"use strict";
const $=id=>document.getElementById(id);
const fmt=(n,d=0)=>n.toLocaleString("fr-FR",{minimumFractionDigits:d,maximumFractionDigits:d});
function bar(label,value,pct,ok=true){return '<div class="metric"><div class="metricTop"><b>'+label+'</b><span>'+value+'</span></div><div class="bar"><span class="'+(ok?"":"warn")+'" style="width:'+Math.min(100,Math.max(0,pct))+'%"></span></div></div>'}
function renderBudget(){
 const u=Number($("uplift").value),y=Number($("years").value);$("upliftLabel").textContent=u+" %";
 const results=compare(CASE,y,u),max=Math.max(...results.map(o=>o.tco)),min=Math.min(...results.map(o=>o.tco));
 $("options").innerHTML=results.map((o,i)=>bar(CASE.options[i].name,fmt(o.tco)+" k€ · ADR "+fmt(o.score,2)+"/5",100*o.tco/max)).join("");
 $("budgetNote").textContent="Coût minimal : "+results.filter(o=>Math.abs(o.tco-min)<0.00001).map(o=>o.id).join(" / ")+" · "+fmt(min)+" k€. Le choix d’architecture ne se résume pas au TCO.";
}
function renderCapacity(){
 const g=Number($("growth").value),f=Number($("failed").value),c=CASE.capacity,r=capacity(c,g,f);$("growthLabel").textContent=g+" %";
 $("capacityResult").innerHTML='<p class="'+(r.passes?"good":"bad")+'">'+(r.passes?"Hypothèses dans les seuils":"Seuil dépassé — revoir le dimensionnement")+'</p>'+bar("vCPU / cœur",fmt(r.cpu_ratio,2)+" / "+c.cpu_ratio_limit,100*r.cpu_ratio/c.cpu_ratio_limit,r.cpu_ratio<=c.cpu_ratio_limit)+bar("RAM disponible",fmt(r.ram_pct,1)+" % · "+r.ram_gib+" GiB",r.ram_pct,r.ram_pct<=100)+bar("Stockage utile",fmt(r.storage_pct,1)+" %",r.storage_pct,r.storage_pct<=c.storage_limit_pct);
}
function renderGates(){const checked=Array.from(document.querySelectorAll("#checklist input:checked")).map(n=>n.value),ok=readiness(CASE,checked);$("gateStatus").className=ok?"good":"bad";$("gateStatus").textContent=checked.length+"/"+CASE.gates.length+" critères simulés — "+(ok?"GO théorique uniquement":"NO-GO / preuves à obtenir")}
$("steps").innerHTML=CASE.roadmap.map(w=>'<article class="step"><small>'+w.period+' · '+w.id+'</small><b>'+w.title+'</b>'+w.deliverable+'<br><small>'+w.owner+' · Gate : '+w.gate+'</small></article>').join("");
$("riskRows").innerHTML=[...CASE.risks].sort((a,b)=>b.likelihood*b.impact-a.likelihood*a.impact).map(r=>'<tr><td><b>'+r.id+'</b> '+r.title+'</td><td>'+r.likelihood*r.impact+'</td><td>'+r.owner+'</td><td>'+r.mitigation+'</td></tr>').join("");
$("checklist").innerHTML=CASE.gates.map(g=>'<label><input type="checkbox" value="'+g.id+'"><span>'+g.id+' · '+g.title+'<small>'+g.evidence+'</small></span></label>').join("");
["years","uplift"].forEach(id=>$(id).addEventListener("input",renderBudget));
["growth","failed"].forEach(id=>$(id).addEventListener("input",renderCapacity));
$("checklist").addEventListener("change",renderGates);$("reset").addEventListener("click",()=>{document.querySelectorAll("#checklist input").forEach(n=>n.checked=false);renderGates()});
renderBudget();renderCapacity();renderGates();
