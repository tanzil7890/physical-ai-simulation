# Simulation infrastructure for physical AI

**Which hardware tests can we skip, and who gets paid when we do?**

Mohammad Tanzil Idrisi · Independent investment research · December 2026

[**Open the live Duniya demo ↗**](https://tanzil7890.github.io/physical-ai-simulation/) · [Two-page investment memo](Physical_AI_Simulation_Memo.pdf) · [Five company notes](companies/README.md) · [Market map](market/README.md) · [Original sources](ORIGINAL.md#sources)

I would start with **[About:Energy](companies/about-energy.md)**. A robotics team used the company’s battery models to choose a cell and took the winning model into detailed design. That second use is the interesting part. If the engineer comes back after the first physical test and pays again, a one-time cell search could become a recurring software purchase. I would ask for the original prediction, the measured result and the renewal decision for the same project.

I tested two assumptions behind the broader thesis. In one comparison a simulator chose better candidates than a simple rule. In the next, the simple rule matched it. In a separate battery experiment, improving average accuracy led to fewer forecasts that met a fixed tolerance. **Before paying for fidelity, find the expensive decision it changes.**

![Hardware policy retention and 24-hour battery forecasts. Simulation led history 8 to 7 on SIMPLER and tied it 7 to 7 in the follow-up. The one-hour exponential model kept nine out of 30 traces within 10 mV versus 16 for a simple baseline.](figures/decisions.svg)

## What I would do with an hour

| Time | Read or run | Question |
| --- | --- | --- |
| 5 min | [Memo](Physical_AI_Simulation_Memo.pdf) and [investment calls](companies/README.md) | Which company merits the first meeting? |
| 10 min | [Duniya](https://tanzil7890.github.io/physical-ai-simulation/) with the built-in sample | Which real candidate would your shortlist miss? |
| 15 min | [Robot results](experiments/robots/README.md) and [battery study](experiments/battery/README.md) | Does the new method beat what the buyer already knows? |
| 10 min | [Lab economics](experiments/finance/README.md) | Who funds the measurement required by the next customer? |
| 20 min | [Market map](market/README.md) and [field study](diligence/FIELD_STUDY.md) | Which buyer could disprove the case? |

## Three findings

### 1. A simulator can be accurate and still add little to the shortlist

In [SIMPLER](https://arxiv.org/abs/2405.05941), shortlisting two policies per task kept a best observed hardware result on eight of nine tasks. Ranking policies by their physical outcomes on other tasks kept seven. Combining both lists used 22 of 42 policy–task slots and kept all nine winners. That last rule is exploratory.

I then [recorded a two-pick comparison](https://github.com/tanzil7890/physical-ai-simulation/commit/159248b9b3698517050e9be471a7b46b6e43ce9e) before scoring another study. On [SimFoundry’s paired tables](https://arxiv.org/html/2606.28276v3), history and SimFoundry each kept a winner on all seven tasks. The paper’s PolaRiS setup kept four with the specified tie rule. Adding simulation to history used more slots without improving coverage. All three comparisons share the same seven hardware outcomes. [View every selection](experiments/robots/results/two_picks.csv).

### 2. The threshold can reverse the model choice

Using [30 published resting-voltage traces](https://doi.org/10.21227/651q-8v82), I ran 270 forecasts covering three methods and three waiting periods. At one hour, two exponentials cut mean absolute error from 49.12 to 44.60 mV. Only 9 of 30 predictions landed within 10 mV of the 24-hour reading, versus 16 for simply keeping the last observation. At four hours the fitted curve cleared that band on 22 traces. A useful next result would identify the remaining eight misses **before** the lab stops measuring. [Inspect errors](experiments/battery/errors.csv).

### 3. A good library can still be a difficult business

Under [illustrative assumptions](experiments/finance/README.md), a $20,000 annual license and $300,000 planned lab budget need 75 paid accounts for a 60% contribution margin. If each hundred active customers require eight additional $25,000 models a year, funded by the supplier, the threshold doubles to 150. At sixteen extras it becomes unreachable. Ask how many customers used a second buyer’s measurements, who paid the first time and who retained reuse rights. [Explore 63 scenarios](experiments/finance/sensitivity.csv).

## Companies to study

| Company | Investment call | What would change it |
| --- | --- | --- |
| [About:Energy](companies/about-energy.md) | First diligence call | Paid reuse after the chosen cell reaches hardware |
| [Batemo](companies/batemo.md) | Compare on the same cell | Free lookups converting into repeat licenses |
| [Lightwheel](companies/lightwheel.md) | Seek a two-release trial | Lower recalibration effort with a different gripper |
| [PhysicsX](companies/physicsx.md) | Study scaling costs | Fewer new solver runs to enter a second domain |
| [Applied Intuition](companies/applied-intuition.md) | Benchmark repeat demand | Cost of carrying test cases to another vehicle class |

[40 companies across eight markets](market/companies.csv) · [Tracked hypotheses](diligence/predictions.csv) · [Buyer interview queue](diligence/OUTREACH.md)

## Run the research

[Launch Duniya in your browser](https://tanzil7890.github.io/physical-ai-simulation/) and open **Your data**. Select **Use sample data without downloading files**, then **Lock picks** and **Score run**. With two picks per task, simulation keeps the best observed hardware policy on eight of nine tasks. The baseline keeps it on seven.

You can also [compare your own CSVs](duniya/README.md), export the results, or [download the offline app](https://github.com/tanzil7890/physical-ai-simulation/raw/refs/heads/main/duniya/Duniya.html). Duniya processes files in your browser. The app sends no uploaded data to a server.

Use Python 3.10+ and Node.js 18+ to reproduce the repository offline. No package installation is required.

```sh
python3 -B verify.py
python3 economics.py --price 15000 --target 0.60
```

The verification script builds a temporary copy, reruns the experiments, compares generated artifacts byte for byte and checks internal file links. With Chrome installed, run `python3 duniya/browser_check.py` to exercise the app at two viewport sizes. [Methods and rules](experiments/PROTOCOL.md) · [Original memo companion](ORIGINAL.md)

## Evidence and limits

- **Measured by others.** Robotics results come from published aggregate success rates. Battery readings come from a public university dataset. The project adds new selection comparisons, model fitting, sensitivity tests and a local decision tool. We have no new robot trials, bench measurements or verified cost savings.
- **Company evidence.** Named case studies are supplier or partner accounts. The market map labels buyer and revenue assumptions. No private financial data or customer interviews are included.
- **Open questions.** The [P45B vendor comparison](diligence/FIELD_STUDY.md) requires comparable, authorized predictions and held-out measurements. The open battery test concerns resting voltage on other cells. It cannot assess pack safety or rank those vendors.
- **Attribution.** [SIMPLER license](experiments/robots/SIMPLER-LICENSE.txt) · [Robot table provenance](experiments/robots/README.md#data-and-audit) · [Battery attribution and CC BY 4.0 terms](experiments/battery/README.md#data-rights-and-reproduction).
