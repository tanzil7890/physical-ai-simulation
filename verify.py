"""Rebuild every published output, then check invariants and relative links."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import re
import subprocess
import sys
import shutil

ROOT=Path(__file__).resolve().parent


def check(root):
    def run(folder, *args):
        subprocess.run([sys.executable,'-B',*args],cwd=root/folder,check=True)
    run('experiments/robots','-m','unittest','-q')
    run('experiments/robots','study.py','--export','results')
    run('experiments/robots','replicate.py')
    run('experiments/robots','union.py')
    run('experiments/battery','forecast.py')
    run('experiments/finance','scenarios.py')
    run('market','render.py')
    run('figures','render.py')
    run('duniya','build.py')
    subprocess.run(['node','duniya/test.js'],cwd=root,check=True)
    for md in root.rglob('*.md'):
        for href in re.findall(r'\]\(([^)]*)\)',md.read_text()):
            if not href.startswith(('http:', 'https:', '#')):
                assert (md.parent/href.split('#')[0]).is_file(),(md,href)
    for data in root.rglob('*.csv'):
        with data.open() as f:
            header,*rows=csv.reader(f)
        assert all(len(row)==len(header) for row in rows),data
    with (root/'experiments/battery/summary.csv').open() as f:
        by={(int(r['minutes']),r['method']):r for r in csv.DictReader(f)}
    assert len(by)==9
    assert by[(60,'two_exp')]['mae_mv']=='44.599'
    assert by[(60,'two_exp')]['within_10mv']=='9'
    assert by[(240,'two_exp')]['within_10mv']=='22'
    assert by[(60,'hold')]['within_10mv']=='16'
    assert len((root/'experiments/battery/errors.csv').read_text().splitlines())==271
    with (root/'market/companies.csv').open() as f:
        companies=list(csv.DictReader(f))
        assert len({r['sector'] for r in companies})==8
        assert all(r['source'].startswith('https://') and all(r.values()) for r in companies)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable validation')
    with TemporaryDirectory() as temp:
        tmp=Path(temp)/'test'
        shutil.copytree(ROOT,tmp,ignore=shutil.ignore_patterns('.git','__pycache__','.venv','node_modules','private'))
        check(tmp)
        for file in tmp.rglob('*'):
            if file.is_file():
                published=ROOT/file.relative_to(tmp)
                assert published.read_bytes()==file.read_bytes(),f'Stale output: {published}'
        print('Rebuilt CSVs, app, and market map with byte-for-byte parity. Local links pass.')
