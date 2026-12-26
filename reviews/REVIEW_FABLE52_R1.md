**Verdict: minor revision** — the proofs of §§3–6 and the arithmetic of the tables hold up, but Theorem 1.1 is false as printed (one-line repair), and several verification and counting claims are overstated or cannot be traced.

I had only the text supplied here; the supplement, the logs and the records (`REPRO.md`, `REVIEW_TRIAGE.md`, `LAYER13`–`15`) were not available, so findings about them concern internal consistency only.

**F1 (major) — Theorem 1.1, §2.** The "if" direction fails because the displayed condition is imposed only for "$j\neq0$". Counterexample: $c\equiv\tfrac12$ on $E^*$, $c|_\pi=0$, $c_P=-(q-1)/2$, $T_w=\emptyset$. All $P$-lines and $\pi$-lines have sum 0 and every $j\ne0$ equation reads $0=0$, yet every $\Omega$-line has sum $q/2$. The proof actually establishes the indicator property, which also needs $j=0$. Fix: add "$|T_w|=q\hat c_0+N_0e_0$" to the statement (then "Moreover" is automatic). Only the "only if" direction is used downstream, so §§4–5 are unaffected. The abstract's "a class is the same thing as a family of subsets" should be worded to match.

**F2 (minor) — Abstract, §1.4, §7.2.** "The census and the ideal norms were recomputed with independent code" is stronger than the body supports.
- $q=49$ and $q=53$ ($N_0=q-1$) were "computed with `census_check.py` only", yet Theorem 1.7(a) at $q=53$ and the Table 2 rows for 49 and 53 rest on them.
- For $N_0=q-1$, $q\in\{37,41,43,47\}$, both programs delegate completeness to the same solver (CP-SAT).
- Only 19 of the 24 ideal norms were recomputed.

Fix: qualify the abstract and §1.4 accordingly, and flag $q=49,53$ in Theorem 1.7 as single-program results, or recompute them with a second method.

**F3 (minor) — Theorem 1.4, Theorem 1.7(a), references.** Several steps rest on [B26c], listed as "preprint, 2026" with no DOI or locator: the last clause of Theorem 1.4 ("one of the 24 classes"), the count of 8 or 24, and "equivalent to $\mathcal{L}_z$ [B26c, Corollary 1.4]". $\mathcal{L}_z$ and the index $z$ are never defined in this paper. Fix: give a locator, define $\mathcal{L}_z$, and state the hypotheses on $q$ under which [B26c, Thm 1.1, Cor. 1.4, Cor. 1.5] hold. The 8-class case ($4\nmid N_0$) follows directly from the three line-sum equations and needs no citation.

**F4 (minor) — §7.2, §8.2, counts.** "In all $85$ cases … agree with Table 1" cannot be derived from Table 1.
- The 21 prime powers $3\le q\le43$, $q=47$ give $\sum d(q-1)=103$ pairs $(q,N_0)$, or 82 with $N_0\ge2$. Adding the four $N_0=6$ runs gives 107 or 86, not 85.
- The "25 cases with $q\le13$, $q\ne3$" matches only if $N_0=1$ is counted, so the convention appears to change between counts.
- "116 cases" plus "the $q=53$ case twice" equals "118 lines" only under one particular reading ($103+12+1$).
- The log sizes "58, 22 and 1 lines" do not obviously match the gate's split of the three scripts (the third group has four cases).

Fix: print the explicit case list and one convention for $N_0=1$, and reconcile 85, 116, 118 and 58/22/1.

**F5 (minor) — §8.2, Lean battery.** "contradiction probe 0 contradictory (8 probed ok…)" and the summary "non-contradictory hypothesis sets" conflict with the same paragraph's statement that `no_two_values` has hypotheses that "are provably unsatisfiable". Fix: report 7 consistent and 1 contradictory by design, and correct the summary sentence.

**F6 (minor) — §8.2, statement sheet, ablation.** "20 needed, 2 unused" is wrong in the logical sense the text uses for `h3`. In `order_ten`, `h1 : 0 ≤ r₁` is equally redundant: $r_1\neq0\Rightarrow r_1=2r_3\Rightarrow r_3\ne0\Rightarrow r_3=2r_1\Rightarrow r_1=4r_1$. If "needed" means "the given proof script breaks", say so. Otherwise report 3 redundant hypotheses. Also explain why the linter flags `h3` but not the equally unused `hq`.

**F7 (minor) — §8.2, §9, gate.** "frozen before formalisation" appears twice, yet the same section concedes "The supplement's Lean core predates the gate", and that core is all eleven theorems verbatim. Only the alias file postdates the gate. The gate timestamps also show the prior-art window was 22:00:30–22:03:00 (150 seconds), with earlier records reused. Fix: say "before the bridge module was added", and state the duration and the reuse in §8.2.

**F8 (minor) — §1.1 versus `rho`, layer 10.** Lean `rho 1 = 1`, because $r=0$ lies in `Finset.range 1`, is coprime to 1 and satisfies $3\cdot0<1$. The paper's $\rho(1)=\#\{0<r<1/3\}=0$. This is harmless, since $\rho(1)$ is unused, but the definitions differ. `bridge_rho_eq` and `bridge_tau_eq` are `rfl` against the Lean body itself, so they bridge nothing to the paper's definition. The `Bridge.lean` docstring ("introduces no new definitions") contradicts the existence of `rho` and `tau`. Fix: add `0 < r` or state the $m=1$ discrepancy, and describe layer 10 as naming only.

**F9 (minor) — Statement sheet, `rho_tau_values`.** The sheet prints "$\rho(5)=\tau(5)=\rho(7)=2$", but Lean has `rho 5 = 1 ∧ tau 5 = 1 ∧ rho 7 = 2`. The docstring "Sample values used in Table 3" is inaccurate: Table 3's $m=14,18$ are absent and $m=4,6,10$ (not in Table 3) are present. The sheet's "§1/§7 definitions" should read §1.1.

**F10 (minor) — §1.3, §1.4, §7.5, §8.1.**
- §1.3 says "the interval step and the counting step of Lemma 3.2". The interval step belongs to Lemma 4.2, as §8.1 says.
- §1.4 says "the finite combinatorics of §§3–4 are formalised". The order bookkeeping of Lemma 4.4 (which terms of (C2) survive) is not formalised; only the final two-real-number step is.
- §8.1 writes "`order_two` (Lemma 4.1), `order_ten` (Lemma 4.4)", which reads as the lemmas themselves. Write "a step of".
- §1.4 says "the lemmas of §3 are checked by computer (§7)". §7.5 checks only Lemmas 3.1 and 3.2; Lemma 3.3 appears only in the §8.2 re-implementation.
- `moments.py` "checks … Lemma 3.2 for $q\in\{7,9,13,31\}$", but Lemma 3.2 needs $3\mid q-1$, which excludes $q=9$.
- `values.py` "showing finitely many values exactly for $m\in\{3,4,6,10\}$": a finite run cannot show this. Say "value sets independent of $q$ in the range tested".

**F11 (minor) — Theorems 1.5 and 1.7(c), §9.** "are the sporadic examples of Rodgers' thesis" is asserted as fact while "We could not read [R12]". The identification is valid only if Rodgers' examples admit the cyclic group of order $q^2+q+1$ (then Theorem 1.7 gives uniqueness), and this is known here only second-hand. The matching group orders are stabilisers in $M$, not full stabilisers, since `nauty` was run only for $q\le25$. Fix: state the identification as conditional on the report in [I25], or say "agree in parameter, number and group order with".

**F12 (minor) — Edge cases.**
- Theorems 1.5 and 1.7 say "$q\le43$", "$q\le53$ a prime power", but $q=2$ appears in neither table. It is trivial ($N_0=1$), so say so or write $3\le q$.
- Conjecture 1.8 at $q=3$ and at $q=2$ predicts parameter 0 (the empty class). Exclude these or note they are vacuous.
- "$3(q^3-1)/4$ for $\mathcal{L}_z$" holds only for $e=1$ (Table 2 has 1092 at $q=9$). This is fine within (a), but say "$q$ prime".

**F13 (minor) — Abstract.** By my count it is about 380–400 words, above the 300 limit. "the author's quartic construction" is unexplained there.

**F14 (minor) — References and E-scope.**
- [B26a] and [BD99] are listed but never cited by key.
- The [B26d] title is garbled ("with a Lean 4 core the Smith group…").
- §8.2 says Lemmas 3.1 and 3.2 "are cited or restated", but the paper gives no reference for either. The gate names Singer and Lidl–Niederreiter, and neither is in the list. Add them.
- The gate and scout use different keys ([B26o], [4], [10], [11], [16]–[18]) from the paper; give a concordance.
- §9 says "Not checked: … zbMATH" in one paragraph and "zbMATH Open (51 records)" in the next. Make clear these are two searches.
- Novelty wording is otherwise within the gate. $q=17$ is credited to [B26d], and no first-ness is claimed beyond the search record.

**F15 (minor) — Presentation.**
- LaTeX debris appears in the table headers ("`| p{2.6cm}p{7.2cm}}`", "`| }`").
- "*Proof (Proof of Theorem …).*" is doubled.
- The proof of Theorem 1.1 cites "(1)", but no display is numbered.
- Proposition 2.1(i) has no content, yet Lemma 4.2 cites it for the formula $(q+1)e_0+2\operatorname{Re}(e_j\Psi_0u)$. State that formula in 2.1(i).
- Symbols are overloaded: $\rho$ (count, automorphism, $\hat c_j\Psi_0/N_0$), $\tau$ (count, automorphism), $\varphi$ (Euler, quadratic character, semilinear map), $c_0$ ($c(D_0)$ and $e_j-\hat c_j/N_0$), $x$.
- The header reads "Final version … independent full-remit review (layer 12) … applied" on a text still under review.
- "the series' earlier scout records" is internal jargon.

**F16 (informational) — Conjecture 1.3 versus Theorem 1.4.** Of the 24 verified cases, only $(N_0,q)=(5,41)$ and $(5,61)$ satisfy $q>Q(N_0)$, since $Q(5)=2.5^4\approx39.06$. The numerical evidence therefore makes Theorem 1.4 unconditional in just these two instances. Say so. Consider applying Proposition 4.3 directly with the computed $\prod_u\max|S_u|$, which `ideal.py` already outputs.

**F17 (informational) — Gate.**
- The Scope paragraph lists orthogonality and the Singer difference set as `EXISTS-FULL`, while rows C10 and C11 say `EXISTS-PARTIAL`.
- C9 mis-transcribes Proposition 2.1(ii) and (iii): parentheses are missing, and so is $\chi^j(\mathrm{N}d)$ on the first sum.
- C2 lists `norm_step` for Theorem 1.2, although §5 says Proposition 4.3 is not needed.

**Checked, no issue:**
- (A) The $\tau(m)=0$ list and its proof; $\varphi/\tau=10$ at $m=22$.
- (A) Proposition 2.1(ii),(iii) and (C1)–(C3).
- (A) Lemma 3.1 ($q(q^3-1)-q(q-1)=q^2(q^2-1)$), Lemma 3.2 and Lemma 3.3.
- (A) Lemma 4.1, Lemma 4.2 (constants $5/6$, $25/12$, $N_0^2/9$), Proposition 4.3 and Lemma 4.4 (all surviving terms verified).
- (A) The thresholds and residual $q$-lists in the proof of Theorem 1.2.
- (A) Theorem 1.6(i)–(iii), including $q=4$, the $r$-part of $|\mathrm{P}\Gamma\mathrm{L}(4,q)|$, the normaliser argument and the polarity formula.
- (B) All eleven Lean statements match the sheet apart from F8 and F9. The line anchors and the 115/35/53 line counts resolve, and the "not formalised" list is honest.
- (C) The counts 24 declarations, 26 constants, 22 ablation jobs, 8+5 probes and 13 satisfiability statements are consistent, and the five surviving mutants are indeed true statements.
- (D) $|G(N_0)|$ and $|M|$; every stabiliser in Table 2 equals $|M|$ divided by the orbit length; the class totals 24, 88 and 856; all parameter and complement arithmetic in Tables 1–2; the 24 and 19 cases of Table 3 with their $\rho$ values; the $n$ values of §7.2.
- (H) §1.3 and §8 state plainly what the Lean core does not establish, apart from F10.