# NUMBERS — traceability of the numbers in the paper

Every number in `PAPER.md` appears here with the record or command that produced it. References are to the
deposit; the Lean pin is `9acfdfcd6cef25a1a332e2527753ca83bf65d922`.

| number in the paper | value | source / command |
|---|---|---|
| $\lvert G(N_0)\rvert$ | $(q^3-1)/N_0$ | definition; orbit counts in `records/repro/independent_general.log` |
| orbits on $E^*$ / on $\pi$ | $N_0$ / $g_3=\gcd(3,N_0)$ | definition; `independent_general.py` |
| the 8 trivial classes | $X\cup Y$, $X\in\{\emptyset,\Omega\}$, $Y$ a union of $\mathrm{star}(P)$, $\mathrm{lines}(\pi)$ | Table 1; `code/table*.py`; `review/census_check.py` |
| Table 1 class counts | non-trivial rows: $q=5,N_0=4$: 24; $8,7$: 64; $9,4$: 24; $9,8$: 24; $11,10$: 88; $13,4$: 24; $13,12$: 24; $17,4$: 24; $17,8$: 24; $17,16$: 216; $23,22$: 360; $25,4,8,12,24$: 24; $27,13,26$: 112; $29,4$: 24; $29,28$: 472; $32,31$: 752; $37,4,12,36$: 24; $41,4,8,20$: 24; $41,40$: 664; $47,46$: 744; $49,48$: 24; $53,52$: 856; all other listed rows 8 | `logs/table*.log`, `review/logs/census*.log`; fresh runs `records/repro/`; independent: $q=5,7,11,13$ |
| $q=5$: parameters $12:4,13:8,14:4$ | $12=(q^2-1)/2$, $13=(q^2+1)/2$, $14=(q^2+3)/2$ | `censusA0.log`; independent `independent_general.log` |
| Table 1 parameters $(q+1)^2/3$ etc. | $(q+1)^2/3$: $q=8,11,17,23,29,32,41,47$; $(q^2-1)/2$: $q=17,29,41$; $(q+1)(q-3)/2$: $23,27,47$; $(q+1)(q-2)/2$: $32$ | Table 1; `logs/table*.log`, `census*.log` |
| $q=49,53$: 24 / 856 classes; $1200$, $1404$ | Table 1; `review/logs/census49.log`, `census53.log`, `census53b.log` | fresh runs reproduce |
| Table 2: base-class counts and orbit lengths | 4, 7, 4, 10, 4, 16, 20, 22, 22, 4, 13, 28, 60, 31, 62, 4, 40, 84, 46, 46, 4, 52, 108 | `review/logs/equiv.log`; `records/repro/*` |
| Table 2: stabilisers in $M$ | 93, 657, 1092, 399, 1647, 921, 3684, 1659, 23436, 13626, 15855, 18291, 2613, 5169, 51690, 6771, 176472, 8589, 111657 | `equiv.py` ($3e(q^3-1)/s$); reproduced; nauty `stab.log` (q ≤ 25) |
| Table 2: stabiliser $3(q^2+q+1)$ | $921$ ($q=17$), $2613$ ($29$), $5169$ ($41$), $8589$ ($53$), $1659$ ($23$), $6771$ ($47$) | `equiv.log`; arithmetic $3\cdot(307,871,1723,2863,553,2257)$ |
| Table 3: 24 cases | $(m,\rho)$ pairs and $q$ lists as displayed | `code/ideal.py` (`logs/ideal.log`); 19 recomputed `review/ideal_check.py`; independent $N(I_5)=11$ at $q=11$ |
| $\tau(m)=0$ list | $\{1,2,3,4,6,10\}$ | `ideal_check.py --tau 3000`; Lean `tau_zero_list` ($m\le60$) |
| $\max\varphi(m)/\tau(m)$, $m\le3000$ | 10 at $m=22$ | `ideal_check.py --tau 3000` |
| 116 / 118 recount cases | 116 cases of `census_check.py` (118 lines with q=53 twice) | `review/logs/census*.log`; fresh runs |
| 85 agreeing cases; 81 by exhaustive search, 4 by CP-SAT | 85 in both; 81 bf, 4 cpsat | `review/logs/compare.log`; fresh `compare_logs.py` |
| 25 direct cases | 25 lines of `direct.log` ($q\le13$, $q\ne3$) | `census_check.py --direct`; fresh |
| 19 ideal norms recomputed; $q=52,54$ unknowns | 19; $n=52$ ($q=49$), $n=54$ ($q=53$) | `ideal_check.log`; `census49/53.log` |
| counts of $q=53$ run twice | 856 both, 1788 s and 853 s (original); fresh 453 s and 343 s | `census53.log`, `census53b.log`; fresh logs |
| supplement entries | 81 = 10 dirs + 71 files; 70 in `SHA256SUMS` | `unzip -l cl-norm-general-v3.zip`; `sha256sum -c` |
| Lean pin | `9acfdfcd6cef25a1a332e2527753ca83bf65d922` | `lean/` git, `PIN.md` |
| Lean source sizes | Core 115, Bridge 35, root 2, Check 53 lines | `wc -l lean/NormCL2/*.lean lean/*.lean` |
| gate | 24 required names = 11 theorems + 11 aliases + 2 definitional lemmas; sweep 26 constants | `records/lean_gate/gate_last.log` |
| tamper | 6/6 rejected | `records/lean_gate/tamper_last.log` |
| mutations | 47 generated, 42 rejected, 5 hand-classified survivors | `records/lean_battery/report.md` |
| contradiction probe | 0 contradictory, 8 probed ok, 5 hypothesis-free | `records/lean_battery/report.md` |
| hypothesis ablation | 22 jobs, 20 needed, 2 unused, 0 skipped | `records/lean_battery/report.md` |
| satisfiability | 12 of 13 certified, 1 unresolved (`no_two_values`) | `records/lean_battery/report.md` |
| linter | 1 warning in 2 files (`h3` of `order_ten`) | `records/lean_battery/lint.json` |
| bridge inventory | 2 notions (`rho`, `tau`), 2 has-bridge | `records/lean_battery/inventory.md` |
| blind restatement | 13 items (11 theorems + 2 definitions), 11 sorry warnings, 0 errors | `LAYER13_BLIND.md`, `records/PaperNormGeneralBlind.lean` |
| prior-art counts | arXiv 33 / 0 / 1 / 0 / 3; zbMATH 51; OpenAlex 23; Zenodo 13; GitHub Lean 0; Mathlib 0 | `SCOUT.md` §0; `GATE.md` 26 rows |
| 16 classes $\mathcal{L}_z\cup Y$ of [B26c] | 4 choices of $z$ times 4 choices of $Y$ | [B26c, Theorem 1.1]; arithmetic |
| $|M|=3e(q^3-1)$ | $e=\lvert\mathrm{Aut}(E)\rvert=3e_0$ field automorphisms times $q^3-1$ | Theorem 1.6 statement; `equiv.py` ($3e$) |
