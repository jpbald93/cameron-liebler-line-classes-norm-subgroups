# SCOUT — prior-art search for PaperNormGeneral

Cameron–Liebler line classes of PG(3,q) invariant under norm subgroups (Josh Bald, Draft v3 of
23 December 2026, `cl-norm-general-paper-v3.pdf`, sha256 `acc698b8…`; supplement
`cl-norm-general-v3.zip`, sha256 `2551883d…`, 81 entries, SHA256SUMS verified; task #56,
`AFM/PaperNormGeneral/`).

**Date:** 2026-12-23, 22:00–22:03Z. **Tools:** arXiv API (`export.arxiv.org`), zbMATH Open API
(`api.zbmath.org`), OpenAlex API (`api.openalex.org`), Zenodo API (`zenodo.org/api/records`),
GitHub (`gh api search/code`, `search/repositories`), Mathlib grep at the v4.25.0 pin on the
compute host (commit `1ccd71f8`), general web search, and the series' earlier CL scout records
(`AFM/PaperNormOrd4/SCOUT.md`, `AFM/PaperPG37X25/SCOUT.md`, `AFM/PaperPG37X18/SCOUT.md`,
`AFM/PaperCL7/SCOUT.md`, `AFM/PaperD_lattice/SCOUT.md`, `AFM/PaperCLN11/SCOUT.md`).

**Timing.** Pre-formalisation gate. The supplement's Lean core predates the gate; the AFM project
`AFM/PaperNormGeneral/lean/` (the same core verbatim plus the bridge module) was created after
`prior_art_finished_at`. The draft and supplement predate the gate.

## 0. Dated log

| # | what | command / URL | result |
|---|------|---------------|--------|
| 1 | arXiv API, all fields, `Cameron-Liebler`, newest 100 | `export.arxiv.org/api/query?search_query=all:%22Cameron-Liebler%22&max_results=100&sortBy=submittedDate` → `scout_raw/arxiv_cl.xml` | 33 entries, 2012-05 → 2026-08. Titles/abstracts read: nothing on a norm-subgroup classification, a general-N0 reduction, or the elimination bounds. |
| 2 | arXiv API, `Cameron-Liebler` AND `norm` / `cyclic` / `invariant` / `subgroup` | `…scout_raw/arxiv_cl_norm.xml`, `arxiv_cl_cyclic.xml`, `arxiv_cl_invariant.xml`, `arxiv_cl_subgroup.xml` | 0 / 1 / 0 / 3 entries; the cyclic hit is Rodgers `2006.16352`; the subgroup hits are AG(3,q), Rodgers, Boolean degree 1 — none on the claims. |
| 3 | arXiv API, `"character sums" AND "irreducible cubic"` | `arxiv_char_sum_cubic.xml` | 0 entries. |
| 4 | arXiv API, author Bald + Cameron-Liebler | `arxiv_bald.xml` | 0 entries (the author's preprints are on Zenodo). |
| 5 | zbMATH Open API, `Cameron-Liebler`, 51 records (fresh) | `api.zbmath.org/v1/document/_search?search_string=Cameron-Liebler&results_per_page=100` → `scout_raw/zbmath_cl.json` | 51 records; no title on the reduction, the general census, the norm subgroup elimination, or the new parameters. |
| 6 | OpenAlex, records since 2026-11-01, `Cameron-Liebler` | `api.openalex.org/works?...` → `scout_raw/openalex_cl_recent.json` | 23 records: the author's Zenodo notes, one survey, one unrelated; no third-party paper on the claims. |
| 7 | Zenodo API, exact phrase `"Cameron-Liebler"`, newest 25 | `zenodo.org/api/records?q=%22Cameron-Liebler%22&size=25&sort=newest` → `scout_raw/zenodo_exact.json` | 13 records, all the author's (incl. lattice points 25546305, PG37X25). None third-party on the claims. |
| 8 | GitHub code search, `gh api search/code` | `"Cameron-Liebler" language:Lean` → 0; `"Cameron Liebler" language:Lean` → 0; `search/repositories?q=Cameron-Liebler` → 11 repositories, all `jpbald93/…` | no Lean/Isabelle/Coq/Mizar development of Cameron–Liebler classes was located; no formalisation of the claims. |
| 9 | Mathlib at the pin (v4.25.0, commit `1ccd71f8`) | grep -ril `cameron.liebler\|CameronLiebler` in `Mathlib` and `docs` on the compute host | 0 files (same finding as the series' CL7/PG37X25/NormOrd4 scouts). |
| 10 | General web search | `Cameron-Liebler line classes PG(3,q) invariant under norm subgroup cyclic group order q^2+q+1 classification theorem` | 6 results, classical CL papers (Gavrilyuk, De Beule, the author's Zenodo); nothing on the claims. |
| 11 | The paper's §9 literature statement (search of 22 December 2026) | read in the PDF | arXiv, OpenAlex (37 works since 2019 + 45 citing papers), GitHub, Mathlib (commit e533319), Zenodo (12 records), survey [I25]; found: [B26d] for q ≤ 19, [FMRXZ21], Rodgers [R12] (via [I25]); not found: the new parameters (23,240), (47,1056), the second-kind classes for q = 29,41,53. |
| 12 | Earlier series scouts | `AFM/PaperNormOrd4/SCOUT.md` + `scout_raw/`, `AFM/PaperPG37X25/SCOUT.md`, etc. | the classical inputs (Waterhouse [W69], Singer difference set [S38], Zsigmondy [Zs92], nauty [MP14], CP-SAT [ORT]) and the order-four case [B26c] are recorded there; none states the present theorems. |
| 13 | AFP, HOL Light, Rocq, Mizar | per the earlier scouts (no CL formalisation in any) | reused, not re-crawled. |

## 1. Verdict rows (frozen claim sheet numbering, `GATE.md`)

| id | claim | verdict | locator / gap |
|----|-------|---------|----------------|
| C1 | **Theorem 1.1.** Reduction: c is a G(N0)-invariant point function iff line sums on star(P) and lines(π) in {0,1} and T_w exists with (1). | `NONE-FOUND` | sources in §0; gap: paywalled; private manuscripts |
| C2 | **Theorem 1.2.** N0 ∈ {2,3,6}: only the 8 trivial classes. | `NONE-FOUND` | same; [B26c] is N0 = 4 only |
| C3 | **Conjecture 1.3.** N(I_m) ≤ q^{ρ(m)} (conjecture, not proved). | `NONE-FOUND` | conjectural; computed 24 cases |
| C4 | **Theorem 1.4.** Conditional on H(m,q), q > Q(N0) ⟹ G(gcd(N0,4))-invariant, 8 or 24 classes. | `NONE-FOUND` | same searches |
| C5 | **Theorem 1.5.** Census for q ≤ 43, q = 47. | `EXISTS-PARTIAL` | N0 = q−1, q ≤ 19 in [B26d]; (q+1)²/3 in [FMRXZ21]; Rodgers [R12] via [I25]; rest new |
| C6 | **Theorem 1.6.** (i) cyclic subgroup order q²+q+1 conjugate to G(q−1); (ii) M-equivalence; (iii) polarity formula. | `EXISTS-PARTIAL` | standard Sylow/Zsigmondy [Zs92] argument; polarity identity classical [P91]; no earlier statement of (i),(ii) located |
| C7 | **Theorem 1.7.** Classes with cyclic group q²+q+1, q ≤ 53. | `EXISTS-PARTIAL` | (c) [R12], [I25]; q = 17 in [B26d]; (a) q = 29,41,53 and (b) new |
| C8 | **Conjecture 1.8.** Further family. | `NONE-FOUND` | conjecture |
| C9 | **Proposition 2.1.** Line sums. | `NONE-FOUND` | no source |
| C10 | **Lemma 3.1.** Second moment q²(q²−1). | `EXISTS-PARTIAL` | standard character orthogonality (Lidl–Niederreiter Ch. 5) |
| C11 | **Lemma 3.2.** Cube characters / Singer difference set values. | `EXISTS-PARTIAL` | classical Singer difference set [S38]; no exact statement located |
| C12 | **Lemma 3.3.** Quadratic character takes every admissible trace. | `EXISTS-FULL` | Waterhouse [W69] (every admissible trace occurs) |
| C13 | **Lemma 4.1.** Order 2 vanishes for q > ((N0+8)/4)². | `NONE-FOUND` | no source |
| C14 | **Lemma 4.2.** Order 3 vanishes for q > (25/12)N0². | `NONE-FOUND` | no source |
| C15 | **Proposition 4.3.** Ideal criterion. | `NONE-FOUND` | no source |
| C16 | **Lemma 4.4.** Orders 6 and 10. | `NONE-FOUND` | no source |
| C17 | **§7.1.** table.py census. | `NONE-FOUND` | own computation |
| C18 | **§7.2.** census_check.py recount. | `NONE-FOUND` | own computation |
| C19 | **§7.3.** equiv.py, dualcomp.py, stab_check.py. | `NONE-FOUND` | own computation; nauty [MP14] |
| C20 | **§7.4.** ideal.py, ideal_check.py. | `NONE-FOUND` | own computation |
| C21 | **§7.5.** moments.py, values.py. | `NONE-FOUND` | own computation |
| C22 | **§8.** NormCL2/Core.lean, 11 theorems. | `NONE-FOUND` | GitHub Lean 0; Mathlib 0 |
| C23 | **§9.** Related work and novelty. | `EXISTS-PARTIAL` | own scout agrees; coverage limits in §4 |
| C24 | **§10.** Further work, rule search. | `NONE-FOUND` | exploratory |
| C25 | **Meta claim.** Formalised inequalities; computer checks. | `NONE-FOUND` | audit row |
| C26 | **Integrity.** SHA256SUMS and logs. | `NONE-FOUND` | reproduced |

## 2. Competitor sources read in detail

No such statement was located in the sources searched. The sources read in detail (from the series' records):
`jpbald93/cameron-liebler-line-classes-pg3q-lattice-points` (own previous work [B26d]: q ≤ 19
census and the q = 17 second-kind class), `jpbald93/cameron-liebler-line-classes-…` repos (the
author's published Lean developments), Ihringer's survey arXiv:2411.16288v2 §5.1 (catalogue of
known classes; records the Rodgers sporadics with group orders 13626, 15855 and no (23,240),
(47,1056)), Rodgers arXiv:2006.16352 (the group of order (3/4)(q−1)(q²+q+1)), [FMRXZ21] (classes with
parameter (q+1)²/3).

## 3. Published mathematics

- P. J. Cameron, R. A. Liebler, Tactical decompositions and orbits of projective groups, LAA 46
  (1982) — definition.
- T. Penttila, CL line classes in PG(3,q), GD 37 (1991) — polarity / parameters.
- W. C. Waterhouse, Abelian varieties over finite fields, Ann. Sci. ÉNS (4) 2 (1969) — trace
  theorem used in Lemma 3.3 (`EXISTS-FULL`, cited).
- J. Singer (1938); Lidl–Niederreiter — Singer difference set, character orthogonality.
- K. Zsigmondy (1892) — primitive prime divisor.
- McKay–Piperno (2014) — nauty; Perron–Didier — CP-SAT.
- Feng–Momihara–Xiang (JCTA 2015), De Beule–Demeyer–Metsch–Rodgers (DCC 2016),
  Feng–Momihara–Rodgers–Xiang–Zou (Adv. Math. 2021), Cossidente–Pavese (JCTA 2019), Rodgers
  (DCC 2013; thesis 2012), Ihringer survey (2025) — known families and examples.

## 4. Gaps of this search

- Paywalled 2025–2026 journal issues via zbMATH indexing only; MathSciNet not searched.
- Private or unindexed manuscripts cannot be excluded; Rodgers' thesis [R12] could not be read.
- Of the 45 citing papers of [R13]/[FMRXZ21] listed by OpenAlex, only titles read in the paper's search.
- Character-sum literature for Conjecture 1.3 not searched in depth (the paper says so).
- Mathlib at `1ccd71f8` grep only; no AFP/HOL Light/Rocq/Mizar crawl beyond the series' records.

## 5. What the paper may claim and may not

May claim: the reduction (Thm 1.1), the elimination lemmas (4.1, 4.2, 4.3, 4.4), the conditional
classification (Thm 1.4), the general-N0 census (Thm 1.5), the equivalence theorem (Thm 1.6), the
new classes in Thm 1.7(a),(b) for q = 29,41,53 and q = 23,47, the formalisation. May not claim
first-ness for: existence/known classes ([FMRXZ21], [FMX15], [DDMR16], [CP19], [R12]), the q = 17 second-kind class
([B26d]), Waterhouse's trace theorem, standard character orthogonality, Singer difference sets,
the polarity formula, Sylow's theorem. No "first", "new" without the §9 limits. The paper's §9
already says so; the layer-15 table carries these verdicts.
