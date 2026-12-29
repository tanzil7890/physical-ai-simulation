"use strict";
// No network calls, storage or dynamic execution. Rates are fractions in [0,1].
const Duniya = (() => {
  const id = /^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$/;
  const key = r => [r.group,r.task,r.policy].join("/");
  const group = r => r.group + "/" + r.task;
  function parse(raw, type) {
    const fields = type === "prediction" ? ["group","task","policy","sim","baseline"] : ["group","task","policy","real"];
    const lines = raw.replace(/^\uFEFF/, "").trim().split(/\r?\n/);
    if (lines.length < 2 || lines.length > 5001) throw Error("Provide between 1 and 5,000 data rows.");
    if (lines.shift().trim() !== fields.join(",")) throw Error("Expected header: "+fields.join(","));
    const seen = new Set();
    return lines.map((line,i) => {
      const cells = line.split(",").map(s=>s.trim());
      if (cells.length !== fields.length || cells.some((s,j)=>j<3 ? !id.test(s) :
        !/^(?:0(?:\.\d+)?|1(?:\.0+)?|\.\d+)$/.test(s))) {
        throw Error("Check row "+(i+2)+". Use plain IDs and decimal rates from 0 to 1.");
      }
      const row = Object.fromEntries(fields.map((f,j)=>[f,j<3?cells[j]:Number(cells[j])]));
      if(seen.has(key(row))) throw Error("Duplicate row for "+key(row));
      seen.add(key(row));
      return row;
    });
  }

  function freeze(predictions,k) {
    if (!Number.isInteger(k) || k < 1) throw Error("Pick a positive whole number of policies.");
    const tasks = new Map();
    predictions.forEach(r=>{
      if (!tasks.has(group(r))) tasks.set(group(r),[]);
      tasks.get(group(r)).push({...r});
    });
    return Array.from(tasks,([task,rows])=>{
      if (rows.length < k) throw Error(task+" has fewer than "+k+" candidates.");
      const choose = field => [...rows].sort((a,b)=> b[field] - a[field] ||
        (a.policy < b.policy ? -1 : 1)).slice(0,k).map(x=>x.policy);
      return {task,rows,sim:choose("sim"),baseline:choose("baseline")};
    });
  }

  function score(plan,measured) {
    const real = new Map(measured.map(row=>[key(row),row.real]));
    if(real.size!==plan.reduce((n,t)=>n+t.rows.length,0)) throw Error("Include exactly one hardware outcome for every candidate, including those left out.");
    return plan.map(t=>{
      const rows=t.rows.map(r=>{
        if(!real.has(key(r))) throw Error("Missing hardware result for "+key(r));
        return {...r,real:real.get(key(r))};
      });
      const best = list => Math.max(...rows.filter(r=>list.includes(r.policy)).map(r=>r.real));
      const full = Math.max(...rows.map(r=>r.real));
      const kept = best(t.sim), reference=best(t.baseline);
      return {...t,rows,full,kept,reference,loss:100*(full-kept),baseLoss:100*(full-reference),
        extra:t.sim.filter(p=>!t.baseline.includes(p)).length};
    });
  }

  function metrics(results) {
    const sum = f => results.reduce((a,t)=>a+f(t),0);
    return {n:results.length,total:sum(t=>t.rows.length),slots:sum(t=>t.sim.length),
      hits:sum(t=>Number(t.full===t.kept)),other:sum(t=>Number(t.full===t.reference)),
      gap:sum(t=>t.loss)/results.length,baseGap:sum(t=>t.baseLoss)/results.length,
      extra:sum(t=>t.extra), changed:sum(t=>Number(t.extra>0))};
  }

  function finance(price,extra,reimbursed) {
    const room=(price*40-400000-250*extra*(100-reimbursed))/100;
    return {room,need:room>0?Math.ceil(300000/room):null};
  }
  return {parse,freeze,score,metrics,finance};
})();
if(typeof module!=="undefined") module.exports=Duniya;
