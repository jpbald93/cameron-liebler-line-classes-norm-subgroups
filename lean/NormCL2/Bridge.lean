import NormCL2.Core

/-!
# Layer-10 definition bridges

The paper's formalised core (`NormCL2/Core.lean`) defines only two notions, `rho` and `tau`;
every other declaration is a statement about `ℝ`, `ℤ`, `Finset` and `ℕ` and the standard Mathlib
notations. The bridges below name each declaration under the paper's prose label (Lemma 4.2's
interval step, the Eisenstein norm, the counting step of Lemma 3.2, a step of Lemma 4.1 (order two),
the final step of Lemma 4.4 (order ten), the norm step of Proposition 4.3, and the definitions of ρ
and τ with their value list). The two definitional lemmas `bridge_rho_eq` and `bridge_tau_eq` restate
the Lean definitions themselves; for `m ≥ 2` they agree with the paper's ρ, τ (in Lean `rho 1 = 1`,
the paper's ρ(1) = 0). No local definition is left without a bridge; the paper's geometric
definitions (PG(E ⊕ F), G(N0), the point function c) are prose and are outside Lean.
-/

namespace NormCL2

alias bridge_sum_sq_three := sum_sq_three
alias bridge_three_in_interval := three_in_interval
alias bridge_range_bound := range_bound
alias bridge_eisenstein_norm := eisenstein_norm
alias bridge_no_two_values := no_two_values
alias bridge_no_one_value := no_one_value
alias bridge_order_two := order_two
alias bridge_order_ten := order_ten
alias bridge_norm_step := norm_step
alias bridge_tau_zero_list := tau_zero_list
alias bridge_rho_tau_values := rho_tau_values

/-- Definitional restatement of the paper's `rho(m)`. -/
lemma bridge_rho_eq (m : ℕ) : rho m = ((Finset.range m).filter (fun r => Nat.Coprime r m ∧ 3 * r < m)).card := rfl

/-- Definitional restatement of the paper's `tau(m)`. -/
lemma bridge_tau_eq (m : ℕ) : tau m = ((Finset.range m).filter (fun r => Nat.Coprime r m ∧ m < 3 * r ∧ 2 * r < m)).card := rfl

end NormCL2
