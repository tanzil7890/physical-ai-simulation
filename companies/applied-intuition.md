# Applied Intuition | The value of a regression test that survives a release

**Use as the reference for recurring demand.** When evaluating a young autonomy company, ask for the last software release that one of its tests blocked. That tells us where the budget sits and why the customer keeps paying.

## What carries over from cars to construction

In the [May Mobility account](https://www.appliedintuition.com/case-studies/may-mobility), engineers search vehicle logs for unusual events, replay them in Log Sim and use Cloud Engine to detect regressions. New behavior can be tried against stored situations in Object Sim. A customer that replaces the tool must preserve the meaning of old tests as well as the files.

[The Caterpillar announcement](https://www.appliedintuition.com/press-releases/caterpillar) discusses off-road tasks including pedestrian detection and pallet handling. The shared part is the process of turning incidents into tests. Terrain, sensing and machine dynamics all require new work. A collaboration alone does not establish how much transferred, whether an enduring contract followed or what the customer saved.

[The Series F announcement](https://www.appliedintuition.com/press-releases/series-f) describes $600m in financing and a tender offer at a $15bn valuation. I would avoid treating the full amount as fresh operating cash or assigning the entire valuation to simulation. The company also sells vehicle software and autonomy products.

## A practical switching-cost test

Ask an engineering lead to take ten failure cases from a release six months ago and rerun them after a sensor or software upgrade. Record which cases can still reproduce the same failure, how many need repair and how many affect the decision to deploy. Compare against [Foretellix](https://www.foretellix.com/foretify-generate/) or a small internal replay stack.

Hypothetically, preserving 1,000 tests that each cost two hours to rebuild saves 2,000 engineering hours once. At $100 per hour that creates a $200,000 migration hurdle. A replacement that can import 90% of the tests cuts the same hurdle to $20,000. Neither number is annual recurring value. The ongoing case depends on detecting new regressions cheaply.

**What I would fund next.** A focused team that can turn a rare, costly field incident into a trustworthy test for a class of machines poorly served by general tools. Ask for repeat use by a second operator, permission to transfer lessons across fleets, and a cost per reproduced incident that falls over time. If the team earns a one-time integration fee each time a machine changes, I would pass on a software-scale thesis.

---

[Compare the five cases](README.md) · [Market map](../market/README.md) · [Evidence and limits](../README.md#evidence-and-limits)
