# SIPACL replay-score pilot

The absolute-advantage score did not earn a 30-seed follow-up. At a replay
probability of 0.75, it beat positive value loss (PVL) on 2 of 8 paired
seeds. Its mean return was also below the no-replay control.

| Seeds 1–8 | Mean evaluation return | Difference vs. PVL (paired 95% CI) |
| --- | ---: | ---: |
| No replay | 88.57 | −1.72 [−23.54, 20.10] |
| PVL, p = 0.75 | 90.28 | |
| Absolute GAE advantage, p = 0.75 | 72.57 | −17.72 [−39.72, 4.29] |

Absolute advantage versus no replay was −16.00 [−38.37, 6.38]. The
intervals are exploratory paired t intervals. They include zero. Each
seed used 100,000 requested training steps and 50 post-training
evaluation episodes with replay disabled. The controls use the
December 12–14 post-terminal-reward-fix sweep.

## Completed PVL sweep

| 30 seeds per arm | Mean evaluation return |
| --- | ---: |
| No replay | 83.36 |
| PVL, p = 0.75, EMA β = 0.2, rank α = 1 | 99.44 |
| PVL, p = 0.75, EMA β = 0.05 | 94.81 |
| PVL, p = 0.75, rank α = 2 | 92.16 |
| PVL, p = 0.75, rank α = 0.5 | 91.65 |
| PVL, p = 0.75, EMA β = 0.5 | 87.10 |
| PVL, p = 0.5 | 86.10 |
| PVL, p = 0.9 | 84.16 |

The default PVL arm averaged +16.08 [5.42, 26.73] over no replay across
the 30 paired seeds. Each single-parameter variation used the default
values for its other parameters.

The eight pilot CSV returns agree with the means of the corresponding
50 `eval_return` entries in `Work/logs_ab/pilot_abs_s*.log`. Five
completed runs for EMA β = 0.5 were missing from the local CSV after
a concurrent-write incident and cleanup. Their 50-episode evaluation
means were recovered from the original logs for the table above.

| Recovered seed | Mean evaluation return |
| --- | ---: |
| 23 | 115.557952 |
| 24 | 64.898218 |
| 25 | 120.979824 |
| 27 | 110.404422 |
| 28 | 95.778051 |

Several runs shared a checkpoint filename because the original run names
had minute precision and omitted the seed. The analysis uses seed-keyed
CSV rows and logs. The surviving checkpoints cannot reproduce every seed.
