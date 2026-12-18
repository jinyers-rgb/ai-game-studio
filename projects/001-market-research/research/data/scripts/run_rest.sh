#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f stage1_lists.py >/dev/null; do sleep 5; done
python3 stage2_boundaries.py > ../stage2.log 2>&1
python3 stage3_samples.py > ../stage3.log 2>&1
python3 stage4_cases_checks.py > ../stage4.log 2>&1
echo done > ../stages_done.flag
