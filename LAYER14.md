# LAYER 14 — restatement audit (statement by statement, against the source)

Frozen revision: `PAPER.md` sha256 `cf962742acd6417e772948ab6097caa76c05b06ce98bf0acae9e400954cb5c73` (2026-12-23);
Lean pin `65bc337`. Source side: the paper's own prose proofs and the deposited computations; for cited
statements the cited texts as recorded in `SCOUT.md` (arXiv versions and the quotations noted there; the exact
page of a cited result was not re-read in a library copy). Each row: **S** = what the source establishes
(hypotheses and conclusion from the source side); **C** = comparison with the printed sentence.

| # | printed item | S (source side) | C |
|---|---|---|---|
| 1 | Theorem 1.1 (reduction) (revised: (1) for all j∈Z/N0, S₀=q) | §2: Proposition 2.1 (i)–(iii) gives the line sums of a $G(N_0)$-invariant $c$; for fixed $w$, as $d$ runs over $E^*$ with $v_0=wd$, $\chi(Nd)$ runs over all of $\mu_{N_0}$, so the sums in (iii) lie in $\{0,1\}$ for all lines of $\Omega$ with this $w$ exactly when $G_w(\kappa)=\sum_j G_j(w)\zeta^{j\kappa}$, $G_j=\hat c_jS_j(w)/N_0+e_j$, is the indicator of a set $T_w$; Fourier inversion gives (1); $|T_w|=N_0G_0(w)=q\hat c_0+N_0e_0$ is independent of $w$ | identical; the two conditions on star($P$) and lines($\pi$) are those of (i),(ii) |
| 2 | Theorem 1.2 (unconditional cases) | §4–5: for $N_0\in\{2,3,6\}$ only orders 1,2,3,6 occur; Lemma 4.1 (order 2) and Lemma 4.2 (order 3) give $\hat c_{N_0/2}=0$ and $\hat c_{\pm N_0/3}=e_{\pm N_0/3}=0$ for $q$ above the bounds; Lemma 4.4 needs only the vanishing of orders 2,3,12,30 (12,30 do not occur); the argument of Theorem 1.4 then gives $c$ constant on $E^*$ with $c|_\pi$ constant, hence one of the 8 trivial classes; the finitely many smaller $q$ are covered by the census (§7; Table 1: $q=3,4,5,7,9,13,16,19,25,31,37,43$ all trivial, $q=49,61,67,73$ for $N_0=6$ only) | identical; the finite list of small $q$ is exactly the list of §5 |
| 3 | Conjecture 1.3 ($H(m,q)$) | a conjecture: $\mathrm{N}(I_m)\le q^{\rho(m)}$; computed $\mathrm{N}(I_m)=q^{\rho(m)}$ in the 24 cases of Table 3 (`code/ideal.py`; 19 recomputed by `review/ideal_check.py`) | identical; stated as a conjecture, no proof claimed; the lower bound is explicitly not used |
| 4 | Theorem 1.4 (general $N_0$) | §4–5: assuming $H(m,q)$ for all $m\mid N_0$ with $\tau(m)\ge1$ and $q>Q(N_0)$ as displayed (Lemma 4.1 bound, Lemma 4.2 bound, and $(N_0/2)^{\varphi(m)/\tau(m)}$ from Proposition 4.3 under $H$), Lemmas 4.1, 4.2, Proposition 4.3 and Lemma 4.4 force $\hat c_j=\hat e_j=0$ for every $j$ of order outside $\{1,4\}$; then $c$ is $G(\gcd(N_0,4))$-invariant, and [B26c, Theorem 1.1, Corollary 1.5] apply: the 8 trivial classes, or if $4\mid N_0$ the 24 classes of [B26c, Theorem 1.1] ($16$ of them $\mathcal L_z\cup Y$) | identical; the three terms of $Q(N_0)$ match the three bounds; the citation is to the sister paper [B26c] |
| 5 | Theorem 1.5 (census) | §7: `code/table.py`, `table2.py`, `table3.py` (exact rational basis inverse + CP-SAT, status OPTIMAL) and `review/census_check.py` give Table 1 for $q\le37$ (all $N_0$), $q=41,43,47$ (all $N_0$), $N_0=6$ for $q=49,61,67,73$, $q=8,32$ from the command line; non-trivial parameters as listed | identical; the characters of the new classes, the citations [FMRXZ21], [R12], [I25], [B26d] agree with §9 and the gate |
| 6 | Theorem 1.6 (equivalence) | §6: (i) Sylow argument with a primitive prime divisor of $p^{3e}-1$ (for $q=4$, $r=7$) — the $r$-part of $|\mathrm{P}\Gamma\mathrm{L}(4,q)|$ is the $r$-part of $q^2+q+1$, so a cyclic subgroup $Z$ of order $q^2+q+1$ has Sylow $r$-subgroup $R$ conjugate to that of $G(q-1)$, and the centraliser of $R$ has a unique subgroup of order $q^2+q+1$, which is $G(q-1)$; (ii) two Sylow $r$-subgroups of the stabiliser of $L'$ are conjugate there, so $h'=sh\in M$; (iii) the polarity of $\mathrm{Tr}(uv)-st$ normalises $M$ and every $G(N_0)$ by the displayed computation, and the point function of $L^\perp$ is $((q+1)\sum_{Q\in X^\perp}c(Q)-x)/(q^2+q)$ | identical; (i),(ii) are prose only; (iii) was checked computationally on all 24 classes at $q=5$ (`independent_general.log`) |
| 7 | Theorem 1.7 (cyclic-group classes) | §7.3: `equiv.py` (orbits of $\kappa\mapsto p^j\kappa+\beta$ and the polarity on the classes), `dualcomp.py` (complement via a correlation), `stab_check.py` (nauty, $q\le25$); Table 2 and the lists (a) $q=17,29,41,53$: $1,2,2,2$ further classes; (b) $q=23,47$: one class $(q+1)(q-3)/2$; (c) $q=27$: one 336, $q=32$: two 495; orders $3(q^2+q+1)$ and $13626,15855$ | identical; the numbers reproduced by the fresh runs; the survey [I25, §5.1] and Rodgers [R12, §4.3] citations as in §9 |
| 8 | Conjecture 1.8 (a further family) | a conjecture with evidence from the census ($q=11,23,27,47$; $q=8,32$), and the $q=47$ value $1056$; explicitly thin evidence for the second statement | identical; stated as conjecture |
| 9 | Proposition 2.1 (line sums) | §2: (i) a line of $\pi$ has sum involving only the $e_j$; (ii) the line through $P$ and $\langle d\rangle$ has sum $c_P+e_0+\frac{q-1}{N_0}\hat c_0+\sum_{j\ne0,N_0\mid3j}e_j+\frac{q-1}{N_0}\hat c_j\chi^j(Nd)$; (iii) a line of $\Omega$ through $\langle d\rangle$ and $v_0=wd$ has sum $\sum_j\frac1{N_0}\hat c_j S_j(w)+\sum_j e_j\chi^j(Nd)$, $S_0=q$ | identical; proof by $\sum_{t\ne0}\chi^{3j}(t)=(q-1)[N_0\mid 3j]$ and $N(v_0+td)=N(d)f_w(t)$ |
| 10 | Lemma 3.1 (second moment) | §3: for $\chi^{3j}\ne1$, $\sum_{w\in E\setminus F}|S_j(w)|^2=q^2(q^2-1)$; proof by $u\mapsto(u+t)/(u+s)$ bijection, $q(q^3-1)-q(q-1)$ | identical; checked by `moments.py` and independently |
| 11 | Lemma 3.2 (cube characters) | §3: $3\mid N_0$, $j=N_0/3$: $|\Psi_0|^2=q$ (Singer difference set $(q^2+q+1,q+1,1)$), every line sum in $\Psi_0\mu_3$ and every value occurs, $S_j(w)=\Psi_0u_w-1$ with $u_w\in\mu_3$ all three values; the last two clauses use `no_one_value`, `no_two_values` | identical; the no-one/no-two-value step is the Lean part |
| 12 | Lemma 3.3 (quadratic characters) | §3: $q$ odd, $-S$ takes every odd $a$ with $|a|\le2\sqrt q$, $p\nmid a$; by Waterhouse [W69] every admissible trace is an elliptic curve trace, $q+1-a$ odd means no rational 2-torsion, a model $y^2=f(x)$ has $f$ a monic irreducible cubic | identical; Waterhouse cited, not proved; checked at $q=5,7,11,13$ by the independent implementation |
| 13 | Lemma 4.1 (order 2) | §4: $2\mid N_0$, $q>((N_0+8)/4)^2$: $e_{N_0/2}=0$, $S_{N_0/2}(w)=-a(w)$, $X_{w,N_0/2}=-\hat c\,a(w)\in\mathbb Z$, $|\hat c|\le N_0/2$; $a=1$ occurs; $\hat c\in\mathbb Z$; among two consecutive odd numbers one is not divisible by $p$, so some admissible $a\ge2\sqrt q-4$; if $\hat c\ne0$ then $2\sqrt q-4\le N_0/2$ | identical; the Lean `order_two` is the integrality step $2|ca|\le N\Rightarrow2|a|\le N$ |
| 14 | Lemma 4.2 (order 3) | §4: $3\mid N_0$, $q>(25/12)N_0^2$: $y=e_j+\frac{q-1}{N_0}\hat c_j$ has $|y|\le1/3$ (`range_bound`); $G_j(w)=c_0+\rho u_w$, $c_0=e_j-\hat c_j/N_0$, $\rho=\hat c_j\Psi_0/N_0$; $|c_0|\le1/2$; $|\hat c_j|\le5N_0/(6q)$, $|\rho|\le1/(6\sqrt q)$; three values in $\frac1{N_0}\mathbb Z[\zeta_3]$ differ by $|\rho|\sqrt3\ge1/N_0$ unless equal; hence $q\le(25/12)N_0^2$; then $\hat c_j=0$, $e_j$ likewise unless $q\le N_0^2/9$ | identical; the Lean `sum_sq_three`, `three_in_interval`, `range_bound`, `eisenstein_norm` are its arithmetic steps |
| 15 | Proposition 4.3 (ideal criterion) | §4: $j$ of order $m\ge3$, $m\nmid3$, $I_m$ as in Conjecture 1.3: if $\mathrm{N}(I_m)(N_0/2)^{\varphi(m)}<\prod_{u\in(\mathbb Z/m)^*}\max_w|S_{uj}(w)|$ then $\hat c_j=0$; under $H(m,q)$ this holds when $q^{\tau(m)}>(N_0/2)^{\varphi(m)}$ (using $\max|S_{uj}|\ge\sqrt q$ and $\rho+\tau=\varphi/2$) | identical; the Lean `norm_step` is the last step |
| 16 | Lemma 4.4 (orders 6 and 10) | §4: if $\hat c_j=0$ for every $j$ of order outside $\{1,4,6,10\}$ and $e_j=0$ for $j\ne0$, then $\hat c_j=0$ for $j$ of order 6 or 10, by applying (C2) at $j=2b$ (order 3 resp. 5) and the bookkeeping of orders; for order 10 the relations $|x_b|=2|x_{3b}|$ and $|x_{3b}|=2|x_b|$ (`order_ten`) contradict $x_b\ne0$ | identical |
| 17 | Remark 5.1 | Theorem 1.4 explains the census: classes outside [B26c] need components of order $m$ with $\tau(m)\ge1$, and Proposition 4.3 allows these only when $N_0$ is large compared with $q^{\tau(m)/\varphi(m)}$ | identical (a remark) |

## Recomputations made in this audit

* $|G(N_0)|=(q^3-1)/N_0$, $g_3=\gcd(3,N_0)$ orbits on $\pi$; checked in `independent_general.py` (orbits and
  class parameters at $q=5,7,11,13$).
* Table 1 at $q=5$ (8 trivial; 24 with $12:4,13:8,14:4$ for $N_0=4$), $q=7,11,13$: recomputed by the independent
  implementation; every fresh supplement run reproduces the logs (`REPRO.md`).
* Table 2/Theorem 1.7 numbers: the stabiliser in $M$ is $3e(q^3-1)/s$ for an orbit of length $s$ (`equiv.py`): hence
  $3(q^2+q+1)$ at $q=17$ ($3\cdot 307=921$), $q=29$ ($3\cdot 871=2613$), $q=41$ ($3\cdot 1723=5169$),
  $q=53$ ($3\cdot 2863=8589$), $q=23$ ($3\cdot 553=1659$), $q=47$ ($3\cdot 2257=6771$); $13626=9\cdot 19682/13$
  ($q=27$) and $15855=15\cdot 32767/31$ ($q=32$); all displayed in `equiv.log` and reproduced.
* Table 3: 24 cases `ideal.py`; $N(I_m)=q^{\rho(m)}$; the independent check $N(I_5)=11$ at $q=11$; the $\tau$ list
  for $m\le3000$ and $\max\varphi/\tau=10$ at $m=22$ (`ideal_check.py --tau 3000`).
* "$q>Q(N_0)$" terms: $(N_0+8)^2/16$ (Lemma 4.1), $25N_0^2/12$ (Lemma 4.2), $(N_0/2)^{\varphi/\tau}$; checked
  algebraically from the two lemmas and Proposition 4.3.
* $q=53$: 856 classes, two runs with different bases and seeds (`census53`, `census53b`); reproduced.
* The "16 classes $\mathcal L_z\cup Y$" of Theorem 1.4: 4 choices of $z$ and 4 choices of $Y$ — 16.

## What the audit does not cover

* The cited papers [B26a], [B26b], [B26c], [B26d], [B26f], [FMX15], [DDMR16], [FMRXZ21], [R12], [R13], [I25]
  were read from arXiv versions / the deposited PDFs / the gate records (not library copies); exact page numbers
  of cited theorems were not re-read. [R12] could not be read at all.
* No human referee has read the paper. Layers 1–9 do not establish that the Lean statements mean what the prose
  says; layers 10–15 and the hand check are the whole of the interpretation check.


## Re-audit after the review revisions (r2, r3)

The statements revised after reviews were re-checked against the same sources: Theorem 1.1 — the displayed identity
(1) is now imposed for all j (including j=0 with S₀=q and |T_w|=qĉ₀+N₀e₀), which is what the proof of §2 shows;
the row is identical. Theorem 1.4 — the added parenthetical (4|N₀ ⇒ q≡1 mod 4; the ℒ_z are the four classes of
[B26c] with parameter (q²−1)/2; Y as stated) agrees with [B26c, Theorem 1.1]. Theorem 1.5 — the range is now
3≤q≤43, q=47 (q=2 and N₀=1 are trivial for every q: transitivity on E* and π); the added q=49, 53 rows agree with
the census logs (q=49, N₀=48: 1200:4, 1201:8, 1202:4; q=53, N₀=52: 972:52, 973:104, 974:52, 1404:108 = 4+104,
1405, 1406, 1836–1838, 2808–2810). Theorem 1.7 — 3≤q≤53; (b),(c) "up to collineations"; $3e(q^3-1)/4$ for ℒ_z;
the cyclic-subgroup argument for q=27 (757 | 13626) and q=32 (1057=7·151; 15855=15·1057; 7 ∤ 150) is correct
arithmetic; the single-program note for q=49,53 agrees with §7.2. Conjecture 1.3 — I_m is now defined for every
m≥3 and the inequality stated "for τ(m)≥1": same content. Proposition 4.3 — "m≥4 with 3∤m" is the same domain as
"m≥3, m∤3"; the "in particular" clause now carries τ(m)≥1 (the domain of H). Conjecture 1.8 — q>3, q>2 remove the
vacuous parameter-0 cases; "non-trivial" in the evidence sentence. §10(1) — the added identity
Σ_{w∈E}A(w+a)conj A(w) = −q² (m∤3, a∉F) was verified numerically for (m,q) = (4,5), (3,7), (4,13), (6,13), (8,17)
in `records/repro/independent_general.py`-style field arithmetic; the conclusion q∈I_m follows as every summand lies
in I_m. Remark 5.1 — the direction is now q ≤ (N₀/2)^{φ/τ}, i.e. N₀ ≥ 2q^{τ/φ}, under H(m,q), the complement of
the vanishing condition of Proposition 4.3. All other rows are unchanged.
