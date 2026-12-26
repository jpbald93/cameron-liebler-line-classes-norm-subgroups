**Verdict: minor revision** — the proofs of the numbered statements hold as stated on my check, but the revision contains one reversed inequality, one contradiction between §8.2 and the gate addendum, two reference defects, and several record inconsistencies.

`REVIEW_TRIAGE.md`, the logs and the supplement were not supplied. The round-1 check below is therefore against the gate's reconciliation addendum only, and counts that live in the logs are checked for internal consistency, not against the files.

**F1 (minor, mathematical misstatement) — Remark 5.1.** "can survive only when $(\frac{N_0}{2})^{\varphi(m)/\tau(m)}<q$" has the inequality reversed. Proposition 4.3 kills the component when $q>(N_0/2)^{\varphi(m)/\tau(m)}$, so survival requires $(N_0/2)^{\varphi(m)/\tau(m)}\ge q$. The gloss that follows ("$N_0$ large compared with $q^{\tau(m)/\varphi(m)}$") is the correct direction, so the sentence contradicts itself. Fix: replace "$<q$" by "$\ge q$" and add "under $H(m,q)$".

**F2 (minor) — §8.2 against gate addendum C26.** §8.2 says "`code/values.py` reproduce … `values.log`", but the addendum says "`logs/values.log` is not shipped; the fresh `values.py` output is in the reproduction records". There is then no deposited log to reproduce. This round-1 correction was not carried into the paper. Fix: say that `values.py` was re-run and its output recorded in `REPRO.md`, or ship the log and add it to `SHA256SUMS` (which changes the 70/71 count).

**F3 (minor) — References, abstract, Theorem 1.4.** Two defects, both linked to the round-1 key cleanup.
- [B26b] is in the reference list and is cited nowhere in the text.
- "built from the author's quartic construction" (abstract and Theorem 1.4) now has no reference, since the addendum records that [B26a] was removed.

Fix: cite [B26b] where it is used (the natural places are the $\tau(m)=0$ list in §1.1 or §7.5; the Lean docstring's "finite-monodromy list" points to it) or delete it. Either restore a reference for the quartic construction or reword to "the classes $\mathcal L_z$ of [B26c]". CP19, S38 and LN97 are also appended out of order.

**F4 (minor) — Theorem 1.4, Theorem 1.7(a), §1.** Three steps rest on [B26c], an "unpublished accompanying manuscript" with no DOI and not stated to be in the deposit:
- the "Hence" clause of Theorem 1.4 (the 24 classes);
- the equivalence of [FMX15; DDMR16] with $\mathcal L_z$ ("Corollary 1.4");
- existence and uniqueness of the point function ("[B26c, §1]").

A reader cannot verify these. The proof of Theorem 1.4 cites "Corollary 1.5" while Theorem 1.7(a) cites "Corollary 1.4"; confirm both numbers. Fix: deposit [B26c] with an identifier or include it in the supplement, state its hypotheses on $q$ explicitly, and cite a published source for the point-function fact. The first conclusion of Theorem 1.4 ($G(\gcd(N_0,4))$-invariance) does not depend on [B26c]; say so.

**F5 (minor) — §7.2, §8.2, Theorem 1.5: the figure 85.** By direct count, the range $3\le q\le43$, $q=47$ has 103 pairs $(q,N_0)$ with $N_0\mid q-1$, of which 82 have $N_0\ge2$. Adding the four $N_0=6$ runs gives 86 or 107. The "$85$ … cases of the paper's logs" matches neither. So at least one pair asserted in Theorem 1.5 and Table 1 is not in `logs/table*.log`, or the logs contain some $N_0=1$ lines. The line counts "58, 22 and 1 … plus the `table4.log` lines" do not settle it. Fix: list which pairs are in the paper's logs, which rest on `census_check.py` alone, and how $N_0=1$ is handled. (The figures 104, 12, 2, 118, 119, 25 and the six pairs with $n>34$ all check.)

**F6 (minor) — §7.2, Theorem 1.7, abstract: completeness for $n>34$.** For $N_0=q-1$, $q\in\{37,41,43,47,49,53\}$, both programs obtain completeness from CP-SAT. These include the cases with the new classes at $q=41,47,53$. Existence is solid because candidates are checked exactly. The word "exactly" in Theorem 1.7(a),(b) for these $q$, and the absence of further classes, rest on one solver's completeness report; for $q=49,53$ they rest on one program. The body admits this ("for the most part", "one program only"), but the abstract does not. Fix: add a clause to the abstract and to Theorem 1.7 that the $n>34$ cases are complete only by CP-SAT in both programs, or give a solver-free check for these cases.

**F7 (minor) — §8.2, Lean battery.** "contradiction probe: 0 statements found contradictory, 8 statements with hypotheses probed without deriving `False`" conflicts with the same paragraph. `no_two_values` is one of the eight and its hypotheses are contradictory by design (the satisfiability line says so). Fix: report 7 probed without `False` and 1 with intentionally inconsistent hypotheses, or explain why the probe does not see it.

**F8 (minor) — Statement Sheet.** "`NormCL2/Bridge.lean` (35 lines)" is inconsistent with the anchor `bridge_tau_eq` at `Bridge.lean:35`. A blank line and `end NormCL2` follow, so the file as supplied has 37 lines. Fix the count. All other anchors resolve on the supplied text, including `Core.lean` at 115 lines and `Check.lean` at 53.

**F9 (minor) — Gate reconciliation addendum.** The addendum is incomplete and in one place does not correct what it says it corrects.
- **C9.** The "corrected" formulas are again printed without the parentheses, and in (iii) the factor $\chi^j(\mathrm N d)$ is missing from the first sum. The paper's Proposition 2.1 is correct.
- **C3.** The frozen row lacks the paper's hypothesis $\tau(m)\ge1$.
- **C8.** The frozen row lacks $q>3$ and $q>2$.
- **C21.** "finite exactly for $m\in\{3,4,6,10\}$" against the paper's "small only for".
- **C25.** It quotes "The elementary inequalities and the finite combinatorics of §§3–4 are formalised", which the paper no longer says (§1.4: "Selected arithmetic inequalities").
- **C4, C7.** The rows still carry the keys "[B26o]" and "[11, §5.1.8]".

Fix: add these to the addendum and print C9 correctly.

**F10 (minor) — Proof of Theorem 1.2.** "Lemma 4.4 needs only the vanishing of orders 2, 3, 12 and 30" is false as a general statement. The order-6 step also needs every pair $(l,2b-l)$ of other orders to vanish, for example both of order 9. It is true for $N_0\in\{2,3,6\}$, where only orders 1, 2, 3, 6 exist. Fix: "for $N_0\mid6$ the hypothesis of Lemma 4.4 reduces to the vanishing of orders 2 and 3".

**F11 (minor) — Abstract.**
- "a component of any other order $m$ vanishes for $q>(N_0/2)^{\varphi(m)/\tau(m)}$" literally includes $m=4$, where $\tau=0$. Say "of any order $m$ with $\tau(m)\ge1$".
- "Hence for $N_0\in\{2,3,6\}$ every … class is trivial" hides that the small $q$ are settled by computation (Theorem 1.2).
- The Lemma 4.4 hypothesis $e_j=0$ is omitted.
- By my count the abstract is at or just above 300 words, depending on how formulas are tokenised. Verify against the 130–300 rule.
- No citations appear in the abstract; no issue there.

**F12 (minor) — Notation.** Several symbols are overloaded:
- $\rho$ is $\rho(m)$, the number $\hat c_j\Psi_0/N_0$ in Lemma 4.2, and an automorphism in §6;
- $\tau$ is $\tau(m)$ and an automorphism of $F$;
- $\varphi$ is Euler's function, the quadratic character and a semilinear map;
- $c_0$ in Lemma 4.2 clashes with $c_\kappa$ at $\kappa=0$;
- (C1)–(C3) in §2 clash with the gate ids C1–C26.

Rename the local symbols.

**F13 (minor) — Small wording and consistency slips.**
- §8.2: "it exposed the `rho 1` agreement" should read "disagreement".
- §8.2: "`review/ideal_check.py` the 20 lines of `ideal.log`" is ambiguous with `logs/ideal.log` from `ideal.py` (24 cases). Give the path.
- §7.4: "its index is $\mathrm N(I_m)$, and $\prod_u\max|S_u|$" is a fragment.
- Theorem 1.7(c): "the cyclic group of Theorem 1.7" should be "of Theorem 1.6(i)".
- Theorem 1.7(c): "orders 13626 and 15855" should be attached to $q=27$ and $q=32$ respectively.
- Table 1: the row "$49$ … $6$ (only $N_0$ run)" disagrees with §7.2 and Table 2, where $q=49$ was also run for $N_0=2,3,48$.
- §8.2: "24 at $q=5,13$ for $N_0=4,12$" is loose, since $12\nmid 4$.
- §1.4: "the lemmas of §3 are checked by computer" should be "spot-checked at the listed $q$".
- Table 2: "not found in the literature" should be "in the sources searched", since [R12] was not read and covers $q=23,47$.
- §8.1 omits Conjecture 1.3's computations from "Not formalised", while §1.3 lists them.
- Neither list mentions that $\tau(m)=0$ for $m>60$ and "largest exponent 10 at $m=22$ for $m\le3000$" are prose or computation only.

**F14 (informational) — §7.1–7.2.** The Gray-code test works modulo $2147483629$. "No solution is lost" requires the chosen basis matrix to be invertible modulo that prime. State that this is checked.

**F15 (informational) — §8.1, Bridge.** `bridge_rho_eq` and `bridge_tau_eq` are `rfl` restatements of the Lean definitions, not of the paper's $\rho,\tau$. The docstrings say "of the paper's". The "bridge inventory: 2 notions, both with a bridge" therefore records a vacuous bridge. The paper concedes "adds no mathematical statement"; the docstring should match.

**F16 (informational) — Proposition 4.3.** "$m\ge3$ with $m\nmid3$" means $m\ge4$. $H(m,q)$ is defined only for $\tau(m)\ge1$, so the "in particular" clause should carry that restriction.

**Round-1 corrections (per the addendum).**
- C1 ($j=0$ included in Theorem 1.1): made, consistent in abstract and proof.
- C2 (`norm_step` not a target of Theorem 1.2): made.
- C10, C11 (cited as [LN97], [S38]): made.
- C17–C18 accounting (119, 118, 116, 85, 25): made, and consistent between §7.2 and §8.2, subject to F5.
- C20–C21 wording (`ideal.py`, §7.5): made, and consistent with §1.4.
- C22 (`rho 1 = 1`): made in §8.1, the Bridge docstring and the Sheet.
- Search window: made.
- New or residual defects: F1 (reversed inequality), F2 (C26 not propagated), F3 (key cleanup left one orphan and one dangling attribution), F9 (C9 restated wrongly).

**Checked; no issue.**
- **(A) Mathematics.** Proposition 2.1, Theorem 1.1 and (C1)–(C3). Lemma 3.1 ($q(q^3-1)-q(q-1)$, vanishing on $F$). Lemma 3.2 (incl. $3n_1n_2=q^2+q+1$, $(n_1-n_2)^2=-(q-1)^2/3$). Lemma 3.3 (odd order gives no 2-torsion, $p=3$ included; Waterhouse cited in the form used). Lemma 4.1 (the bound and $q\ge7$). Lemma 4.2 ($y-c_0=q\hat c_j/N_0$, $5\sqrt3/(6\sqrt q)\ge1/N_0$, $N_0^2/9<25N_0^2/12$). Proposition 4.3, including the $\rho+\tau=\varphi/2$ step. Lemma 4.4 (the terms $l=b,5b$ and $l=b,3b,7b,9b$, and the $\sigma_3$ image). Theorem 1.4 and $Q(N_0)$; $Q(5)=39.06$ and the two instances $(5,41)$, $(5,61)$. The small-$q$ lists in Theorem 1.2. The $\tau(m)=0$ proof. Theorem 1.6 in full (the $r$-part, $q=4$ with $r=7$, fixed point and plane, normaliser, centraliser, the polarity formula and $h(X)^\perp=h^*(X^\perp)$). The $e(q-1)$ substitutions. The arithmetic in Theorem 1.7(c) ($757$ prime, $1057=7\cdot151$, $7\nmid150$). Conjecture 1.8's residue classes and the floor/ceiling identities.
- **(B) Lean correspondence.** All eleven statements and both definitions match the Sheet in domain, hypotheses and conclusion. The 19 conjuncts match. The 22 ablation jobs equal the hypothesis count. The five surviving mutants are true statements.
- **(D) Numbers.** Every Table 1 parameter and complement; the class counts 88, 664, 744, 752, 856; every Table 2 stabiliser as $3e(q^3-1)$ divided by orbit length; the 20/60/84/108 counts; Table 3's 24 cases, the 19 with $q\le43$, and all $\rho$ values; $n=N_0+g_3+1$ for the six large pairs; the statement numbering.
- **(E) Prior art.** §9 is scoped to the search record. Waterhouse, [LN97], [S38], [P91], [B26d] ($q=17$), [FMRXZ21] and Rodgers are cited and not claimed. No priority language beyond the search record, except the wording noted in F13.
- **(F) House format.** British spelling, no host names, no draft label, AI paragraph present.
- **(H) Interpretation gap.** Stated plainly in §1.3, §8.1 and §8.2.