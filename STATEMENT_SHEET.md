# STATEMENT SHEET — PaperNormGeneral (paper ↔ Lean correspondence, pin `9acfdfc`)

Pinned tree: `lean/` (commit `9acfdfcd6cef25a1a332e2527753ca83bf65d922`, at which the battery ran; project
`NormCL2`). Files: `NormCL2/Core.lean` (115 lines), `NormCL2/Bridge.lean` (37 lines, layer-10 bridges),
root `NormCL2.lean` (2 lines), `Check.lean` (53 lines, prints the axioms), `lakefile.toml`,
`lake-manifest.json`, `lean-toolchain` (`leanprover/lean4:v4.25.0`), `gate.sh`, `tests/tamper.sh`.
`NormCL2/Core.lean` is the supplement's `lean/NormCL2/Core.lean` verbatim. Every Lean declaration named below
exists at the pinned commit; line anchors are in `PAPER.md` §8.1. The eleven declarations are arithmetic statements
about `ℝ`, `ℤ` and `ℕ`; no field, projective space, group or character is constructed in Lean.

## Formalised (Lean)

| paper item | Lean declaration | statement |
|---|---|---|
| Lemma 4.2, sum of squares identity | `sum_sq_three` (`NormCL2/Core.lean:15`) | for real $a,b$: $(2a)^2+(-a-\sqrt3\,b)^2+(-a+\sqrt3\,b)^2=6(a^2+b^2)$ |
| Lemma 4.2, three numbers in an interval | `three_in_interval` (`NormCL2/Core.lean:21`) | for real $x,y,z$ with $x+y+z=0$ and pairwise distances $\le1$: $x^2+y^2+z^2\le 2/3$ |
| Lemma 4.2, range bound | `range_bound` (`NormCL2/Core.lean:39`) | for real $a,b$ with $\lvert 2a-(-a-\sqrt3 b)\rvert$, $\lvert(-a-\sqrt3 b)-(-a+\sqrt3 b)\rvert$, $\lvert 2a-(-a+\sqrt3 b)\rvert\le1$: $a^2+b^2\le 1/9$ |
| Lemma 4.2, Eisenstein norm | `eisenstein_norm` (`NormCL2/Core.lean:47`) | for integers $a,b$ not both zero: $1\le a^2-ab+b^2$ |
| Lemma 3.2, no two values | `no_two_values` (`NormCL2/Core.lean:56`) | for integers $q\ge2$, $n_1+n_2=q+1$, $n_1^2+n_2^2-n_1n_2=q$: `False` |
| Lemma 3.2, no one value | `no_one_value` (`NormCL2/Core.lean:64`) | for every integer $q\ge1$: $(q+1)^2\ne q$ |
| Lemma 4.1, order two | `order_two` (`NormCL2/Core.lean:67`) | for integers $c,a,N$ with $c\ne0$ and $2\lvert ca\rvert\le N$: $2\lvert a\rvert\le N$ |
| Lemma 4.4, order ten | `order_ten` (`NormCL2/Core.lean:73`) | for real $r_1,r_3\ge0$ with $r_1^2=2r_3r_1$ and $r_3^2=2r_1r_3$: $r_1=0$ |
| Proposition 4.3, norm step | `norm_step` (`NormCL2/Core.lean:91`) | for real $NI,Nc,B,Q$ with $NI>0$, $Q>0$, $1/NI\le Nc\le B/Q$: $Q\le NI\cdot B$ |
| §1.1 definitions of $\rho,\tau$ | `rho` (`NormCL2/Core.lean:98`), `tau` (`NormCL2/Core.lean:99`) | $\rho(m)=\#\{r\in\{0,\dots,m-1\}:\gcd(r,m)=1,\ 3r<m\}$, $\tau(m)=\#\{r:\gcd(r,m)=1,\ m<3r,\ 2r<m\}$; for $m\ge2$ these agree with the paper (the paper counts $r\in(\mathbb Z/m)^*$, $0<r<m/3$); at $m=1$ Lean gives `rho 1 = 1` and the paper $\rho(1)=0$ |
| §1.1 the orders with $\tau(m)=0$ | `tau_zero_list` (`NormCL2/Core.lean:104`) | $\{m\in\{0,\dots,60\}:1\le m,\ \tau(m)=0\}=\{1,2,3,4,6,10\}$ |
| §1.1 sampled values | `rho_tau_values` (`NormCL2/Core.lean:109`) | the 19 conjuncts: $\rho5=\tau5=1$, $\rho7=2$, $\tau7=1$, $\rho8=1$, $\tau8=1$, $\rho9=2$, $\tau9=1$, $\rho12=1$, $\tau12=1$, $\rho15=3$, $\tau15=1$, $\rho16=3$, $\tau16=1$, $\rho20=2$, $\tau20=2$, $\rho4=1$, $\rho6=1$, $\rho10=2$; it is a sample (it has no $m=14,18$ and includes $m=4,6,10$), not the whole of Table 3 |
| layer 10 bridges | `bridge_sum_sq_three` … `bridge_rho_tau_values`, `bridge_rho_eq` (`NormCL2/Bridge.lean:32`), `bridge_tau_eq` (`NormCL2/Bridge.lean:35`) | aliases of the eleven declarations and definitional equalities for `rho`, `tau`; no new statement |

## Conventions

In the Lean statements $q$ is an integer (except in `range_bound`, `sum_sq_three`, `three_in_interval`,
`order_ten`, `norm_step`, where the objects are real) and $\lvert\cdot\rvert$ is Lean's absolute value; the
hypotheses are those displayed in each declaration. The ablation probe replaces one hypothesis by `True` and re-checks the given proof; the unused hypotheses are `hq : 1 ≤ q`
of `no_one_value` (the inequality holds for every integer) and `h3 : 0 ≤ r₃` of `order_ten` ($r_3>0$ follows from
$r_1=2r_3$ and $r_1>0$). The probe measures dependence of the given proof, not logical necessity: `h1 : 0 ≤ r₁` of
`order_ten` is also logically redundant (without it the two equations still force $r_1=0$) although its removal breaks
the proof. `no_two_values` has unsatisfiable hypotheses (that is its content), so no satisfiability witness exists
(layer 8 unresolved).

## Not formalised

The geometry of $\mathrm{PG}(E\oplus F)$ (points, lines, $\pi$, $\Omega$), the Fourier reduction (Theorem 1.1),
Proposition 2.1, Lemmas 3.1–3.3, the ideal theory behind Proposition 4.3 and Theorem 1.4, the order-six case and
the Galois step for order ten of Lemma 4.4, the order-two trace selection, the application of the lattice-spacing
inequality in Lemma 4.2, Theorem 1.6, the non-arithmetic content of Theorems 1.2 and 1.4, the computations of
Theorems 1.5 and 1.7 and of Conjecture 1.3, and the assertions $\tau(m)=0\iff m\in\{1,2,3,4,6,10\}$ beyond
$m\le60$ and $\max\varphi/\tau=10$ for $m\le3000$ (prose and computation). The Lean statements do not by themselves establish Theorems 1.1, 1.2 or 1.4.
