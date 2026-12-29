# How long must a lab wait for a useful voltage estimate?

**A lower average error led to fewer acceptable forecasts.** With one hour of readings, fitting a two-timescale curve cut mean absolute error by 9.2% versus using the last observation. It also reduced the number of traces within a 10 mV example tolerance from 16 to 9. Its largest miss was 282 mV. Under that tolerance I would keep the one-hour baseline and investigate the four-hour fit.

## What was measured

The data cover 30 open-circuit voltage traces from eight cells across six chemistries. A recorded voltage at hour 24 is the target. The data were published by other researchers. All model fits and the comparisons below were run for this project from the time series. The [analysis plan](../PROTOCOL.md) was committed before scoring. Each fit only receives observations through its cutoff.

| Minutes observed | Model | Mean absolute error, mV | Equal cell weight, mV | Within 10 mV | Worst miss, mV |
| ---: | --- | ---: | ---: | ---: | ---: |
| 60 | Last observation | 49.123 | 71.565 | 16/30 | 238.127 |
| 60 | Two exponentials | 44.599 | 52.040 | 9/30 | 282.344 |
| 60 | Log time | 45.603 | 35.922 | 7/30 | 435.481 |
| 120 | Last observation | 33.678 | 49.120 | 18/30 | 153.000 |
| 120 | Two exponentials | 17.885 | 25.923 | 19/30 | 152.960 |
| 120 | Log time | 36.485 | 35.594 | 13/30 | 269.407 |
| 240 | Last observation | 21.239 | 30.865 | 18/30 | 93.638 |
| 240 | Two exponentials | 7.269 | 9.743 | 22/30 | 36.560 |
| 240 | Log time | 27.308 | 31.274 | 18/30 | 139.872 |

[All 270 forecasts](errors.csv) · [Machine-readable results](summary.csv) · [Fitting code](forecast.py)

The fitted curve is an intercept plus two exponential terms with fixed time constants of 10 and 180 minutes. A second model uses an intercept and log(1 + minutes). All coefficients are fitted separately by least squares. This is empirical extrapolation. The 10 mV band illustrates a decision threshold, with no implication for product safety. It was chosen before fitting. APR accounts for 12 traces and BSE for six, so equal cell weighting can change which method appears best. Thirty traces do not represent 30 independent batteries.

At four hours the exponential model wins on average and on tolerance hits, yet eight traces still miss the band. An actionable next experiment would predict which cases need a full wait, then test that rule on **new cells**. A missed 24-hour target is only observable after waiting. Counting the 22 good fits as 22 tests a buyer could have skipped introduces hindsight.

These observations come from resting cells. They cannot establish pack behavior under load, predict a regenerative pulse or rank commercial P45B models. No safety or certification step is being replaced.

## Data rights and reproduction

VOICILA Iulian-Teodor, ENACHE Bogdan-Adrian, VILCIU Irina and SERITAN George-Calin. [24-hour raw OCV relaxation dataset for rechargeable batteries with different chemistries](https://doi.org/10.21227/651q-8v82), IEEE DataPort version 1, 2026. [Original release mirror and conditions](https://github.com/BulyK47/battery-datasets/tree/ec8f3f3bc0898bb440432cb11a434250d6bcbb0c/ocv-relaxation-24h). [Related article by Voicila et al.](https://www.mdpi.com/2313-0105/11/5/186). Adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No endorsement implied.

[ocv.csv](ocv.csv) merges the 16 files by elapsed minute. Columns encode cell, direction and target state of charge. Values are volts. Minutes 0–240 and 1440 are retained, intervening observations omitted. All source grids passed the one-minute check. Run the forecast offline with Python. Optional reconstruction from the source mirror needs internet.

```sh
python3 forecast.py
# Optional, from this directory, into a fresh cache outside the repo
python3 prepare.py /tmp/ocv-originals --download
python3 forecast.py
```
