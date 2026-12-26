#!/bin/bash
cd $HOME/AFM/PaperNormGeneral/records/repro/local_run/cl-norm-general/code
for t in table.py table2.py table3.py; do
  echo "=== $t $(date -u +%FT%TZ)"
  python3 $t > $HOME/AFM/PaperNormGeneral/records/repro/machine1_${t%.py}.log 2>&1
  echo "=== done $t $(date -u +%FT%TZ)"
done
