# Which two policies would you try on hardware?

The first dataset suggested a reason to buy simulation. The replication exposed a reason to ask for a better comparison.

| Source | Selection method | Candidate slots | Best hardware policy retained | Mean loss in percentage points | Worst loss |
| --- | --- | ---: | ---: | ---: | ---: |
| SIMPLER | Simulation | 18 of 42 | 8/9 | 0.14 | 1.3 |
| SIMPLER | Other tasks | 18 of 42 | 7/9 | 3.58 | 22.2 |
| SimFoundry G.1 | Simulation | 14 of 29 | 7/7 | 0.00 | 0.0 |
| SimFoundry G.2 | PolaRiS configuration | 14 of 29 | 4/7 | 8.00 | 28.0 |
| Shared G.1/G.2 hardware | Other tasks | 14 of 29 | 7/7 | 0.00 | 0.0 |

[Comparison](results/comparison.csv) · [Every two-pick decision](results/two_picks.csv) · [Original budget sweep](results/shortlist_summary.csv) · [Protocol](../PROTOCOL.md)

## What changed

**Initial case.** On Google Robot’s apple-in-drawer task, the best hardware result retained by simulation was 40.7% versus 18.5% for history. Even that stronger policy failed more than half the time. On the can task, history kept a 92% policy that the simulation shortlist missed, retaining at best 90.7%. Both methods kept all four WidowX winners. Picking two of three policies is a relatively generous budget.

**Replication.** The directional prediction of strictly lower mean loss from simulation failed. The same model family, pi0.5, was at least tied for best on all seven hardware tasks. That makes the history rule unusually strong. Both simulation columns in the replication come from the **same paper and hardware results**. Counting them as two independent replications would double count the evidence.

**Tie sensitivity.** All three PolaRiS scores are zero for the trash task. Alphabetical order drops the 48% hardware policy and keeps a 20% one. Resolving every simulator tie optimistically brings mean loss down from 8.00 to 3.43 points. Clear Table still loses 24 points. A buyer should demand a tie policy and a fallback on uninformative tasks.

## Method and interpretation

Rank by simulated success or mean real success on every other task in the comparable group. Hold the target hardware column out of selection. Resolve equal ranking scores alphabetically by the IDs recorded here. Credit any policy tied for highest observed hardware score. The loss is the best observed hardware rate minus the best remaining rate, in percentage points. Average across tasks. We assume the finalists can be distinguished using their published hardware scores. Actual testing can rank them incorrectly.

The replication uses all seven tasks from Tables G.1 and G.2. We keep the three fine-tuned DROID tasks with three candidates separate from four zero-shot DROID tasks with five candidates, matching the authors’ policy pools. Unreported model/task pairs stay absent. Fine-tuning changes the model between tasks, so that baseline compares model families. Appendix H also describes upstream checkpoint selection using simulation on fine-tuned tasks. This can favor the tested pipeline. Different simulators, scene construction and policy choices confound attribution.

These are retrospective, descriptive calculations on aggregate results. A candidate slot may involve many physical trials. History assumes the other tasks have already been measured. Neither nine nor seven tasks establish statistical superiority, savings or real-time performance. We ran selection code against the published tables. No new robot or simulator episodes were collected.

## Data and audit

1. Li et al., [Evaluating Real-World Robot Manipulation Policies in Simulation](https://arxiv.org/abs/2405.05941). [Paired rates](paired_rates.csv) reproduce SIMPLER_PERF and REAL_PERF from [the pinned code](https://github.com/simpler-env/SimplerEnv/blob/eddb5690749a1e34267807c0f7b5eede323918d7/simpler_env/utils/metrics.py). [MIT notice](SIMPLER-LICENSE.txt). Use `python3 verify_source.py /path/to/metrics.py` to compare a saved source copy.
2. [PolaRiS](https://arxiv.org/abs/2512.16881) motivated the search. We did not derive rates from charts. [SimFoundry v3, Appendix G.1, tables G.1–G.2 and §H.2](https://arxiv.org/html/2606.28276v3) provides matched numerical outcomes and the comparison configuration. [Normalized inputs](replication.csv) are percentages in the original table order with a shared hardware column. G.3 changes the task start conditions and is excluded. These scores describe that paper’s reconstruction and need not generalize to other configurations.

Run from this directory with Python 3.10 or later.

```sh
python3 study.py --export results
python3 replicate.py
python3 -m unittest -v
```

## Follow-up after the planned analysis

What if we test both lists wherever they disagree? This uses **more** hardware slots. On SIMPLER the two methods disagree on four tasks. The [combined lists](results/union.csv) retain all nine observed winners with 22 slots, compared with 18 for either method alone or 42 for full enumeration. On the second dataset, history already captures every winner with 14 slots. Adding the SimFoundry selections takes 18 and adding the PolaRiS selections takes 23, with no improvement in retained winners. This is an exploratory comparison motivated by the observed misses. The extra cost must be weighed against a missed candidate in a new trial. Run `python3 union.py` after the other analysis scripts.
