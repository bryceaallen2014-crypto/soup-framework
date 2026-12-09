#!/bin/bash
cd /home/claude/work; export OMP_NUM_THREADS=1
for job in "$@"; do set -- $job; python -W ignore fit2.py $1 $2 $1 $3 pant_best.json > o2_$1_$2.txt 2>&1; done
