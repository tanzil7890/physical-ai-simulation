"""Exercise the standalone file in locally installed Chrome without dependencies."""
from pathlib import Path
from tempfile import TemporaryDirectory
from html import escape
import json
import shutil
import subprocess
import os
import time

HERE=Path(__file__).resolve().parent
code=r"""
(async()=>{
  const check = (pass,name)=>{if(!pass)throw Error(name)};
  check($('report').textContent.includes('8 / 9'),'initial results');
  check(window.innerWidth===WIDTH,'viewport mismatch');
  const fits = id=>check(document.documentElement.scrollWidth<=window.innerWidth,'overflow in '+id);
  fits('policy selection');
  $('dataset').value='polaris';$('dataset').onchange();
  check($('report').textContent.includes('4 / 7'),'replication');
  const go=id=>{
    document.querySelector('[data-panel="'+id+'"]').click();
    fits(id);
  };
  go('own');
  // Capture the exact Blob and filename offered to the browser, without writing to Downloads.
  const blobs=new Map(), downloads=[];
  const objectURL=URL.createObjectURL.bind(URL);
  URL.createObjectURL=blob=>{
    const url=objectURL(blob);
    blobs.set(url,blob);
    return url;
  };
  HTMLAnchorElement.prototype.click=function(){
    downloads.push({file:this.download,blob:blobs.get(this.href)});
  };
  async function download(id,name){
    $(id).click();
    const saved=downloads.shift();
    check(saved?.file===name && saved.blob instanceof Blob,'missing '+name);
    return saved.blob.text();
  }
  const pred=await download('sample','sample.csv'), truth=await download('truth','truth.csv');
  for(const [raw,fixture,type] of [[pred,PRED,'prediction'],[truth,TRUTH,'hardware']]){
    check(JSON.stringify(Duniya.parse(raw,type))===JSON.stringify(Duniya.parse(fixture,type)),type+' download');
  }
  const setFile=(id,txt)=>{
    const dt=new DataTransfer();
    dt.items.add(new File([txt], 'sample.csv',{type:'text/csv'}));
    $(id).files=dt.files;
  };
  setFile('pred',pred);
  await $('lock').onclick();
  check($('pred').disabled && !$('outcomes').disabled,'lock');
  const log=async()=>JSON.parse(await download('export','duniya-runs.json'));
  const before=await log();
  check(before.pending?.plan.length===9 && before.history.length===0,'pending JSON');
  check(before.pending.plan.every(t=>t.rows.every(r=>!('real' in r))),'early disclosure');
  setFile('outcomes',truth.split('\n').slice(0,-1).join('\n'));
  await $('reveal').onclick();
  check($('msg').textContent.includes('every candidate') && !$('reveal').disabled,'incomplete CSV');
  setFile('outcomes',truth);
  await $('reveal').onclick();
  check($('result').textContent.includes('8 / 9'),'score');
  fits('scored CSV');
  $('reset').click();
  check($('past').textContent.includes('Release 1'),'history');
  $('demo').click();
  await $('lock').onclick();
  check($('demo').disabled && !$('reveal').disabled,'sample lock');
  await $('reveal').onclick();
  check($('result').textContent.includes('8 / 9') && $('past').textContent.includes('Release 2'),'sample run');
  const after=await log();
  check(after.pending===null && after.history.length===2,'history JSON');
  check(after.history[0].source==='CSV' && after.history[1].source==='SIMPLER','run sources');
  check(after.history.every(r=>r.metrics.hits===8 && r.metrics.other===7),'exported scores');
  fits('run history');
  $('reset').click();
  check(!$('demo').checked && !$('predlabel').hidden,'sample reset');
  go('battery');
  $('cut').value='240';$('cut').onchange();
  check($('btable').textContent.includes('22 / 30'),'battery');
  go('money');
  $('extra').value=16;$('extra').oninput();
  check($('moneyresult').textContent.includes('unreachable'),'margin');
  go('map');
  $('search').value='PULSAR';$('search').oninput();
  check($('market').textContent.includes('About:Energy'),'map');
  check($('market').textContent.includes('1 company'),'search count');
  console.log('DUNIYA_CHECK PASS');
})().catch(e=>console.error('DUNIYA_CHECK FAIL '+e.message));
"""
binary=os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
if not binary:
    raise SystemExit('Set CHROME to a Chromium-based browser executable.')
for width in (390,1200):
    with TemporaryDirectory() as t:
        path=Path(t)/'check.html'
        injected='const PRED='+json.dumps((HERE/'predictions.csv').read_text())+', TRUTH='+json.dumps((HERE/'outcomes.csv').read_text())+';'
        # A fixed frame avoids Chrome's platform-dependent minimum window width.
        source=(HERE.parent/'docs/index.html').read_text()
        app=source.replace('</script>',f'const WIDTH={width};'+injected+code+'</script>')
        path.write_text(f'<!doctype html><body><iframe width="{width}" height="900" srcdoc="{escape(app)}"></iframe></body>')
        # --dump-dom can finish while asynchronous File.text() reads are still pending.
        # Wait for the final assertion in real time, even on a busy runner.
        log=Path(t)/'chrome.log'
        with log.open('w') as output:
            proc=subprocess.Popen([binary,'--headless','--disable-gpu','--no-first-run',
                                   '--user-data-dir='+t+'/profile','--window-size='+str(width)+',950',
                                   '--enable-logging=stderr',path.as_uri()],
                                  stdout=output,stderr=subprocess.STDOUT)
            try:
                deadline=time.monotonic()+35
                while True:
                    messages=log.read_text(errors='replace')
                    if 'DUNIYA_CHECK FAIL' in messages:
                        raise SystemExit(messages.split('DUNIYA_CHECK FAIL',1)[1][:300])
                    if 'DUNIYA_CHECK PASS' in messages:
                        break
                    if proc.poll() is not None or time.monotonic()>=deadline:
                        raise SystemExit('No browser result at width '+str(width)+'\n'+messages[-1200:])
                    time.sleep(.1)
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.wait()
        print('Browser check passed',width)
