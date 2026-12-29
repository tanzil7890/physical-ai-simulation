"use strict";
const assert=require("node:assert/strict"), fs=require("node:fs");
const D=require("./engine.js");
const file=name=>fs.readFileSync(__dirname+"/"+name,"utf-8");
const html=file("Duniya.html");
assert.equal(file("../docs/index.html"), html, "Pages and standalone HTML must match");
assert.equal(file("../docs/.nojekyll"), "");
const data=JSON.parse(html.match(/const DATA=(.+);\n/)[1]);
const pred=D.parse(file("predictions.csv"),"prediction");
const measured=D.parse(file("outcomes.csv"),"hardware");
assert.equal(data.market.length,40);
assert.equal(data.battery.length,270);
assert.equal(pred.length,42);
assert(!html.includes("@@"));
const pinned=D.freeze(pred,2);
const baseline=D.metrics(D.score(pinned,measured));
assert.equal(baseline.hits,8);
assert.equal(baseline.other,7);
assert.equal(baseline.slots,18);
assert.equal(baseline.extra,4);
assert.equal(baseline.changed,4);
for(const [key,expected] of Object.entries({simpler:[8,7,0.14],simfoundry:[7,7,0],polaris:[4,7,8]})){
  const rows=data.robots[key];
  const m=D.metrics(D.score(D.freeze(rows,2),rows));
  assert.deepEqual([m.hits,m.other,Number(m.gap.toFixed(2))], expected);
}
assert.deepEqual(D.metrics(D.score(pinned,measured.slice().reverse())),baseline);
assert.throws(()=>D.score(pinned,measured.slice(1)));
assert.throws(()=>D.freeze(pred,4));
assert.throws(()=>D.parse(file("outcomes.csv"),"prediction"));
assert.throws(()=>D.parse(file("outcomes.csv").replace("0.907","2"),"hardware"));
assert.throws(()=>D.parse(file("predictions.csv").replace("rt-2-x","<p>"),"prediction"));
assert.throws(()=>D.parse(file("predictions.csv")+file("predictions.csv").split("\n")[1],"prediction"));
const finance=file("../experiments/finance/sensitivity.csv").trim().split("\n").slice(1);
for(const row of finance){
 const [p,x,s,lab,room,required]=row.split(",");
 const result=D.finance(+p,+x,+s*100);
 assert.equal(result.room,+room);
 assert.equal(result.need,required==="unreachable"?null:+required);
}
console.log("Duniya passed selection, CSV, tie handling and all 63 pricing cases.");
