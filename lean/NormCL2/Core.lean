import Mathlib

/-!
# Arithmetic core of the norm-subgroup classification (general `N₀`)

The geometric reduction, the character-sum evaluations and the ideal-theoretic step are prose;
this file checks the elementary inequalities and the finite combinatorics they use.
-/

namespace NormCL2

open Real

/-- The three numbers `2 Re(y u)`, `u ∈ μ₃`, for `y = a + b i`, have square sum `6|y|²`. -/
theorem sum_sq_three (a b : ℝ) :
    (2 * a) ^ 2 + (-a - √3 * b) ^ 2 + (-a + √3 * b) ^ 2 = 6 * (a ^ 2 + b ^ 2) := by
  have h : (√3) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  nlinarith [h]

/-- Three reals with sum `0`, pairwise within distance `1`, have square sum at most `2/3`. -/
theorem three_in_interval (x y z : ℝ) (hs : x + y + z = 0)
    (h1 : |x - y| ≤ 1) (h2 : |y - z| ≤ 1) (h3 : |x - z| ≤ 1) :
    x ^ 2 + y ^ 2 + z ^ 2 ≤ 2 / 3 := by
  have e1 := abs_le.mp h1; have e2 := abs_le.mp h2; have e3 := abs_le.mp h3
  -- `x² + y² + z² = ((x-y)² + (y-z)² + (x-z)²)/3` when `x + y + z = 0`
  have key : x ^ 2 + y ^ 2 + z ^ 2 = ((x - y) ^ 2 + (y - z) ^ 2 + (x - z) ^ 2) / 3 := by
    have hz : z = -x - y := by linarith
    subst hz; ring
  rw [key]
  -- the three differences satisfy `(x-y) + (y-z) = (x-z)`; maximise the square sum on the box
  have hd : (x - y) + (y - z) = x - z := by ring
  nlinarith [mul_nonneg (sub_nonneg.mpr e1.2) (sub_nonneg.mpr e2.2),
    mul_nonneg (by linarith : (0:ℝ) ≤ (x - y) + 1) (by linarith : (0:ℝ) ≤ (y - z) + 1),
    mul_nonneg (sub_nonneg.mpr e1.2) (by linarith : (0:ℝ) ≤ (y - z) + 1),
    mul_nonneg (by linarith : (0:ℝ) ≤ (x - y) + 1) (sub_nonneg.mpr e2.2), e3.1, e3.2]

/-- Consequence used in Lemma 4.2: if the three values `2Re(yu)` lie in an interval of length `1`,
then `|y|² ≤ 1/9`. -/
theorem range_bound (a b : ℝ)
    (h1 : |2 * a - (-a - √3 * b)| ≤ 1) (h2 : |(-a - √3 * b) - (-a + √3 * b)| ≤ 1)
    (h3 : |2 * a - (-a + √3 * b)| ≤ 1) : a ^ 2 + b ^ 2 ≤ 1 / 9 := by
  have := three_in_interval (2 * a) (-a - √3 * b) (-a + √3 * b) (by ring) h1 h2 h3
  rw [sum_sq_three] at this
  linarith

/-- Nonzero Eisenstein integers have norm at least `1`. -/
theorem eisenstein_norm (a b : ℤ) (h : a ≠ 0 ∨ b ≠ 0) : 1 ≤ a ^ 2 - a * b + b ^ 2 := by
  rcases h with h | h
  · have : 0 < a ^ 2 := by positivity
    nlinarith [sq_nonneg (a - 2 * b), sq_nonneg b]
  · have : 0 < b ^ 2 := by positivity
    nlinarith [sq_nonneg (2 * a - b), sq_nonneg a]

/-- Lemma 3.2: a nontrivial cube character takes all three values on a line of `PG(2,q)`:
two values with multiplicities `n₁ + n₂ = q + 1` cannot give `|Ψ|² = n₁² + n₂² - n₁n₂ = q`. -/
theorem no_two_values (q n₁ n₂ : ℤ) (hq : 2 ≤ q) (hs : n₁ + n₂ = q + 1)
    (hn : n₁ ^ 2 + n₂ ^ 2 - n₁ * n₂ = q) : False := by
  have h3 : 3 * (n₁ * n₂) = q ^ 2 + q + 1 := by
    have : (n₁ + n₂) ^ 2 - 3 * (n₁ * n₂) = q := by nlinarith [hn]
    rw [hs] at this; nlinarith
  nlinarith [sq_nonneg (n₁ - n₂), hs]

/-- ... nor can one value (`|Ψ|² = (q+1)² ≠ q`). -/
theorem no_one_value (q : ℤ) (hq : 1 ≤ q) : (q + 1) ^ 2 ≠ q := by nlinarith

/-- Lemma 4.1 (order two): if `c` is a nonzero integer and `|c·a| ≤ N/2`, then `|a| ≤ N/2`. -/
theorem order_two (c a N : ℤ) (hc : c ≠ 0) (h : 2 * |c * a| ≤ N) : 2 * |a| ≤ N := by
  have : |a| ≤ |c * a| := by
    rw [abs_mul]; exact le_mul_of_one_le_left (abs_nonneg a) (Int.one_le_abs hc)
  linarith

/-- Lemma 4.4 (order ten): `|x₁|² = 2|x₃||x₁|` and `|x₃|² = 2|x₁||x₃|` force `x₁ = 0`. -/
theorem order_ten (r₁ r₃ : ℝ) (h1 : 0 ≤ r₁) (h3 : 0 ≤ r₃)
    (e1 : r₁ ^ 2 = 2 * r₃ * r₁) (e3 : r₃ ^ 2 = 2 * r₁ * r₃) : r₁ = 0 := by
  by_contra hne
  have hp : 0 < r₁ := lt_of_le_of_ne h1 (Ne.symm hne)
  have a1 : r₁ = 2 * r₃ := by
    have : r₁ * (r₁ - 2 * r₃) = 0 := by ring_nf; linarith
    rcases mul_eq_zero.mp this with h | h
    · linarith
    · linarith
  have hr3 : 0 < r₃ := by linarith
  have a3 : r₃ = 2 * r₁ := by
    have : r₃ * (r₃ - 2 * r₁) = 0 := by ring_nf; linarith
    rcases mul_eq_zero.mp this with h | h
    · linarith
    · linarith
  linarith

/-- The norm step of Proposition 4.3: `1/N(I) ≤ |N(ĉ)| ≤ B/Q` gives `Q ≤ N(I)·B`. -/
theorem norm_step (NI Nc B Q : ℝ) (hNI : 0 < NI) (hQ : 0 < Q)
    (lo : 1 / NI ≤ Nc) (hi : Nc ≤ B / Q) : Q ≤ NI * B := by
  have h := le_trans lo hi
  rw [div_le_div_iff₀ hNI hQ] at h
  linarith

/-- `ρ(m)` and `τ(m)`: units `r` of `ℤ/m` with `3r < m`, resp. `m < 3r` and `2r < m`. -/
def rho (m : ℕ) : ℕ := ((Finset.range m).filter (fun r => Nat.Coprime r m ∧ 3 * r < m)).card
def tau (m : ℕ) : ℕ :=
  ((Finset.range m).filter (fun r => Nat.Coprime r m ∧ m < 3 * r ∧ 2 * r < m)).card

/-- The orders `m ≤ 60` with `τ(m) = 0` are exactly `1, 2, 3, 4, 6, 10`
(the cubic case of the finite-monodromy list). -/
theorem tau_zero_list :
    (Finset.range 61).filter (fun m => 1 ≤ m ∧ tau m = 0) = {1, 2, 3, 4, 6, 10} := by
  decide

/-- Sample values used in Table 3. -/
theorem rho_tau_values :
    rho 5 = 1 ∧ tau 5 = 1 ∧ rho 7 = 2 ∧ tau 7 = 1 ∧ rho 8 = 1 ∧ tau 8 = 1 ∧
    rho 9 = 2 ∧ tau 9 = 1 ∧ rho 12 = 1 ∧ tau 12 = 1 ∧ rho 15 = 3 ∧ tau 15 = 1 ∧
    rho 16 = 3 ∧ tau 16 = 1 ∧ rho 20 = 2 ∧ tau 20 = 2 ∧ rho 4 = 1 ∧ rho 6 = 1 ∧ rho 10 = 2 := by
  decide

end NormCL2
