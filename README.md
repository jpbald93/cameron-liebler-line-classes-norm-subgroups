# PaperNormGeneral deposit

*Cameron–Liebler line classes of PG(3,q) invariant under norm subgroups, with a Lean 4 core* (house format of the
author's manuscript of 23 December 2026; pinned Lean commit `9acfdfc`; gate 26 rows).

* `PAPER.md`, `paper.pdf`, `paper.tex` — the paper and its LaTeX source.
* `GATE.md`, `SCOUT.md` — the stage-0 prior-art gate on the 26-row claim sheet (with its reconciliation addendum)
  and the search log with raw API responses in `scout_raw/`.
* `STATEMENT_SHEET.md` — paper <-> Lean correspondence, conventions and the not-formalised list.
* `VERIFICATION.md` — the Lean battery (layers 1–9), layers 10–15, reproduced computations and what was not re-run.
* `REPRO.md`, `records/repro/` — reproduction record and logs of the two machines (the unpacked fresh copy is
  not shipped here; the zip is in `supplement/`).
* `LAYER13_BLIND.md`, `layer13/`, `records/PaperNormGeneralBlind.lean` — the blind restatement.
* `LAYER14.md`, `LAYER15_CLAIMS.md` — restatement audit and claim-by-claim table from the gate.
* `REVIEW_TRIAGE.md`, `reviews/` — four reviewer families, four concurrent rounds on frozen revisions, prompts,
  logs and the disposition of every finding.
* `lean/` — Lean 4 sources at the pinned commit: `NormCL2/Core.lean` (the supplement's core verbatim),
  `NormCL2/Bridge.lean` (layer-10 bridges), `NormCL2.lean`, `Check.lean`, `lakefile.toml`, `lake-manifest.json`,
  `lean-toolchain`, `gate.sh`, `tests/tamper.sh`.
* `records/` — gate/tamper logs, the Lean battery report and inventory, the frozen-revision hashes, the blind
  Lean file, and the reproduction logs.
* `supplement/` — the original supplement zip and manuscript PDF as received.
* `scripts/` — the paper conversion/assembly scripts and the house format checkers.
* `NUMBERS.md`, `PIN.md`, `verify.sh` — number traceability, the pin and source hashes, and the self-check.

Verify from a fresh unpack:

```
sha256sum -c SHA256SUMS
python3 namecheck.py
python3 scripts/check_paper_format.py PAPER.md --final --lean-tree lean --pdf paper.pdf
cd lean && bash gate.sh && bash tests/tamper.sh     # needs Lean 4.25.0 + Mathlib at the pinned rev
```
