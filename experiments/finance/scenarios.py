"""Illustrative annual contribution economics with net lab costs."""
import csv
from decimal import Decimal as D
from math import ceil
from pathlib import Path

HOME = Path(__file__).resolve().parent


def hurdle(price=20000, extra=8, reimbursement=0, delivery=4000, lab=25000,
           base=12, target=D(".60")):
    """Reimbursement offsets extra lab spend. Denominator is license revenue."""
    if min(price,lab,base)<=0 or min(extra,delivery)<0 or not 0<=target<1 or not 0<=reimbursement<=1:
        raise ValueError('Invalid commercial assumption')
    variable = D(extra)*lab*(1-D(str(reimbursement)))/100
    room = D(price)*(1-D(str(target))) - delivery - variable
    return variable, room, ceil(D(lab)*base/room) if room>0 else None


def run():
    with (HOME/'sensitivity.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('license_usd extra_per_100 reimbursed_fraction net_lab_per_account_usd room_usd customers_for_60pct'.split())
        for price in (15000,20000,30000):
            for extra in (0,4,8,12,15,16,20):
                for paid in (0,.5,1):
                    lab,room,accounts = hurdle(price,extra,paid)
                    out.writerow([price,extra,paid,lab,room,accounts or 'unreachable'])


if __name__=='__main__':
    run()
