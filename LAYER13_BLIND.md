# LAYER 13 — blind re-formalisation (writer: gemini-4-argon)

The writer read only `layer13/blind_extract.txt` (a 13-item prose extract of the formalised
arithmetic core, written without any Lean identifier, paper citation or code), and produced a
single Lean file restating the items as `blind_1` … `blind_13` with `:= by sorry`, and the two
definitions as `BlindRho`, `BlindTau` (`layer13/BLIND_RESTATEMENT_ARGON.raw.md`, 2892 chars, 20 s;
timings in `layer13/argon_times.txt`). The code block was extracted to
`records/PaperNormGeneralBlind.lean` (2,230 chars) and type-checked with Lean 4.25.0 + Mathlib at
the pinned environment: 11 `declaration uses 'sorry'` warnings, 0 errors (`layer13/blind_typecheck.log`).
The writer had not written the Lean, the paper or any review of them before this run.

## Pairing (by inspection)

| blind | Lean declaration(s) | comparison |
|---|---|---|
| blind_1 | `sum_sq_three` (`NormCL2/Core.lean:15`) | identical: same identity with `Real.sqrt 3` |
| blind_2 | `three_in_interval` (`NormCL2/Core.lean:21`) | identical: same four hypotheses and bound `2/3` |
| blind_3 | `range_bound` (`NormCL2/Core.lean:39`) | identical: same three distance hypotheses and bound `1/9` |
| blind_4 | `eisenstein_norm` (`NormCL2/Core.lean:47`) | identical content; the blind writes `¬ (a = 0 ∧ b = 0)` for `a ≠ 0 ∨ b ≠ 0` (equivalent classically) |
| blind_5 | `no_two_values` (`NormCL2/Core.lean:56`) | identical: `q ≥ 2`, `n₁ + n₂ = q + 1`, `n₁² + n₂² − n₁n₂ = q`, conclusion `False` |
| blind_6 | `no_one_value` (`NormCL2/Core.lean:64`) | identical: `q ≥ 1`, `(q + 1)² ≠ q` |
| blind_7 | `order_two` (`NormCL2/Core.lean:67`) | identical: `c ≠ 0`, `2|c a| ≤ N`, `2|a| ≤ N` |
| blind_8 | `order_ten` (`NormCL2/Core.lean:73`) | identical: both nonnegativity hypotheses, both equations, conclusion `r₁ = 0` |
| blind_9 | `norm_step` (`NormCL2/Core.lean:91`) | identical: `NI > 0`, `Q > 0`, `1/NI ≤ Nc ≤ B/Q`, `Q ≤ NI·B` |
| BlindRho | `rho` (`NormCL2/Core.lean:98`) | identical definition; `Nat.gcd r m = 1` for `Nat.Coprime r m` (the same definition in Mathlib) |
| BlindTau | `tau` (`NormCL2/Core.lean:99`) | identical definition; same `Nat.gcd` remark |
| blind_12 | `rho_tau_values` (`NormCL2/Core.lean:109`) | identical: the 19 displayed values in one conjunction |
| blind_13 | `tau_zero_list` (`NormCL2/Core.lean:104`) | identical: for `1 ≤ m ≤ 60`, `τ m = 0 ↔ m ∈ {1,2,3,4,6,10}` |

## Recorded differences

No difference of mathematical content was found. Encoding differences only: (i) `¬ (a = 0 ∧ b = 0)`
versus `a ≠ 0 ∨ b ≠ 0` in item 4; (ii) `Nat.gcd r m = 1` versus `Nat.Coprime r m` in items 10, 11;
(iii) natural-number `r` in `Finset.range m` (as the text says `0 ≤ r < m`). The pairing was made by
inspection from the paper's list of formalised statements; it is not a machine-checked equivalence proof
(as for the companion papers). The layer-13 record is not the end of the ladder: `LAYER14.md`
(restatement audit) and `LAYER15_CLAIMS.md` (claim by claim against the signed gate) follow.
