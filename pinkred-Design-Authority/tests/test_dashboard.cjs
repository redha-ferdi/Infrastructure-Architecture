// Redha Ferdi | pinkred — simulated DOM, not a real browser
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const base=path.join(__dirname,"../18-Architecture-Dashboard");
const ids=["years","uplift","upliftLabel","options","budgetNote","growth","growthLabel","failed","capacityResult","steps","riskRows","checklist","reset","gateStatus"];
const nodes=Object.fromEntries(ids.map(id=>[id,{value:({years:3,uplift:0,growth:25,failed:1})[id],innerHTML:"",textContent:"",className:"",handlers:{},addEventListener(ev,fn){this.handlers[ev]=fn}}]));
const checks=Array.from({length:8},(_,i)=>({value:"G0"+(i+1),checked:false}));
const document={getElementById:id=>nodes[id],querySelectorAll:s=>s.endsWith(":checked")?checks.filter(n=>n.checked):checks};
const ctx=vm.createContext({document});
for(const f of ["data.js","model.js","app.js"])vm.runInContext(fs.readFileSync(path.join(base,f),"utf8"),ctx);
assert.match(nodes.options.innerHTML,/450 k€/);
assert.match(nodes.capacityResult.innerHTML,/dans les seuils/);
assert.match(nodes.gateStatus.textContent,/0\/8.*NO-GO/);
nodes.uplift.value=20;nodes.uplift.handlers.input();assert.match(nodes.budgetNote.textContent,/A \/ B/);
nodes.failed.value=2;nodes.failed.handlers.input();assert.match(nodes.capacityResult.innerHTML,/Seuil dépassé/);
checks.forEach(c=>c.checked=true);nodes.checklist.handlers.change();assert.match(nodes.gateStatus.textContent,/8\/8.*GO théorique/);
nodes.reset.handlers.click();assert.match(nodes.gateStatus.textContent,/0\/8.*NO-GO/);
assert.match(nodes.steps.innerHTML,/W6/);assert.match(nodes.riskRows.innerHTML,/R01/);
console.log("9 assertions DOM simulé OK");
