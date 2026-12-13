#!/bin/bash
# Full study grid: replay_resample_prob {-1, 0.75} x seeds 1-30, 100k steps +
# 50-episode eval, 6 workers. Appends rows to policy/runs_results.csv.
cd "$(dirname "$0")"
PY=../.venv/bin/python
JOBS=()
for p in -1 0.75; do
  for s in $(seq 1 30); do
    JOBS+=("$PY policy/ppo.py --no-cuda --no-evaluate-model --seed $s \
      --replay-resample-prob $p --total-timesteps 100000 \
      --eval-after-train --eval-episodes 50 --save-model --render False")
  done
done
mkdir -p logs
printf '%s\n' "${JOBS[@]}" | xargs -P 6 -I CMD sh -c 'CMD > logs/grid_$(date +%s%N).log 2>&1'
echo "grid done: $(grep -c . policy/runs_results.csv) rows total"
