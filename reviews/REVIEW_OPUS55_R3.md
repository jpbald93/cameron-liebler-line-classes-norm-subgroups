**Verdict: minor revision.** The mathematics checks out except for one hypothesis that was narrowed during the revision; that narrowing leaves Theorem 1.4 without a proof for orders divisible by 3, and the fix is a one-word change. The remaining findings are presentation and record inconsistencies.

**Round-1 corrections.** The round-1 corrections are present in the text:
- $j=0$ is now included in Theorem 1.1.
- The §7.2 accounting reads 118 pairs, 116 + 2, with 85 shared with the paper's logs.
- The §7.4 description of `ideal.py` now matches the ideal $I_m$.
- The §7.5 scope of Lemma 3.2 is corrected, and Lemma 3.3 is moved to the independent implementation.
- The `rho 1` discrepancy is disclosed.
- `values.log` is disclosed as absent.

One new error was introduced in the revision: F1.

1. **F1 (major) — §4, Proposition 4.3; §5, proof of Theorem 1.4.**
   - **What is wrong.** Proposition 4.3 now reads "Let $j$ have order $m\ge4$ with $3\nmid m$ (so $e_j=0$)". The frozen gate row C15 reads "$m\ge3$, $m\nmid3$".
   - **Why it matters.** As revised, the proposition excludes $m=9,12,15,18,\dots$. Yet the proof of Theorem 1.4 applies it to "every component of an order $m$ with $\tau(m)\ge1$ … in particular $12$, $20$, $30$". Table 3 also verifies $H(m,q)$ for $m=9,12,15,18$. So Theorem 1.4 is unproved, as written, whenever $N_0$ has a divisor $m$ with $3\mid m$ and $\tau(m)\ge1$.
   - **Why the fix works.** The proof needs only two facts:
     - Lemma 3.1, which requires $\chi^{3j}\ne1$, i.e. $m\nmid3$.
     - $e_j=0$, which holds whenever the order of $j$ does not divide 3.
     
     Both hold for every $m\ge4$.
   - **Fix.** Replace "$3\nmid m$" by "$m\nmid 3$" (equivalently drop the condition, given $m\ge4$). Record this correction in the gate addendum alongside C1/C2/C9.

2. **F2 (minor) — §7.1, Table 1, row $q=53$.**
   - **What is wrong.** The row lists only "$972$, $1404$". The caption rule says "the last listed parameter of a group is the complement of the first", and that rule requires $1836=q^2-1-972$.
   - **Evidence that these classes exist.** The total of $856$ classes reported in §7.2 equals $8+4(52+52+108)$. That count includes the $52$ complements with parameter $1836$.
   - **Fix.** Add $1836$ to the row.

3. **F3 (minor) — §7.1, Table 1, row $q=49$.**
   - **What is wrong.** The row puts "$N_0=48$: $1200=(q^2-1)/2$" in the column headed "further non-trivial parameters". Table 2, however, shows that these are only the four $\mathcal L_z$, i.e. [B26c] classes.
   - **Why it matters.** This contradicts the column heading, the convention used in every other row, and Theorem 1.5's statement that non-[B26c] classes occur only in the listed cases.
   - **Fix.** Move $N_0=48$ to the [B26c] column, or footnote it.

4. **F4 (minor) — §10(1).**
   - **What is wrong.** The text says "one has $q\in I_m$". The displayed computation gives $\sum_w A(w+a)\overline{A(w)}=-q^2$ with every summand in $I_m$, so it shows $q^2\in I_m$, not $q$.
   - **Fix.** Write $q^2\in I_m$. The conclusion that only $p$ divides $\mathrm N(I_m)$ is unaffected.

5. **F5 (minor) — §1.2 and §9, citation of [R12].**
   - **What is wrong.** The paper twice cites "[R12, §4.3]". It also states "We could not read [R12]".
   - **Why it matters.** Citing a section of a source the authors have not read is unsupported.
   - **Fix.** Cite "[R12] as recorded in [I25, §5.1.8]", and drop the section locator, or source it explicitly to [I25].

6. **F6 (minor) — §8.2, Lean battery, contradiction probe.**
   - **What is wrong.** The record says "0 statements found contradictory, 8 statements with hypotheses probed without deriving `False`". But `no_two_values` has hypotheses that derive `False`, and its own proof does exactly that. The same paragraph also says those hypotheses are unsatisfiable.
   - **Why it matters.** The two statements are mutually inconsistent as written.
   - **Fix.** State what the probe targets (e.g. the conclusion, or hypotheses other than the theorem's own), or report `no_two_values` as an expected contradiction.

7. **F7 (minor) — §8.2, supplement reproduction.**
   - **What is wrong.** The text says "`code/table.py`, `code/table2.py`, `code/table3.py` reproduce every line they share with `logs/table*.log` (58, 22 and 1 lines; plus the `table4.log` lines …)". The three counts sum to 81. §7.2 says the logs contain 85 pairs.
   - **Why it matters.** It is unclear whether the four $N_0=6$ cases at $q=49,61,67,73$ are among the reproduced lines, and whether the $q=8,32$ lines of `table4.log` duplicate any of the 81.
   - **Fix.** Give a per-file accounting that sums to 85.

8. **F8 (minor) — Abstract.**
   - **What is wrong.** The abstract is roughly 340 words, above the 300-word house limit. "Under the ideal hypothesis (verified in 24 cases)" suggests the 24 cases support Theorem 1.4. §1.2, however, says only $(5,41)$ and $(5,61)$ are instances of it.
   - **Fix.** Shorten the abstract, for example by dropping the sentence on the second program and condensing the census list. Write "(verified numerically in 24 cases, two of them within the range of the theorem)".

9. **F9 (minor) — §1.2, Theorem 1.4 parenthesis.**
   - **What is wrong.** The text reads "built from the author's quartic construction". The reference [B26a] was removed, per the gate addendum.
   - **Why it matters.** The phrase now points to an uncited source.
   - **Fix.** Cite it or delete the phrase.
   - **Also:** the theorem statement cites "[B26c, Theorem 1.1]", while the proof uses "Theorem 1.1 and Corollary 1.5". Align the two.

10. **F10 (informational) — Theorems 1.4 and 1.7(a); §6.**
    - **What it concerns.** Theorem 1.4 for $4\mid N_0$ and the non-equivalence claim in 1.7(a) ("equivalent to $\mathcal L_z$ [B26c, Corollary 1.4]") rest on [B26c].
    - **Why it matters.** [B26c] is an "unpublished accompanying manuscript".
    - **Fix.** State this dependence in §1.3, or deposit [B26c].

11. **F11 (informational) — References.** [CP19], [S38] and [LN97] are appended out of alphabetical order. Reorder them.

**Checks with no issue**
- Checked: Theorem 1.1 with $j=0$; Proposition 2.1(i)–(iii).
- Checked: Lemma 3.1 (the computation $q(q^3-1)-q(q-1)$); Lemma 3.2, including $(n_1-n_2)^2=-(q-1)^2/3$; Lemma 3.3 (sign, absence of 2-torsion).
- Checked: Lemma 4.1 (threshold $\sqrt q<(N_0+8)/4$); Lemma 4.2 ($5/6$ bound, $\sqrt3$ spacing, $25/12$); Lemma 4.4 (term bookkeeping at $2b$, the $\sigma_3$ image).
- Checked: Theorem 1.2 thresholds and the small-$q$ lists ($\{3,5\}$, $\{4,7,13,16\}$, the eleven values for $N_0=6$).
- Checked: the $\tau=0$ proof and $\varphi(22)/\tau(22)=10$.
- Checked: Theorem 1.6 (Zsigmondy with the $q=4$ exception, Sylow argument, normaliser, $|M|=3e(q^3-1)$, the polarity point-function formula); no issue.
- Checked: all Table 2 stabiliser orders as $3e(q^3-1)/\text{orbit}$; the orbit counts against Theorem 1.7(a)–(c); the group-order arguments in (c); no issue.
- Checked: the parameter formulas in Table 1 and Theorem 1.5 apart from F2/F3; the Table 3 count (24 cases, 19 with $q\le43$) and the $\rho$ values; the §7.2 pair counts (104, 81, 85, 33, 25) and the $n$ values (40–54); no issue.
- Checked: each Lean declaration against the statement sheet, including the domains, the $\sqrt3$ forms, `rho 1 = 1`, and the 19 conjuncts.
- Checked: the battery counts (24 declarations, 26 constants, 22 hypotheses, 5 mutation survivors all true, 8 statements with hypotheses and 5 without); no mismatch apart from F6.
- Checked: the "not formalised" lists in §1.3, §8.1 and the statement sheet are mutually consistent and honest; the interpretation gap is stated plainly; no issue.
- Checked: prior art. The cited inputs (Waterhouse, Singer, orthogonality, [P91], [FMRXZ21], [B26d], [I25]) are cited and not claimed, and no first-ness is claimed beyond the search record; no issue apart from F5.
- Checked: house format (British spelling, AI paragraph, no host names); no issue apart from F8.