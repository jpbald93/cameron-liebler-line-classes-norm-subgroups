# leancheck — normcl_generallean (2026-12-23 23:15 UTC)

- path: ~//normcl_generallean
- HEAD: 9acfdfcd6cef25a1a332e2527753ca83bf65d922
- uncommitted entries: 0

## Layers 1-2 — gate and tamper
```
PASS (24 declarations, standard axioms only)
ok sum_sq_three_factor rejected
ok three_in_interval_bound rejected
ok eisenstein_norm_one rejected
ok order_two_coeff rejected
ok order_ten_factor rejected
ok rho_tau_values_five rejected
ALL 6 TAMPERING TESTS REJECTED
```
## Layers 4,5,8 — mutations, contradiction probe, satisfiability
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

## Layers 6,9 — hypothesis ablation and bridge inventory
# gap checks (ablation + bridge inventory)

## hypothesis ablation
jobs 22 | UNUSED 2 | NEEDED 20 | SKIP 0 | timeout 0 | bad-control decls 0

- UNUSED `no_one_value` : `(hq : 1 ≤ q)`
- UNUSED `order_ten` : `(h3 : 0 ≤ r₃)`

see inventory.md for the definition table
## Layer 7 — unused-variable linter
linter (library): 1 warnings in 2 files
linter (scratch): 0 warnings in 0 files

## Verdict
| check | result |
|---|---|
| gate (layer 1) | PASS (24 declarations, standard axioms only) |
| tamper (layer 2) | 6/6 planted defects rejected, ALL TAMPERING TESTS REJECTED |
| baseline build | 2 of 2 files ok |
| conclusion mutations (layer 4) | **42/47 rejected** (42 by error, 0 by timeout/heartbeat); 5 SURVIVED, 0 unattributed |
| contradiction probe (layer 5) | 0 contradictory, 8 probed ok — no-hyp 5 |
| satisfiability (layer 8) | 12/13 certified [7 with hypotheses, 3 hypothesis-free binders, 2 closed], 1 unresolved, 0 stmt-invalid |
| satisfiability by linked hand-written witness (layer 8b, separate) | 0 theorems linked (0 not certified by layer 8); 0 rejected claims; layer 8 + 8b: 12/13 credited, 1 unresolved |
| hypothesis ablation (layer 6) | 20 needed, **2 unused**, 0 skipped, 0 timeout; bad controls 0 |
| linter, library (layer 7) | 1 warnings in 2 files |
| linter, scratch (layer 7) | 0 warnings in 0 files |
| bridge inventory (layer 9) | 2 notions, 2 has-bridge, 0 NO-BRIDGE (see inventory.md) |

unused hypotheses (check each by hand): `no_one_value`: (hq : 1 ≤ q), `order_ten`: (h3 : 0 ≤ r₃)

mutation survivors (classify by hand): `range_bound` [lit1->2@17] ; `no_two_values` [False->True@1] ; `no_one_value` [lit1->2@6] ; `tau_zero_list` [lit61->62@19] ; `rho_tau_values` [lit5->6@9] 

satisfiability not certified (recorded as unresolved, not success): `no_two_values` (unresolved)
LEANCHECK DONE Wed Dec 23 11:28:10 PM UTC 2026
