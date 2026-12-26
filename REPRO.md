# REPRO — supplement reproduction (PaperNormGeneral)

Source documents: `work/grouping/incoming/cl-norm-general/cl-norm-general-paper-v3.pdf` (sha256
`acc698b8ea4010e4d26f72be8081ca306631ae93ccadf148158057f3958e1c93`) and
`cl-norm-general-v3.zip` (sha256 `2551883dfbf6309b5ff6cc221c8b20cd17c461fdede1a248bf5157bdc53c0f4e`,
81 entries = 10 directories + 71 files). Logs and scripts: `records/repro/`.

## Fresh unpack and checksums

`records/repro/fresh` (the unpacked copy is kept outside this folder at `work/normgeneral/repro/fresh`
so that the AFM folder holds no second `.lean` tree): `unzip` of the zip, then `sha256sum -c SHA256SUMS`
exits 0 with 70/70 files OK (`records/repro/sha_check.log`). The same check on the second machine
(`shasum -a 256 -c`) exits 0 with 70/70 OK.

## Scripts re-run on two independent machines

Machine 1: a 2-core workstation; machine 2: a second independent arm64 machine. Both copies were
fresh unpacks of the same zip; the second machine's copy is `~/normcl_general_repro/cl-norm-general`.
All comparisons are made against the shipped logs by exact text (timings removed) or as sets where the
shipped logs are slices of a longer run.

| procedure (shipped log) | machine 1 (logs `machine1_*.log`) | machine 2 (`machine2_run/`) | agreement |
|---|---|---|---|
| `code/moments.py` (`logs/moments.log`, 13 lines) | all 13 lines | — | identical |
| `code/values.py` (no shipped log; `logs/values.log` is absent from the zip) | 15 lines (fresh record) | — | — |
| `code/ideal.py` (`logs/ideal.log`, 24 lines) | all 24 lines | — (machine 2 ran `ideal_check.py` only) | identical as sets (24/24) |
| `code/table.py` (`logs/table.log`, 58 lines) | all 58 lines | — | identical as sets (58/58) |
| `code/table2.py`, `code/table3.py` (`logs/table2.log` 22 lines, `table3a` 4, `table3b` 1, `table3c` 1, `table4` 2) | table2.py running: lines to q=47 agree; remaining jobs not complete at freeze | — | partial (see below) |
| `review/census_check.py` (`review/logs/census*.log`, 119 lines: 118 distinct pairs, q=53 twice) | — | all 119 lines (censusA0, A, B, C, 49, 53, 53b) | identical as multisets (119/119) |
| `review/census_check.py --direct` (`direct.log`, 25 lines) | — | all 25 lines | identical as sets (25/25) |
| `review/equiv.py` (`equiv.log`, 140 lines) | all 140 lines | all 140 lines | identical |
| `review/dualcomp.py` (`dualcomp.log`, 4 lines) | all 4 lines | all 4 lines | identical |
| `review/stab_check.py` (`stab.log`, 11 lines, nauty) | — | all 11 lines | identical as sets (11/11) |
| `review/ideal_check.py` (`ideal.log`, 20 lines: 19 cases + tau) | all 20 lines | all 20 lines | identical as sets |
| `review/check_table.py` | 1 line: 23 rows, no difference, none missing | — | identical |
| `review/compare_logs.py` | 85 in both, 0 missing, 0 disagreements, 81 bf / 4 cpsat, 33 only in recount | — | identical |
| `review/dualcomp.py` outputs | as above | identical | — |

Fresh runtimes (machine 2): `census_check.py 53 52` 453 s (shipped 1788 s); with `CENSUS_SHUFFLE=1`
343 s (shipped 853 s); `47 46` 241 s (933 s); `41 40` 116 s (308 s); `49 48` 11 s (26 s).
Machine 1 `table.py` completed (58 lines); `table2.py` completed the lines for q = 43, 41, 4, 16, 47
(all agreeing) and continued (q = 61, 67, 73, 49, 53, 59) until the freeze — its complete log is
`records/repro/machine1_table2.log`; the remaining heavy jobs (q = 73, 49, 53, 59) were not finished
on this machine within the window and their lines were reproduced from `table2.py`/`table3.py` on
the original logs only (not re-run on machine 1). 

## Regenerated data files

`review/census_check.py q N0 --save data_new` was run on machine 2 for all 16 data files (the 16
(q, N0=q−1) pairs of `review/data/`), and the sets of line types and of classes of every regenerated
file equal the shipped ones (16/16, `records/repro/machine2_data_new/`).

## Independent re-implementation (written for this verification from the paper's statements)

`records/repro/independent_general.py` shares no code with the supplement: its own `F_{q^3}`
arithmetic (irreducible cubic, primitive element, log tables), its own orbit and line model, and its
own exact rational enumeration of the line-type system. Log: `records/repro/independent_general.log`
(`ALL INDEPENDENT CHECKS PASS`). Results: for q = 5, 7, 11, 13, every N0 | q−1, the complete census
(8 classes for N0 ∈ {2,3,6}; 24 at q = 5, N0 = 4 and q = 13, N0 = 4, 12; 88 at q = 11, N0 = 10 with
the listed parameters; 24 at q=13,N0=4,12 with 84:4, 85:8, 86:4); Theorem 1.1's condition (1) with
sets T_w and |T_w| constant in w; Lemma 3.1 for all j with order not dividing 3; Lemma 3.2 at q = 7, 13
(line sums in Ψ₀μ₃, S = Ψ₀u−1); Lemma 3.3 at q = 5, 7, 11, 13; N(I₅) = 11 at q = 11; and Theorem
1.6(iii) at q = 5 (all 24 classes map to a class of the same parameter).

## Caveats recorded

- `logs/values.log` is not in the zip although the README says `logs/` holds all outputs; the fresh
  `values.py` run is `records/repro/machine1_values.log`.
- The shipped `logs/table2.log`, `table3a/b/c`, `table4.log` are slices of longer runs of `table2.py`
  (some lines, e.g. q = 61, appear in two files); the fresh run covers their union.
- The shipped recount includes 116 pairs of the first two groups within its 118 distinct pairs
  (the remaining two are q = 49, 53 with N0 = q−1, computed by `census_check.py` only).
