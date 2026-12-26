# LAYER 15 — claim by claim against the signed prior-art gate

Frozen revision: `PAPER.md` sha256 `d05135d776088e7344de414641934964dc603ed50e5b74c3cd11468e7a1c6127` (r3; r1 was `cf962742…`); gate
`GATE.md` (26 rows, decision `REFRAME`) and `SCOUT.md`.

| printed claim (order of the paper) | gate row | verdict and source | what the paper says |
|---|---|---|---|
| Theorem 1.1 (reduction) | C1 | `NONE-FOUND` — arXiv 33, zbMATH 51, Zenodo 13 (author's), OpenAlex 23, GitHub Lean 0, Mathlib 0; coverage limits recorded | claims it with the proof of §2; no first-ness beyond the search record |
| Theorem 1.2 (unconditional cases $N_0\in\{2,3,6\}$) | C2 | `NONE-FOUND` — [B26c] settles $N_0=4$ only | claims it; small $q$ from the exact census |
| Conjecture 1.3 ($H(m,q)$) | C3 | `NONE-FOUND` — conjecture, no proof; 24 computed cases | states as conjecture; the lower bound is stated as expected, not used |
| Theorem 1.4 (general $N_0$, conditional on $H$) | C4 | `NONE-FOUND` | claims it, conditional on Conjecture 1.3, citing [B26c] for the $G(\gcd(N_0,4))$ classes |
| Theorem 1.5 (census) | C5 | `EXISTS-PARTIAL` — $q\le19$, $N_0=q-1$ in [B26d]; $(q+1)^2/3$ in [FMRXZ21]; Rodgers [R12] via [I25]; rest not found | cites [B26d], [FMRXZ21], [R12], [I25]; claims the general-$N_0$ census and the new parameters with §9 limits |
| Theorem 1.6 (equivalence) | C6 | `EXISTS-PARTIAL` — standard Sylow/Zsigmondy [Zs92] argument, polarity identity classical [P91]; no earlier statement of (i),(ii) located | proves (i)–(iii) in §6, cites [Zs92]; no priority claim for the argument's ingredients |
| Theorem 1.7 (cyclic-group classes) | C7 | `EXISTS-PARTIAL` — (c) [R12] via [I25]; $q=17$ second-kind in [B26d]; (a) $q=29,41,53$ and (b) not found | cites [R12], [I25], [B26c], [B26d]; claims the new enumerations and the new classes (23,240), (47,1056); says "we did not find them elsewhere" |
| Conjecture 1.8 (a further family) | C8 | `NONE-FOUND` — conjecture | states as conjecture with the thin evidence named |
| Proposition 2.1 (line sums) | C9 | `NONE-FOUND` | claims it |
| Lemma 3.1 (second moment) | C10 | `EXISTS-PARTIAL` — character orthogonality (standard, e.g. [LN97, Ch. 5]) | proves it; no priority claimed |
| Lemma 3.2 (cube characters) | C11 | `EXISTS-PARTIAL` — Singer difference set (classical) | proves it; the counting step is formalised; no priority claimed |
| Lemma 3.3 (quadratic characters) | C12 | `EXISTS-FULL` — Waterhouse [W69] | cited, not proved |
| Lemma 4.1 (order 2) | C13 | `NONE-FOUND` | claims it; Lean `order_two` |
| Lemma 4.2 (order 3) | C14 | `NONE-FOUND` | claims it; Lean arithmetic steps |
| Proposition 4.3 (ideal criterion) | C15 | `NONE-FOUND` | claims it; Lean `norm_step` |
| Lemma 4.4 (orders 6 and 10) | C16 | `NONE-FOUND` | claims it; Lean `order_ten` |
| Remark 5.1 | — | audit row (follows from Theorems 1.4 and 1.5) | a remark, no novelty claim |
| §7.1 census: table.py, table2.py, table3.py, Table 1 | C17 | `NONE-FOUND` — own computation | reported with the $q$-lists and exact ranges |
| §7.2 independent recount: census_check.py, bf.c | C18 | `NONE-FOUND` — own computation | reported; 116 cases, 85 agree, $q=49,53$ by CP-SAT only |
| §7.3 equivalence and stabilisers: equiv.py, dualcomp.py, stab_check.py | C19 | `NONE-FOUND` — own computation; nauty [MP14] | reported |
| §7.4 ideal norms: ideal.py, ideal_check.py, Table 3 | C20 | `NONE-FOUND` — own computation | reported |
| §7.5 moments.py, values.py | C21 | `NONE-FOUND` — own computation | reported |
| §8 the eleven Lean theorems, axioms, not-formalised list | C22 | `NONE-FOUND` — no Lean/Isabelle/Coq development (GitHub 0, Mathlib 0) | reports the battery and the exact scope; no overclaim |
| §9 related work and novelty | C23 | `EXISTS-PARTIAL` — own scout agrees; limits repeated | says "not found in the sources searched" and cites the known inputs; no absolute first-ness |
| §10 further work, rule search | C24 | `NONE-FOUND` — exploratory | presents as exploratory; not claimed |
| §1/§8 meta: "the elementary inequalities and finite combinatorics of §§3–4 are formalised"; "checked by computer" | C25 | `NONE-FOUND` — audit rows checked in Layer 14 | states the scope and the not-formalised list |
| Supplement integrity and logs | C26 | `NONE-FOUND` — SHA256SUMS verified; logs reproduced | §8.2 states the reproduction and its checks |

## Notes

* The gate's `EXISTS-FULL` row is Lemma 3.3 (Waterhouse [W69]): cited, not claimed as new.
* `EXISTS-PARTIAL` rows (C5, C6, C7, C10, C11, C23) are worded as the gate allows: the paper says what the cited
  source provides and what was not located, without first-ness. The classes of Theorem 1.7(c) and the $q=17$
  class are cited to [R12], [I25], [B26d]; the classes $(23,240)$, $(47,1056)$ and those of Theorem 1.7(a) for
  $q=29,41,53$ are claimed only with the §9 search record.
* The "what is new" material names exactly the `NONE-FOUND` rows: the reduction (Theorem 1.1), the elimination
  results (Lemmas 4.1, 4.2, 4.4, Proposition 4.3), Theorem 1.4 (conditional), the general census (Theorem 1.5),
  Theorem 1.6, Theorem 1.7's new enumerations, and the formalised arithmetic.
* Coverage limits of the gate (paywalled issues through zbMATH indexing only, MathSciNet not searched, citing
  papers by title only, [R12] not read, private manuscripts) are repeated in §8.2 and §9.


## Notes after the review revisions

- The novelty claims are unchanged by the r2/r3 edits: Theorem 1.1's jestatement now covers j=0 (gate C1),
  Conjecture 1.3 is stated "for τ(m)≥1" (gate C3), Conjecture 1.8 excludes the vacuous q=3, 2 (gate C8), and the
  Rodgers identification is worded as "parameters of" / "consistent with" with the cyclic-subgroup argument
  (gate C7, `EXISTS-PARTIAL`). No claim was added or strengthened; §10(1) now records that q ∈ I_m for m∤3
  (an observation, not a novelty claim).
- [B26b] and [B26a] were removed from the reference list (not cited in the text); [BD99], [S38], [LN97] are cited
  (§9; §3); the key CP18 became CP19.
- The gate addendum lists the key concordance and the corrected transcriptions of C2, C3, C8, C9, C11, C15, C16,
  C21, C25.
