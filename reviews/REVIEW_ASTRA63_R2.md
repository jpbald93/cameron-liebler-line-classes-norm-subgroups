**Verdict: major revision** — The principal prose arguments withstand examination, but the revision retains a reversed mathematical inequality, inconsistent computational coverage and verification claims, and several incompletely implemented round-1 corrections; moreover, the stated arithmetic obstruction appears removable.

1. **F1 (major) — §5, Remark 5.1.** “A component … can survive only when \((N_0/2)^{\varphi(m)/\tau(m)}<q\)” is the reverse of Proposition 4.3. Under \(H(m,q)\), a nonzero component requires
   \[
   q\le (N_0/2)^{\varphi(m)/\tau(m)},
   \qquad\text{equivalently}\qquad
   N_0\ge 2q^{\tau(m)/\varphi(m)}.
   \]
   The current inequality gives the sufficient condition for *vanishing*. Correct the direction, include equality, and make the dependence on \(H(m,q)\) explicit. Theorem 1.4 itself uses the correct direction.

2. **F2 (major) — Conjecture 1.3 and §10(1).** “The part of the upper bound prime to \(p\) is the main gap” is incorrect. In fact \(q\in I_m\) whenever \(m\nmid3\). Write \(A(w)=\sum_{t\in F}\psi_E(w+t)\), extending the multiplicative character by zero. This is constant on additive cosets of \(F\), and \(A(0)=0\). For \(a\notin F\), the same orthogonality calculation as in Lemma 3.1 gives
   \[
   \sum_{w\in E/F}A(w+a)\overline{A(w)}
   =\frac1q\sum_{t,s\in F}\sum_{w\in E}
       \psi_E(w+a+t)\overline{\psi_E(w+s)}
   =-q.
   \]
   Every summand on the left belongs to \(I_m\). Thus no prime away from \(p\) divides the ideal norm. Remove the asserted gap and record this elementary consequence.

3. **F3 (major) — Conjecture 1.3 and Theorem 1.4.** The remaining upper bound also appears accessible by Stickelberger's Jacobi-sum valuation formula. The following argument should be checked for inclusion, since it would make the principal classification unconditional.

   Fix a \(p\)-adic embedding, write \(q=p^e\), and express the lifted character on \(E^*\) as \(\omega^{-D}\), where \(\omega\) is the Teichmüller character and
   \[
   D=d(1+q+q^2),\qquad d=(q-1)r/m,\qquad (r,m)=1.
   \]
   For a nonzero exponent \(X\) such that \(Y=X+D\bmod(q^3-1)\) is nonzero and divisible by \(q-1\), summing \(\omega^{-X}(w)A(w)\) over \(E^*\) shows that the extended ideal contains, up to a unit, \((q-1)J(\omega^{-X},\omega^{-D})\). The Jacobi-sum valuation is the number of cyclic base-\(p\) carries in adding \(X,D\).

   Here is a carry construction. Put \(u_i=\{p^ir/m\}\), \(a_i=\lfloor pu_i\rfloor\), \(k_i=\lceil3u_i\rceil\), \(b_i=\min(k_i,2)\), \(c_i=k_i-b_i\), with indices modulo \(e\). The digits of \(D\) are three copies of the \(a_i\) in most-significant-first order. Set
   \[
   t_i=pk_i-k_{i+1}-3a_i\in\{0,\ldots,p-1\};
   \]
   these are the digits associated to the fractions \(k_i-3u_i\). Distribute \(t_i\) among the three corresponding digits of \(X\), prescribing \(c_i\) outgoing carries, always in the third copy when a carry is required. Choose the block boundary immediately after a digit \(a_i<p-1\), possible by cyclic rotation. The total in a column including incoming carries is
   \[
   3a_i+t_i+c_{i+1}=pk_i-b_{i+1}.
   \]
   If \(k_i\le2\), this is at most \(3(p-1)\), and the digits can be distributed without overflow (an incoming carry on a digit \(p-1\) cannot occur in this case). If \(k_i=3\), put all \(t_i\) in the third copy: the other two cannot overflow by the boundary choice, and the displayed total forces the third to overflow. The resulting output column totals are \(pb_i-b_{i+1}\), so \(Y\) is nonzero and divisible by \(q-1\); \(X\) is nonzero since \(m\nmid3\). Thus the valuation is at most \(\#\{i:u_i>2/3\}\). Summing over the \(\varphi(m)\) embeddings gives
   \[
   v_p(\mathrm N I_m)\le e\rho(m),
   \]
   since multiplication by \(p^i\) permutes the units modulo \(m\). Together with F2 this gives the proposed upper bound. Supply a precise Stickelberger reference and verify the carry construction independently before changing the theorem's status.

4. **F4 (major) — Abstract, Theorem 1.5, §§7.1–7.2, 8.2.** “The census was recomputed with a second, independent program” overstates the reported comparison. The revision itself says that only 85 of 118 distinct pairs occur in both programs' logs, and that \(N_0=q-1\) at \(q=49,53\) was computed with one program only. Distinguish the complete coverage of the recount from the intersection independently computed by both programs. Give the actual list or a compact partition of the 33 single-program pairs, and qualify the abstract and §1.4 accordingly. The independent small-field implementation is a further, narrower check.

5. **F5 (major) — Theorem 1.5 and Table 1.** “For \(q=49\) and \(q=53\) we computed the case \(N_0=q-1\) only” contradicts both the small cases used in Theorem 1.2 and §7.2, which reports \(N_0=2,3,6\) at \(q=49\). Likewise “\(6\) (only \(N_0\) run)” in Table 1 is false of the combined computations. Specify which program's original runs are meant. Restrict “for every \(N_0\mid q-1\)” to the complete range \(3\le q\le43\) and \(q=47\); list the additional partial ranges separately. Otherwise the subsequent parameter list also incorrectly appears exhaustive for \(q=53\).

6. **F6 (major) — §7.1, computational completeness.** “Every \(0,1\)-assignment to its values is visited … status OPTIMAL means the enumeration is complete” conflates enumeration of feasible solutions with visiting all Boolean assignments. CP-SAT can prune infeasible assignments; its completion status certifies exhaustion of its encoded model under the stated enumeration settings, not correctness of that encoding. Specify the integer constraints obtained from the rational inverse, denominator clearing, coefficient-range checks, solver settings and how distinct assignments are recovered. For the modular recount, specify the invertibility check for the chosen basis modulo the prime and the handling of instances with fewer than 32 additional types. These details matter particularly for the six solver-dependent pairs.

7. **F7 (major) — Verification record and round-1 dispositions.** The supplied review materials do not include `REVIEW_TRIAGE.md`, the supplement README, scripts, computational logs, `REPRO.md`, battery reports or layers 13–15. Consequently the requested comparison against those records, the two-machine reproduction, the reported solver outputs and the disposition of *every* round-1 finding cannot be certified from this submission. The reconciliation addendum permits a partial audit only. Supply the referenced records or a directly accessible immutable deposit and reconcile the discrepancies below before treating the verification claims as independently established.

8. **F8 (minor) — Round-1 correction C1, Theorem 1.1 and abstract.** The addition of \(j=0\) is correct and repairs the failed converse: the constant Fourier coefficient now fixes \(|T_w|\), and Fourier inversion gives the entire indicator. The abstract still says “the Fourier coefficients are prescribed multiples” of the sums, whereas the formula is affine, with the additive term \(N_0e_j\). Moreover, the family \(T_w\) alone does not describe the choices on the star and plane. Replace this with a characterization including the boundary line conditions and “prescribed affine functions of the character sums”.

9. **F9 (minor) — Round-1 correction C9, gate reconciliation.** The purported correction still drops exactly the factors and parentheses it says it restores. In (ii) the character must multiply the entire coefficient \(e_j+(q-1)\hat c_j/N_0\); in (iii) it must multiply both summands. Copy the actual formulas of Proposition 2.1 into the addendum. The proposition in the paper is correct; the corrected audit transcription is not.

10. **F10 (minor) — Gate correspondence C2–C4, C8, C11, C15–C16, C21.** The signed record remains materially different from the revised statements. C3 omits \(\tau(m)\ge1\); C8 omits the new lower bounds on \(q\); C11 should sum over projective trace-zero points, not unnormalised field elements. C2 still includes `order_ten`, unused for \(N_0=2,3,6\); C15 does not depend on Lemma 4.2; C16 also needs Lemma 3.1. C21's “finite exactly for” is false for fixed finite fields. C4 and the C7 verdict retain obsolete reference keys. Preserve the frozen record if necessary, but append an accurate, exhaustive statement crosswalk rather than asserting that the verdicts already attach to identical corrected statements.

11. **F11 (minor) — Proposition 4.3 and Conjecture 1.3.** “Let \(I_m\) be the ideal of Conjecture 1.3” now refers to a definition introduced under \(\tau(m)\ge1\), while the first assertion of the proposition also covers \(m=4,6,10\). Define the ideal separately for all orders under consideration and apply \(H(m,q)\) only in its stated range. The norm argument itself is valid, including the product over embeddings and the exponent \(\varphi(m)/2-\rho(m)=\tau(m)\).

12. **F12 (minor) — §7.4, Table 3 and §7.5.** “Its index is \(\mathrm N(I_m)\), and \(\prod_u\max|S_u|\)” is grammatically and mathematically ambiguous: the latter is a separately computed quantity, not the lattice index. Separate the two computations. The revised lattice generators \(\zeta_m^sS\) are correct. “The number of distinct values is small only for” is not a checkable numerical claim without a specified criterion and sample; replace it with the actual observed cardinalities or a precisely qualified observation. The Table 3 inventory does contain 24 pairs, 19 with \(q\le43\), and the printed \(\rho\)-values agree with the definitions.

13. **F13 (minor) — §§7.2 and 8.2, recount accounting.** The corrected totals \(104+12+2=118\) distinct pairs and 119 runs, and the 25 direct-comparison cases, are arithmetically correct. However, “58, 22 and 1 lines; plus the `table4.log` lines” leaves the 85 overlapping cases unreconciled: supply the number of distinct additional pairs in `table4.log` and identify any overlaps. Also state explicitly that the 116-pair subtotal excludes the two large \(N_0=q-1\) cases. The revised \(n=40,42,46,48,52,54\) values are correct.

14. **F14 (minor) — §8.2, supplement reproduction, round-1 correction C26.** The paper still says that `values.py` reproduces `values.log`, while the reconciliation addendum explicitly says that `logs/values.log` is not shipped. State that the output was generated afresh and give its actual record location. Distinguish regeneration from comparison with an archived reference output. The checksum inventory \(10+71=81\), with 70 files besides the manifest, is internally consistent but not independently verified here.

15. **F15 (minor) — §§8.1–8.2 and statement sheet.** “It exposed the `rho 1` agreement noted in §8.1” reverses the correction: this is a **disagreement**. The paper defines \(\rho(1)=0\), whereas Lean returns 1. The discrepancy is harmless for the elimination argument and is correctly disclosed elsewhere. Change “agreement” to “discrepancy”; preferably align the definition in a subsequent pin. The supplied `Bridge.lean` has 37 lines including `end NormCL2`, not 35 as the statement sheet says; line 35 is the last lemma. The declaration anchors themselves resolve.

16. **F16 (informational) — Lean correspondence and interpretation gap.** Checked: `sum_sq_three`, `three_in_interval`, `range_bound`, `eisenstein_norm`, `no_two_values`, `no_one_value`, `order_two`, `order_ten`, `norm_step`, `tau_zero_list` and all 19 conjuncts of `rho_tau_values` match the statement sheet. `tau` agrees on the stated domain; `rho` has the disclosed exception in F15. The eleven aliases and two reflexive equalities introduce no independent mathematical validation. The non-formalised list is substantively accurate; in particular `norm_step` proves only the final real inequality, not the ideal argument. No additional correspondence issue.

17. **F17 (informational) — §8.2, Lean battery.** Checked: the sources support the inventory of eleven original theorems, eleven aliases, two definitional lemmas and two definitions, hence 24 checked declarations and 26 named constants. The eight original theorems with hypotheses have 22 displayed hypotheses in total; the two reported redundant hypotheses are indeed redundant. The five surviving mutations described are true statements, and the unsatisfiability of `no_two_values` is intentional. The figures for actual runs, axiom output, tampering, mutation rejection, satisfiability and linting require the missing records. Do not describe the 20 failed ablations as proving logical necessity.

18. **F18 (minor) — Theorem 1.7(c), abstract, Table 2 and §9.** “It contains Rodgers' sporadic examples” and the categorical table identifications are stronger than the body’s qualification that the identification is “consistent with the survey rather than established by it”. The group-order argument does establish the requisite cyclic subgroup: at \(q=32\) the normal Sylow \(151\)-subgroup is centralised by an element of order 7 since \(7\nmid150\). Identification of both reported \(q=32\) examples additionally requires that the source distinguishes them up to the same equivalence relation. Document that premise or qualify the identification consistently throughout, especially given that the thesis was not read.

19. **F19 (minor) — §§1.2, 5–6 and references.** The classification into 24 quartic-invariant classes and the equivalence to [FMX15; DDMR16] depend on [B26c], cited only as an “unpublished accompanying manuscript”. Supply an immutable accessible copy or reproduce the precise requisite results and hypotheses. This is a substantive external dependency, not something established by the Lean core or the general Fourier elimination. In the proof of Theorem 1.7, restrict “consists of the classes that are \(G(4)\)-invariant” to base classes of the specified parameter; literally there are also trivial classes and boundary variants.

20. **F20 (informational) — §§1–6, remaining mathematics.** Checked: the norm-group order and orbit labels, Proposition 2.1, the corrected all-frequency Fourier inversion, (C1)–(C3), Lemmas 3.1–3.3, the order-two trace selection, the order-three lattice argument, the order-six and order-ten convolution bookkeeping, and the conditional deduction of Theorem 1.4; no further mathematical issue. The exceptional orders and the small-field lists for Theorem 1.2 are correct. Its remaining finite cases are computational dependencies, not prose proofs.

21. **F21 (informational) — §6, equivalence.** Checked: the primitive-divisor argument, the exceptional \(q=4\) centraliser, the Sylow fusion argument within the line-set stabiliser, the semilinear normaliser, and the polarity formula, including in characteristic two; no issue. The polarity normalises the relevant groups, so the reduction of correlation equivalence to the stated orbit calculation is valid.

22. **F22 (informational) — Tables 1–2 and Theorems 1.5–1.7.** Checked: the displayed parameters and complementary parameters, and all listed stabiliser orders obtained by dividing \(3e(q^3-1)\) by the orbit lengths, are arithmetically consistent. Counting the eight trivial classes and four boundary choices per base class gives, for \(N_0=q-1\) and \(q=8,11,17,23,27,29,32,41,47,53\), respectively
   \[
   64,\ 88,\ 216,\ 360,\ 112,\ 472,\ 752,\ 664,\ 744,\ 856.
   \]
   The quartic-only cases give 24 and the trivial-only cases eight. These are checks of consistency between the tables, not independent verification of exhaustiveness, orbit membership, polarity images or the nauty calculations.

23. **F23 (minor) — §9 and prior-art gate.** The search limitations and absence of an unconditional priority claim are appropriate. However, “no occurrence of ‘Cameron’ or ‘Liebler’” is stronger than the documented compound-name grep, and “before formalisation” is misleading without the qualification that the entire mathematical Lean core already existed. Use the actual query and distinguish creation of the bridge project from first formalisation wherever the timing is mentioned. The search record supports “not found in the sources searched”, not a general exclusion of prior work, especially for the character-sum ideal question.

24. **F24 (minor) — Presentation, references and cross-references.** [B26b] occurs in the bibliography but is not cited in the paper; cite it where relevant or remove it. The gate's references to displayed “(1)” do not resolve to a numbered display in the supplied manuscript. Correct these locators and replace \(Q(5)=39.06\) with \(Q(5)=39.0625\) or use an approximation sign. The abstract is within the requested word range under ordinary mathematical-word counting and contains no citations. The main numbered statements and section references otherwise resolve; British spelling, absence of host names and absence of a draft label present no issue. The AI disclosure is present, although exact conformity to an external canonical template cannot be checked without that template.