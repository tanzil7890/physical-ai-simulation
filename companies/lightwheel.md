# Lightwheel | Would a buyer keep paying for the same scene?

**Meet the evaluation team.** I would test the recurring revenue case on a single manipulation task before paying for a large asset library. The strongest evidence would be a customer using a calibrated scene to decide which robot policy to run after a change of gripper.

## Why an asset might be valuable twice

A gripper can slip on a part that looks identical in two renders. [Lightwheel’s SimReady system](https://lightwheel.ai/media/simready) describes measuring physical behavior, fitting parameters and generating assets. A customer can make its own mesh. It may be much harder to maintain a library of measurements, calibrations and failure cases that remain useful across robot versions.

[The RoboChallenge collaboration](https://lightwheel.ai/media/robchallenge-lightwheel-nvidia-embodied-ai-evaluation) describes a planned simulation counterpart to Table 30. It aims to pair tasks and metrics across environments. The announcement is evidence of a benchmark effort. It supplies no independent commercial renewal data. [NVIDIA’s partner account](https://www.nvidia.com/en-us/case-studies/lightwheel/) cites a Geely factory deployment with Unitree H1 and a 100-to-1 ratio of simulated to real data. That ratio tells us how much data was generated. It cannot establish incremental reliability, customer savings or repeat purchases.

## What our analysis changed

In the [second robot study](../experiments/robots/README.md), a simulator retained the best observed policy in seven of seven shortlists. History did just as well. Neither evaluation is a test of Lightwheel. The result motivates a tougher baseline for any new supplier. A successful simulation matters commercially when it changes a costly choice, especially after a hardware revision breaks yesterday’s rule.

## A two-release pilot

For two successive releases, log the original shortlist, two simulator picks and two inexpensive history picks before opening hardware results. Use the same policy pool. Compare errors on held-out object and gripper combinations. Keep a record of hours spent remeasuring contacts, rebuilding geometry and troubleshooting assets. Count missed releases separately from ordinary retries.

For illustration, 100 avoided setups at $150 each create $15,000 of gross capacity. Forty integration hours at $150 consume $6,000. Only $9,000 remains for software before simulation compute or the cost of a missed candidate. These are example costs. Ask the team whether the freed bench was used.

**Advance** if release two costs less to calibrate and catches an error the incumbent misses. **Wait** if every workcell needs fresh manual work or a platform vendor can bundle adequate assets. Ask who may reuse customer-derived contact parameters after the contract ends.

---

[Compare the five cases](README.md) · [Market map](../market/README.md) · [Evidence and limits](../README.md#evidence-and-limits)
