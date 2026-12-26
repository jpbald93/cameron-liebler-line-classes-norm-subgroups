#!/bin/bash
cd "$(dirname "$0")"
D=../../tools/dispatch.py
( python3 $D --model gpt-6.3-astra --effort high --prompt prompt_full_r4.txt --out REVIEW_ASTRA63_R4.md --max-tokens 32000 > log_r4_astra63.txt 2>&1; echo "astra r4 rc=$?" >> status_r4.txt ) &
( python3 $D --model claude-opus-5-5 --effort low --prompt prompt_full_r4.txt --out REVIEW_OPUS55_R4.md --max-tokens 32000 > log_r4_opus55.txt 2>&1; echo "opus r4 rc=$?" >> status_r4.txt ) &
( python3 $D --model claude-fable-5-2 --effort medium --prompt prompt_full_r4.txt --out REVIEW_FABLE52_R4.md --max-tokens 128000 > log_r4_fable52.txt 2>&1; echo "fable r4 rc=$?" >> status_r4.txt ) &
( python3 run_argon_full_r4.py r4 > log_r4_argon.txt 2>&1; echo "argon r4 rc=$?" >> status_r4.txt ) &
wait
echo R4_DONE
