const $=id=>document.getElementById(id);
const val=id=>$(id).value;
const esc=s=>String(s).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
const pct=v=>(v*100).toFixed(1)+"%";
const usd=v=>v.toLocaleString("en-US",{style:"currency",currency:"USD",maximumFractionDigits:2});
const avg=xs=>xs.reduce((a,b)=>a+b,0)/xs.length;
const pretty=s=>esc(s.replaceAll("_"," "));
const opts=(id,items)=>$(id).innerHTML=items.map(s=>'<option value="'+esc(s)+'">'+pretty(s)+'</option>').join("");
const table=(heads,rows,cls="")=>'<div class="scroll"><table class="'+cls+'"><thead><tr>'+heads.map(s=>'<th>'+s+'</th>').join("")+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(s=>'<td>'+s+'</td>').join("")+'</tr>').join("")+'</tbody></table></div>';
const bar=(v,css="")=>pct(v)+'<div class="bar '+css+'"><i style="display:block;width:'+(v*100)+'%"></i></div>';
const stats=arr=>'<div class="stats">'+arr.map(([n,label])=>'<div><b>'+n+'</b><span>'+label+'</span></div>').join("")+'</div>';
const notes=document.querySelectorAll("nav button");
notes.forEach(n=>n.onclick=()=>notes.forEach(b=>{
  $(b.dataset.panel).hidden=b!==n;
  b.setAttribute("aria-pressed",String(n===b));
}));
function draw(rows,base="History") {
  const m=Duniya.metrics(rows);
  return stats([[m.slots+" / "+m.total,"Candidates kept"],[m.hits+" / "+m.n,"Simulation hits"],[m.other+" / "+m.n,base+" hits"]])+
    '<p class="note">Mean loss against the best observed score in percentage points · Simulation '+m.gap.toFixed(2)+' · '+base+' '+m.baseGap.toFixed(2)+'</p>'+
    table(["Task","Best","Sim picks",base+" picks","Loss (pp)"],rows.map(r=>[pretty(r.task.split("/")[1])+'<br><small>'+pretty(r.task.split("/")[0])+'</small>',pct(r.full),bar(r.kept),bar(r.reference,"old"),'<span class="'+(r.loss>0?'miss':'')+'">'+r.loss.toFixed(2)+'</span>']))+
    '<p class="aside">The shortlists differ on '+m.changed+' of '+m.n+' tasks. Testing every candidate on either list would require '+m.extra+' additional candidate tests beyond the simulation list.</p>';
}
let selected=[];
function detail(){
  const t=selected.find(r=>r.task===val("task"));
  $("individual").innerHTML=table(["Policy","Sim","History","Measured","Kept by"],t.rows.map(r=>[esc(r.policy),pct(r.sim),pct(r.baseline),pct(r.real),[t.sim.includes(r.policy)?"Sim":"",t.baseline.includes(r.policy)?"History":""].filter(Boolean).join(" + ")||"—"]));
}
function refresh() {
  let records=DATA.robots[val("dataset")].filter(r=>val("subset")==="All"||val("subset")===r.group);
  selected=Duniya.score(Duniya.freeze(records,+val("budget")),records);
  $("report").innerHTML=draw(selected);
  const previous=val("task");
  opts("task",selected.map(r=>r.task));
  if(selected.some(t=>t.task===previous)) $("task").value=previous;
  detail();
}
function dataset(){opts("subset",["All",...new Set(DATA.robots[val("dataset")].map(r=>r.group))]); refresh()}
$("dataset").onchange=dataset;
$("subset").onchange=$("budget").onchange=refresh;
$("task").onchange=detail;
dataset();

function save(file,data){
  const url=URL.createObjectURL(new Blob([data],{type:file.endsWith("csv")?"text/csv":"application/json"}));
  const link=document.createElement("a"); link.download=file;link.href=url;link.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}
for(const id of ["sample","truth"]){
  $(id).onclick=()=>{
    const fields=id==="truth"?["group","task","policy","real"]:["group","task","policy","sim","baseline"];
    save(id+".csv",[fields.join(","),...DATA.robots.simpler.map(r=>fields.map(k=>r[k]).join(","))].join("\n"));
  };
}
let run=null,runHistory=[],epoch=0;
function sampleMode(){
  const active=$("demo").checked;
  for (const id of ["predlabel","outlabel","demohint"]) $(id).hidden = id==="demohint" ? !active : active;
  $("k").max=active ? "3" : "5000";
  $("msg").textContent="";
}
$("demo").onchange=sampleMode;
async function uploaded(id,type){
  if ($("demo").checked) {
    return DATA.robots.simpler.map(({group,task,policy,sim,baseline,real})=>
      type==="prediction" ? {group,task,policy,sim,baseline} : {group,task,policy,real});
  }
  const file=$(id).files[0];
  if (!file || file.size>2000000) throw Error("Choose a CSV file smaller than 2 MB.");
  return Duniya.parse(await file.text(),type);
}
function lockInput(state){
  for (const id of ["pred","k","lock","runlabel","demo"]) $(id).disabled=state;
  for (const id of ["reveal","outcomes"]) $(id).disabled=!state;
}
function past(){
  $("past").innerHTML=runHistory.length ? "<h3>Runs in this tab</h3>"+table(["Run","Tasks","Budget","Sim loss (pp)","Baseline (pp)"],runHistory.map(r=>[esc(r.label),r.metrics.n,r.k,r.metrics.gap.toFixed(2),r.metrics.baseGap.toFixed(2)]))+'<p class="note">Compare releases only when tasks, candidates and budgets match.</p>':"";
}
$("lock").onclick=async()=>{
  const stamp=++epoch;
  $("msg").textContent="";
  try{
    const pred=await uploaded("pred","prediction");
    if(stamp!==epoch)return;
    const k=+val("k"),plan=Duniya.freeze(pred,k);
    run={label:val("runlabel"),source:$("demo").checked?"SIMPLER":"CSV",locked:new Date().toISOString(),k,plan};
    lockInput(true);$("export").disabled=false;
    $("picks").innerHTML='<p class="note">Picks fixed at '+run.locked+'</p>'+table(["Task","Simulation","Baseline"],plan.map(t=>[esc(t.task),esc(t.sim.join(", ")),esc(t.baseline.join(", "))]));
  }catch(e){$("msg").textContent=e.message}
};
function cost(){
  if(!run?.metrics)return;
  let c=+val("cost"), x=run.metrics.extra;
  $("delta").textContent=Number.isFinite(c)&&c>=0? "Testing the "+x+" additional candidates needed to cover both shortlists would cost "+usd(x*c)+" at the assumed unit cost. This excludes repeated trials and simulator overhead.":"Enter a nonnegative test cost.";
}
$("cost").oninput=cost;
$("reveal").onclick=async()=>{
  const stamp=++epoch;
  $("msg").textContent="";
  try{
    const data=await uploaded("outcomes","hardware");
    if(stamp!==epoch)return;
    const rows=Duniya.score(run.plan,data);
    run={...run,results:rows,metrics:Duniya.metrics(rows),scored:new Date().toISOString()};
    runHistory.push(run); $("result").innerHTML=draw(rows,"Baseline");
    $("outcomes").disabled=$("reveal").disabled=true;
    past();cost();
  }catch(e){$("msg").textContent=e.message}
};
$("reset").onclick=()=>{
  epoch++;run=null;lockInput(false);$("demo").checked=false;sampleMode();
  for(const id of ["msg","picks","result","delta"]) $(id).textContent="";
  $("pred").value=$("outcomes").value="";
  $("runlabel").value="Release "+(runHistory.length+1);
  $("export").disabled=!runHistory.length;
};
$("export").onclick=()=>save("duniya-runs.json",JSON.stringify({schema:1,history:runHistory,pending:run&&!run.scored?run:null,unitCostScenarioUSD:+val("cost")},null,2));

function battery(){
  const tol=+val("tol"), rows=DATA.battery.filter(r=>r.minutes===val("cut"));
  $("tolval").textContent=tol+" mV";
  const groups=["hold","two_exp","log"];
  const methods=["Last reading","Two exponentials","Log time"];
  const scores=groups.map(s=>rows.filter(r=>r.method===s));
  $("btable").innerHTML=table(["Model","Mean error (mV)","Inside band","Worst (mV)"],scores.map((rs,i)=>{
    const v=rs.map(r=>Math.abs(+r.signed_error_mv));
    return [methods[i],avg(v).toFixed(2),v.filter(x=>x<=tol).length+" / "+v.length,Math.max(...v).toFixed(2)];
  }));
  $("traces").innerHTML=table(["Trace",...methods],scores[0].map(r=>[pretty(r.trace),...scores.map(rs=>{
    const v=Math.abs(+rs.find(x=>x.trace===r.trace).signed_error_mv);
    return '<span class="'+(v>tol?'miss':'')+'">'+v.toFixed(2)+'</span>';
  })]));
}
$("cut").onchange=$("tol").oninput=battery;battery();
function money(){
  const p=+val("price"),q=+val("extra"),c=+val("paid");
  $("pricev").textContent=usd(p);$("extrav").textContent=q;$("paidv").textContent=c+"%";
  const {room,need}=Duniya.finance(p,q,c);
  $("moneyresult").innerHTML='<h2>'+(need?need.toLocaleString("en-US")+" accounts required":"Target unreachable")+'</h2><p>'+usd(room)+' remains per account for the $300,000 planned catalog after reserving the margin and covering delivery and additional models.</p>';
}
for(const id of ["price","extra","paid"]) $(id).oninput=money;
$("restore").onclick=()=>{$("price").value=20000;$("extra").value=8;$("paid").value=0;money()};money();
opts("sector",["All",...new Set(DATA.market.map(r=>r.sector))]);
function market(){
  const items=DATA.market.filter(r=>(val("sector")==="All"||r.sector===val("sector"))&&Object.values(r).join(" ").toLowerCase().includes(val("search").toLowerCase()));
  $("market").innerHTML='<p class="legend">'+items.length+(items.length===1?' company':' companies')+'</p>'+table(["Company","Product","Likely buyer","Risk","Next question"],items.map(r=>['<a href="'+esc(r.source)+'">'+esc(r.company)+'</a>',...["product","likely_buyer","risk","next_question"].map(k=>esc(r[k]))]),"left");
}
$("sector").onchange=$("search").oninput=market;market();
