#!/bin/bash
# Pilot: l1@0.75 on seeds 1-8 only (decide l1's fate before spending more).
# PVL ablations in full (30 seeds each): p=0.5, p=0.9, rank a={0.5,2.0}, ema b={0.05,0.5}.
# Existing arms for comparison: p=-1 baseline, pvl@0.75 (30 seeds, post-fix).
cd "$(dirname "$0")"
PY=../.venv/bin/python
mkdir -p logs_ab
i=0
launch() { # p strat beta alpha seed
  i=$((i + 1))
  $PY policy/ppo.py --no-cuda --no-evaluate-model --seed "$5" \
    --replay-resample-prob "$1" --lp-strategy "$2" \
    --lp-ema-beta "$3" --lp-rank-alpha "$4" \
    --total-timesteps 100000 \
    --eval-after-train --eval-episodes 50 --save-model --render False \
    > "logs_ab/run_${i}_p${1}_${2}_b${3}_a${4}_s${5}.log" 2>&1 &
  if (( i % 6 == 0 )); then wait; fi
}
for s in $(seq 1 8); do launch 0.75 l1 0.2 1.0 "$s"; done
declare -a ARMS=(
  "0.5 pvl 0.2 1.0" "0.9 pvl 0.2 1.0"
  "0.75 pvl 0.2 0.5" "0.75 pvl 0.2 2.0"
  "0.75 pvl 0.05 1.0" "0.75 pvl 0.5 1.0"
)
for arm in "${ARMS[@]}"; do
  read -r p strat beta alpha <<< "$arm"
  for s in $(seq 1 30); do launch "$p" "$strat" "$beta" "$alpha" "$s"; done
done
wait
echo "ablation done: $(grep -c . policy/runs_results.csv) rows total"
