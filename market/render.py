from pathlib import Path
from itertools import groupby
import csv

HOME = Path(__file__).resolve().parent


def render():
    with (HOME/'companies.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert len(set(r['company'] for r in rows)) == len(rows) == 40
    out = ['# 40 companies across eight markets', '',
           'Who gets paid when simulation changes a decision? The map follows the likely budget holder from selecting cells through operating factories. It includes buyers, tools and incumbents as comparables. The five [investment notes](../companies/README.md) are the diligence shortlist.', '',
           'Each name links to a first-party or partner source for the product or example. The remaining analysis is a set of hypotheses. A listing establishes availability. A reported deployment is stronger evidence, though neither establishes revenue or retention. Missing commercial numbers stay unknown. These are selected examples, not a market-size estimate.', '',
           '[Full CSV](companies.csv) includes buyer, possible revenue model, alternative, risk and a question for each company. Sources reviewed December 2026.', '']
    for sector, companies in groupby(rows,key=lambda x:x['sector']):
        out += ['## '+sector,'','Company | Public evidence | Potential advantage | Question for a buyer',
                '---|---|---|---']
        for r in companies:
            out.append('[{company}]({source}) | {public_evidence} | {possible_advantage} | {next_question}'.format(**r))
        out.append('')
    (HOME/'README.md').write_text('\n'.join(out),encoding='utf-8')


if __name__=='__main__':
    render()
