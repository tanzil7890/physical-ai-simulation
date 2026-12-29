# Analysis plan · second robot study and battery forecasts

This dated Git record fixes the rules before computing the new comparisons. These are retrospective tests on published data. The first nine-task SIMPLER analysis already informed the two-candidate rule. This is an internal analysis plan, without an independent registration or a blind research team.

## Robotics replication

Use the first accessible independent study with matched simulated and physical success rates by task, at least three shared policies per task and two comparable tasks per robot. Check [PolaRiS](https://arxiv.org/abs/2512.16881) first. Require numeric results, with no inference from plot positions. Record exclusions. Use the authors’ primary configuration where available and identify every variant used. A pooled success rate alone cannot test this hypothesis.

Pick two policies using simulation and, separately, the average hardware success on *other* tasks for that robot. Sort ties alphabetically by stable policy ID. For each shortlist, subtract its best observed physical success rate from the best observed physical rate among all candidates. Weight each task equally. The directional prediction is lower mean loss for simulation. Report both wins and misses, including tied hardware results. If matching data cannot be found, leave this test open.

## Battery screening

Use [Voicila et al., IEEE DataPort](https://doi.org/10.21227/651q-8v82), all 30 open-circuit voltage traces, with no exclusion based on error. Predict the minute-1440 recorded voltage using only samples through minute 60. The simple baseline holds the last measurement. Compare an intercept plus two exponential terms with fixed time constants of 10 and 180 minutes, fitted by ordinary least squares separately to each prefix. Also test a line on log(1 + elapsed minutes) as a sensitivity. Repeat at minutes 120 and 240. No post-hoc choice of time constants or winning method.

Primary endpoint is mean absolute error in mV across traces at the 60-minute cutoff. The prediction is that the exponential fit beats holding the last observation. Also report worst error, number within an illustrative 10 mV band, and equal-weight cell-level mean error because one battery contributes 12 traces. Disclose missing timestamps or irregularities. A 24-hour reading is an observed endpoint, not necessarily equilibrium. This tests a proxy for shortening lab waits. It cannot validate pulse behavior, operating limits, commercial models or lab savings.

## Economics

Keep the [original assumptions](../economics.py). Vary supplier-funded measurement burden and reimbursement. Treat inputs as scenarios. No customer interviews or commercial model results are assumed.
