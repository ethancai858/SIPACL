# SIPACL replay autoresearch

These are exploratory CPU screens from base `fcec245`, with PPO and the
replay probability of 0.75 fixed. Each trained arm ran 20 post-training
evaluation episodes with replay disabled and the same evaluation RNG
initialization for each paired seed (100000 + training seed). Evaluation
episodes were capped at 1,000 steps. Each candidate changed one mechanism.

- Full-episode PVL records the reward and critic value for the final
  transition before computing the score. The same positive GAE aggregation
  and EMA are used.
- PVL + staleness gives 10% of the replay distribution to episode age
  since the last visit. The other 90% comes from the existing PVL ranking.

The primary measure was mean evaluation return. The diagnostic lower
tail averages the lowest 20% of episodes pooled across the seeds in each
arm. Paired comparisons use training seeds as the unit. Evaluation used
fresh random draws from the same scenario generator.

At 16,384 steps, only 3 of the 30 archived baseline runs had a positive
mean training return in the preceding 8,192 steps. At 49,152 steps,
29 of 30 did. The longer screen tests the three original arms on two
fresh seeds, which were chosen before launching that stage.

## 16,384 training steps

| Arm | Seed 31 | Seed 32 | Seed 33 | Mean | Paired difference vs. PVL | Wins | Lower tail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Current PVL | -1.85 | -0.34 | -1.46 | -1.22 | — | — | -4.22 |
| Full-episode PVL | -2.35 | 0.20 | -2.58 | -1.58 | -0.36 | 1/3 | -4.34 |
| PVL + 10% staleness | -1.86 | 0.39 | -1.22 | -0.90 | +0.32 | 2/3 | -3.84 |

Neither candidate met the exploratory rule of a mean gain of at least 5 points and two paired wins.

## 49,152 training steps

| Arm | Seed 34 | Seed 35 | Mean | Paired difference vs. PVL | Wins | Lower tail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current PVL | 38.79 | 21.24 | 30.01 | — | — | 11.40 |
| Full-episode PVL | -0.34 | 22.28 | 10.97 | -19.05 | 1/2 | -2.57 |
| PVL + 10% staleness | 0.95 | 7.45 | 4.20 | -25.82 | 0/2 | -1.61 |

Neither candidate met the exploratory rule of a mean gain of at least 5 points and two paired wins.

The screens leave uncertainty about performance at the original 98,304-step
budget and on unseen scene families. Both candidates were screened out.
Elapsed time per job varied with concurrent CPU use.

The 15 scored jobs used 122.0 summed process-minutes
of elapsed time, including evaluation.
