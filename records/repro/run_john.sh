#!/bin/bash
cd $HOME/normcl_general_repro/cl-norm-general/review
L=$HOME/normcl_general_repro/logs
mkdir -p $L
# job 1: q=53 first run
( python3 census_check.py 53 52 > $L/machine2_census53.log 2>&1 ) &
# job 2: q=53 shuffled run
( CENSUS_SHUFFLE=1 python3 census_check.py 53 52 > $L/machine2_census53b.log 2>&1 ) &
# job 3: censusC
( { python3 census_check.py 37 36; python3 census_check.py 47 46; python3 census_check.py 41 40; python3 census_check.py 43 42; } > $L/machine2_censusC.log 2>&1 ) &
# job 4: census49
( python3 census_check.py 49 48 > $L/machine2_census49.log 2>&1 ) &
# job 5: A0 + A + B
( { python3 census_check.py 2 1; python3 census_check.py 3 1 2; python3 census_check.py 4 1 3; python3 census_check.py 5 1 2 4; python3 census_check.py 7 1 2 3 6; python3 census_check.py 8 1 7; python3 census_check.py 9 1 2 4 8; python3 census_check.py 11 1 2 5 10; python3 census_check.py 13 1 2 3 4 6 12; \
    python3 census_check.py 16 1 3 5 15; python3 census_check.py 17 1 2 4 8 16; python3 census_check.py 19 1 2 3 6 9 18; python3 census_check.py 23 1 2 11 22; python3 census_check.py 25 1 2 3 4 6 8 12 24; python3 census_check.py 27 1 2 13 26; python3 census_check.py 29 1 2 4 7 14 28; python3 census_check.py 31 1 2 3 5 6 10 15 30; python3 census_check.py 32 1 31; \
    python3 census_check.py 37 1 2 3 4 6 9 12 18; python3 census_check.py 41 1 2 4 5 8 10 20; python3 census_check.py 43 1 2 3 6 7 14 21; python3 census_check.py 47 1 2 23; python3 census_check.py 49 2 3 6; python3 census_check.py 61 2 3 6; python3 census_check.py 67 2 3 6; python3 census_check.py 73 2 3 6; } > $L/machine2_censusAB.log 2>&1 ) &
# job 6: direct checks
( { for q in 4 5 7 8 9 11 13; do python3 census_check.py $q --direct; done; } > $L/machine2_direct.log 2>&1 ) &
wait
echo ALL_CENSUS_DONE
