// Redha Ferdi | pinkred
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),{capacity,compare,readiness}=require("../18-Architecture-Dashboard/model.js");
const d=JSON.parse(fs.readFileSync(path.join(__dirname,"../data/case.json"),"utf8"));
assert.equal(capacity(d.capacity).cpu_ratio,1.875);
assert.equal(capacity(d.capacity).storage_pct,62.5);
assert.equal(capacity(d.capacity).passes,true);
assert.equal(capacity(d.capacity,100).passes,false);
assert.equal(capacity(d.capacity,25,2).passes,false);
assert.deepEqual(compare(d).map(x=>x.tco),[510,450,525]);
assert.equal(compare(d,3,20)[1].tco,510);
assert.deepEqual(compare(d).map(x=>x.score),[3.8,4.3,3.3]);
assert.equal(readiness(d,[]),false);
assert.equal(readiness(d,d.gates.map(g=>g.id)),true);
assert.throws(()=>readiness(d,["INVALID"]));
console.log("11 assertions OK");
