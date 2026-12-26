**Verdict: minor revision.** The mathematics checks out as stated; the remaining problems are inconsistencies in the computational provenance, a few unclear numbers, and presentation, and I found no new error introduced by the round-1 corrections.

1. **F1 (minor) — §7.1, Table 1 versus §7.2.**
   - §7.1 says "the lines with $q\ge41$ and the further cases come from `table2.py` and `table3.py`".
   - Table 1 lists $q=49$ with "$2,3,6,48$" and $q=53$ with $N_0=52$.
   - §7.2 says $(49,2)$, $(49,3)$, $(49,48)$ and $(53,52)$ "were computed by `census_check.py` only" and "are not in the paper's logs".
   - *Why it matters:* the provenance of these Table 1 rows is stated two incompatible ways.
   - *Fix:* mark these rows in Table 1 as census_check-only, or restrict the §7.1 sentence.

2. **F2 (minor) — Table 1, last row.**
   - The row "$61,67,73$ | $6$ (only $N_0$ run)" contradicts the abstract and §1.2 ("for $q=61,67,73$ only $N_0\in\{2,3,6\}$").
   - It also contradicts §7.2, where $N_0\in\{2,3\}$ were run for these $q$.
   - *Fix:* write "$2,3,6$ ($2,3$ by census_check only)".

3. **F3 (minor) — §8.2, Supplement.**
   - The section claims the scripts were "re-run from a fresh copy on two independent machines".
   - It then concedes that `code/table2.py` "was not completed for its remaining jobs ($q=61,67,73,49,53,59$)". So the shipped `table2.log` lines for $N_0=6$, $q=49,61,67,73$ were not reproduced by the author's program on machine 1.
   - The job list includes $q=53$, which §7.2 says is absent from the paper's logs, and $q=59$, which appears nowhere else except as future work in §10(4).
   - *Why it matters:* this is a mild overclaim, and the job list is unexplained.
   - *Fix:*
     - State which lines remain unreproduced by `table2.py`, and on which machine.
     - Explain the $q=53,59$ jobs (aborted or never logged).
     - Capitalise "the shipped logs…".

4. **F4 (minor) — §7.2, final sentence.**
   - The text reads "For the sixteen pairs with $N_0=q-1$, the classes saved … are the same sets as the shipped data files."
   - There are $22$ prime powers $2\le q\le47$ (one pair $N_0=q-1$ each), plus $49$ and $53$; none of these counts gives sixteen.
   - *Fix:* list the sixteen pairs, or state the criterion (e.g. pairs with non-trivial classes, data files shipped).

5. **F5 (minor) — Abstract.**
   - The abstract is about 340 words, above the 130–300 limit.
   - It uses $e_j$ without defining it.
   - *Fix:* shorten; for example, move the census and Rodgers comparison to one sentence and drop the boundary-condition detail.

6. **F6 (minor) — Header and §§7–8, house format.**
   - "Final version, 2026-12-23" functions as a version label.
   - Version tokens appear in the text: "OR-Tools 9.15", "Lean 4.25.0, Mathlib v4.25.0".
   - The text also refers to "machine 1".
   - *Fix:* move version and host details to the supplement README, and keep only the commit pin.

7. **F7 (minor) — §9 and references.**
   - "the examples of Govaerts–Penttila ($q=4$) and Gavrilyuk–Metsch ($q=5$)" are named without references.
   - *Fix:* add references, or attribute them explicitly "as recorded in [I25]".

8. **F8 (informational) — §1 and the citation to [B26c].**
   - The standard characterisation "every real $c$ whose line sums all lie in $\{0,1\}$ arises this way" is cited to [B26c, §1], an unavailable manuscript.
   - *Fix:* cite a published source, e.g. [P91] or [CL82], for the row-space characterisation.

9. **F9 (informational) — Lean docstring of `tau_zero_list`.**
   - The docstring reads "(the cubic case of the finite-monodromy list)". This is an interpretive claim the paper deliberately withdrew (gate addendum C21).
   - *Fix:* drop the parenthesis, or leave it but do not echo it in the paper.

10. **F10 (informational) — §8.2, ablation.**
    - "20 probes fail without the hypothesis" could be read as 20 hypotheses being necessary.
    - The statement sheet notes that `h1` of `order_ten` is logically redundant.
    - *Fix:* add "(proof dependence, not logical necessity; `h1` of `order_ten` is logically redundant)" to §8.2 as well.

Checks with no issue found:

- **(A) Mathematics.** I re-derived all of the following and found no issue:
  - Theorem 1.1 and Proposition 2.1 (signs, $S_0=q$, Fourier convention).
  - Lemma 3.1 (inner sums $q^3-1$ and $-1$; total $q^2(q^2-1)$).
  - Lemma 3.2.
  - Lemma 3.3, via Waterhouse, $p\nmid a$ and no rational 2-torsion.
  - Lemma 4.1 (the bound $\sqrt q\le(N_0+8)/4$).
  - Lemma 4.2 ($|\hat c_j|\le5N_0/6q$, giving $q\le25N_0^2/12$; the $e_j$ step giving $q\le N_0^2/9$).
  - Proposition 4.3, where $\rho+\tau=\varphi/2$ gives $q^\tau>(N_0/2)^\varphi$.
  - Lemma 4.4 (term bookkeeping at orders 5 and 3 and the $\sigma_3$ step).
  - The thresholds and the residual lists of Theorem 1.2 (7/19/79).
  - The $\tau(m)=0$ classification argument.
  - Theorem 1.6:
    - Zsigmondy and the $q=4$ case; $r$-part of $|\mathrm{P\Gamma L}(4,q)|$; fixed point and plane; normaliser equal to $M$.
    - The Sylow argument in (ii); the centraliser in (i).
    - The polarity formula $((q+1)\sum c-x)/(q^2+q)$.
  - The divisibility argument in Theorem 1.7(c).
  - Conjecture 1.8 against the census ($q=11,23,27,47$; $8,32$).
- **(B) Lean correspondence.** All eleven statements, `rho`/`tau` (including the `rho 1 = 1` caveat), the 19 conjuncts and the bridges match the statement sheet. The "not formalised" list is complete.
- **(C) Battery figures.** The figures are internally consistent: 24 = 11+11+2; 26 constants; 22 ablation jobs = 4+3+1+3+1+2+4+4; 8+5 = 13 probed statements. The five mutation survivors are true statements.
- **(D) Numbers.**
  - Every stabiliser equals $3e(q^3-1)/\text{orbit length}$.
  - The Table 1 complement relation holds in every row.
  - Table 3 has 24 cases, 19 with $q\le43$, and the $\rho$ values are correct.
  - The census accounting adds up: $104+12+2=118$; $81+4=85$; $22+1+4+6=33$; $n=40,42,46,48,52,54$; `direct.log` covers $25$.
  - $Q(5)=39.0625$.
- **(E) Prior art.** Waterhouse, Singer, orthogonality, Zsigmondy and [P91] are cited, not claimed. Novelty is limited to the search record.
- **(H) Interpretation gap.** It is stated plainly in §1.3, §8.1 and §8.2.
- **Round-1 corrections.** These were checked and no new error was found:
  - Proposition 2.1(i) and (ii).
  - $(j\in\mathbb Z/N_0)$ in Theorem 1.1.
  - $m\nmid3$ in Proposition 4.3.
  - The 118/85/33 accounting.
  - The withdrawal of the value-finiteness claim.
  - The Rodgers identification wording.