"""Reduce 16 original Voicila et al. CSVs into prefixes and held-out targets."""
from pathlib import Path
import argparse
import csv
import math

HOME = Path(__file__).resolve().parent
BASE = 'https://raw.githubusercontent.com/BulyK47/battery-datasets/ec8f3f3bc0898bb440432cb11a434250d6bcbb0c/ocv-relaxation-24h/csv/'
CELLS = ('apr', 'ar', 'au', 'bse', 'lg', 'li', 'oem', 'sg')


def reduce_files(folder, download=False):
    series = {}
    for direction in ('charge', 'discharge'):
        for cell in CELLS:
            key = f'ocv_relaxation_24h__24h_{direction}_{cell}.csv'
            f = folder / key
            if download and not f.exists():
                import urllib.request
                folder.mkdir(parents=True, exist_ok=True)
                with urllib.request.urlopen(BASE + key, timeout=30) as response:
                    f.write_bytes(response.read())
            with f.open(encoding='utf-8-sig', newline='') as fp:
                head, *rows = csv.reader(fp)
            rows = [r for r in rows if r]
            if len(rows) != 1441:
                raise ValueError(key)
            for minute, row in enumerate(rows):
                if len(row) != len(head) or not math.isclose(float(row[0])*60, minute, abs_tol=1e-6):
                    raise ValueError((key,minute))
            for i, col in enumerate(head[1:], 1):
                soc = int(col.split('_')[-1].split('-')[0])
                name = f'{cell}_{direction}_{soc}'
                values = [float(row[i]) for row in rows]
                if name in series or not all(map(math.isfinite, values)):
                    raise ValueError(name)
                series[name] = values
    if len(series) != 30:
        raise ValueError('Expected 30 traces')
    return series


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('folder', type=Path)
    cli.add_argument('--download', action='store_true')
    args = cli.parse_args()
    data = reduce_files(args.folder, args.download)
    with (HOME/'ocv.csv').open('w',newline='') as fp:
        w = csv.writer(fp,lineterminator='\n')
        w.writerow(['minute',*data])
        for t in [*range(241),1440]:
            w.writerow([t, *(v[t] for v in data.values())])
