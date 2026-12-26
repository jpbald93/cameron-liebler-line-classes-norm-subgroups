#!/bin/bash
cd $HOME/normcl_general_repro/cl-norm-general/review
L=$HOME/normcl_general_repro/logs
( for qn in "5 4" "8 7" "9 8" "11 10" "13 12" "17 16" "23 22" "25 24" "27 26" "29 28" "32 31" "37 36" "41 40" "47 46" "49 48" "53 52"; do set -- $qn; python3 equiv.py $1 $2; done ) > $L/machine2_equiv.log 2>&1 &
( python3 dualcomp.py 17; python3 dualcomp.py 29; python3 dualcomp.py 41; python3 dualcomp.py 53 ) > $L/machine2_dualcomp.log 2>&1 &
( python3 stab_check.py 5 4 12; python3 stab_check.py 8 7 27; python3 stab_check.py 9 8 40; python3 stab_check.py 11 10 48; python3 stab_check.py 13 12 84; python3 stab_check.py 17 16 108; python3 stab_check.py 17 16 144; python3 stab_check.py 23 22 192; python3 stab_check.py 23 22 240; python3 stab_check.py 25 24 312 ) > $L/machine2_stab.log 2>&1 &
( python3 ideal_check.py 5:11 5:31 5:41 7:29 7:43 8:9 8:17 8:25 8:41 9:19 9:37 12:13 12:25 12:37 14:29 15:31 16:17 18:37 20:41; python3 ideal_check.py --tau 3000 ) > $L/machine2_ideal_check.log 2>&1 &
wait
echo ALL_JOHN2_DONE
