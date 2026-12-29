"""Exploratory extension after inspecting results. Keep both lists where they differ."""
import csv
from pathlib import Path
from decimal import Decimal as D

BASE = Path(__file__).resolve().parent/'results'


def collect():
    with (BASE/'two_picks.csv').open() as f:
        rows = list(csv.DictReader(f))
    def index(source, method):
        return {(r['robot'],r['task']):r for r in rows
                if r['study']==source and r['method']==method}
    for source in ['simpler','simfoundry','polaris']:
        sim=index(source,'sim')
        history=index('simpler' if source=='simpler' else 'replication','history')
        assert sim.keys()==history.keys()
        for task, r in sim.items():
            h=history[task]
            combined=sorted(set(r['shortlist'].split('|')+h['shortlist'].split('|')))
            yield [source,*task,'|'.join(combined),len(combined),
                   int(r["retained"]) or int(h['retained']),
                   min(D(r['gap_pp']),D(h['gap_pp']))]


if __name__=='__main__':
    results=list(collect())
    with (BASE/'union.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('source group task candidates slots retained gap_pp'.split())
        w.writerows(results)
    for s in ['simpler','simfoundry','polaris']:
        sub=[r for r in results if r[0]==s]
        print(s, sum(r[4] for r in sub),'slots,',sum(r[5] for r in sub),'hits')
