"""Sensitivity model for a hypothetical battery simulation library. USD per year.

All inputs are illustrative, not estimates of any company's actual finances.
No external dependencies. Run: python3 economics.py --help
"""
import argparse
from math import ceil
from decimal import Decimal as D


def margin(accounts, price, variable, additions, lab):
    """Share of annual sales left after serving accounts and updating the catalog."""
    revenue = accounts * price
    return (revenue - accounts * variable - additions * lab) / revenue


def required_accounts(price, variable, additions, lab, target):
    """Smallest integer count that meets target margin, or None if unattainable."""
    cushion = price * (1 - target) - variable
    return ceil(additions * lab / cushion) if cushion > 0 else None


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--price', type=D, default=D(20000), help='annual price per account')
    parser.add_argument('--variable', type=D, default=D(4000), help='support and compute per account')
    parser.add_argument('--additions', type=int, default=12, help='new models per year')
    parser.add_argument('--lab', type=D, default=D(25000), help='cost to measure and validate each model')
    parser.add_argument('--target', type=D, default=D('0.60'), help='target margin as a fraction')
    parser.add_argument('--accounts', type=int, nargs='+', default=[25, 50, 75, 100])
    args = parser.parse_args()
    if any(not x.is_finite() for x in [args.price, args.lab, args.target, args.variable]):
        parser.error('All amounts must be finite.')
    if min(args.price, args.lab, args.additions, *args.accounts) <= 0 or args.variable < 0:
        parser.error('Counts, lab cost and price must be positive. Variable costs cannot be negative.')
    if not 0 <= args.target < 1:
        parser.error('Use a fractional target in [0,1).')
    print('Hypothetical annual economics, USD')
    print(f'Fee per account ${args.price:,.0f} | Delivery ${args.variable:,.0f} | Cost per model ${args.lab:,.0f}')
    for count in [args.additions, args.additions * 2]:
        need = required_accounts(args.price, args.variable, count, args.lab, args.target)
        print(f'\n{count} new models | Lab spend ${count * args.lab:,.0f}')
        print(f'Accounts for {args.target:.1%} margin: {need if need is not None else "unattainable"}')
        print('Accounts     Annual sales   Contribution    Margin')
        for n in args.accounts:
            m = margin(n, args.price, args.variable, count, args.lab)
            contribution = n * (args.price - args.variable) - count * args.lab
            print(f'{n:8d} {n*args.price:16,.0f} {contribution:14,.0f} {m:9.1%}')


if __name__ == '__main__':
    run()
