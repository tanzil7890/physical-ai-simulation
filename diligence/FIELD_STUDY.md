# From a simulation result to an investment decision

**Working view.** I would meet About:Energy first. Its [PULSAR HRI case](https://www.aboutenergy.io/post/pulsar-hri-robotics-battery-the-voltt) gives us a prediction to follow from cell selection into hardware. I would use a comparable cell from Batemo to test whether the customer needed that specific supplier. I would hold off on a stronger conclusion until a buyer can show a repeated purchase and a decision that changed.

The independent robotics calculation and [local comparison tool](../duniya/README.md) are complete. Interviews and the commercial comparison remain proposals. The kit contains no buyer interviews, vendor predictions, private traces or original lab tests.

## The first 30 days

| Timing | Action | Output and stop condition |
| --- | --- | --- |
| Days 1–5 · [scored](../experiments/robots/README.md) | Set a two-candidate budget in advance for a second robotics dataset. Require paired results for the same tasks and policies on physical hardware. | Commit the selection rule before scoring. Report every eligible task, including ties and misses. If no data qualifies, document what is missing. |
| Days 6–12 | Aim for six conversations with two battery designers, two test lab leads and two people who sign off on software budgets. Include a team that stopped buying simulation. | Write up the last actual decision for each team. Separate invoices from estimates and released capacity from cash savings. |
| Days 13–20 | Seek permission to compare a current customer method with two models of the same cell using one previously unseen duty cycle. | Publish the protocol below. If access is unavailable, publish a data request. Never score a missing prediction as a loss. |
| Days 21–30 | Write a one-page investment update and a dated prediction log. | State whom to meet, the strongest counterexample, the next document needed and what would reverse the recommendation. Mark any open work as pending. |

## Questions for the buyer

1. Walk me through your last design review. Which candidate would you have built before the simulation? Which one did you build?
2. Can you show the actual test booking that changed? Was that test canceled, shortened, deferred or run again for certification?
3. What did you already know from older designs, supplier charts or a spreadsheet? Would that have led to the same choice?
4. Which setup took longer than expected? Who had to prepare the input data and tune the model?
5. What did the next project reuse? What would have stopped working if you had canceled the license?
6. Which line item paid for the renewal? Did the supplier, your team or a third party retain rights to reuse measurements?

Log answers in [buyer_log.csv](./buyer_log.csv). Copy this blank template outside the repository. Keep individual records private and publish approved aggregates only. Count independent buying organizations separately from interviewees.

## Proposed comparison on a Molicel P45B

[About:Energy](https://voltt.aboutenergy.io/cell-library/Molicel_INR-21700-P45B) and [Batemo](https://www.batemo.com/products/batemo-cell-explorer/molicel-inr21700-p45b/) both list this cell. Catalog overlap alone tells us nothing about which model works better.

**Decision.** Would the team keep a candidate in its next engineering review under its existing voltage limits? A single cell study concerns one operating profile. It cannot establish a best battery, a safe operating envelope or the accuracy of a complete pack.

**Freeze the comparison.** Agree with a qualified lab on a customer-approved historical trace held out of tuning. Record cell revision, age, state of charge, ambient and initial temperature, time grid, load profile, measurement tolerance and the engineering team’s existing evaluation rules. Confirm model versions, past exposure to the trace and publication rights. Use comparable inputs for all participants.

**Collect predictions.** Obtain timestamped predictions from each supplier and the customer’s incumbent method before disclosing the measured result. Record preparation time, compute cost, expert time and manual tuning. If commercial access fails, compare an independently parameterized open model with the incumbent, and label the comparison appropriately.

**Score.** First report cases where a model clears a candidate that measurements would reject. Next report false rejections, peak voltage error, timing of excursions, out-of-scope cases and engineering hours. Apply the same measurement uncertainty band to every method and show borderline cases separately. Keep the full measured evidence with the authorized team. Required safety and compliance checks remain in place.

**Measure value.** Count only verified, avoidable expenses. Report lab hours reassigned, engineering effort and calendar time separately. Deduct licenses, compute, integration, maintenance and any repeat testing before estimating net benefit. A salary equivalent for idle time is a capacity estimate.

## The next investment decision

| Evidence | What would strengthen the case | What would weaken it |
| --- | --- | --- |
| Technical advantage | An incumbent would have made a costly wrong choice and a locked prediction changes it | A historical lookup reaches the same decision or setup consumes the time saved |
| Repeatability | A second team can use the same validated measurements within its existing license terms | New customer work needs exclusive data and substantial unpaid tuning |
| Pricing power | A buyer pays again for the next development stage and can document why | A one-time purchase answers the entire question |
| Business quality | Incremental supplier-funded testing cost per paid account falls as the catalog grows | Extra work uses most of the license contribution even at larger scale |

Track these in [predictions.csv](./predictions.csv). Preserve the original wording when follow-up evidence arrives. A missing response should stay unknown.

## Test the Duniya prototype

Begin with the [offline prototype](../duniya/README.md) and observe what the buyer actually uses. Let a team import a table of simulation scores and a separate table of hardware results. Before revealing outcomes, lock a shortlist and an incumbent rule. Show the disagreements, which candidate the team would have missed, and the cost of resolving each disagreement on hardware. Keep an exportable record of the decision.

Try it on the second release with the same team. If they come back with new results and ask to make it part of a release review, build the integration they use. If the tool only generates a one-time chart, keep it as a research utility. Treat battery decisions as a separate study with their own scoring rules.
