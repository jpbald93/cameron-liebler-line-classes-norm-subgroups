#!/bin/bash
R=$HOME/AFM/PaperNormGeneral/records/repro
P=$R/local_run/cl-norm-general/review
cd $P
( for qn in "5 4" "8 7" "9 8" "11 10" "13 12" "17 16" "23 22" "25 24" "27 26" "29 28" "32 31" "37 36" "41 40" "47 46" "49 48" "53 52"; do set -- $qn; python3 equiv.py $1 $2; done ) > $R/machine1_equiv.log 2>&1
( python3 dualcomp.py 17; python3 dualcomp.py 29; python3 dualcomp.py 41; python3 dualcomp.py 53 ) > $R/machine1_dualcomp.log 2>&1
( python3 ideal_check.py 5:11 5:31 5:41 7:29 7:43 8:9 8:17 8:25 8:41 9:19 9:37 12:13 12:25 12:37 14:29 15:31 16:17 18:37 20:41; python3 ideal_check.py --tau 3000 ) > $R/machine1_ideal_check.log 2>&1
python3 check_table.py ../paper/paper.tex logs/equiv.log > $R/machine1_check_table.log 2>&1
python3 compare_logs.py ../logs logs/census*.log > $R/machine1_compare_logs.log 2>&1
