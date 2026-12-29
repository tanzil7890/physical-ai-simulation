"""Compare retrospective shortlists using published success rates and run
a separate hypothetical model of recurring testing costs. Standard library.
"""
import argparse
import csv
from decimal import Decimal as D
from math import ceil
from pathlib import Path
from statistics import mean

HOME = Path(__file__).resolve().parent
SOURCE = "https://github.com/simpler-env/SimplerEnv/blob/eddb5690749a1e34267807c0f7b5eede323918d7/simpler_env/utils/metrics.py"


def read_rates(path=HOME / 'paired_rates.csv'):
    dataset = {}
    with path.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            values = (D(row['sim']), D(row['real']))
            task = row['robot'], row['task']
            block = dataset.setdefault(task, {})
            policy = row['policy']
            if policy in block or not all(0 <= rate <= 1 for rate in values):
                raise ValueError(row)
            block[policy] = values
    return dataset


def candidates(dataset, task, k, method):
    """Choose by simulation only, or using OTHER tasks on the same robot."""
    block = dataset[task]
    training = [v for t, v in dataset.items() if t[0] == task[0] and t != task]
    if not training or any(v.keys() != block.keys() for v in training):
        raise ValueError("The history baseline needs matching policies for other tasks.")
    if method == 'sim':
        scores = {p: block[p][0] for p in block}
    elif method == 'history':
        scores = {p: mean(v[p][1] for v in training) for p in block}
    else:
        raise ValueError(method)
    if not 1 <= k <= len(block):
        raise ValueError(k)
    return sorted(scores, key=lambda p: (-scores[p], p))[:k]


def evaluate(dataset, k, method):
    for task, block in dataset.items():
        selected = candidates(dataset, task, k, method)
        best = max(v[1] for v in block.values())
        kept = max(block[p][1] for p in selected)
        yield dict(robot=task[0], task=task[1], method=method, k=k,
                   shortlist='|'.join(selected), retained=int(best == kept),
                   best_full=best, best_kept=kept, gap_pp=100 * (best - kept))


def summarize(rows):
    return dict(tasks=len(rows), slots=sum(row['k'] for row in rows),
                retained=sum(row['retained'] for row in rows),
                mean_gap_pp=mean(row['gap_pp'] for row in rows).quantize(D('.01')),
                worst_gap_pp=max(row['gap_pp'] for row in rows).quantize(D('.1')))


def needed(custom_per_100, fee=20000, delivery=4000, base=12,
           per_model=25000, goal=D('0.6')):
    """Illustrative annual budget. Fractional additions are expected costs."""
    available = fee * (1 - goal) - delivery - per_model * D(custom_per_100) / 100
    return ceil(base * per_model / available) if available > 0 else None


def save_csv(file, rows):
    with file.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', type=Path, help='write CSV results into this directory')
    args = parser.parse_args()
    dataset = read_rates()
    details, totals = [], []
    for k in (1, 2, 3):
        for method in ('sim', 'history'):
            results = list(evaluate(dataset, k, method))
            details.extend(results)
            rec = dict(method=method, k=k, **summarize(results))
            totals.append(rec)
            print(rec)
    print('Lab cost scenario, required accounts for 60% margin')
    costs = []
    for c in (0, 4, 8, 12, 15, 16, 20):
        n = needed(c)
        row = dict(annual_extra_models_per_100_accounts=c,
                   paid_accounts_required=n if n is not None else 'unreachable')
        print(row)
        costs.append(row)
    if args.export:
        args.export.mkdir(exist_ok=True, parents=True)
        save_csv(args.export/'decisions.csv', details)
        save_csv(args.export/'shortlist_summary.csv', totals)
        save_csv(args.export/'catalog_sensitivity.csv', costs)


if __name__ == '__main__':
    main()
