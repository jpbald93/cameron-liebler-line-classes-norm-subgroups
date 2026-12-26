**Verdict: minor revision**
The mathematical proofs, computational census, Lean 4 formalisation, and verification records are sound and internally consistent, requiring only minor editorial and formatting corrections.

1. **F1 (minor) — Abstract.** The abstract is 396 words long, which exceeds the house limit of 130–300 words. It is otherwise well-formed and contains no bracketed citations. Trim the abstract by approximately 100 words (for instance, by condensing the detailed description of the elimination bounds and the summary of the sporadic/new examples).

2. **F2 (minor) — §7.1 (Table 1) and §7.3 (Table 2).** The Markdown table headers contain leftover LaTeX column-specification fragments: `| p{2.6cm}p{7.2cm}}` in Table 1 and `| }` in Table 2. These are conversion artifacts that corrupt the first column headers of both tables. Delete `p{2.6cm}p{7.2cm}}` and `}` so the header rows begin cleanly with `| $q$ |`.

3. **F3 (minor) — References.** Two references, `[B26a]` (*"J. Bald, Cameron–Liebler line classes with parameter $(q^2-1)/2$ for every $q\equiv1\pmod4$..."*) and `[BD99]` (*"A. A. Bruen, K. Drudge, The construction of Cameron–Liebler line classes..."*), are listed in the bibliography but are never cited by tag in the body (Bruen–Drudge is mentioned only by name in §9). Either cite `[B26a]` (e.g., alongside `[B26c]` in §1) and `[BD99]` (in §9 where Bruen–Drudge is mentioned), or remove them from the References.

4. **F4 (minor) — References.** Reference `[B26d]` reads *"with a Lean 4 core the Smith group of the incidence matrix..."*, which is missing a colon or punctuation after *"core"*, and `[ORT]` contains a raw LaTeX command `\url{https://developers.google.com/optimization}`. Insert a colon after *"core"* in `[B26d]` and replace `\url{...}` with a standard Markdown link or plain URL in `[ORT]`.

5. **F5 (informational) — §2 (Proof of Theorem 1.1).** The proof states *"That is (1), by Fourier inversion"*, referring to the displayed equation in Theorem 1.1, which is unnumbered in the Markdown text. Either add the tag `(1)` to the displayed equation in Theorem 1.1 or replace *"(1)"* with *"the displayed equation of Theorem 1.1"*.

Checked: (A) Mathematics (all proofs, character-sum moments, Waterhouse application, elimination bounds in Lemmas 4.1–4.4 and Proposition 4.3, ideal norm step, Zsigmondy/Sylow normaliser argument in Theorem 1.6, polarity point-function identity, and edge cases $q=4, 8, 9, 25, 27, 32$); no issue.
Checked: (B) Lean <-> paper correspondence (all 11 theorems and 2 definitions in `NormCL2/Core.lean`, the 13 bridge declarations in `NormCL2/Bridge.lean`, line anchors, unused hypotheses `hq` and `h3`, and the scope of the "not formalised" disclosures); no issue.
Checked: (C) Verification record (consistency of the 26-row gate, SHA256SUMS manifest count, Lean battery metrics, mutation/ablation/satisfiability disclosures, and layers 10–15); no issue.
Checked: (D) Numbers and inventories (group orders, parameter values, base class counts, orbit lengths, stabiliser orders $|M|/|\text{orbit}|$ in Table 2, the 24 ideal norm cases in Table 3, and the 85/116/118 recount figures); no issue.
Checked: (E) Prior art and scoping (proper attribution of Waterhouse, Singer, Penttila, Rodgers, FMRXZ, FMX/DDMR, and Ihringer's survey, with explicit coverage limits); no issue.
Checked: (G) Computational claims (coherence of `table*.py`, `census_check.py`, `equiv.py`, `dualcomp.py`, `stab_check.py`, `ideal*.py`, `moments.py`, `values.py`, and `independent_general.py`); no issue.
Checked: (H) Interpretation gap (clear separation between the elementary arithmetic checked by Lean and the unformalised geometric/algebraic reductions and external computations); no issue.