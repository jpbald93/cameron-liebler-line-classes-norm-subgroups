**Verdict: minor revision.** The mathematics checks out except for one misstated equivalence in Theorem 1.1; the remaining findings concern unverified identifications, citations, record consistency and presentation.

**F1 (major) — §1.2 Theorem 1.1 / §2 proof.**
- The displayed condition is imposed only for "$j\neq0$". The proof needs the $j=0$ equation too: $g_w=\mathbf 1_{T_w}$ requires $|T_w|=N_0G_0(w)=q\hat c_0+N_0e_0$.
- Without it, the stated conditions only give $g_w=\mathbf 1_{T_w}+\text{const}$. So the "if" direction fails as written, and "Moreover $|T_w|$ does not depend on $w$" is not a consequence.
- Fix: include $j=0$ in (1), or add "$|T_w|=q\hat c_0+N_0e_0$" to the condition. Mirror the change in gate row C1.

**F2 (major) — Abstract, §1.2 after Thm 1.5, Thm 1.7(c), Table 2.**
- The paper asserts that the $(27,336)$ and $(32,495)$ classes "are the sporadic examples of Rodgers' thesis".
- The only evidence is that the parameter, the number of examples and the group order match [I25]. [R12] was not read (§9), and full stabilisers were computed only for $q\le25$. So even the equality of the full stabiliser with the $M$-stabiliser at $q=27,32$ is unchecked.
- Fix: say "have the parameters, multiplicities and group orders recorded for Rodgers' sporadic examples", or establish the equivalence explicitly.

**F3 (major) — Theorem 1.4, Theorem 1.2 proof, references.**
- Both the conclusion of Theorem 1.4 (the 24 classes) and the last step of its proof rest on [B26c, Theorem 1.1 and Corollary 1.5]. The last step of Theorem 1.2's proof also relies on this.
- [B26c] is listed as "preprint, 2026" with no DOI or location. The gate calls it "Draft v4, task #55".
- Fix: give a citable location, or summarise the needed statements with enough detail that the reader can check them.

**F4 (minor) — §3 Lemmas 3.1, 3.2; §8.2; §9.**
- §8.2 says these classical facts are "cited or restated, not claimed", but §3 cites nothing for them.
- The Singer difference-set fact $|\Psi_0|^2=q$ and the orthogonality computation carry no reference, and Singer and Lidl–Niederreiter are absent from the reference list. The gate decision required "cite classically".
- Theorem 1.6(iii)'s point-function formula is likewise unattributed.
- Fix: add the citations, and mark these as known in the statements.

**F5 (minor) — References.**
- [B26a] and [BD99] are never cited by key.
- Govaerts–Penttila and Gavrilyuk–Metsch are named in §9 but have no entries.
- The [CP18] key labels a 2019 paper.
- Fix: cite or remove these entries, add the missing ones, and correct the key.

**F6 (minor) — §9 internal consistency.**
- "Not checked: [R12], MathSciNet, zbMATH" contradicts the next paragraph and §8.2, which report "zbMATH Open (51 records)".
- Mathlib is given as commit `e533319` in §9 but as "the v4.25.0 pin" (gate: `1ccd71f8`) in §8.2.
- Fix: reconcile the two descriptions and name the commits consistently.

**F7 (minor) — §7.2 vs §8.2 (case counts).**
- §7.2 reports "In all 85 cases ... agree with Table 1". §8.2 reports "118 lines ... (116 cases of the recount ...)".
- The paper never says what the other 31 cases are. My count of the coverage stated in §7.2 (all divisors including $N_0=1$, excluding $q=2$) gives 117, not 116.
- Table 1 gives parameters, not numbers of classes per parameter (apart from the 20/60/84 note), so "numbers of classes ... agree with Table 1" cannot be checked from the paper.
- Fix: state the 116 cases explicitly, and print the per-parameter counts (e.g. 472, 664, 744, 752, 856 at $q=29,41,47,32,53$).

**F8 (minor) — Statement sheet / Lean `rho_tau_values`.**
- The sheet's shorthand "$\rho(5)=\tau(5)=\rho(7)=2$" is wrong: the Lean values are $\rho(5)=\tau(5)=1$ and $\rho(7)=2$.
- The Lean lemma is described as "the sampled values used in Table 3". It omits $m=14,18$, which are in Table 3, and includes $\rho(4),\rho(6),\rho(10)$, which are not.
- Fix: correct the sheet, and either add $\rho(14),\rho(18)$ or drop "Table 3".

**F9 (minor) — Lean `rho`/`bridge_rho_eq` vs §1.1.**
- The paper's $\rho$ counts $r\in(\mathbb Z/m)^*$ with $0<r<m/3$.
- Lean ranges over $r\in\{0,\dots,m-1\}$ with `Coprime r m`, so `rho 1 = 1` while the paper's $\rho(1)=0$. The bridge is "definitional" only for $m\ge2$.
- This is harmless for $m\ge3$, but "states the two definitions as equalities" overstates it.
- Fix: add $0<r$ in Lean, or note the discrepancy at $m=1$.

**F10 (minor) — §1.3/§8.1 "Not formalised" lists.**
- Proposition 2.1 is missing from the paper's lists, though it is on the sheet.
- Several "formalised steps" are only final arithmetic steps. Lemma 4.4's index bookkeeping, Lemma 4.1's Waterhouse/parity step, and Lemma 4.2's lattice step are not formalised.
- `tau_zero_list` covers only $m\le60$; the general claim is prose.
- Fix: list Proposition 2.1, and say "the final arithmetic step of ..." for each item.

**F11 (minor) — Conjecture 1.3, §1.2 vs §10(1).**
- §1.2 says Stickelberger should give the *lower* bound $\mathrm N(I_m)\ge q^{\rho(m)}$, which is not used. §10(1) says "The $p$-part [of the conjecture, an upper bound] should follow from Stickelberger". These are inconsistent.
- The conjecture also covers $m=3,4,6,10$, which are never tested and never used.
- Fix: restrict to $\tau(m)\ge1$ and make the two remarks consistent.

**F12 (minor) — §1.4 "the lemmas of §3 are checked by computer".**
- §7.5 checks only Lemmas 3.1 and 3.2. Lemma 3.3 is checked only in the REPRO re-implementation, for $q\le13$.
- Fix: qualify the sentence.

**F13 (minor) — Abstract / house format.**
- The abstract is roughly 370 words, over the 300-word limit.
- The front matter reads "Final version ...", which is inapt for a revision under review, and lists internal process layers (1–15, "independent full-remit review").
- §7.2 says "for the review of this paper".
- Fix: trim the abstract, and move the process apparatus into §8.

**F14 (informational) — Gate/Scout records.**
- Reference numbering in GATE.md does not match the paper's keys: "[6] Singer" is actually [CL82] in the paper's list, and the gate uses [B26o] for [B26c].
- Gate row C2 lists `norm_step` for Theorem 1.2, which the paper says does not use Proposition 4.3.
- The prior-art window ran 22:00:30–22:03:00, i.e. automated queries. The paper's "read" language for titles and abstracts in §8.2 should not suggest more depth than that.

**F15 (informational) — §8.2 battery.** "1 warning in 2 files" is unclear; one warning (unused `h3`) was found.

Checked, no issue:
- §2–§6 arithmetic: Lemmas 3.1–3.3, 4.1, 4.2 (the bound $5\sqrt3/(6\sqrt q)\ge1/N_0\Rightarrow q\le\frac{25}{12}N_0^2$), Proposition 4.3, the order-6/10 bookkeeping of Lemma 4.4, the Theorem 1.2 thresholds and the residual $q$ lists, Theorem 1.6 (Zsigmondy, the $q=4$ case, normaliser, (ii), the polarity formula).
- Counts: $|G(N_0)|$, $|M|$, all Table 2 stabilisers as $|M|/\text{orbit}$, the Table 1 complement rule, Table 3's 24/19 cases, $\varphi/\tau$ maximum 10 at $m=22$, and the 25 direct cases.
- The Lean statements match the sheet otherwise.