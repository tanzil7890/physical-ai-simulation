"""Exercise the standalone file in locally installed Chrome without dependencies."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import shutil
import subprocess
import os

HERE=Path(__file__).resolve().parent
code=r"""
(async()=>{
  const check = (pass,name)=>{if(!pass)throw Error(name)};
  check($('report').textContent.includes('8 / 9'),'initial results');
  check(document.documentElement.scrollWidth<=window.innerWidth,'responsive layout');
  $('dataset').value='polaris';$('dataset').onchange();
  check($('report').textContent.includes('4 / 7'),'replication');
  const go=id=>document.querySelector('[data-panel="'+id+'"]').click();
  go('own');
  const setFile=(id,txt)=>{
    const dt=new DataTransfer();
    dt.items.add(new File([txt], 'sample.csv',{type:'text/csv'}));
    $(id).files=dt.files;
  };
  setFile('pred',PRED);
  await $('lock').onclick();
  check($('pred').disabled && !$('outcomes').disabled,'lock');
  setFile('outcomes',TRUTH);
  await $('reveal').onclick();
  check($('result').textContent.includes('8 / 9'),'score');
  $('reset').click();
  check($('past').textContent.includes('Release 1'),'history');
  $('demo').click();
  await $('lock').onclick();
  check($('demo').disabled && !$('reveal').disabled,'sample lock');
  await $('reveal').onclick();
  check($('result').textContent.includes('8 / 9') && $('past').textContent.includes('Release 2'),'sample run');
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
  document.body.setAttribute('data-tested','pass');
})().catch(e=>document.body.setAttribute('data-tested','fail-'+e.message));
"""
binary=os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
if not binary:
    raise SystemExit('Set CHROME to a Chromium-based browser executable.')
for width in (390,1200):
    with TemporaryDirectory() as t:
        path=Path(t)/'check.html'
        injected='const PRED='+json.dumps((HERE/'predictions.csv').read_text())+', TRUTH='+json.dumps((HERE/'outcomes.csv').read_text())+';'
        path.write_text((HERE/'Duniya.html').read_text().replace('</script>',injected+code+'</script>'))
        r=subprocess.run([binary,'--headless','--disable-gpu','--no-first-run',
                          '--user-data-dir='+t+'/profile','--window-size='+str(width)+',950',
                          '--virtual-time-budget=8000','--dump-dom',path.as_uri()],
                         capture_output=True,text=True,timeout=55)
        if '<body data-tested="pass">' not in r.stdout:
            print(r.stderr[-800:],r.stdout[r.stdout.find('<body'):r.stdout.find('<body')+100])
            raise SystemExit('UI check failed')
        print('Browser check passed',width)
