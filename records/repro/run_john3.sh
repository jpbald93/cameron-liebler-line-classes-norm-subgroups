#!/bin/bash
cd $HOME/normcl_general_repro/cl-norm-general/review
L=$HOME/normcl_general_repro/logs
( for qn in "5 4" "8 7" "9 8" "11 10" "13 12" "17 16" "23 22" "25 24" "27 26" "29 28" "32 31" "37 36" "41 40" "47 46" "49 48" "53 52"; do set -- $qn; python3 census_check.py $1 $2 --save data_new; done ) > $L/machine2_census_save.log 2>&1 &
wait
echo SAVE_DONE
