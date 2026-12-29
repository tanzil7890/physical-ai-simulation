# Can a lab sell the same test twice?

The original [economics model](../../economics.py) doubles the annual catalog budget to show what happens when the lab gets busier. This extension asks whether the next hundred accounts themselves create extra experiments. The distinction matters. Adding customers can pay for a fixed catalog. Adding customers cannot fix an inadequate contribution per customer.

**All inputs are hypothetical.** Price is $20,000 per active full-year account, delivery $4,000, planned work 12 models at $25,000 each, target contribution 60% of license revenue. Every additional supplier-funded model per hundred accounts consumes $250 of the $4,000 available per account for lab work. Reimbursement is treated as an offset to incremental cost. This measure excludes overhead, acquisition cost, taxes, previous R&D and any services margin.

| Extra models per 100 active accounts annually | Supplier covers all | Customer covers half | Customer covers all extra cost |
| ---: | ---: | ---: | ---: |
| 0 | 75 | 75 | 75 |
| 4 | 100 | 86 | 75 |
| 8 | 150 | 100 | 75 |
| 12 | 300 | 120 | 75 |
| 16 | Unreachable | 150 | 75 |
| 20 | Unreachable | 200 | 75 |

Each cell is the minimum whole account count for the target. Divide the $300,000 planned cost by remaining per-account capacity and round up. At zero remaining capacity, a fixed catalog expense always leaves the realized contribution below 60%. With a $15,000 license, the same constraint arrives at eight unfunded extras per hundred. See [63 scenarios](sensitivity.csv).

**What to collect next.** Split out unique models from duplicates, reusable measurements from exclusive work and calendar-year lab expenses from work that retains economic value for several years. Reimbursement can protect today’s margin while exclusivity undermines future sales. Measure repeat use directly, by the number of distinct paying customers per model over its lifetime.

A buyer also needs to recapture the time saved. For an illustrative two projects saving 16 days each at $750 per day, an annual $20,000 license needs 26.67 productive days to break even. Add $4,000 of implementation and all 32 days must be productive. The [Elfa analysis](../../companies/about-energy.md) distinguishes reported time from estimated cash benefit.
