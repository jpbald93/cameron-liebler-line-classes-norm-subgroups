**Verdict: minor revision.** The mathematics checks out and the round-1 corrections are in place, but one remark has a reversed inequality, one reproduction claim contradicts the record, and there are several bookkeeping and reference inconsistencies.

**F1 (major) — §5, Remark 5.1.** The remark says a component of order $m$ with $\tau(m)\ge1$ "can survive only when $(\frac{N_0}{2})^{\varphi(m)/\tau(m)}<q$, that is when $N_0$ is large compared with $q^{\tau(m)/\varphi(m)}$". This is the wrong way round. Proposition 4.3 under $H(m,q)$ kills the component when $q>(N_0/2)^{\varphi/\tau}$. Survival therefore requires $(N_0/2)^{\varphi(m)/\tau(m)}\ge q$. As printed, the first clause contradicts the second clause and Theorem 1.4. Fix: replace "$<q$" with "$\ge q$", and state the second clause as $N_0/2\ge q^{\tau(m)/\varphi(m)}$.

**F2 (major) — §8.2, Supplement.** The text says "`code/ideal.py`, `code/moments.py`, `code/values.py` reproduce `logs/ideal.log`, `moments.log`, `values.log`". The gate's reconciliation addendum (C26) states that "`logs/values.log` is not shipped; the fresh `values.py` output is in the reproduction records". A file that is not in the supplement cannot have been reproduced, so §8.2 overclaims. Fix: say that `values.py` was run and its output is recorded in `REPRO.md`, and that no shipped log exists to compare it against. Check that the "70 hashed files" count is consistent with this.

**F3 (minor) — References / §1.2, Abstract.** The phrase "built from the author's quartic construction" appears in the abstract and in Theorem 1.4. The addendum says the quartic-construction paper [B26a] "is not cited in the final paper and was removed from its reference list". The construction is therefore attributed but has no source. Conversely, [B26b] (sextic character sums) is in the reference list but is cited nowhere in the text. Fix: cite the quartic construction (restore [B26a], or point to [B26c] where it is defined) and either cite [B26b] or delete it.

**F4 (minor) — Abstract.** By my count the abstract runs to roughly 330 words, which exceeds the 300-word house limit. The parameter lists and the final verification sentence could be shortened.

**F5 (minor) — Abstract vs Theorem 1.1.** The abstract says the Fourier coefficients are "prescribed multiples of the character sums". After the round-1 correction, the identity holds for all $j$ and includes the shift $N_0e_j$, which is nonzero for $N_0\mid3j$, including $j=0$. Fix: write "prescribed affine functions of the character sums $\ldots$ (with $S_0=q$)", or similar.

**F6 (minor) — Proposition 4.3.** The hypothesis "$m\ge3$ with $m\nmid3$" is easily misread as $3\nmid m$, which would wrongly exclude $m=9,12,15,18$. These orders are used in Table 3. Fix: write "$m\ge4$", since $m\nmid3$ together with $m\ge3$ means exactly that. The gate row C15 has the same wording.

**F7 (minor) — Theorem 1.7(c).** "so the classes admit the cyclic group of Theorem 1.7" refers to the theorem from inside its own statement.

The argument given in (c) also goes further than the theorem claims. Granting [I25]'s group orders, each group contains a cyclic subgroup of order $q^2+q+1$. Theorem 1.6(i) and the census then force Rodgers' classes to be equivalent to the listed ones. The remaining caveat is that the full stabilisers for $q=27,32$ were not computed (nauty was run for $q\le25$ only). Fix: rephrase as "these groups contain a cyclic subgroup of order $q^2+q+1$, so by Theorem 1.6(i) and the census, Rodgers' classes, if the recorded orders are correct, are equivalent to the classes listed". Note that the comparison is between stabilisers in $M$ and the recorded full group orders.

**F8 (minor) — §1.3 vs §8.1, "Not formalised" lists.** §1.3 ends its list with "the computations of Theorems 1.5 and 1.7 and of Conjecture 1.3". §8.1 ends with "the computations of Theorems 1.5 and 1.7" and omits the Table 3 computations. Neither list mentions the integrality step $\hat c\in\mathbb Z$ of Lemma 4.1 separately from the "trace selection". Fix: make the two lists identical.

**F9 (minor) — §9, Searches (22 December 2026).** The text reads: "Mathlib (commit `1ccd71f8`, the v4.25.0 pin; the author's search of 22 December used `e533319`)". This places the 23 December gate's commit inside the paragraph describing the 22 December search. Fix: report `e533319` here, and `1ccd71f8` only in the prior-art-gate paragraph.

**F10 (minor) — §7.4.** The sentence "computes $\ldots$ the Hermite normal form $\ldots$; its index is $\mathrm N(I_m)$, and $\prod_u\max|S_u|$" is garbled. Fix: "…; its index is $\mathrm N(I_m)$. It also computes $\prod_u\max_w|S_{u}(w)|$."

**F11 (informational) — Gate.** Row C7 still uses the numeric key "[11, §5.1.8]", which the key translation in the addendum does not cover. Fix: change it to [I25, §5.1.8].

**F12 (informational) — §8.2, Lean battery.** The figure "12 of the 13 statements with a satisfiability question" has no derivation in the text. There are 8 statements with hypotheses and 5 hypothesis-free ones, which does not give 13 without a stated convention. Fix: name the 13 statements, or point to the battery record that lists them.

Checked, no issue found:

- **Theorem 1.1 and Proposition 2.1.** Signs, $S_0=q$, and the $j=0$ case are correct.
- **Lemma 3.1.** The total is $q(q^3-1)-q(q-1)$, and the averaging over $w$ gives $\max_w|S_j(w)|^2\ge q$.
- **Lemma 3.2.** The two-value case gives $(n_1-n_2)^2=-(q-1)^2/3<0$.
- **Lemma 3.3.** The parity, monic and irreducibility steps are correct.
- **Lemma 4.1.** The $(N_0+8)/4$ bound is correct.
- **Lemma 4.2.** $|\hat c_j|\le5N_0/(6q)$, which gives the $25N_0^2/12$ threshold.
- **Proposition 4.3.** The norm and Euler-factor step is correct, using $\rho+\tau=\varphi/2$.
- **Lemma 4.4.** The surviving terms are $l=b,3b,9b$, and $\sigma_3$ acts on $\mathbb Q(\zeta_{10})$.
- **Theorem 1.2 thresholds.** These are $q\ge7,19,79$, and the lists of residual $q$ are complete.
- **Theorem 1.6.**
  - The $r$-part of $|\mathrm{P\Gamma L}(4,q)|$ and the $q=4$ exception are handled correctly.
  - The normaliser of $R$ is $M$, the Sylow argument for (ii) is correct, and the polarity point-function formula is correct.
  - The substitution $\kappa\mapsto p^j\kappa+\beta$ has period $e$.
- **The $\tau(m)=0$ list and values.**
  - The $\tau(m)=0$ list and its proof are correct.
  - The values of $\rho$ and $\tau$ in Table 3 and in `rho_tau_values` are correct.
  - The maximum exponent 10 at $m=22$ is plausible.
- **Table 3.** There are 24 cases, 19 of them with $q\le43$, and $Q(5)=39.06$.
- **Stabilisers.** All values in Table 2 agree with $3e(q^3-1)/\text{orbit length}$.
- **Class counts.** 24, 88, 664, 744, 752 and 856 follow from (base classes)×4+8.
- **Parameter arithmetic.** All entries of Tables 1 and 2 are correct, including the complement rule $q^2+1-(x+2)$.
- **§7.2 accounting.** The figures 104+12+2=118, 119 runs, 25 direct cases, and six pairs with $n>34$ are correct.
- **Lean correspondence.** Every statement-sheet row matches its declaration. This includes the `rho 1` caveat and the ablation remarks about `hq`, `h3` and `h1`.
- **Battery bookkeeping.** The counts of 24 declarations, 26 constants and 22 ablation jobs are consistent, and the five mutation survivors are indeed true.
- **Prior art.** §9 is correctly scoped. Waterhouse, the classical character-sum facts and the polarity identity are cited and not claimed, and no first-ness claim is made beyond the search records.
- **Round-1 corrections.** The changes to the $j=0$ clause, the C2 Lean list, the recount accounting, the `ideal.py` wording and the §7.5 scope were all made. Apart from F2 and F5, they introduce no new error.