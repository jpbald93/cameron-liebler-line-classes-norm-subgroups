# Lean statement audit

Generated 2026-12-23 23:22 UTC

## TOTAL (per repo, duplicates counted in each repo)
{"thm": 13, "mut": 47, "killed": 42, "surv": 5, "tout": 0, "contra": 0, "sat": 12, "unres": 1, "nohyp": 0, "invalid": 0}

Baseline failures (files skipped): 0

## normcl_generallean
- theorems: 13
- step 1 mutants: 47 | killed 42 | killed-timeout 0 | SURVIVED 5 | unattributed 0
- step 2a contradiction probe: CONTRADICTORY 0 | ok 8 | no-hyp 5 | invalid 0 | timeout 0
- step 2b satisfiable: CERTIFIED 12 | unresolved 1 | stmt-invalid 0 | llm-error 0
- step 2b+ satisfiable by linked hand-written witness (separate from CERTIFIED): 0 [0 of them not certified by step 2b] | rejected claims 0
  - SURVIVED detail: 
  - SURVIVOR `range_bound` [lit1->2@17]: `a ^ 2 + b ^ 2 ≤ 1 / 9` -> `a ^ 2 + b ^ 2 ≤ 2 / 9`
  - SURVIVED detail: 
  - SURVIVOR `no_two_values` [False->True@1]: `False` -> `True`
  - SURVIVED detail: 
  - SURVIVOR `no_one_value` [lit1->2@6]: `(q + 1) ^ 2 ≠ q` -> `(q + 2) ^ 2 ≠ q`
  - SURVIVED detail: 
  - SURVIVOR `tau_zero_list` [lit61->62@19]: `(Finset.range 61).filter (fun m => 1 ≤ m ∧ tau m = 0) = {1, 2, 3, 4, 6, 10}` -> `(Finset.range 62).filter (fun m => 1 ≤ m ∧ tau m = 0) = {1, 2, 3, 4, 6, 10}`
  - SURVIVED detail: 
  - SURVIVOR `rho_tau_values` [lit5->6@9]: `rho 5 = 1 ∧ tau 5 = 1 ∧ rho 7 = 2 ∧ tau 7 = 1 ∧ rho 8 = 1 ∧ tau 8 = 1 ∧
    rho 9 = 2 ∧ tau 9 = 1 ∧ rho 12 = 1 ∧ tau 12 = 1 ∧ rho 15 = 3 ∧ tau 15 = 1 ∧
    rho ` -> `rho 6 = 1 ∧ tau 5 = 1 ∧ rho 7 = 2 ∧ tau 7 = 1 ∧ rho 8 = 1 ∧ tau 8 = 1 ∧
    rho 9 = 2 ∧ tau 9 = 1 ∧ rho 12 = 1 ∧ tau 12 = 1 ∧ rho 15 = 3 ∧ tau 15 = 1 ∧
    rho `
  - needs manual satisfiability check: `no_two_values` (unresolved)

