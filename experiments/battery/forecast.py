"""Fit the prespecified curve families without looking at the endpoint."""
from math import exp, log1p
from statistics import mean
from pathlib import Path
import csv

HOME = Path(__file__).resolve().parent
CUTS = (60, 120, 240)


def fit(prefix):
    # Center regressors to solve the two-variable least squares normal equations.
    def center(xs):
        avg = mean(xs)
        return [x - avg for x in xs], avg

    def dot(xs, ys):
        return sum(x*y for x, y in zip(xs, ys))

    ts = range(len(prefix))
    v, vbar = center(prefix)
    x, xb = center([exp(-t/10) for t in ts])
    y, yb = center([exp(-t/180) for t in ts])
    z, zb = center([log1p(t) for t in ts])
    xx, xy, yy = dot(x, x), dot(x, y), dot(y, y)
    xv, yv = dot(x, v), dot(y, v)
    det = xx * yy - xy * xy
    a, b = (xv * yy - xy * yv)/det, (xx * yv - xy * xv)/det
    return {'hold': prefix[-1],
            'two_exp': vbar + a*(exp(-1440/10)-xb) + b*(exp(-1440/180)-yb),
            'log': vbar + dot(z, v)/dot(z, z)*(log1p(1440)-zb)}


def read():
    with (HOME/'ocv.csv').open() as f:
        reader = csv.DictReader(f)
        table = list(reader)
    if [int(row['minute']) for row in table] != [*range(241),1440]:
        raise ValueError('Bad minute grid')
    return {key: [float(row[key]) for row in table] for key in reader.fieldnames[1:]}


def run(data):
    details, summary = [], []
    for cut in CUTS:
        predictions = {key:fit(volts[:cut+1]) for key,volts in data.items()}
        for method in ['hold','two_exp','log']:
            groups, errors = {}, {}
            for key, pred in predictions.items():
                target = data[key][-1]
                err = round(1000*(pred[method]-target),8)
                groups.setdefault(key.split('_')[0],[]).append(abs(err))
                errors[key] = abs(err)
                details.append([cut,method,key,f'{pred[method]:.8f}',target,f'{err:.5f}'])
            summary.append([cut,method,len(errors),round(mean(errors.values()),3),
                            round(mean(map(mean,groups.values())),3),
                            sum(e<=10 for e in errors.values()),round(max(errors.values()),3),
                            max(errors,key=errors.get)])
    return summary, details


def write(name, header, rows):
    with (HOME/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([header.split(), *rows])


if __name__=='__main__':
    summary, rows = run(read())
    write('errors.csv','minutes method trace prediction_v target_v signed_error_mv',rows)
    write('summary.csv','minutes method n mae_mv equal_cell_mae_mv within_10mv worst_mv worst_trace',summary)
