**Verdict: minor revision** — the mathematics and the numerical tables check out on recomputation, but Proposition 4.3 as printed does not cover the orders divisible by 3 to which the proof of Theorem 1.4 applies it, and several record-level inconsistencies remain.

Scope note: `REVIEW_TRIAGE.md`, the logs and the supplement README were not in the material I received. I checked the round-1 corrections against the GATE reconciliation addendum and the current text only, and could check the §7 claims for internal coherence only.

**F1 (major) — Proposition 4.3 / proof of Theorem 1.4.** The hypothesis reads "Let $j$ have order $m\ge4$ with $3\nmid m$ (so $e_j=0$)". The proof of Theorem 1.4 then applies it to "every component of an order $m$ with $\tau(m)\ge1$ … in particular $12$, $20$, $30$ and $5$", and Table 3 tests $m=9,12,15,18$. As printed, the proposition excludes $m=9,12,15,18,30,\dots$, so the proof of Theorem 1.4 is incomplete for every $N_0$ with such a divisor. The gate row C15 has "$m\nmid3$", and §10(1) also writes "$m\nmid3$", so this looks like a transposition. The proof itself only needs $e_{uj}=0$, i.e. $N_0\nmid3j$, which holds for every order $m\ge4$. Fix: "Let $j$ have order $m\ge4$ (so $m\nmid3$ and $e_{uj}=0$ for all units $u$)".

**F2 (minor) — §10(1).** "one has $q\in I_m$" is not what the displayed argument gives. $\sum_{w}A(w+a)\overline{A(w)}=-q^2$ with every summand in $I_m$ yields $q^2\in I_m$. That suffices for the stated conclusion (only $p$ divides $\mathrm N(I_m)$) but not for $q\in I_m$. Fix: write "$q^2\in I_m$", or supply an argument for $q$.

**F3 (minor) — §8.2, Lean battery.** "contradiction probe: 0 statements found contradictory, 8 statements with hypotheses probed without deriving `False`" conflicts with the next item, which says `no_two_values` has unsatisfiable hypotheses. `no_two_values` is one of the eight statements with hypotheses, and its hypotheses do derive `False`; that is the theorem. Either the figure is misreported or the probe failed on a known-contradictory set. Fix: report "1 contradictory by design (`no_two_values`), 7 probed without deriving `False`", or state the probe's limitation explicitly.

**F4 (minor) — Abstract, §1.4.** "A second, independent program recomputed the census" and "The census was recomputed with a second, independent program" overstate. The pairs $(49,48)$ and $(53,52)$ were computed by `census_check.py` only (§7.2, end of Theorem 1.7), and $(3,2)$ is not in the paper's logs. Theorem 1.2 at $q=3$, Theorem 1.7 at $q=49$, and Theorem 1.7(a) and the 856-class count at $q=53$ therefore rest on one program. Fix: add "except $N_0=q-1$ at $q=49,53$ (and $q=3$), computed once".

**F5 (minor) — Table 1, Theorem 1.5.** Four inconsistencies:
- Row $q=53$ lists $972$ and $1404$ but not $1836=q^2-1-972$. The caption rule "the last listed parameter … is the complement of the first with $+2$" fails there, although the 856 total requires the 52 classes with parameter 1836.
- Row $q=49$ lists "$N_0=48$: $1200$" as a "further" parameter. By Table 2 these are the [B26c] classes $\mathcal L_z$, which for $q=5,9,13,25,37$ are placed in the first row with "none".
- "$61,67,73$: $6$ (only $N_0$ run)" and Theorem 1.5's "for $q=49$ the cases computed are $N_0=6$ … and $N_0=48$; … for $q=61,67,73$ only $N_0=6$" contradict §7.2, where $N_0\in\{2,3\}$ were also run for $q=49,61,67,73$.
- "–" means "no other divisor $\ge2$" for $q=8,32$ but "not computed" for $q=53$.

Fix: add 1836; move $q=49$, $N_0=48$ to the [B26c] column; state which program ran which case; use distinct marks for "none" and "not run".

**F6 (minor) — §8.2, supplement reproduction.** "`table.py`, `table2.py`, `table3.py` reproduce every line they share with `logs/table*.log` (58, 22 and 1 lines; plus the `table4.log` lines, $q=8$ and $q=32$)". That is 81 lines plus 2, but §7.2 says the logs hold 85 pairs. I can match 58 to the odd $q$ with $5\le q\le37$ and $N_0\ge2$, but cannot reconcile the rest. Fix: give a per-log table (file, pairs, lines re-run) summing to 85, and say explicitly if any log line was not re-run. §7.1 also names only `table.py`; mention `table2.py`/`table3.py` there.

**F7 (minor) — STATEMENT SHEET.** "`NormCL2/Bridge.lean` (35 lines)" with `bridge_tau_eq` at line 35 is incompatible with the printed file, which continues with a blank line and `end NormCL2`. The file is 37 lines by my count; the anchors 32 and 35 themselves are right. `Core.lean` (115 lines, all eleven anchors) and `Check.lean` (53 lines) check out. Fix: correct the line count.

**F8 (minor) — GATE addendum.** Three points on the round-1 reconciliation:
- The C9 entry says the transcription "dropped parentheses" but then prints (ii) and (iii) again without them, and (iii) lacks the factor $\chi^j(\mathrm Nd)$ on the first sum. The paper's Proposition 2.1 is correct; the addendum is not.
- The addendum says corrections were "made in the rows named", yet rows C1 ("$j\ne0$"), C4 ("[B26o]"), C9, C18 ("116 cases") and C21 are unchanged, while C2 appears edited in place. Decide between a frozen sheet plus addendum and an edited sheet, and say which.
- C21 still asserts "`values.py` … finite exactly for $m\in\{3,4,6,10\}$". §7.5 now draws "no theoretical conclusion" and its counts ($31$, $41$ for $m=10$) do not support the assertion. The addendum is silent, and the `tau_zero_list` docstring ("the cubic case of the finite-monodromy list") carries the same unsupported remark. Record the retraction.

**F9 (minor) — §7.5.** "at the listed fields" lists no fields. Only $q=11,31$ for $m=10$ are named; "$7$ for $m=6$", "$42$ for $m=7$", "$40$ and $72$ for $m=8$" and others have no $q$. Since `values.log` is not shipped, these numbers are not traceable from the text. Fix: give $q$ for each count.

**F10 (minor) — Table 2, §9, dependence on [B26c].** Three load-bearing items rest on an "unpublished accompanying manuscript" that a reader cannot check: the "24 classes" conclusion of Theorem 1.4, the identification of $\mathcal L_z$, and the equivalence with [FMX15; DDMR16] via "Corollary 1.4". Table 2 also lists $\mathcal L_z$ at $q=13,25,37,49$ ($q\equiv1 \pmod{12}$), while §9 describes the published $(q^2-1)/2$ examples only for $q\equiv5,9\pmod{12}$ and says the survey has "only the family of [FMX15; DDMR16]". The paper should say whether the $q\equiv1\pmod{12}$ classes are claimed in [B26c] or known elsewhere. Also, "built from the author's quartic construction" (Theorem 1.4) has no reference now that [B26a] is removed. Fix: deposit or cite [B26c] retrievably, add the sentence on $q\equiv1\pmod{12}$, and restore or drop the quartic-construction phrase.

**F11 (informational) — Theorem 1.7(c).** "If the recorded group orders are those of the full stabilisers …" is stronger than needed. The paper's own argument shows any group of order $13626$ or $15855$ contains a cyclic subgroup of order $q^2+q+1$. Theorem 1.6(i) and the census then give equivalence to a listed class as soon as the recorded group merely stabilises the class. The remaining uncertainty is only that [R12] was not read.

**F12 (informational) — Abstract.** "vanish once all other components outside order 4 do" should read "outside orders 1 and 4" (Lemma 4.4). By my count the abstract is about 290 words, inside the limit but close to it, and it has no citations.

**F13 (informational) — Notation.** Several symbols are overloaded: $\rho$ (the function $\rho(m)$, a complex number in Lemma 4.2, an automorphism in Theorem 1.6); $\tau$ ($\tau(m)$ and a field automorphism); $\varphi$ (Euler function, quadratic character, semilinear map); $c_0$ ($c(D_0)$ and the mean in Lemma 4.2); $c$ (point function and "$c$ odd" in §10(3)). Rename the local ones.

**F14 (informational) — §8.2, prior-art gate.** The paper discloses that the Lean core predates the gate and that the automated search took about two and a half minutes. Given that, "pre-formalisation gate" is nominal, and the 26 verdicts rest largely on reused scout records. This is disclosed; no change is needed beyond not describing the gate more strongly anywhere.

**Round-1 corrections, checked individually.**
- Theorem 1.1 now imposes the identity for all $j$ including $j=0$; statement, proof and abstract agree. No new error.
- §7.2 accounting (119 runs, 118 pairs, 104 + 12 + 2, 85 shared, 33 recount-only, 25 direct cases, six pairs with $n>34$) is correct on recount.
- The `ideal.py` wording (the $\mathbb Z$-span of $\zeta_m^sS$, $s<\varphi(m)$, is $I_m$) is correct.
- The `rho 1 = 1` versus $\rho(1)=0$ note is correct.
- `norm_step` is no longer attributed to Theorem 1.2; the `values.log` absence is stated; reference keys are consistent.
- Residual or new problems: F1 (Proposition 4.3 hypothesis) and F8 (addendum).

**(A) Mathematics.** Checked, with no issue beyond F1 and F2:
- Proposition 2.1 and the Fourier inversion of Theorem 1.1; (C1)–(C3).
- Lemma 3.1, including the $t\ne s$ bijection and the total $q^2(q^2-1)$.
- Lemma 3.2, including $3n_1n_2=q^2+q+1$ and $(n_1-n_2)^2=-(q-1)^2/3$.
- Lemma 3.3: Waterhouse is used in the form cited; the monic model exists for $p=3$.
- Lemma 4.1, including the $p=3$ case of "two consecutive odd numbers".
- Lemma 4.2: the constants $5N_0/(6q)$, $5/(6\sqrt q)$, $25N_0^2/12$ and $N_0^2/9$.
- Lemma 4.4: the order bookkeeping for $l$ of orders 4, 6, 10, and the $\sigma_3$ image.
- The norm inequality of Proposition 4.3.
- The thresholds of Theorem 1.2 ($q\ge7$, $19$, $79$) and its residual lists.
- The $\tau(m)=0$ proof, and $\varphi/\tau=10$ at $m=22$.
- Theorem 1.6: the Zsigmondy exception at $q=4$, the $r$-part of $|\mathrm{P\Gamma L}(4,q)|$, fixed points and planes, the normaliser, (ii), (i) including the $q=4$ centraliser, and the polarity formula of (iii).
- Conjecture 1.8: the congruence conditions and the floor/ceiling identities.

**(B) Lean ↔ paper.** All eleven declarations and both definitions match the STATEMENT SHEET in domain, hypotheses and conclusion. The 19 conjuncts of `rho_tau_values` are correct and agree with Table 3's $\rho$ values where they overlap. The redundancy remarks on `order_ten` are correct. The "not formalised" lists are honest. Only F7.

**(C) Verification record.** 24 declarations, 26 constants, 47 = 42 + 5 mutations (all five survivors are true statements), 22 ablation jobs (matches the hypothesis count), 8 + 5 = 13 probed statements, 70 + 1 files: all internally consistent. Exceptions: F3, F6, F8.

**(D) Numbers.** Recomputed and correct:
- every stabiliser order in Table 2 as $3e(q^3-1)$ divided by orbit length, and $3(q^2+q+1)$ in Theorem 1.7(a),(b);
- class totals 24, 88, 664, 744, 752, 856;
- all parameters and complements in Table 1 (apart from F5);
- 24 cases in Table 3, 19 of them with $q\le43$, and $Q(5)=39.0625$;
- $757\mid13626$ and $15855=15\cdot1057$;
- eleven `stab.log` lines.

Numbering and cross-references resolve.

**(E) Prior art.** §9 is correctly scoped. Waterhouse, [LN97], [S38] and [P91] are cited and not claimed. The $q=17$ class is attributed to [B26d]. The classes at $(23,240)$, $(47,1056)$ and $q=29,41,53$ carry "not found in the sources searched". No first-ness language. Only F10.

**(F) Presentation.** British spelling is consistent. No host names or draft label appear in the paper. Every reference is cited and every citation resolves. The reference list is not in a single order ([CP19], [S38], [LN97] appended). Otherwise F12, F13.

**(G) Computations.** Coherent within the text. The modular-test argument ("no solution is lost") is sound given the non-zero pivot check. Exceptions: F4, F5, F6, F9.

**(H) Interpretation gap.** §§1.3, 8.1 and 8.2 say plainly that the Lean core is elementary arithmetic, that the bridges are definitional, and that layers 10–15 do not close the gap mechanically. No overclaim beyond F3.