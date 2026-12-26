#!/usr/bin/env python3
"""Build the frozen full-remit review prompt for PaperNormGeneral."""
from pathlib import Path
import sys
root = Path('$HOME/AFM/PaperNormGeneral')
paper = (root / 'PAPER.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()
gate = (root / 'GATE.md').read_text()
sco = (root / 'SCOUT.md').read_text()
lean = ''
for f in ('lean/NormCL2/Core.lean', 'lean/NormCL2/Bridge.lean', 'lean/NormCL2.lean', 'lean/Check.lean'):
    lean += f'\n\n--- {f} ---\n' + (root / f).read_text()
intro = ("You are reviewing a mathematics paper for a strict, careful referee report. "
         "Read everything below and then write the report only (no preamble).\n\n"
         "This is a full review of the current revision of the paper: the whole text below is the "
         "revision under review.\n\n"
         "THE PAPER (Markdown, house format):\n\n")
what = ("\n\nSTATEMENT SHEET (paper <-> Lean correspondence):\n\n" + sheet +
        "\n\nPRIOR-ART GATE (signed claim sheet and verdicts):\n\n" + gate +
        "\n\nSCOUT (search log):\n\n" + sco +
        "\n\nLEAN SOURCES (pinned commit; read the statements and check what is actually claimed):\n\n" + lean + """

YOUR REMIT — check all of it, and report findings:

(A) Mathematics. Is every numbered statement TRUE as stated, with its hypotheses? Attack the proofs of
Theorem 1.1 (reduction), Proposition 2.1, Lemmas 3.1, 3.2, 3.3, Lemmas 4.1, 4.2, 4.4, Proposition 4.3,
Theorems 1.2 and 1.4, Theorem 1.6 (equivalence), the proofs of Theorems 1.5 and 1.7 from the computation,
and the statements of Conjectures 1.3 and 1.8. Look for missing hypotheses, wrong quantifiers, edge cases
(q = 4, 5, 7, 8, 9, p = 2, p = 3, N0 not divisible by 2,3, N0 = 2, 3, 6, m = 3, 4, 6, 10, m | 3, the
range of j, e_j conventions, the definition of rho and tau at small m, the bound Q(N0)), sign or conjugation
slips in the character sums, the Euler-factor phi/tau step, the polarity formula of Theorem 1.6(iii), the
Sylow/Zsigmondy argument of Theorem 1.6(i),(ii), and whether the "known inputs" are stated in the form the
citations support.

(B) The Lean <-> paper correspondence. Do the eleven Lean declarations and the two definitions say exactly
what the paper claims they say? Check each item of the STATEMENT SHEET against the Lean statement:
sum_sq_three, three_in_interval, range_bound, eisenstein_norm, no_two_values, no_one_value, order_two,
order_ten, norm_step, rho, tau, tau_zero_list, rho_tau_values and the bridge aliases. Note any mismatch of
domain, hypotheses or conclusion. Is the "not formalised" list honest and complete? Does section 8 claim
any layer or number that the records would not support?

(C) Verification record. Are the claims of section 8.2 supported by the text and internally consistent:
the prior-art gate (26 rows, decision, cited inputs), the supplement reproduction (70 hashed files, scripts
re-run on two independent machines, the independent re-implementation), the Lean battery figures
(24 declarations, 26 constants, 6/6 tamper, 47 mutations with 5 hand-classified survivors, 20 needed and 2
unused hypotheses, 12/13 satisfiability certified with 1 unresolved, 1 linter warning, 2 bridge-inventory
notions with bridges), layers 10-15? Is any overclaim made for what the reproduction or the battery
establishes?

(D) Numbers and the inventories. Every number must be traceable to a formula or a record. Check the counts:
|G(N0)| = (q^3-1)/N0, q^2+q+1 orbits, the number of classes in Table 1 (8, 24, 88, 664, 744, 752, 856, ...),
the parameter lists, the stabilisers in M (93, 657, 1092, 399, 1647, 921, 3684, 1659, 23436, 13626, 15855,
...), the 24 cases of Table 3, the 116/118 census cases and the 85 agreeing cases of 7.2, and the statement
numbering (every numbered item referenced consistently, no duplicate or missing number, every section
cross-reference resolving).

(E) Prior art. Is section 9 correctly scoped? Is any novelty claim too strong given the cited sources and
the signed gate? The gate marks as EXISTS-FULL Waterhouse's trace theorem and as EXISTS-PARTIAL the classical
character-sum and difference-set facts (Lemmas 3.1, 3.2), the polarity identity, the classes of Theorem
1.7(a),(b),(c); check that the paper cites them, does not claim them as new, and claims no priority beyond
the search record.

(F) Consistency and presentation. Abstract against the body (word count 130-300, no citations), references
cited in the text and vice versa, the house format rules (British spelling, no machine or host names, no
version token, no draft label in a final, canonical AI paragraph).

(G) The computational claims. Are the stated results of section 7 coherent with the supplement README and
with the logs: table.py, table2.py, table3.py (Table 1), census_check.py (the independent recount, the
85-case comparison, the q = 49 and q = 53 cases), equiv.py, dualcomp.py, stab_check.py (nauty),
ideal.py and ideal_check.py (Table 3), moments.py, values.py, and the independent re-implementation of
REPRO?

(H) The interpretation gap. Does the paper say plainly what the Lean core does not establish, and is the
verification apparatus described without overclaiming?

OUTPUT FORMAT. Start with one line: "**Verdict: <accept | minor revision | major revision>**" and one
sentence. Then a numbered list of findings, each: "**F<n> (<major|minor|informational>) — <section>.**
<what is wrong> <why it matters> <the concrete fix>". Be specific and terse; quote the offending
phrase. If you find no issue in a category, say so in one line ("Checked: ...; no issue."). Do not invent
problems; do not praise.
""")
out = intro + paper.rstrip('\n') + what
(root / 'reviews').mkdir(exist_ok=True)
tag = sys.argv[1] if len(sys.argv) > 1 else 'r1'
if tag != 'r1':
    out = ("This is the revised text after the round-1 full-remit reviews; the round-1 findings and their "
           "dispositions are in REVIEW_TRIAGE.md in the deposit. Please review the current text afresh with "
           "the full remit below, and check explicitly whether the round-1 corrections were made without "
           "introducing a new error.\n\n" + out)
(root / f'reviews/prompt_full_{tag}.txt').write_text(out)
print('prompt chars', len(out))
