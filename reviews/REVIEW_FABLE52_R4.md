**Verdict: minor revision** — I found no mathematical error in the proofs or in the Lean↔paper correspondence, but the verification record overclaims in two places, parts of two theorems rest on an inaccessible manuscript, and there are several inconsistencies in tables and records.

Scope of this review: REVIEW_TRIAGE.md was not supplied, so I could not match round-1 findings to dispositions item by item. I checked the corrections visible in the gate's reconciliation addendum against the current text (F17), and re-derived the mathematics and the numbers from the text. Nothing was compiled or re-run.

**F1 (minor, required) — §1.2 Thm 1.4, Thm 1.7(a), §1 "[B26c, §1]".** Three things rest on [B26c], which is "unpublished … and is not publicly available". They are the "Hence … one of the 24 classes of [B26c, Theorem 1.1]" clause of Theorem 1.4, the statement that the classes of [FMX15; DDMR16] "are equivalent to $\mathcal L_z$ [B26c, Corollary 1.4]", and the basic fact that every real $c$ with line sums in $\{0,1\}$ is a point function. A referee cannot check these. Fix: deposit [B26c] with the supplement, or state those clauses as conditional on it. Cite a public source ([CL82]/[P91]) for the point-function characterisation. For $4\nmid N_0$ replace the citation of Corollary 1.5 by the one-line direct argument ($c$ constant on $P$, $E^*$, $\pi$ gives a union of $\mathrm{star}(P)$, $\mathrm{lines}(\pi)$, $\Omega$).

**F2 (minor, required) — header vs §8.2, supplement reproduction.** The header says "all scripts on two machines". §8.2 says `table2.py` "was not completed for its remaining jobs ($q=61,67,73,49,53,59$)", does not mention `table3.py` or the source of `table4.log` at all, and names only "machine 1" for any specific result. So the lines of `table2.log` beyond $q=47$ and the logs `table3a/b/c`, `table4` are not reported as reproduced. Fix: change the header to what was done, and list per script and per machine what was reproduced and what was not.

**F3 (minor, required) — header and §8.2, layer 12.** The header lists "independent full-remit review (layer 12) … applied" on a text titled "Final version", and §8.2 says "each frozen revision was dispatched … to four reviewer families". That review is still in progress on this revision. Fix: state the layer as "in progress, see REVIEW_TRIAGE.md" until the last round is closed, and drop "Final version" until then.

**F4 (minor) — records timeline.** The gate has `formalization_started_at: 2026-12-23T22:03:30Z`. The paper is dated 2026-12-23, and the addendum, also dated 2026-12-23, is "after the round-1 to round-3 reviews". That puts project creation, battery, layers 10–15 and three review rounds into under two hours. The request for this report also calls this text the revision "after the round-1" reviews. Fix: reconcile the dates and round numbering across the header, GATE.md and REVIEW_TRIAGE.md.

**F5 (minor) — GATE.md, frozen sheet vs addendum.** The addendum says the sheet is verbatim "except for the key translation ([B26o]→[B26c] …)", but row C4 still reads "[B26o, Thm 1.1]". Row C18 still says "116 cases" and row C21 still says $q\in\{7,9,13,31\}$ for Lemma 3.2; both are corrected only in the addendum, which is acceptable. Fix: either apply the key translation to C4 or stop claiming it was applied.

**F6 (minor) — Table 1, row $q=61,67,73$.** The row says "$6$ (only $N_0$ run)". §1.2 and §7.2 say $N_0\in\{2,3,6\}$ were run for these $q$ ($N_0=2,3$ by `census_check.py` only). Fix: write "$2,3,6$" with the provenance, or delete "(only $N_0$ run)".

**F7 (minor) — §7.1 and Theorem 1.5, provenance and scope.**
- §7.1 says the Table 1 lines "with $q\ge41$ and the further cases come from `table2.py` and `table3.py`". By §7.2 the rows $(49,2),(49,3),(49,48),(53,52)$ come from `census_check.py` only. Fix: correct the attribution.
- `table4.log` has no script named anywhere in §7. Fix: name it.
- Theorem 1.5 covers "the further cases listed in §7", but its parameter lists stop at $q=47$ and omit $q=53$ ($972$, $1404$). Fix: add $q=53$ to the lists or restrict the theorem to $q\le47$ and state $49,53$ separately.

**F8 (minor) — Theorem 1.7(c), logic of the hedge.** The text says the identification with Rodgers' examples holds "If the recorded group orders are those of the full stabilisers". The paper's own argument does not need that. Any collineation group of order $13626$ (resp. $15855$) fixing the class contains a cyclic subgroup of order $757$ (resp. $1057$). Theorem 1.6(i) and the census (one orbit with $x=336$, two with $x=495$) then give equivalence. The hypothesis actually needed is that the recorded groups are groups of collineations of $\mathrm{PG}(3,q)$ fixing the class, not, say, groups that include correlations. Fix: state that hypothesis and drop the "full stabilisers" condition.

**F9 (minor) — Conjecture 1.8 discussion.** "found by Rodgers [R12, §4.3]" gives a section of a thesis that §9 says "We could not read". Fix: cite as "[R12], as recorded in [I25, §5.1.8]", or state the source of the section number.

**F10 (minor) — §1, "This paper treats all orders".** The result for general $N_0$ is conditional on Conjecture 1.3 and on $q>Q(N_0)$; only two of the 24 tested cases fall in its range. Fix: write "treats all orders, unconditionally for $N_0\in\{2,3,6\}$ and conditionally otherwise".

**F11 (minor) — Abstract.**
- By my count it is about 320–330 words with formulas counted as words, above the 300 limit.
- It never says "Cameron–Liebler line classes" ("We study the $G(N_0)$-invariant classes").
- It uses $P$, $\pi$, $e_j$, $\tau$, $\rho$, $\varphi$ undefined.
- "19 of the 24 ideal norms" reads as if five disagreed. Fix: "the 19 recomputed of the 24".
- It mentions neither the Lean core of the title nor the dependence on [B26c] for the "16 classes".

**F12 (minor) — notation clashes.** Fix: rename the following.
- $\rho$ is $\rho(m)$, an automorphism (§1.2, §6) and $\hat c_j\Psi_0/N_0$ (Lemma 4.2).
- $\tau$ is $\tau(m)$ and an automorphism of $F$ (§6).
- $\varphi$ is Euler's function, the quadratic character (Lemma 3.3) and a semilinear map (§6).
- $x$ is the parameter, $x_l$ (Lemma 4.4) and an "angle" (§10).
- $c$ is the point function and "with $c$ odd" (§10).
- $E'$ is an elliptic curve beside the field $E$.

**F13 (minor) — Proposition 4.3 and §1.2 wording.**
- "order $m\ge3$ with $m\nmid3$" means $m\ge4$; say so.
- "only $(N_0,q)=(5,41)$ and $(5,61)$" indexes Table 3's $(m,q)$ cases by $N_0$. Fix: "only the cases $m=5$, $q=41,61$, taken with $N_0=5$". I confirmed that $N_0=m$ gives $q\le Q(N_0)$ for all other 22 cases.

**F14 (minor) — STATEMENT SHEET, "Not formalised".** The sheet's list omits items that §1.3 and §8.1 do list: the prose parts of Lemmas 4.1, 4.2, 4.4 (trace selection, lattice spacing, order-six case, Galois step). Fix: make the sheet's list match the paper's.

**F15 (minor) — §8.2 typography and "deposit".** "(records `REPRO.md`; logs in the deposit). the shipped logs" has a lower-case sentence start. The header says "the deposit is pinned by its SHA256SUMS", but §8.2 says the manifest covers the 70 files of the supplement zip. The records (`REPRO.md`, `GATE.md`, `LAYER*.md`, `records/…`) are not stated to be hashed. Fix: say exactly what is pinned.

**F16 (informational) — computational completeness.**
- For $N_0=q-1$, $q\in\{37,41,43,47\}$, both programs rely on CP-SAT's exhaustion status (different models, same solver).
- For $q=49,53$ there is one program only.
- So the "exactly" counts of Theorem 1.7(a) at $q=53$ and the absence of base classes at $q=43$ depend on solver completeness; existence is exact.
- `table2.py` apparently lists jobs for $q=49,53,59$ that produced no shipped log line.
- The paper discloses the first two points; add the completeness caveat to the statement of Theorem 1.7 and say what the `table2.py` jobs are.

**F17 (informational) — visible corrections.** Checked against the current text: C1 (all $j$), C3, C5, C7, C8 ($q>3$, $q>2$), C9, C11 (projective points), C15, C16, C17–C18 counts, C20–C21, C22 (`rho 1`), C25, C26. Each is made, and I found no new error introduced by them. The residue is F5, F6, F7.

**F18 (informational) — references.** All 18 entries are cited. Govaerts–Penttila and Gavrilyuk–Metsch are named in §9 without entries; add them or mark "as recorded in [I25]". The Lean docstring of `tau_zero_list` says "the cubic case of the finite-monodromy list", which the paper neither states nor supports; delete or explain.

**F19 (informational) — prior-art gate.** The gate is honestly described: about 2.5 minutes of automated queries, earlier scouts reused, [R12] unread. It is thin for the claims on $(23,240)$ and $(47,1056)$, since by the paper's own account [R12] used the same cyclic group for $q<150$. The hedged wording ("not found in the sources searched") is adequate; keep it everywhere. SCOUT row 11 says "$q=29,41$" where the paper says $29,41,53$.

**Checked; no issue.**

- **(A) Mathematics.**
  - §1.1: $|G(N_0)|$, the orbits $D_\kappa$, $g_3$ orbits on $\pi$, $n=N_0+g_3+1$; $\rho+\tau=\varphi/2$ for $m\ge4$; the proof that $\tau(m)=0$ exactly for $\{1,2,3,4,6,10\}$.
  - Proposition 2.1(i)–(iii), Theorem 1.1 and (C1)–(C3).
  - Lemma 3.1: $q(q^3-1)-q(q-1)=q^2(q^2-1)$, zero on $F$, mean $q$.
  - Lemma 3.2: Singer difference set, $S_j=\Psi_0u_w-1$, $(n_1-n_2)^2=-(q-1)^2/3$.
  - Lemma 3.3: Waterhouse, odd order gives no 2-torsion, monic model; includes $p=3$.
  - Lemma 4.1, including $p\mid a_0$ at $q=27$.
  - Lemma 4.2: $y-c_*=q\hat c_j/N_0$, constants $5/6$, $25/12$, $N_0^2/9$.
  - Proposition 4.3: fractional-ideal norm inequality, exponent $\varphi/\tau$.
  - Lemma 4.4: order bookkeeping at $2b$ in both cases, the $\sigma_3$ image, conjugates.
  - Theorem 1.4 and Theorem 1.2: thresholds $7$, $19$, $79$, and the exceptional lists $\{3,5\}$, $\{4,7,13,16\}$, $\{7,\dots,73\}$ all lie in the census.
  - Theorem 1.6: Zsigmondy exception only at $q=4$; $r\nmid e$; the $r$-part; fixed point and plane; normaliser; centraliser including $q=4$; $h(X)^\perp=h^*(X^\perp)$; the point-function formula.
  - The $q\in I_m$ argument of §10(1).
  - $\varphi/\tau=10$ at $m=22$, spot-checked for other small $m$.
- **(B) Lean.** All eleven statements and both definitions match the sheet and the paper's use. Line anchors and file lengths (115/37/53) agree with the sources shown. The `rho 1 = 1` discrepancy is disclosed. The sheet's remark that `h1` of `order_ten` is logically redundant is correct.
- **(C) Battery figures.** $24=11+11+2$; $26$ constants; $47=42+5$ with the five survivors true as described; $22$ ablation jobs equals the hypothesis count, $20+2$; $8+5=13$; $12+1$. All internally consistent.
- **(D) Numbers.**
  - Every Table 2 stabiliser equals $3e(q^3-1)$ divided by the orbit length.
  - $3(q^2+q+1)$ values; $757\mid13626$; $15855=15\cdot1057$ and the Sylow argument.
  - Table 1 parameters and complements.
  - Class counts $88$, $664$, $744$, $752$, $856$ follow from $8+4\cdot\#\text{base}$.
  - Table 3: 24 cases, 19 with $q\le43$, $m\mid q-1$, $\rho$ values.
  - $104+12+2=118$, $81+4=85$, $22+1+4+6=33$, $88$ lines $=85$ pairs, six pairs with $n>34$, sixteen $N_0=q-1$ files, eleven `stab.log` lines.
  - Statement numbering and cross-references.
- **(H) Interpretation gap.** §1.3, §8.1 and §8.2 say plainly what the core does not establish. The only overclaims of the apparatus are F2 and F3.