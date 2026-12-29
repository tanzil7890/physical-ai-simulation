"""Generate the two-panel decision graphic on the repository front page."""
from pathlib import Path
from csv import DictReader
from html import escape

folder=Path(__file__).resolve().parent


def label(x,y,string,size=16,color='#16383d',weight=400,anchor='start'):
    return f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(string)}</text>'


def bar(x,y,end,value,color):
    return f'<rect x="{x}" y="{y}" width="{end}" height="13" rx="3" fill="#e3e9e4"/><rect x="{x}" y="{y}" width="{value:.2f}" height="13" rx="3" fill="{color}"/>'


def read(name):
    with (folder.parent/'experiments'/name).open() as f:
        return list(DictReader(f))


def render():
    robots=read('robots/results/comparison.csv')
    cells=read('battery/summary.csv')
    ink,accent,muted,bronze='#123338','#087766','#466163','#94622e'
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="366" viewBox="0 0 980 366">',
         '<title>When does a better prediction change a decision?</title>',
         '<rect width="980" height="366" rx="12" fill="#f8f8f2"/>',
         '<path d="M486 28V334" stroke="#c8d3cf"/>',
         label(28,38,'01   /   ROBOTICS',13,accent,700),label(514,38,'02   /   BATTERY FORECASTS',13,accent,700),
         label(28,75,'Best policy kept with two picks',24,ink,700),
         label(514,75,'Within 10 mV after one hour',24,ink,700),
         label(28,101,'Share of tasks retaining a hardware winner',16,muted),
         label(514,101,'Share of traces close to the 24-hour reading',16,muted)]
    for j,(title,idx) in enumerate([('SIMPLER',0),('History',1),('SimFoundry',2),('History',4)]):
        y=142+36*j+(12 if j>1 else 0)
        row=robots[idx]
        n,d=int(row['retained']),int(row['tasks'])
        svg.extend([label(28,y,title,17),bar(160,y-13,225,225*n/d,accent if j%2==0 else bronze),label(452,y,f'{n} / {d}',17,ink,600,'end')])
    for j,title in enumerate(['Last reading','Two exponentials','Log time']):
        y=142+42*j
        n=int(cells[j]['within_10mv'])
        svg.extend([label(514,y,title,17),bar(667,y-13,194,194*n/30,accent if j else bronze),label(951,y,f'{n} / 30',17,ink,600,'end')])
    for x,y,t in [(28,307,'On the second dataset, history alone kept'),(28,330,'a hardware winner on every task.'),
                  (514,307,'The exponential fit lowered mean error but'),(514,330,'missed the tolerance on seven more traces.')]:
        svg.append(label(x,y,t,17,muted))
    svg.append('</svg>')
    (folder/'decisions.svg').write_text('\n'.join(svg)+'\n')


if __name__=='__main__':
    render()
