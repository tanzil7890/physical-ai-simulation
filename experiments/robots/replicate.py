"""Use both simulation columns from SimFoundry Appendix G on matched tasks."""
from decimal import Decimal as D
import csv
import itertools
import statistics
from study import evaluate, summarize, save_csv, read_rates, HOME


def paired(column):
    out = {}
    with (HOME/'replication.csv').open() as f:
        for r in csv.DictReader(f):
            task = r['group'], r['task']
            block = out.setdefault(task, {})
            if r['policy'] in block:
                raise ValueError('duplicate')
            block[r['policy']] = (D(r[column])/100,D(r['real_pct'])/100)
    return out


def boundary(dataset, k=2):
    # Best and worst possible mean loss when arbitrary names resolve a simulator tie.
    lower, upper = [], []
    for block in dataset.values():
        cutoff = sorted([s for s,r in block.values()],reverse=True)[k-1]
        certain = [r for s,r in block.values() if s>cutoff]
        tied = [r for s,r in block.values() if s==cutoff]
        best = max(r for s,r in block.values())
        gaps = [(best-max([*certain,*others]))*100 for others in
                itertools.combinations(tied,k-len(certain))]
        lower.append(min(gaps))
        upper.append(max(gaps))
    return [round(statistics.mean(arr),2) for arr in [lower,upper]]


def run():
    output, tables = [], []
    for source, method, d in [('simpler','sim',read_rates()),('simpler','history',read_rates()),
                              ('simfoundry','sim',paired('simfoundry_pct')),
                              ('polaris','sim',paired('polaris_pct')),
                              ('replication','history',paired('simfoundry_pct'))]:
        rows = list(evaluate(d,2,method))
        for row in rows:
            output.append({'study':source,**row})
        lo, hi = boundary(d) if method=='sim' else ('','')
        tables.append({'study':source, 'method':method, **summarize(rows),
                       'optimistic_sim_tie_pp':lo, 'pessimistic_sim_tie_pp':hi})
    save_csv(HOME/'results'/'two_picks.csv',output)
    save_csv(HOME/'results'/'comparison.csv',tables)


if __name__ == '__main__':
    run()
