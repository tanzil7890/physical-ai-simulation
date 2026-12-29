"""Assemble a portable, offline report. No third-party Python packages."""
import csv
import json
from pathlib import Path
from html import escape
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ROBOTS = ROOT/'experiments/robots'


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def prepare(rates):
    result = []
    for r in rates:
        others = [v['real'] for v in rates if v['group']==r['group']
                  and v['task']!=r['task'] and v['policy']==r['policy']]
        result.append({**r,'baseline':round(mean(others),12)})
    return result


def build():
    first = read(ROBOTS/'paired_rates.csv')
    rep = read(ROBOTS/'replication.csv')
    data = {'market':read(ROOT/'market/companies.csv'),
            'battery':read(ROOT/'experiments/battery/errors.csv'),
            'robots':{'simpler':prepare([dict(group=r['robot'],task=r['task'],policy=r['policy'],
                                              real=float(r['real']),sim=float(r['sim'])) for r in first])}}
    for key in ['simfoundry','polaris']:
        data['robots'][key] = prepare([dict(group=r['group'],task=r['task'],policy=r['policy'],
                                           real=int(r['real_pct'])/100,sim=int(r[key+'_pct'])/100) for r in rep])
    html = (HERE/'template.html').read_text(encoding='utf-8')
    for label, path in [('UI','ui.js'),('ENGINE','engine.js')]:
        html=html.replace('@@'+label+'@@',(HERE/path).read_text(encoding='utf-8'))
    encoded = json.dumps(data,separators=(',',':'),ensure_ascii=False).replace('<',r'\u003c')
    html=html.replace('@@DATA@@',encoded)
    html=html.replace('@@LICENSE@@',escape((ROBOTS/'SIMPLER-LICENSE.txt').read_text()))
    (HERE/'Duniya.html').write_text(html,encoding='utf-8')
    # GitHub Pages publishes only this directory from main.
    pages = ROOT / 'docs'
    pages.mkdir(exist_ok=True)
    (pages / 'index.html').write_bytes((HERE / 'Duniya.html').read_bytes())
    (pages / '.nojekyll').touch()
    for name, fields in [('predictions','group task policy sim baseline'),('outcomes','group task policy real')]:
        with (HERE/(name+'.csv')).open('w',newline='') as f:
            writer=csv.DictWriter(f,fields.split(),extrasaction='ignore',lineterminator='\n')
            writer.writeheader()
            writer.writerows(data['robots']['simpler'])


if __name__=='__main__':
    build()
