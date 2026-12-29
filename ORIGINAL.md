# Simulation infrastructure for physical AI

[Back to the research project](README.md) · Original memo companion

**Mohammad Tanzil Idrisi** · Independent investment research · December 29, 2026

[**Read the two-page investment memo (PDF)**](./Physical_AI_Simulation_Memo.pdf) · [Market map](#market-map) · [Economics model](#economics-model) · [Sources](#sources)

When a robot slows a joint, its motor can send energy back into the battery. Which cells will take that pulse without tripping a voltage limit? A robotics team needs an answer before it has a complete robot to test.

I’d start with **About:Energy**. Its customer PULSAR HRI used simulations to choose a cell and carried the model into the robot’s design. The next piece of evidence I want is the first measured pack trace, expected in the first half of 2027 according to the [customer story](https://www.aboutenergy.io/post/pulsar-hri-robotics-battery-the-voltt). I’d compare it with the prediction the team made before seeing hardware.

The commercial question is whether customers pay again after they choose a cell. A library can spread testing costs across many users. A custom project with exclusive data rights may start from scratch every time.

## Market map

These nine companies illustrate four ways to sell simulation infrastructure. They span different stages. The questions in the last column are my hypotheses to test.

| Market | Companies | Question for a buyer |
| --- | --- | --- |
| Batteries | [About:Energy](https://docs.aboutenergy.io/get-started/what-is-the-voltt/) · [Batemo](https://www.batemo.com/better-batteries/models/batemo-cell-model/) | After selecting a cell, do you renew to size the pack or model aging? |
| Robotics | [Lightwheel](https://lightwheel.ai/media/simready) · [FieldAI](https://www.fieldai.com/news/fieldai-and-nvidia-omniverse-building-the-next-generation-of-industrial-ai) | After a gripper or site changes, how much of the prior simulation still works? |
| Autonomy | [Applied Intuition](https://www.appliedintuition.com/case-studies/may-mobility) · [Foretellix](https://www.foretellix.com/foretify-generate/) | Which road incidents have become permanent tests in your release process? |
| Engineering | [PhysicsX](https://www.physicsx.ai/resources/siemens-physicsx-collaborate-to-build-ai-based-deep-physics-simulation) · [Neural Concept](https://www.neuralconcept.com/) · [BeyondMath](https://beyondmath.com/) | Which designs can you reject before running a full solver or building a prototype? |

## A test for the first meeting

Two public catalogs list the Molicel P45B. That overlap is enough to design a comparison. It says little about the relative accuracy of the two products. I have not run this test.

1. Obtain a customer-approved load profile that neither supplier has used for tuning. Lock the starting conditions and the acceptable voltage range.
2. Ask each supplier to submit predictions before seeing matched bench measurements. Record peak errors, missed limit violations and false alarms. Compare with the team’s current method.
3. Ask whether the result changed the shortlist, what the customer still had to test and how long the next deployment took. A smaller average error matters most when it changes a decision.

## Economics model

The [Python model](./economics.py) uses only the standard library. All amounts below are **illustrative USD assumptions** for a hypothetical supplier. They are not reported prices, costs, customer counts or forecasts for any named company.

| Annual inputs | Base case | Higher lab workload |
| --- | ---: | ---: |
| Price per paying account | $20,000 | $20,000 |
| Support and compute per account | $4,000 | $4,000 |
| Cost to measure and validate a new model | $25,000 | $25,000 |
| New models per year | 12 | 24 |
| Annual catalog additions, cost | $300,000 | $600,000 |
| Paying accounts to cover modeled costs | 19 | 38 |
| Paying accounts for 60% contribution margin | 75 | 150 |

Annual contribution = accounts × (price − support and compute) − new models × lab cost.

Contribution margin divides that amount by annual license revenue. The model expenses new measurements in the year incurred and excludes prior research, sales, overhead, taxes and financing. It assumes a full year per account, no custom services and flat support costs per account. This is a sensitivity test, not an accounting gross margin or a company break-even forecast.

```sh
python3 economics.py
python3 economics.py --price 15000 --target 0.60 --accounts 50 100 150 200
```

At a $15,000 annual price, the base case needs **150** accounts to reach the same 60% margin. A 25% price cut doubles the required account count because the $4,000 delivery cost stays fixed.

**Buyer check.** Elfa’s reported 16 days of released capacity on one project would be worth $12,000 at an assumed $750 per day. Two comparable projects would clear a hypothetical $20,000 license only if the buyer could put more than five-sixths of that capacity to productive use. Idle lab time does not generate cash savings by itself.

**Scale check.** Reaching $100 million in annual recurring revenue takes 5,000 accounts at $20,000 or 1,000 at $100,000. These are arithmetic hurdles. I would need data on paid renewals, enterprise expansion and the number of qualified buyers before treating either as a plausible outcome.

## Sources

The numbers in the PDF correspond to the links below. Product details and customer results come from company publications. The comparisons, proposed tests and investment judgments are my own. The analysis uses public information as of December 29, 2026 and includes no private customer data.

1. [About:Energy · PULSAR HRI and the regenerative load test, December 8, 2026](https://www.aboutenergy.io/post/pulsar-hri-robotics-battery-the-voltt)
2. [About:Energy · Elfa’s cell selection process, November 24, 2026](https://www.aboutenergy.io/post/elfa-battery-cell-selection-one-week-the-voltt)
3. [About:Energy · The Voltt, validation methods and survey of 56 teams](https://docs.aboutenergy.io/get-started/what-is-the-voltt/)
4. [About:Energy · Simulation allowances and subscription terms](https://voltt.aboutenergy.io/subscription)
5. [Batemo · Molicel INR21700-P45B measurements and model errors](https://www.batemo.com/products/batemo-cell-explorer/molicel-inr21700-p45b/)
6. [About:Energy · Molicel P45B catalog entry](https://voltt.aboutenergy.io/cell-library/Molicel_INR-21700-P45B)
7. [Batemo · Library subscriptions, custom models and integrations](https://www.batemo.com/better-batteries/models/batemo-cell-model/)
8. [Batemo · AI-assisted simulation in MATLAB](https://www.batemo.com/ai-ready/)
9. [Lightwheel · SimReady measurement and validation process](https://lightwheel.ai/media/simready)
10. [FieldAI · Digital twins for industrial robotics](https://www.fieldai.com/news/fieldai-and-nvidia-omniverse-building-the-next-generation-of-industrial-ai)
11. [Applied Intuition · May Mobility’s regression tests](https://www.appliedintuition.com/case-studies/may-mobility)
12. [Foretellix · Foretify Generate and real-world log variants](https://www.foretellix.com/foretify-generate/)
13. [PhysicsX · Using Siemens simulation data to model aircraft performance](https://www.physicsx.ai/resources/siemens-physicsx-collaborate-to-build-ai-based-deep-physics-simulation)
14. [Neural Concept · AI-assisted engineering applications](https://www.neuralconcept.com/)
15. [BeyondMath · Physics models for engineering design](https://beyondmath.com/)
16. [Batemo · Free connector to measured cell data](https://www.batemo.com/ai-connector/)
17. [PyBaMM · Open-source battery simulation library](https://pybamm.org/)
