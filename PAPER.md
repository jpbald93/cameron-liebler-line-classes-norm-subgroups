# Cameron–Liebler line classes of PG(3,q) invariant under norm subgroups, with a Lean 4 core

*Final version, 2026-12-23. House format of the author's manuscript of 23 December 2026. Prior-art gate, supplement reproduction (fresh unpack, checksums, scripts re-run on two machines, an independent re-implementation), Lean battery (layers 1–9), definition bridges (layer 10), name and line anchors (layer 11), independent full-remit review (layer 12), blind restatement (layer 13), restatement audit (layer 14) and claim table (layer 15) applied. The Lean core is pinned at commit `9acfdfcd6cef25a1a332e2527753ca83bf65d922`; the deposit is pinned by its SHA256SUMS.*

## Abstract

Let $F=\mathbb{F}_q$, $E=\mathbb{F}_{q^3}$ and $\mathrm{PG}(3,q)=\mathrm{PG}(E\oplus F)$. For $N_0\mid q-1$ let $G(N_0)$ be the group of collineations $(v,t)\mapsto(av,t)$ with $\mathrm{N}_{E/F}(a)$ an $N_0$-th power (for $N_0=q-1$ the cyclic group of order $q^2+q+1$). We study the $G(N_0)$-invariant Cameron–Liebler line classes. In terms of the characters of order dividing $N_0$, a class is determined by boundary conditions on the lines through $P$ and in $\pi$ and by subsets $T_w\subseteq\mathbb{Z}/N_0$ ($w\in E\setminus F$) whose Fourier coefficients are prescribed affine functions of the character sums $\sum_{t\in F}\chi(\mathrm{N}(t+w))$. We derive four elimination results: the components of order $2$ and $3$ vanish for $q$ above quadratic bounds in $N_0$; those of orders $6$ and $10$ vanish once all components of orders outside $\{1,4,6,10\}$ vanish and $e_j=0$ for $j\ne0$; and a component of any order $m$ with $\tau(m)\ge1$ vanishes for $q>(N_0/2)^{\varphi(m)/\tau(m)}$ if the character sums of order $m$ generate an ideal of norm at most $q^{\rho(m)}$. The exceptional orders are exactly those with $\tau(m)=0$. Hence for $N_0\in\{2,3,6\}$ every $G(N_0)$-invariant class is trivial (small $q$ by computation), and under the ideal hypothesis (checked in $24$ cases, two in range) for large $q$ the classes are the $8$ trivial ones and, when $4\mid N_0$, $16$ classes of parameters $(q^2\pm1)/2$, $(q^2+3)/2$. We give an exact census for every $N_0\mid q-1$, $3\le q\le43$, $q=47$, and $N_0=q-1$ for $q=49,53$; the six large cases rest on CP-SAT. For $N_0=q-1$, $G(q-1)$ is the only cyclic group of collineations of order $q^2+q+1$ up to conjugacy, so the census classifies, up to equivalence, the classes admitting such a group. Besides the known families it contains classes with the parameters of Rodgers' sporadic examples ($q=27,32$), classes with parameter $(q+1)(q-3)/2$ for $q=23,47$, and, for $q=17,29,41,53$, classes with $(q^2-1)/2$ not equivalent to the known family. An independent implementation agrees on $85$ overlapping census pairs and $19$ of the $24$ ideal norms.

## 1. Introduction

A set $\mathcal{L}$ of lines of $\mathrm{PG}(3,q)$ is a *Cameron–Liebler line class* with parameter $x$ if it meets every spread
in $x$ lines [CL82; P91]. Equivalently there is a unique real function $c$ on the points, the *point function*,
with $\mathbf 1_\mathcal{L}(\ell)=\sum_{Q\in\ell}c(Q)$ for every line $\ell$, and every real $c$ whose line sums all lie in
$\{0,1\}$ arises this way [B26c, §1]. The classes with $x\le2$ and their complements are *trivial*. Several of the known
non-trivial families were found by prescribing a group and taking unions of its orbits
[R13; DDMR16; FMX15; FMRXZ21; CP19]. Here we ask the converse question for a natural family of groups: *which classes do
they fix?* The order-four case was settled in [B26c]. This paper treats all orders, unconditionally for $N_0\in\{2,3,6\}$ and conditionally otherwise.

### 1.1 Setting

Let $q$ be a prime power, $F=\mathbb{F}_q$, $E=\mathbb{F}_{q^3}$, $\mathrm{N}=\mathrm{N}_{E/F}$, $\mathrm{PG}(3,q)=\mathrm{PG}(E\oplus F)$, $P=\langle(0,1)\rangle$,
$\pi=\{\langle(v,0)\rangle\}$, and identify the affine points $\langle(v,1)\rangle$ with $v\in E$ (so $P$ is $v=0$). Fix
$N_0\mid q-1$, a character $\chi$ of order $N_0$ of $F^*$, $\zeta=\chi(\gamma)$ for a generator $\gamma$ of $F^*$, and put

$$
G(N_0)=\{g_a:(v,t)\mapsto(av,t)\ :\ a\in E^*,\ \chi(\mathrm{N} a)=1\},\qquad |G(N_0)|=(q^3-1)/N_0 .
$$

Its orbits on $E^*$ are $D_\kappa=\{v:\chi(\mathrm{N} v)=\zeta^\kappa\}$, $\kappa\in\mathbb{Z}/N_0$. On $\pi$ it has $g_3=\gcd(3,N_0)$ orbits,
labelled by $\chi^{N_0/g_3}(\mathrm{N} v)$. Let $\Omega$ be the set of lines neither through $P$ nor in $\pi$. For $j\in\mathbb{Z}/N_0$ and
$w\in E\setminus F$ put

$$
S_j(w)=\sum_{t\in F}\chi^j(\mathrm{N}(t+w)),
$$

the character sum of the monic irreducible cubic $f_w(t)=\mathrm{N}(t+w)$. For a divisor $m$ of $q-1$ let (units represented by integers $1\le r<m$)

$$
\rho(m)=\#\{r\in(\mathbb{Z}/m)^*:0<r<m/3\},\qquad \tau(m)=\#\{r\in(\mathbb{Z}/m)^*: m/3<r<m/2\},
$$

so $\rho(m)+\tau(m)=\varphi(m)/2$ for $m\ge4$ (a unit $r$ with $3r=m$ exists only for $m=3$). We have $\tau(m)=0$
exactly for $m\in\{1,2,3,4,6,10\}$. Indeed, for odd $m\ge5$ the unit $r=(m-1)/2$ lies in $(m/3,m/2)$; for $4\mid m$,
$m\ge8$, so does $r=m/2-1$; for $m=2k$ with $k\ge7$ odd, so does $r=k-2$; and the six listed values are checked directly
(Lean: `tau_zero_list` for $m\le60$).

### 1.2 Results


**Theorem 1.1 (reduction).**
A $G(N_0)$-invariant real function $c$ is the point function of a Cameron–Liebler line class if and only if its sums
over the lines through $P$ and over the lines of $\pi$ lie in $\{0,1\}$, and for every $w\in E\setminus F$ there is a set $T_w\subseteq\mathbb{Z}/N_0$
with

$$
\sum_{\kappa\in T_w}\zeta^{-j\kappa}=\hat c_j\,S_j(w)+N_0e_j\qquad(j\in\mathbb{Z}/N_0),
$$

where $S_0=q$, $\hat c_j=\sum_\kappa c(D_\kappa)\zeta^{-j\kappa}$ and $e_j$ is the $j$-th Fourier coefficient of $c|_\pi$
($e_j=0$ unless $N_0\mid 3j$); for $j=0$ the identity reads $|T_w|=q\hat c_0+N_0e_0$, so $|T_w|$ does not depend on $w$.


**Theorem 1.2 (unconditional cases).** For $N_0\in\{2,3,6\}$ every $G(N_0)$-invariant Cameron–Liebler line class is one of the $8$ trivial classes
$X\cup Y$ with $X\in\{\emptyset,\Omega\}$ and $Y$ a union of some of $\mathrm{star}(P)$, $\mathrm{lines}(\pi)$. This holds
for all $q$ with $N_0\mid q-1$: for $q$ above the bounds of Lemmas 4.1–4.2 by proof, and below them by
exact computation (§7).

For the other orders we use an arithmetic hypothesis about the ideal generated by the character sums.

**Conjecture 1.3 ($H(m,q)$).** Let $m\mid q-1$, $m\ge3$, $\psi$ a character of order $m$ of $F^*$, and $I_m$ the ideal of $\mathbb{Z}[\zeta_m]$ generated by the sums $\sum_{t\in F}\psi(f(t))$, $f$ running over the monic irreducible cubics over $F$. For $\tau(m)\ge1$: $\mathrm{N}(I_m)\le q^{\rho(m)}$.

Computation gives $\mathrm{N}(I_m)=q^{\rho(m)}$ exactly in all $24$ cases tested (Table 3), including prime powers $q=9,25,49$. Nineteen of the cases were recomputed independently (§7). Among the 24 cases of Table 3, only $m=5$ with $q=41,61$ (taken with $N_0=5$) satisfies $q>Q(5)=(5/2)^4=39.0625$; the rest support the hypothesis but are not instances of Theorem 1.4. We expect the lower bound
$\mathrm{N}(I_m)\ge q^{\rho(m)}$ to follow from Stickelberger's congruence, but we have not written out a proof and do not
use it; only the upper bound enters below.

**Theorem 1.4 (general $N_0$).** Let $N_0\mid q-1$, $N_0\ge1$, and assume $H(m,q)$ for every $m\mid N_0$ with $\tau(m)\ge1$. Suppose

$$
q>Q(N_0):=\max\Big\{\Big(\tfrac{N_0+8}{4}\Big)^2[2\mid N_0],\ \tfrac{25}{12}N_0^2[3\mid N_0],\
\max_{m\mid N_0,\ \tau(m)\ge1}\Big(\tfrac{N_0}{2}\Big)^{\varphi(m)/\tau(m)}\Big\}.
$$

(An empty maximum is taken as $0$.)

Then every $G(N_0)$-invariant Cameron–Liebler line class is invariant under $G(\gcd(N_0,4))$. Hence it is one of the $8$
trivial classes, or, if $4\mid N_0$, one of the $24$ classes of [B26c, Theorem 1.1]: the trivial ones and the $16$
classes $\mathcal{L}_z\cup Y$ with parameters $(q^2-1)/2$, $(q^2+1)/2$, $(q^2+3)/2$. (For $4\mid N_0$ we have $q\equiv1\pmod4$, the hypothesis of [B26c]; the $\mathcal{L}_z$, $z\in\{\pm1\pm i\}$, are its four classes with parameter $(q^2-1)/2$, and $Y$ is a union of some of $\mathrm{star}(P)$, $\mathrm{lines}(\pi)$.)

Since $\tau(m)\ge1$ for $m\notin\{1,2,3,4,6,10\}$ and $\varphi(m)/\tau(m)\to6$ as $m\to\infty$ (the units of
$\mathbb{Z}/m$ are equidistributed), the exponents $\varphi(m)/\tau(m)$ are bounded, so $Q(N_0)\le N_0^{O(1)}$; for
$m\le3000$ the largest exponent is $10$, at $m=22$. The bound is far from sharp: the census (§7) finds no extra classes whenever
$N_0<(q-1)/2$, for all $q\le 43$.

**Theorem 1.5 (census).** For $3\le q\le 43$ and $q=47$, for every $N_0\mid q-1$, and for the pairs $(49,2)$, $(49,3)$, $(49,6)$, $(49,48)$, $(53,52)$ and $(q,N_0)$ with $q=61,67,73$ and $N_0\in\{2,3,6\}$, the $G(N_0)$-invariant classes are as in Table 1. (For $q=2$, or $N_0=1$ for any $q$, the group is transitive on $E^*$ and on $\pi$, so every $G(N_0)$-invariant class is trivial.) Non-trivial classes other than those of Theorem 1.4 occur only for
$N_0\in\{q-1,(q-1)/2\}$. Their parameters are $(q+1)^2/3$ ($q=8,11,17,23,29,32,41,47,53$), $(q^2-1)/2$ ($q=17,29,41,53$), $(q+1)(q-3)/2$
($q=23,27,47$) and $(q+1)(q-2)/2$ ($q=32$), each with its variants by $\mathrm{star}(P)$, $\mathrm{lines}(\pi)$ and
complements.

The classes with parameter $(q+1)^2/3$ are those of [FMRXZ21], which prescribe the cyclic group of order
$q^2+q+1$. The classes with $(q,x)=(27,336)$ and $(32,495)$ agree in parameter and number with the sporadic examples of Rodgers' thesis [R12], as recorded in Ihringer's survey [I25, §5.1.8]. The classes with $(q,x)=(23,240)$ and $(47,1056)$
are not among the examples listed in [I25, §5.1], and we did not find them elsewhere (§9). For
$q\le19$ the row $N_0=q-1$ of the census was obtained before in [B26d]; there the classes with
$(q,x)=(17,144)$ other than $\mathcal{L}_z$ were found and left unexplained. For $q=49$ the cases computed are $N_0\in\{2,3,6,48\}$, for $q=53$ only $N_0=52$, and for $q=61,67,73$ only $N_0\in\{2,3,6\}$ (§7.2).
The group $G(q-1)$ is cyclic of order $q^2+q+1$. The next theorem says that it is the only such group up to conjugacy,
and that the equivalence of its invariant classes can be read off from the census.

**Theorem 1.6 (equivalence).** Let $q=p^e$ and let $M$ be the group of the collineations $(v,t)\mapsto(bv^{\rho},t^{\rho})$ with $b\in E^*$ and
$\rho\in\mathrm{Aut}(E)$. It has order $3e(q^3-1)$ and normalises every $G(N_0)$.
- (i)  Every cyclic subgroup of order $q^2+q+1$ of $\mathrm{P}\Gamma\mathrm{L}(4,q)$ is conjugate to $G(q-1)$.
- (ii)  Let $\mathcal{L}$, $\mathcal{L}'$ be $G(q-1)$-invariant sets of lines. If $\mathcal{L}'=h(\mathcal{L})$ for some $h\in\mathrm{P}\Gamma\mathrm{L}(4,q)$, then
$\mathcal{L}'=h'(\mathcal{L})$ for some $h'\in M$.
- (iii)  Let $\perp$ be the polarity of the form $\mathrm{Tr}(uv)-st$ on $E\oplus F$. It normalises $M$ and every $G(N_0)$.
If $\mathcal{L}$ is a class with parameter $x$ and point function $c$, then $\mathcal{L}^\perp$ is a class with parameter $x$ and
point function $X\mapsto\big((q+1)\sum_{Q\in X^\perp}c(Q)-x\big)/(q^2+q)$.


On a $G(q-1)$-invariant point function the map $(v,t)\mapsto(bv^{p^j},t^{p^j})$ acts by the substitution
$\kappa\mapsto p^j\kappa+\beta$ on the labels of the orbits $D_\kappa$, where $\chi(\mathrm{N} b)=\zeta^\beta$, and by the corresponding substitution modulo $g_3$ on the plane labels, fixing $P$. So the census for
$N_0=q-1$, taken modulo these $e(q-1)$ substitutions, is the list of all Cameron–Liebler line classes that admit a
cyclic group of collineations of order $q^2+q+1$, up to collineations; with $\perp$ added it is the list up to
collineations and correlations.

**Theorem 1.7 (classes with a cyclic group of order $q^2+q+1$).** Let $3\le q\le53$ be a prime power. Call a $G(q-1)$-invariant class a *base class* if it is contained in $\Omega$ and is
neither $\emptyset$ nor $\Omega$. Every Cameron–Liebler line class of $\mathrm{PG}(3,q)$ that admits a cyclic group of
collineations of order $q^2+q+1$ is equivalent to one of the $8$ trivial classes, to a base class, or to the union of a
base class with $\mathrm{star}(P)$, with $\mathrm{lines}(\pi)$, or with both. Up to collineations the base classes are
those of Table 2. In particular, among the classes that admit such a group:
- (a)  for $q=17,29,41,53$ there are, besides the class $\mathcal{L}_z$ of [B26c], exactly $1$, $2$, $2$, $2$ classes with
parameter $(q^2-1)/2$ up to collineations, and $1$, $1$, $1$, $1$ up to collineations and correlations. Each of them is
mapped to its complement in $\Omega$ by a correlation; for $q=17$ the class is also self-dual, and for $q=29,41,53$ the two
classes are dual to each other. They are not
equivalent to $\mathcal{L}_z$, hence not to the classes of [FMX15; DDMR16], which are equivalent to $\mathcal{L}_z$
[B26c, Corollary 1.4]. Their stabilisers in $M$ have order $3(q^2+q+1)$, against $3e(q^3-1)/4$ for $\mathcal{L}_z$;
- (b)  for $q=23$ and for $q=47$ there is, up to collineations, exactly one class with parameter $(q+1)(q-3)/2$, with stabiliser of order
$3(q^2+q+1)$ in $M$;
- (c)  for $q=27$ there is, up to collineations, exactly one class with parameter $336$, and for $q=32$ there are exactly two with
parameter $495$, interchanged by $\perp$; their stabilisers in $M$ have orders $13626$ ($q=27$) and $15855$ ($q=32$). These are the numbers
of examples and the group orders recorded for Rodgers' sporadic examples in [I25, §5.1]. The identification is consistent with the survey rather than established by it: the parameters, numbers and orders agree, and each of these groups contains a cyclic subgroup of order $q^2+q+1$ ($757$ divides $13626$; for $q=32$, $1057=7\cdot151$, the Sylow $151$-subgroup is normal in a group of order $15855=15\cdot1057$ and an element of order $7$ centralises it), so the classes admit the cyclic group of Theorem 1.6(i). If the recorded groups act as collineation groups stabilising the reported classes (and for the two $q=32$ examples the source distinguishes them under the same equivalence relation), Theorem 1.6(i) and the census make Rodgers' classes equivalent to the classes listed; the orders are compared here with stabilisers in $M$.
For $q\le25$ the stabiliser in $M$ of every class of Table 2 is its full stabiliser in $\mathrm{P}\Gamma\mathrm{L}(4,q)$ (computed with `nauty` [MP14]). For $q=49,53$ the case $N_0=q-1$ was computed with one program only (§7.2).

Theorems 1.5 and 1.7 are computations (§7). In (a), $q=17,29,41,53$ are the prime
powers $q\le53$ with $q\equiv5\pmod{12}$ other than $5$, that is, those for which both known families exist with
different parameters. The case $q=53$ was computed after this had been noticed for $q\le47$, as a test of it.

**Conjecture 1.8 (a further family).** For every $q\equiv3\pmod4$ with $q\not\equiv1\pmod3$ and $q>3$ there is a $G(q-1)$-invariant Cameron–Liebler line class with
parameter $(q+1)(q-3)/2$, and for every odd power $q$ of $2$ with $q>2$ one with parameter $(q+1)(q-2)/2$.

The evidence is the census: the prediction holds for $q=11,23,27,47$ and $q=8,32$ (for $q=11$ and $q=8$ the value coincides
with $(q+1)^2/3$), and no non-trivial class with these parameters occurs for any other $q\le47$ with $N_0=q-1$. The examples for $q=27$ and $q=32$ were
found by Rodgers [R12] and listed as sporadic in [I25, §5.1.8]; the conjecture asserts that they
are not sporadic. The case $q=47$ was
computed after the conjecture had been formulated from the smaller cases, and confirmed it: $G(46)$ fixes $46$ classes with
parameter $1056=(q+1)(q-3)/2$. For the second statement the evidence is thin: $q=32$ is the only case in which the
parameter differs from $(q+1)^2/3$. Both parameters are $(q+1)\lfloor(q-2)/2\rfloor$, and the complements in $\Omega$
have parameter $(q+1)\lceil q/2\rceil$.

### 1.3 What is formalised and what is not

Of the results above, the following arithmetic steps are formalised in Lean 4 with Mathlib (§8): the interval
step of Lemma 4.2 (`sum_sq_three`, `three_in_interval`, `range_bound`) and the counting step of Lemma 3.2
(`no_two_values`, `no_one_value`); the bound on nonzero Eisenstein integers (`eisenstein_norm`, the final step
of Lemma 4.2); the order-two step of Lemma 4.1 (`order_two`) and the final step of Lemma 4.4 (`order_ten`); the
norm step of Proposition 4.3 (`norm_step`); and the definitions of $\rho$ and $\tau$ with the sampled values and
the list of $m\le60$ with $\tau(m)=0$ (`rho`, `tau`, `rho_tau_values`, `tau_zero_list`). Not formalised: the
geometry of $\mathrm{PG}(E\oplus F)$, Proposition 2.1, the Fourier reduction (Theorem 1.1), Lemmas 3.1–3.3, the
ideal theory behind Proposition 4.3 and Theorem 1.4, the order-six case and the Galois step for order ten of
Lemma 4.4, the order-two trace selection, the application of the lattice-spacing inequality in Lemma 4.2,
Theorem 1.6, the non-arithmetic content of Theorems 1.2 and 1.4, and the computations of Theorems 1.5 and 1.7 and
of Conjecture 1.3. Theorem 1.2 is proved for $q$ above the bounds of Lemmas 4.1–4.2 and checked by the exact
census for the finite list of smaller $q$ (§5, §7). The statements quoted from [B26c] (Theorem 1.1, Corollaries
1.4, 1.5) are used as cited; [B26c] is an unpublished accompanying manuscript and is not publicly available.

### 1.4 Summary of what was checked

Selected arithmetic inequalities of §§3–4 are formalised in Lean 4 (§8); the reduction, the character-sum
lemmas, the ideal step and Theorem 1.6 are proved in prose. The census, the ideal norms and the lemmas of §3 are
spot-checked at the listed fields (§7.5): Lemmas 3.1 and 3.2 by `moments.py`, Lemma 3.3 by the independent
implementation of §8.2. The census was recomputed with a second program from an independent model, for the most part by exhaustive search
without a solver (§7.2): both programs' logs cover 85 of the 118 pairs, the second program alone the other 33; the
supplement was re-run from a fresh unpack on two machines (§8.2 names what was not completed on the first).

## 2. The line sums

Let $c$ be a $G(N_0)$-invariant real function, $c_\kappa=c(D_\kappa)$, $\hat c_j=\sum_\kappa c_\kappa\zeta^{-j\kappa}$ (so
$c(v)=\frac1{N_0}\sum_j\hat c_j\chi^j(\mathrm{N} v)$ for $v\in E^*$), $c_P=c(P)$, and write the restriction of $c$ to the plane $\pi$ as
$c(\langle d\rangle)=\sum_{j: N_0\mid3j}e_j\chi^j(\mathrm{N} d)$. This is possible because the orbit of $\langle d\rangle$ is
determined by $\chi^{N_0/g_3}(\mathrm{N} d)$.

**Proposition 2.1.** 
- (i)  A line $\ell$ of $\pi$ has sum $\sum_{Q\in\ell}c(Q)=(q+1)e_0+2\operatorname{Re}(e_jW)$, where $j=N_0/3$ if $3\mid N_0$ (there is no such term otherwise) and $W=\sum_{\langle d\rangle\in\ell}\chi^j(\mathrm{N}d)$; in particular the sum involves only the $e_j$.
- (ii)  The line through $P$ and $\langle d\rangle$ has sum
$c_P+e_0+\frac{q-1}{N_0}\hat c_0+\sum_{0\ne j,\ N_0\mid 3j}\big(e_j+\frac{q-1}{N_0}\hat c_j\big)\chi^j(\mathrm{N} d)$.
- (iii)  The line of $\Omega$ through $\langle d\rangle$ and $v_0$, with $w=v_0/d\notin F$, has sum
$\sum_{j}\big(\frac1{N_0}\hat c_jS_j(w)+e_j\big)\chi^j(\mathrm{N} d)$, where $S_0=q$.



*Proof.* (ii): $\mathrm{N}(td)=t^3\mathrm{N}(d)$ and $\sum_{t\ne0}\chi^{3j}(t)=(q-1)[N_0\mid3j]$. (iii): $\mathrm{N}(v_0+td)=\mathrm{N}(d)f_w(t)$. *q.e.d.*


*Proof of Theorem 1.1.* For fixed $w$, as $d$ runs over $E^*$ (with $v_0=wd$), $\chi(\mathrm{N} d)=\zeta^\kappa$ runs over all of $\mu_{N_0}$. So the sums in
(iii) lie in $\{0,1\}$ for all lines of $\Omega$ with this $w$ exactly when the function
$g_w(\kappa)=\sum_j G_j(w)\zeta^{j\kappa}$, with $G_j(w)=\frac1{N_0}\hat c_jS_j(w)+e_j$, is the indicator of a set
$T_w\subseteq\mathbb{Z}/N_0$. That is the displayed identity of Theorem 1.1, by Fourier inversion. Finally $|T_w|=N_0G_0(w)=q\hat c_0+N_0e_0$ does not
depend on $w$. *q.e.d.*

Three consequences are used repeatedly. Write $X_{w,j}=\sum_{\kappa\in T_w}\zeta^{-j\kappa}$ and $k=|T_w|$.

(C1) $X_{w,j}\in\mathbb{Z}[\zeta_m]$, $m$ the order of $j$; for $\sigma_u\in\mathrm{Gal}(\mathbb Q(\zeta_m)/\mathbb Q)$ ($\zeta_m\mapsto\zeta_m^u$), $\sigma_u(X_{w,j})=X_{w,uj}$; and $|X_{w,j}|\le\min(k,N_0-k)\le N_0/2$ for $j\neq0$.
(C2) Since $\mathbf 1_T^2=\mathbf 1_T$: $\sum_{l}X_{w,l}X_{w,j-l}=N_0X_{w,j}$ for all $j$.
(C3) $\sigma_u(S_j(w))=S_{uj}(w)$.


## 3. Three facts about the sums $S_j$


**Lemma 3.1 (second moment).** If $\chi^{3j}\neq1$ then

$$
\textstyle\sum_{w\in E\setminus F}|S_j(w)|^2=q^2(q^2-1).
$$

Hence $\max_w|S_j(w)|^2\ge q$.


*Proof.* Put $\chi_E=\chi^j\circ\mathrm{N}$, a nontrivial character of $E^*$ extended by zero at $0$. Then

$$
\textstyle\sum_{w\in E}|S_j(w)|^2=\sum_{t,s\in F}\sum_{u\in E}\chi_E(u+t)\overline{\chi_E}(u+s).
$$
 For $t=s$ the inner sum is $q^3-1$.
For $t\ne s$ the map $u\mapsto(u+t)/(u+s)$ is a bijection $E\setminus\{-s\}\to E\setminus\{1\}$, so the inner sum is $-1$.
This gives $q(q^3-1)-q(q-1)=q^2(q^2-1)$ (character orthogonality, [LN97, Ch. 5]). For $w\in F$, $S_j(w)=\sum_t\chi^{3j}(t)=0$. Finally $|E\setminus F|=q^3-q$. *q.e.d.*


**Lemma 3.2 (cube characters).** Let $3\mid N_0$ and $j=N_0/3$, so $\psi_E=\chi^j\circ\mathrm{N}$ is a character of order $3$ of $E^*$ trivial on $F^*$, hence a
character of the Singer group $E^*/F^*$ of $\mathrm{PG}(2,q)$. Let $\Psi_0=\sum_{\langle a\rangle:\mathrm{Tr}(a)=0}\psi_E(a)$. Then
$|\Psi_0|^2=q$; for every line $\ell$ of $\mathrm{PG}(2,q)$, $\sum_{X\in\ell}\psi_E(X)\in\Psi_0\mu_3$, and every value occurs; and
$S_j(w)=\Psi_0u_w-1$ with $u_w\in\mu_3$, every value of $\mu_3$ occurring as $w$ varies.


*Proof.* The lines of $\mathrm{PG}(2,q)=\mathrm{PG}(E)$ are the translates $a^{-1}\ell_0$ of $\ell_0=\{X:\mathrm{Tr} X=0\}$ under the Singer group, a
difference set with parameters $(q^2+q+1,q+1,1)$ [S38], so $|\Psi_0|^2=q$ and the line sums are $\overline{\psi_E}(a)\Psi_0$. The points
$\langle t+w\rangle$, $t\in F$, are the points other than $\langle1\rangle$ of the line through $\langle1\rangle$ and
$\langle w\rangle$, so $S_j(w)$ is that line sum minus $\psi_E(1)=1$. The lines through $\langle 1\rangle$ are the
$a^{-1}\ell_0$ with $\langle a\rangle\in\ell_0$, so $u_w$ runs over the values of $\overline{\psi_E}$ on $\ell_0$. If only one
value occurred then $|\Psi_0|=q+1$. If two occurred, with multiplicities $n_1+n_2=q+1$, then
$q=|\Psi_0|^2=n_1^2+n_2^2-n_1n_2$, which forces $3n_1n_2=q^2+q+1$ and then $(n_1-n_2)^2<0$ (Lean: `no_one_value`,
`no_two_values`). *q.e.d.*


**Lemma 3.3 (quadratic characters).** Let $q$ be odd and $\varphi$ the quadratic character. As $w$ runs over $E\setminus F$, $-\sum_t\varphi(f_w(t))$ takes every odd
value $a$ with $|a|\le2\sqrt q$ and $p\nmid a$.


*Proof.* By Waterhouse's trace theorem [W69] (every admissible trace occurs for an ordinary elliptic curve over $F$, $q$ odd) each such $a$ is the trace of an elliptic curve $E'/F$. Since $q+1-a$ is odd, $E'$ has no rational
$2$-torsion, so a model $y^2=f(x)$ has $f$ monic irreducible cubic, and $a=-\sum_t\varphi(f(t))$. Every monic irreducible
cubic is some $f_w$. *q.e.d.*


## 4. Elimination of components

Throughout, $c$ is the point function of a $G(N_0)$-invariant class, and $G_j(w)=X_{w,j}/N_0$.

**Lemma 4.1 (order $2$).** If $2\mid N_0$ and $q>\big(\frac{N_0+8}{4}\big)^2$, then $\hat c_{N_0/2}=0$.


*Proof.* Here $e_{N_0/2}=0$, $S_{N_0/2}(w)=-a(w)$ and $X_{w,N_0/2}=-\hat c a(w)\in\mathbb{Z}$ with $|X|\le N_0/2$ (C1). By
Lemma 3.3 the value $a=1$ occurs, so $\hat c\in\mathbb{Z}$. Of two consecutive odd numbers at most one is divisible by
$p$, so some admissible $a$ has $a\ge2\sqrt q-4$. If $\hat c\ne0$ then $2\sqrt q-4\le N_0/2$ (Lean: `order_two`). *q.e.d.*


**Lemma 4.2 (order $3$).** If $3\mid N_0$ and $q>\frac{25}{12}N_0^2$, then $\hat c_j=e_j=0$ for $j=\pm N_0/3$.


*Proof.* Let $j=N_0/3$ and $u=\chi^j(\mathrm{N} d)\in\mu_3$. By Proposition 2.1(ii), the three numbers $2\operatorname{Re}(yu)$ with
$y=e_j+\frac{q-1}{N_0}\hat c_j$ lie in an interval of length $1$, so $|y|\le\frac13$ (Lean: `range_bound`). By
Lemma 3.2, $G_j(w)=c_*+\rho u_w$ with $c_*=e_j-\hat c_j/N_0$ and $\rho=\hat c_j\Psi_0/N_0$, and all three
$u_w$ occur. Since $|G_j(w)|\le\frac12$ (C1), $|c_*|\le\frac12$ ($c_*$ is the mean of the three values). Hence
$|\hat c_j|=\frac{N_0}{q}|y-c_*|\le\frac{5N_0}{6q}$ and $|\rho|\le\frac{5}{6\sqrt q}$. The three values lie in
$\frac1{N_0}\mathbb{Z}[\zeta_3]$, whose nonzero elements have modulus $\ge\frac1{N_0}$ (Lean: `eisenstein_norm`). If
$\rho\neq0$ they differ by $|\rho|\sqrt3\ge\frac1{N_0}$, so $q\le\frac{25}{12}N_0^2$. Thus $\hat c_j=0$ and
$G_j(w)=e_j$. By Proposition 2.1(i) and Lemma 3.2, the lines of $\pi$ give three numbers
$2\operatorname{Re}(e_j\Psi_0u)$ in an interval of length $1$, so $|e_j|\le\frac1{3\sqrt q}$. But $e_j\in\frac1{N_0}\mathbb{Z}[\zeta_3]$, so
$e_j=0$ unless $q\le N_0^2/9$. *q.e.d.*


**Proposition 4.3 (the ideal criterion).** Let $j$ have order $m\ge4$ (so $m\nmid3$, $e_j=0$ and $\chi^{3j}\ne1$), and let $I_m$ be the ideal of Conjecture 1.3 taken for $\psi=\chi^j$. If
$\mathrm{N}(I_m) (N_0/2)^{\varphi(m)}<\prod_{u\in(\mathbb{Z}/m)^*}\max_w|S_{uj}(w)|$, then $\hat c_j=0$. In particular, under
$H(m,q)$ (so $\tau(m)\ge1$) this holds when $q^{\tau(m)}>(N_0/2)^{\varphi(m)}$.


*Proof.* Suppose $\hat c_j\ne0$. By Lemma 3.1 some $S_j(w_0)\ne0$, so $\hat c_j=X_{w_0,j}/S_j(w_0)\in\mathbb Q(\zeta_m)$.
Since $\hat c_jS_j(w)=X_{w,j}\in\mathbb{Z}[\zeta_m]$ for all $w$, $\hat c_jI_m\subseteq\mathbb{Z}[\zeta_m]$, i.e.\ $\hat c_j\in
I_m^{-1}$, so $|\mathrm{N}(\hat c_j)|\ge\mathrm{N}(I_m)^{-1}$. On the other hand, by (C1) and (C3),
$|\sigma_u(\hat c_j)| |S_{uj}(w)|=|X_{w,uj}|\le N_0/2$ for every $w$, so
$|\mathrm{N}(\hat c_j)|\le\prod_u\big((N_0/2)/\max_w|S_{uj}(w)|\big)$ (Lean: `norm_step`). For the second sentence use
$\max_w|S_{uj}(w)|\ge\sqrt q$ (Lemma 3.1) and $\mathrm{N}(I_m)\le q^{\rho(m)}$, with $\rho+\tau=\varphi/2$. *q.e.d.*


**Lemma 4.4 (orders $6$ and $10$).** Suppose $\hat c_j=0$ for every $j$ whose order is not in $\{1,4,6,10\}$, and $e_j=0$ for $j\neq0$. Then $\hat c_j=0$ for
every $j$ of order $6$ or $10$.


*Proof.* Fix $w$ and write $x_l=X_{w,l}$; then $x_l=0$ unless the order of $l$ is in $\{1,4,6,10\}$. Let $b$ have order $6$ and apply
(C2) at $j=2b$, of order $3$, so $x_{2b}=0$. A term $x_lx_{2b-l}$ with both factors possibly nonzero needs $l$ and $2b-l$ of
orders in $\{1,4,6,10\}$. If $l$ has order $4$ or $10$, then $2b-l$ has order $12$ or $30$. If $l\in\{0,2b\}$, the other factor
is $x_{2b}=0$. If $l$ has order $6$, then $l\in\{b,5b\}$, and $2b-5b=3b$ has order $2$. So
$0=N_0x_{2b}=x_b^2$, and $x_b=0$.
Let $b$ have order $10$ and apply (C2) at $j=2b$, of order $5$. By the same bookkeeping the surviving terms are
$l=b,3b,9b$, so $x_b^2+2x_{3b}x_{9b}=0$. By (C1), $x_{9b}=\overline{x_b}$ and $\sigma_3$ maps this relation to
$x_{3b}^2+2x_{9b}x_{7b}=0$, with $x_{7b}=\overline{x_{3b}}$. Taking absolute values, $|x_b|=2|x_{3b}|$ and $|x_{3b}|=2|x_b|$
if $x_b\ne0$, which is impossible (Lean: `order_ten`). So $x_b=0$.
In both cases $\hat c_bS_b(w)=x_b=0$ for all $w$, and $\hat c_b=0$ by Lemma 3.1. *q.e.d.*


## 5. Proofs of Theorems 1.2 and 1.4


*Proof of Theorem 1.4.* By Lemmas 4.1 and 4.2, the components of orders $2$ and $3$ vanish, and so do all $e_j$ with
$j\ne0$. By Proposition 4.3, every component of an order $m$ with $\tau(m)\ge1$ vanishes. These are all
orders outside $\{1,2,3,4,6,10\}$, in particular $12$, $20$, $30$ and $5$. By Lemma 4.4 the orders $6$ and $10$
vanish. What remains is supported on $j$ of order dividing $4$ (order $2$ having been removed), so $c$ is constant on the
cosets of $\ker(\chi^{N_0/4}\circ\mathrm{N})$ if $4\mid N_0$, and on $E^*$ otherwise; $c|_\pi$ is constant. So $c$ is
$G(\gcd(N_0,4))$-invariant, and [B26c, Theorem 1.1 and Corollary 1.5] apply. *q.e.d.*


*Proof of Theorem 1.2.* For $N_0\in\{2,3,6\}$ the only orders are $1,2,3,6$, so Proposition 4.3 and Conjecture 1.3 are not
needed. For $N_0\mid6$ the hypothesis of Lemma 4.4 reduces to the vanishing of orders $2$ and $3$ (only orders $1,2,3,6$ occur). The
argument of Theorem 1.4 then shows that $c$ is $E^*$-invariant with $c|_\pi$ constant, so the class is trivial,
once $q>(\frac{N_0+8}{4})^2$ if $2\mid N_0$ and $q>\frac{25}{12}N_0^2$ if $3\mid N_0$, that is $q\ge7$ ($N_0=2$), $q\ge19$ ($N_0=3$), $q\ge 79$
($N_0=6$). The remaining $q$ are $q\in\{3,5\}$ ($N_0=2$), $q\in\{4,7,13,16\}$ ($N_0=3$) and
$q\in\{7,13,19,25,31,37,43,49,61,67,73\}$ ($N_0=6$). These are covered by the exact census of §7, as recorded
there. *q.e.d.*


**Remark 5.1.** Theorem 1.4 explains the census: after the elimination of orders $2$ and $3$ (Lemmas 4.1, 4.2), of orders $6$ and $10$ (Lemma 4.4) and, under the ideal hypothesis, of the orders $m$ with $\tau(m)\ge1$ (Proposition 4.3), what remains lies in [B26c]; and Proposition 4.3 shows that, under $H(m,q)$, a component of an order $m$ with $\tau(m)\ge1$ can survive only when $q\le(\frac{N_0}{2})^{\varphi(m)/\tau(m)}$, that is when $N_0\ge2q^{\tau(m)/\varphi(m)}$. This happens for the known families, which use $N_0=q-1$, where orders $m\mid q-1$ of size comparable to $q$ are allowed.


## 6. Equivalence


*Proof of Theorem 1.6.* Let $r$ be a primitive prime divisor of $p^{3e}-1$ [Zs92]; for $q=4$, where there is none, let $r=7$. Then
$r\mid q^2+q+1$, $r\neq3$ and $r\nmid e$. Since $q^2+q+1$ is prime to $q$, to $q+1$ and to $q^2+1$, and
$\gcd(q^2+q+1,q-1)$ divides $3$, the $r$-part of $|\mathrm{P}\Gamma\mathrm{L}(4,q)|=e q^6(q^2-1)(q^3-1)(q^4-1)$ is the $r$-part of
$q^2+q+1$. So the Sylow $r$-subgroup $R$ of $G(q-1)$ is a Sylow $r$-subgroup of $\mathrm{P}\Gamma\mathrm{L}(4,q)$. Let $g_a$ generate $R$.
Then $a\notin F$, because $r\nmid q-1$, so $E=F[a]$.
*Fixed elements of $R$.* A point $\langle(d,0)\rangle$ is fixed by $g_a$ only if $ad\in Fd$, and an affine point
$v\ne0$ is moved; so $P$ is the only fixed point. An $F$-subspace $U$ of $E$ with $aU=U$ is an $F[a]$-module, so
$U=0$ or $U=E$; hence no plane through $P$ is $R$-invariant. A plane $\{(v,t):\lambda(v)=t\}$, $\lambda\ne0$ linear, is
$g_a$-invariant only if $\lambda((a-1)v)=0$ for all $v$, which is false as $a-1$ is invertible. So $\pi$ is the only
$R$-invariant plane.
*The normaliser of $R$ is $M$.* Let $h\in\mathrm{P}\Gamma\mathrm{L}(4,q)$ normalise $R$. Then $h$ fixes $P$ and $\pi$, so
$h(v,t)=(\varphi(v),t^\tau)$ with $\tau\in\mathrm{Aut}(F)$ and $\varphi$ a $\tau$-semilinear bijection of $E$. Now
$hg_ah^{-1}=g_{a'}$ for a generator $g_{a'}$ of $R$; the two sides are given by $(v,t)\mapsto(\varphi(a\varphi^{-1}(v)),t)$
and $(v,t)\mapsto(a'v,t)$, which can differ only by a scalar, and the second coordinates show that the scalar is $1$.
So $\varphi(av)=a'\varphi(v)$ for all $v$. Put $b=\varphi(1)$ and $\psi=b^{-1}\varphi$. Then $\psi(1)=1$ and
$\psi(av)=a'\psi(v)$, so $\psi(\lambda a^i)=\lambda^\tau a'^{ i}$ for $\lambda\in F$ and $i\ge0$. Hence
$\psi(xy)=\psi(x)\psi(y)$ when $x$ and $y$ are of the form $\lambda a^i$; these elements span $E=F[a]$ additively and
$\psi$ is additive, so $\psi$ is multiplicative on $E$. Thus $\psi=\rho\in\mathrm{Aut}(E)$ and $h\in M$. Conversely an
element $h=(b,\rho)$ of $M$ satisfies $hg_ah^{-1}=g_{a^\rho}$, so $M$ normalises $R$ and every $G(N_0)$.
*(ii).* $R$ and $hRh^{-1}$ are Sylow $r$-subgroups of the stabiliser of $\mathcal{L}'$. So $s(hRh^{-1})s^{-1}=R$ for some
$s$ in that stabiliser, and $h'=sh$ normalises $R$, lies in $M$, and maps $\mathcal{L}$ to $\mathcal{L}'$.
*(i).* Let $Z$ be a cyclic subgroup of order $q^2+q+1$. Its Sylow $r$-subgroup is a Sylow $r$-subgroup of
$\mathrm{P}\Gamma\mathrm{L}(4,q)$, so after conjugation it is $R$, and then $Z$ centralises $R$. An element $(b,\rho)$ of $M$ centralises
$R$ only if $a^\rho=a$. If $q\ne4$, the order of $a$ is a power of a primitive prime divisor of $p^{3e}-1$, so $a$ lies
in no proper subfield of $E$ and $\rho=1$: the centraliser of $R$ is $\{g_b:b\in E^*\}$, a cyclic group of order $q^3-1$,
and its only subgroup of order $q^2+q+1$ is $G(q-1)$. If $q=4$, the centraliser is $\{g_b\}$ extended by the
automorphism $x\mapsto x^8$ of order $2$; an element outside $\{g_b\}$ has even order, so again $Z\le\{g_b\}$.
*(iii).* For $X=\langle(u,s)\rangle$ we have $X^\perp=\{\langle(v,t)\rangle:\mathrm{Tr}(uv)=st\}$. For $h=(b,\rho)\in M$ put
$h^*=(b^{-1},\rho)$. Since $\mathrm{Tr}(x^\rho)=\mathrm{Tr}(x)^\rho$, a point $(v,t)$ lies in $X^\perp$ if and only if $h^*(v,t)$ lies
in $h(X)^\perp$. So $h(X)^\perp=h^*(X^\perp)$: the polarity normalises $M$ and maps $g_a$ to $g_{a^{-1}}$. The image
$\mathcal{L}^\perp$ of a class is a class with the same parameter [P91]. Every point of a plane $\sigma$ is on $q+1$ lines
of $\sigma$, so $\sigma$ contains $(q+1)\sum_{Q\in\sigma}c(Q)$ lines of $\mathcal{L}$. A point $Q$ is on
$(q^2+q)c(Q)+\sum_{Q'}c(Q')$ lines of $\mathcal{L}$, and $\sum_{Q'}c(Q')=x$. The lines of $\mathcal{L}^\perp$ on $X$ are the
$\ell^\perp$ with $\ell\in\mathcal{L}$, $\ell\subset X^\perp$. Comparing the two counts gives the point function of $\mathcal{L}^\perp$. *q.e.d.*

If $\delta$ is a correlation with $\delta(\mathcal{L})=\mathcal{L}'$, then $\mathcal{L}'=(\delta\circ\perp)(\mathcal{L}^\perp)$ with $\delta\circ\perp$ a
collineation and $\mathcal{L}^\perp$ again $G(q-1)$-invariant, so (ii) applies to $\mathcal{L}^\perp$ and $\mathcal{L}'$. This is how the
orbits joined by $\leftrightarrow$ in Table 2 are found.

*Proof of Theorem 1.7.* By Theorem 1.6(i) a class with a cyclic group of order $q^2+q+1$ is equivalent to a $G(q-1)$-invariant
class. These are listed by the census with $N_0=q-1$; in every case the list consists of the trivial classes, the base
classes and their unions with $\mathrm{star}(P)$, $\mathrm{lines}(\pi)$ or both (`equiv.py`). By
Theorem 1.6(ii) the classes up to collineations are the orbits of the substitutions
$\kappa\mapsto p^j\kappa+\beta$ on this list, and the stabiliser of a class in $M$ has order $|M|$ divided by the length of
its orbit; the orbits, and their images under the map of Theorem 1.6(iii), are computed by
`equiv.py`. The orbit of $\mathcal{L}_z$ has length $4$ and consists of the four $G(4)$-invariant base classes with parameter $(q^2-1)/2$, so the
other classes with parameter $(q^2-1)/2$ are not equivalent to $\mathcal{L}_z$. *q.e.d.*


## 7. Computations


### 7.1 The census

`table.py` lists the line types (incidence vectors with the $N_0+g_3+1$ orbits), inverts a basis of them in exact
rational arithmetic, and enumerates all $\{0,1\}$-assignments with CP-SAT (OR-Tools 9.15) [ORT], which reports the enumeration
complete (status OPTIMAL). Table 1 summarises the non-trivial classes found (the lines with $q\ge41$ in the logs come from `table2.py` and `table3.py`, which use the same enumeration; the pairs $(49,2)$, $(49,3)$, $(49,48)$ and $(53,52)$ come from `review/census_check.py` only, §7.2); the full log is in the supplement. The enumeration is exact in the following sense. The basis of $n=N_0+g_3+1$ independent line types is inverted over $\mathbb{Q}$; multiplying by a common denominator $D$ and introducing one Boolean variable for each further type gives an integer model whose coefficients are below $2^{55}$ in absolute value. CP-SAT enumerates all solutions of this model (`enumerate_all_solutions`, no solution limit); the status OPTIMAL states that the enumeration is exhausted. Every returned candidate is then checked in exact rational arithmetic against every line type. In the exhaustive mode of `review/census_check.py` (next subsection) the $2^n$ assignments of the basis vectors are visited by a Gray code with arithmetic modulo the prime $2147483629$ on the further types (at most $32$; all of them if there are fewer); the basis is inverted modulo the prime by elimination (a zero pivot would abort the run), and a $\{0,1\}$ vector whose exact line sums all lie in $\{0,1\}$ passes the modular test, so no solution is lost; every survivor is checked exactly on all types.

| $q$ | $N_0$: only trivial or [B26c] classes | further non-trivial parameters (each also with $+1,+2$) |
|---|---|---|
| $3,4,5,7,9,13,16,19,$ $25,31,37,43$ | all $N_0\mid q-1$ | none |
| $8$ | – | $N_0=7$: $27=(q+1)^2/3$, $36$ |
| $11$ | $2,5$ | $N_0=10$: $48=(q+1)^2/3$, $72$ |
| $17$ | $2,4,8$ | $N_0=16$: $108=(q+1)^2/3$, $144=(q^2-1)/2$, $180$ |
| $23$ | $2,11$ | $N_0=22$: $192=(q+1)^2/3$, $240=(q+1)(q-3)/2$, $288$, $336$ |
| $27$ | $2$ | $N_0=13,26$: $336=(q+1)(q-3)/2$, $392$ |
| $29$ | $2,4,7,14$ | $N_0=28$: $300=(q+1)^2/3$, $420=(q^2-1)/2$, $540$ |
| $32$ | – | $N_0=31$: $363=(q+1)^2/3$, $495=(q+1)(q-2)/2$, $528$, $660$ |
| $41$ | $2,4,5,8,10,20$ | $N_0=40$: $588=(q+1)^2/3$, $840=(q^2-1)/2$, $1092$ |
| $47$ | $2,23$ | $N_0=46$: $768=(q+1)^2/3$, $1056=(q+1)(q-3)/2$, $1152$, $1440$ |
| $49$ | $2,3,6,48$ (for $48$: the classes of [B26c]) | none |
| $53$ | – | $N_0=52$: $972=(q+1)^2/3$, $1404=(q^2-1)/2$, $1836$ |
| $61,67,73$ | $2,3,6$ | none |


*Table 1.* The census. In each row the last listed parameter of a group is the complement of the first with $+2$, e.g.\
$72=q^2+1-50$. At $q=17,29,41$ the parameter $(q^2-1)/2$ occurs for $20$, $60$, $84$ classes, and at $q=53$ for $108$, of which $4$ are the classes
$\mathcal{L}_z$ of [B26c]; the others are the subject of Theorem 1.7(a).


### 7.2 An independent recount

The census was recomputed for the review of this paper with a second program, `review/census_check.py`, which
shares no code with `table.py`. It builds its own model of $\mathbb{F}_{q^3}$; it lists the line types in two ways, from
the lines as point sets and from the formula of Proposition 2.1(iii), and the two lists agree in all $25$
cases $q\in\{4,5,7,8,9,11,13\}$ with every $N_0\mid q-1$ (`review/logs/direct.log`); and where the number
$n=N_0+g_3+1$ of unknowns is at most $34$ it uses no
solver: it chooses $n$ independent line types, runs through all $2^n$ assignments of $0,1$ to them with a Gray code
(`bf.c`, arithmetic modulo a $31$-bit prime on $32$ further types, nothing pruned), and checks every survivor
exactly on all types. The recount covers $118$ distinct pairs $(q,N_0)$ in $119$ runs: all $N_0\mid q-1$ for
$q\in\{2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47\}$ ($104$ pairs), $N_0\in\{2,3,6\}$ for
$q\in\{49,61,67,73\}$ ($12$ pairs), and $N_0=q-1$ for $q=49$ and $q=53$ ($2$ pairs; $q=53$ was run twice, with
and without a random permutation of the line types and solver seed). The paper's logs (`logs/table*.log`) contain $85$ of the $118$ pairs: the divisors $N_0\ge2$ for
$4\le q\le43$ and $q=47$ ($81$ pairs), and $N_0=6$ for $q=49,61,67,73$. In all $85$ the number of types, the
number of classes and the classes of each parameter agree (`review/logs/census*.log`; the comparison is
`review/logs/compare.log`). The remaining $33$ pairs were computed by `census_check.py` only: $N_0=1$ for the
prime powers $q\le47$ ($22$ pairs), $(3,2)$, $(49,2)$, $(49,3)$, $(49,48)$, $(53,52)$, and $N_0\in\{2,3\}$ for
$q\in\{61,67,73\}$. For $N_0=q-1$ and $q\in\{37,41,43,47\}$ ($n=40,42,46,48$) the program gives its own system
to CP-SAT; the six pairs with $n>34$ are these four and $(49,48)$ and $(53,52)$. The cases $q=49$ and $q=53$
with $N_0=q-1$ ($n=52$ and $n=54$) are not in the paper's logs and were computed with `census_check.py` only, by
CP-SAT; both runs of $q=53$ give the same list of $856$ classes (`review/logs/census49.log`, `census53.log`,
`census53b.log`). For the sixteen pairs $(q,N_0)$ with $N_0=q-1$ for which data files are shipped (the fields of Table 2 with base classes), the classes saved by `census_check.py --save` are the same sets as the shipped data files.


### 7.3 Equivalence classes and stabilisers

`review/equiv.py` computes, on the list of $G(q-1)$-invariant classes, the orbits of the substitutions
$\kappa\mapsto p^j\kappa+\beta$ and the map of Theorem 1.6(iii). As a test, that map sends the list to itself
and is an involution on it, for every $q$ in Table 2. `review/dualcomp.py` checks the statement of Theorem 1.7(a) on
complements: the complement in $\Omega$ of each of these classes is its image under the polarity followed by an element
of $M$. `review/stab_check.py` computes the full
stabiliser in $\mathrm{P}\Gamma\mathrm{L}(4,q)$ with `nauty` [MP14], as the automorphism group of the point–plane graph of
$\mathrm{PG}(3,q)$, with the points and the planes as two colour classes and the points further coloured by the values of the point function; this needs only $2(q^3+q^2+q+1)$ vertices. It
was run for one class of every orbit with $q\le25$ and always returned the order of the stabiliser in $M$
(`review/logs/stab.log`).

| $q$ | $x$ | base classes | orbits | stabiliser in $M$ | identification |
|---|---|---|---|---|---|
| 5 | 12 | 4 | 4 | 93 | $\mathcal{L}_z$ (also $(q+1)^2/3$) |
| 8 | 27 | 7 | 7 | 657 | [FMRXZ21] |
| 9 | 40 | 4 | 4 | 1092 | $\mathcal{L}_z$ |
| 11 | 48 | 10 | 10 | 399 | [FMRXZ21] (also $(q+1)(q-3)/2$) |
| 13 | 84 | 4 | 4 | 1647 | $\mathcal{L}_z$ |
| 17 | 108 | 16 | 16 | 921 | [FMRXZ21] |
| 17 | 144 | 20 | 4, 16 | 3684, 921 | $\mathcal{L}_z$; second kind, found in [B26d] |
| 23 | 192 | 22 | 22 | 1659 | [FMRXZ21] |
| 23 | 240 | 22 | 22 | 1659 | $(q+1)(q-3)/2$; not found in the sources searched |
| 25 | 312 | 4 | 4 | 23436 | $\mathcal{L}_z$ |
| 27 | 336 | 13 | 13 | 13626 | consistent with Rodgers' sporadic example [R12; I25] |
| 29 | 300 | 28 | 28 | 2613 | [FMRXZ21] |
| 29 | 420 | 60 | 4, $28\leftrightarrow28$ | 18291, 2613, 2613 | $\mathcal{L}_z$; second kind |
| 32 | 363 | 31 | 31 | 15855 | [FMRXZ21] |
| 32 | 495 | 62 | $31\leftrightarrow31$ | 15855, 15855 | consistent with Rodgers' sporadic examples [R12; I25] |
| 37 | 684 | 4 | 4 | 37989 | $\mathcal{L}_z$ |
| 41 | 588 | 40 | 40 | 5169 | [FMRXZ21] |
| 41 | 840 | 84 | 4, $40\leftrightarrow40$ | 51690, 5169, 5169 | $\mathcal{L}_z$; second kind |
| 47 | 768 | 46 | 46 | 6771 | [FMRXZ21] |
| 47 | 1056 | 46 | 46 | 6771 | $(q+1)(q-3)/2$; not found in the sources searched |
| 49 | 1200 | 4 | 4 | 176472 | $\mathcal{L}_z$ |
| 53 | 972 | 52 | 52 | 8589 | [FMRXZ21] |
| 53 | 1404 | 108 | 4, $52\leftrightarrow52$ | 111657, 8589, 8589 | $\mathcal{L}_z$; second kind |


*Table 2.* The $G(q-1)$-invariant base classes with parameter $x\le(q^2-1)/2$, $q\le53$; the complement in $\Omega$ of a
base class is a base class with parameter $q^2-1-x$ and the same data. “Orbits” gives the lengths of the orbits under
$M$, that is, the classes up to collineations; orbits joined by $\leftrightarrow$ are interchanged by the polarity, and
every other orbit is mapped to itself. For $q=3,4,7,16,19,31,43$ there is no base class.


### 7.4 The ideal norms

`ideal.py` computes, for $\psi$ of order $m$, the set of sums $\sum_t\psi(f(t))$ over all monic irreducible cubics,
and the Hermite normal form of the $\mathbb{Z}$-lattice generated by all $\zeta_m^s S$, $s=0,\dots,\varphi(m)-1$ (that is, the ideal $I_m$ of $\mathbb{Z}[\zeta_m]$); the index of this lattice is $\mathrm{N}(I_m)$. Separately it computes $\prod_u\max|S_u|$.
In every case $\mathrm{N}(I_m)=q^{\rho(m)}$. The $19$ cases with $q\le43$ were recomputed with `review/ideal_check.py`
(integer row reduction of the cyclic shifts of the profiles of the cosets $w+F$), with the same result.

| $m$ ($\rho(m)$) | $q$ with $\mathrm{N}(I_m)=q^{\rho(m)}$ verified |
|---|---|
| $5$ (1) | $11,31,41,61$ |
| $7$ (2) | $29,43$ |
| $8$ (1) | $9,17,25,41,73$ |
| $9$ (2) | $19,37$ |
| $12$ (1) | $13,25,37,49,61$ |
| $14$ (2) | $29$ |
| $15$ (3) | $31$ |
| $16$ (3) | $17,49$ |
| $18$ (2) | $37$ |
| $20$ (2) | $41$ |


*Table 3.* Verification of Conjecture 1.3.


### 7.5 Other checks

`moments.py` checks Lemma 3.1 for $q\in\{7,9,13,31\}$ and the cube-character statement of Lemma 3.2 for $q\in\{7,13,31\}$; `values.py`
tabulates the value sets of $S$ for orders $3$–$12$ at the listed fields and prints the number of distinct values ($3$ for $m=3$ at $q=7,13,19,31$; $7$ for $m=6$ at $q=13,19$; $31$ and $41$ for $m=10$ at $q=11,31$; $20$ and $40$ for $m=5$ at $q=11,31$; $40$ and $72$ for $m=8$ at $q=17,41$; $24$ and $48$ for $m=12$ at $q=13,37$; $42$ for $m=7$ at $q=29$); no theoretical conclusion is drawn.

## 8. Formalisation and verification

### 8.1 The Lean core

The Lean 4 project in `lean/` (Lean 4.25.0, Mathlib v4.25.0) is pinned at commit
`9acfdfcd6cef25a1a332e2527753ca83bf65d922`; its arithmetic core is `NormCL2/Core.lean` (115 lines), the
supplement's file verbatim. It proves: `sum_sq_three` (`NormCL2/Core.lean:15`), `three_in_interval`
(`NormCL2/Core.lean:21`) and `range_bound` (`NormCL2/Core.lean:39`), the interval step of Lemma 4.2;
`eisenstein_norm` (`NormCL2/Core.lean:47`), nonzero Eisenstein integers have norm at least $1$; `no_two_values`
(`NormCL2/Core.lean:56`) and `no_one_value` (`NormCL2/Core.lean:64`), the counting step of Lemma 3.2;
`order_two` (`NormCL2/Core.lean:67`) (the order-two step of Lemma 4.1), `order_ten` (`NormCL2/Core.lean:73`)
(the final step of Lemma 4.4) and `norm_step` (`NormCL2/Core.lean:91`) (the norm step of Proposition 4.3); and
the definitions of `rho` (`NormCL2/Core.lean:98`) and `tau` (`NormCL2/Core.lean:99`) with the sampled values
`rho_tau_values` (`NormCL2/Core.lean:109`) and `tau_zero_list` (`NormCL2/Core.lean:104`): for $1\le m\le60$,
$\tau(m)=0$ if and only if $m\in\{1,2,3,4,6,10\}$.

The layer-10 module `NormCL2/Bridge.lean` repeats the eleven theorems as `bridge_sum_sq_three` … and states the
two definitions as equalities (`bridge_rho_eq` at `NormCL2/Bridge.lean:32`, `bridge_tau_eq` at
`NormCL2/Bridge.lean:35`); it adds no mathematical statement. In Lean, `rho 1 = 1` (as $0$ is coprime to $1$),
while the paper's $\rho(1)=0$; for $m\ge2$ the two definitions agree. The core contains no `sorry`, and `Check.lean`
prints the axioms of all 24 declarations (11 theorems, 11 aliases and the two definitional lemmas): only
`propext`, `Classical.choice` and `Quot.sound`. Not formalised: the geometry of $\mathrm{PG}(E\oplus F)$,
Proposition 2.1, the Fourier reduction (Theorem 1.1), Lemmas 3.1–3.3, the ideal theory behind Proposition 4.3 and
Theorem 1.4, the order-six case and the Galois step for order ten of Lemma 4.4, the order-two trace selection,
the application of the lattice-spacing inequality in Lemma 4.2, Theorem 1.6, the non-arithmetic content of
Theorems 1.2 and 1.4, the computations of Theorems 1.5 and 1.7 and of Conjecture 1.3, and the assertions
$\tau(m)=0\iff m\in\{1,2,3,4,6,10\}$ beyond $m\le60$ and $\max\varphi/\tau=10$ for $m\le3000$ (prose and
computation).

### 8.2 What was checked

*Prior-art gate.* A claim sheet of 26 rows was frozen before the new project and its bridges were created, and
searched on 23 December 2026 in a window of about two and a half minutes of automated queries (22:00:30–22:03:00
UTC), together with the author's search of 22 December recorded in §9 (the series' earlier scout records were
reused): automated queries to the arXiv API (33 entries for `Cameron-Liebler`, and
queries for `norm`, `cyclic`, `invariant`, `subgroup`), zbMATH Open (51 records), OpenAlex (23 works since
1 November 2026), Zenodo (13 exact-phrase records, all the author's), GitHub code search (0 Lean hits), Mathlib
at the v4.25.0 pin (commit `1ccd71f8`; 0 files), and a general web search; titles and abstracts were read, not full texts. Waterhouse's
trace theorem (Lemma 3.3), the classical character-sum facts (Lemma 3.1, Lemma 3.2) and the polarity identity of
Theorem 1.6(iii) are cited or restated, not claimed; several rows are `EXISTS-PARTIAL` with named gaps (`GATE.md`,
`SCOUT.md`; decision: reframe the cited inputs explicitly, no first-ness language). Coverage limits: paywalled
issues through zbMATH indexing only; of the citing papers only the titles were read; a private or unindexed
manuscript cannot be excluded; Mathlib was searched by name only.

*Supplement.* The supplement (zip with 81 entries: 10 directories and 71 files, of which 70 are listed in
`SHA256SUMS`, the manifest itself being the 71st) was checked from a fresh unpack: `sha256sum -c SHA256SUMS`
passes on all 70 entries. Its scripts were re-run from a fresh copy on two machines (records
`REPRO.md`; logs in the deposit); the jobs not completed on the first machine are named below. The shipped logs have 88 lines = 85 distinct pairs: `table.log` 58, `table2.log` 22, `table3a.log` 4,
`table3b.log` 1, `table3c.log` 1, `table4.log` 2, with three pairs in two logs ($(4,3)$, $(16,3)$, $(61,6)$);
`code/table.py` reproduces all 58 lines of `table.log`, and `code/table2.py` on one machine reproduces the lines up
to $q=47$ (all agree) and was not completed for its remaining jobs ($q=61,67,73,49,53,59$) within the window; `code/ideal.py` and `code/moments.py` reproduce `logs/ideal.log` and `logs/moments.log`; `code/values.py` has
no shipped log (`logs/values.log` is absent from the zip) and its output was generated afresh (recorded in
`records/repro/machine1_values.log`); `review/census_check.py` reproduces all 119 lines of `review/logs/census*.log` (118 distinct pairs
$(q,N_0)$, the $q=53$ case twice, with and without `CENSUS_SHUFFLE`; exhaustive search for $n\le34$, CP-SAT for
the six larger pairs; the 85 pairs shared with the paper's logs agree in types, classes and parameters); `review/equiv.py` reproduces all 140 lines of `equiv.log`, `review/dualcomp.py` the four
lines of `dualcomp.log`, `review/stab_check.py` the eleven lines of `stab.log` (nauty, $q\le25$),
`review/ideal_check.py` the 20 lines of `review/logs/ideal.log` (19 cases and the $\tau$ check), and
`review/census_check.py --direct` the 25 lines of `direct.log`. In addition an independent re-implementation
written for this verification from the statements of the paper alone (records `independent_general.py`)
reproduces for $q=5,7,11,13$, every $N_0\mid q-1$: the complete census (8 classes for $N_0\in\{2,3,6\}$ at
$q=7,13$, 24 at $q=5,13$ for $N_0=4,12$ and 88 at $q=11$ with the listed parameters); Theorem 1.1's Fourier
condition with sets $T_w$ and $|T_w|$ constant in $w$ for representative classes; Lemma 3.1 at all relevant $j$;
Lemma 3.2 at $q=7,13$; Lemma 3.3 at $q=5,7,11,13$; the ideal norm $N(I_5)=11$ at $q=11$; and Theorem 1.6(iii)
(all 24 classes at $q=5$ map to a class of the same parameter).

*The Lean battery.* At the pinned commit `9acfdfcd6cef25a1a332e2527753ca83bf65d922`: gate `PASS (24
declarations, standard axioms only)` — the twenty-four required names are the eleven theorems, the eleven
`bridge_*` aliases and the two definitional lemmas; sweep 26 `NormCL2` constants, 0 non-standard; tamper 6/6
planted defects rejected; conclusion mutations 47 generated, 42 rejected, 5 hand-classified: `range_bound`
(bound $1/9\to2/9$), `no_two_values` (`False`$\to$`True`), `no_one_value` ($(q+1)^2\ne q$ to $(q+2)^2\ne q$),
`tau_zero_list` (range 61 to 62) and `rho_tau_values` ($\rho\,5$ to $\rho\,6$) are all true statements (weaker
or different true claims); contradiction probe (a fixed tactic script tries to derive `False` from the hypotheses): 0 statements found
contradictory, 8 statements with hypotheses probed, 5 statements hypothesis-free — the probe does not see that the
hypotheses of `no_two_values` are contradictory (that is the lemma), consistent with its unresolved satisfiability
entry below; hypothesis ablation (one hypothesis replaced by
`True`, the same proof re-checked): 22 jobs, 20 probes fail without the hypothesis, 2 still compile — `hq : 1 ≤ q`
of `no_one_value`, which is not needed since the inequality holds for every integer $q$, and `h3 : 0 ≤ r₃` of
`order_ten`, which is not needed because $r_3>0$ follows from $r_1=2r_3$ and $r_1>0$ — 0 skipped; satisfiability:
12 of the 13 audited statements (the eleven theorems and the two definitional bridge lemmas) certified by the automated search, 1 unresolved
(`no_two_values`, whose hypotheses are unsatisfiable — that is the content of the lemma — so no witness exists);
linter: 1 warning in the two library files (the unused variable `h3` of `order_ten` in the author's core);
bridge inventory: 2 notions (`rho`, `tau`), both with a bridge (`bridge_rho_eq`, `bridge_tau_eq`). The report is
`records/lean_battery/`. The supplement's Lean core predates the gate; `formalization_started_at` records the
creation of the project directory of this paper (the same core plus the bridge module). The battery (layers 1–9)
reports kernel acceptance with the listed axioms, mutation rejection and the other diagnostics above; it does not
show that a formal statement means what the prose says, and the non-contradiction diagnostic is a failure to
derive `False`, not a consistency proof. That interpretation gap is what layers 10–15 address, and they do not
close it mechanically.

*Layers 10–15.* Layer 10, definition bridges: `NormCL2/Bridge.lean` (eleven aliases and the two definitional
lemmas; the aliases and equalities add no independent formalisation). Layer 11, name and line anchors: every
`NormCL2/Core.lean:NN` anchor resolves to a declaration line at the pin, and `namecheck.py` passes. Layer 12,
independent review: each frozen revision was dispatched concurrently to four reviewer families on one text with
the full remit; the rounds and the disposition of every finding are recorded in `REVIEW_TRIAGE.md`. Layer 13,
blind restatement: a writer that saw only a prose extract of the eleven formalised items and the two definitions,
without names or code, restated them (`LAYER13_BLIND.md`, `layer13/`); the comparison is by inspection, not a
machine-checked equivalence proof, and it confirmed the `rho 1` discrepancy noted in §8.1. Layer 14, restatement
audit: `LAYER14.md` checks every numbered statement against its source. Layer 15, claim table:
`LAYER15_CLAIMS.md` carries the signed gate's verdict and source into every printed claim.

## 9. Related work and prior art

*Earlier searches with these groups.* Rodgers [R13] took unions of line orbits of the cyclic group of order
$q^2+q+1$, which is $G(q-1)$, and for the parameter $(q^2-1)/2$ of the larger group of order
$\frac34(q-1)(q^2+q+1)$ that it generates with $v\mapsto v^q$ and a map $g_a$, $a\in F^*$ a fourth power. For
$q\not\equiv1\pmod3$ that group is $G(4)$ extended by $v\mapsto v^q$. He reports one example up to isomorphism for each
$q<200$ with $q\equiv5,9\pmod{12}$. So his search for this parameter was a search among the $G(4)$-invariant classes, and
the classes of Theorem 1.7(a) lie outside it. According to [FMX15; FMRXZ21; I25], his thesis [R12]
contains the examples with parameter $(q+1)^2/3$ for $q\equiv2\pmod3$, $q<150$, found with the cyclic group, and the
sporadic examples for $q=27$ and $q=32$. We could not read [R12]. So we do not know whether its searches with the
cyclic group were exhaustive, nor whether it mentions the parameters $240$ for $q=23$ and $1056$ for $q=47$; both values
of $q$ are in its range. The classes fixed by the cyclic group for $q\le19$ are listed in [B26d].
*Known classes.* Ihringer's survey [I25, §5.1] catalogues the known classes of $\mathrm{PG}(3,q)$ as of June 2025:
the families of Bruen–Drudge [BD99], its derivations, Cossidente–Pavese, Feng–Momihara–Xiang/De
Beule–Demeyer–Metsch–Rodgers and Feng–Momihara–Rodgers–Xiang–Zou, the examples of Govaerts–Penttila ($q=4$) and
Gavrilyuk–Metsch ($q=5$) recorded there, and Rodgers' sporadic examples: one with $(q,x)=(27,336)$ and two with $(32,495)$, with groups
of orders $13626$ and $15855$. This agrees with Theorem 1.7(c). The list contains no class with
$(q,x)=(23,240)$ or $(47,1056)$, and for the parameter $(q^2-1)/2$ only the family of [FMX15; DDMR16] (defined for $q\equiv5,9\pmod{12}$); for $q\equiv1\pmod{12}$ the classes with this parameter in Table 2 are those of [B26c].
*Searches (22 December 2026).* We looked for the elimination results, for a classification of the
$G(N_0)$-invariant classes, and for the classes of Theorem 1.7(a),(b) in five places. arXiv (web search
restricted to arxiv.org): no report. OpenAlex: the $37$ works since 2019 with “Cameron–Liebler” in title or abstract
and the $45$ works citing [R13] or [FMRXZ21], read by title; apart from the author's preprints none reports new
classes of $\mathrm{PG}(3,q)$. GitHub (web search): only the author's repositories. Zenodo: $12$ records for
“Cameron–Liebler”, all by the author. Mathlib (commit `e533319`, 22 December 2026): no occurrence of
“Cameron–Liebler” or “CameronLiebler”. So these results were not found; that is all these searches can show. Not checked by the author:
[R12], MathSciNet, and the literature on character sums for Conjecture 1.3.

*Prior-art gate.* The claims of the paper were frozen as a 26-row claim sheet before the new project and its bridges were created (`GATE.md`)
and searched on 23 December 2026 with the sources and hit counts of §8.2 and the queries of `SCOUT.md`:
arXiv API (33 entries for `Cameron-Liebler`; 0 for `norm`, 1 for `cyclic`, 0 for `invariant`, 3 for
`subgroup`, none on the claims), zbMATH Open (51 records), OpenAlex (23 works since 1 November 2026), Zenodo
(13 exact-phrase records, all the author's), GitHub code search (`"Cameron-Liebler" language:Lean`: 0), Mathlib
at the v4.25.0 pin (0 files), and a general web search. Verdicts: Lemma 3.3 is `EXISTS-FULL` (Waterhouse);
Lemmas 3.1, 3.2, Theorem 1.6 and the classes of Theorem 1.7 are `EXISTS-PARTIAL` with the gaps named in
`GATE.md`; the reduction, the elimination results, the general census and the classes of Theorem 1.7(a) for
$q=29,41,53$ and (b) were not found in the sources searched. The paper claims no first-ness beyond these
search records, and its coverage limits are those of §9: paywalled issues through zbMATH indexing only,
MathSciNet not searched, [R12] not read, the citing papers read by title only.

## 10. Limits and further work


(1) Prove Conjecture 1.3. For $m\nmid3$ one has $q\in I_m$: with $A(w)=\sum_{t\in F}\psi_E(w+t)$ ($\psi_E=\psi\circ\mathrm{N}$ extended by zero; $A(w)=0$ for $w\in F$ as $m\nmid3$) the computation of Lemma 3.1 gives, summed over one representative $w$ of each additive coset of $F$, $\sum_{w\in E/F}A(w+a)\overline{A(w)}=-q$ for $a\notin F$; every summand lies in $I_m$, so $q\in I_m$, no prime other than $p$ divides $\mathrm{N}(I_m)$, and only its $p$-part is at issue. The expected lower bound $\mathrm{N}(I_m)\ge q^{\rho(m)}$ should follow from Stickelberger's congruence and a generic-ordinarity argument.
(2) Ask Rodgers whether the cases $q=23,47$, and the parameter $(q^2-1)/2$ with the cyclic group alone, were searched in [R12].
(3) Describe the classes of Theorem 1.7(a) and (b) algebraically, and decide whether those of (a) exist for every $q\equiv5\pmod{12}$, $q>5$. The supplement contains their point functions. A first attempt, in the coordinates of [FMRXZ21], is recorded in `review/rule_search/`: there the line through $\langle d\rangle$ and $wd$, $\mathrm{Tr} w=0$, has an angle $x=w/\mathrm{N}(w)^{1/3}$ and an exponent $a$, the discrete logarithm of $\mathrm{N}(d)\mathrm{N}(w)$, and the classes of [FMRXZ21] are given by the rule that two multiplicities in the multiset $[\mathrm{N}(\lambda+x)]_{\lambda\in F}$ add up to $4$; our data reproduce this rule. For the classes of (a) the duality statement of Theorem 1.7(a) becomes: a reflection $a\mapsto c-2t_x-a$, with $c$ odd and $t_x$ the discrete logarithm of $\mathrm{N}(x^q-x^{q^2})$, maps the set of exponents of every angle to its complement. For $q=17$ membership is an explicit combination of twelve such multiplicities; for $q=29$ and $q=41$ we found no combination with few terms in the space searched there (`review/rule_search/l1.py`), so no rule of the shape of [FMRXZ21] was found; we make no claim beyond that space.
(4) Extend the census to $q=59$, $71$ ($N_0=q-1$), to test Conjecture 1.8, to $q=89$, the next $q\equiv5\pmod{12}$, and to $q=128$.


## 11. Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts, to run the prior-art searches, the numerical checks and the verification battery, and to draft this paper. The research idea, the choice of problem and the direction of the work were the author’s, and the assistant worked under the author’s direction throughout. The author reviewed the paper, checked each numbered statement against its informal counterpart by hand, and takes responsibility for all content. Every formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation, the paper says so in its verification section.

## References

* J. Bald, *Cameron–Liebler line classes with parameter $(q^2-1)/2$: uniqueness under the prescribed group, the full stabiliser, and the equivalence of the known constructions*, unpublished accompanying manuscript, 2026. [B26c]
* J. Bald, *Cameron–Liebler line classes of $\mathrm{PG}(3,q)$ as lattice points, with a Lean 4 core: the Smith group of the incidence matrix, two congruence conditions, and complete lists by enumeration*, preprint, Zenodo (2026), doi:10.5281/zenodo.25546305. [B26d]
* A. A. Bruen, K. Drudge, The construction of Cameron–Liebler line classes in $\mathrm{PG}(3,q)$, *Finite Fields Appl.* 5 (1999) 35–45. [BD99]
* P. J. Cameron, R. A. Liebler, Tactical decompositions and orbits of projective groups, *Linear Algebra Appl.* 46 (1982) 91–102. [CL82]
* A. Cossidente, F. Pavese, Cameron–Liebler line classes of $\mathrm{PG}(3,q)$ admitting $\mathrm{PGL}(2,q)$, *J. Combin. Theory Ser. A* 167 (2019) 104–120. [CP19]
* J. De Beule, J. Demeyer, K. Metsch, M. Rodgers, A new family of tight sets in $Q^+(5,q)$, *Des. Codes Cryptogr.* 78 (2016) 655–678. [DDMR16]
* T. Feng, K. Momihara, M. Rodgers, Q. Xiang, H. Zou, Cameron–Liebler line classes with parameter $x=\frac{(q+1)^2}{3}$, *Adv. Math.* 385 (2021) 107780. [FMRXZ21]
* T. Feng, K. Momihara, Q. Xiang, Cameron–Liebler line classes with parameter $x=\frac{q^2-1}{2}$, *J. Combin. Theory Ser. A* 133 (2015) 307–338. [FMX15]
* F. Ihringer, A survey of Cameron–Liebler sets and low degree Boolean functions in Grassmann graphs, arXiv:2411.16288 (2025); published version doi:10.1007/978-3-032-18810-6\_11. [I25]
* R. Lidl, H. Niederreiter, *Finite Fields*, 2nd ed., Encyclopedia of Math. Appl. 20, Cambridge Univ. Press, 1997. [LN97]
* B. D. McKay, A. Piperno, Practical graph isomorphism, II, *J. Symbolic Comput.* 60 (2014) 94–112. [MP14]
* L. Perron, F. Didier, *CP-SAT*, OR-Tools, Google, https://developers.google.com/optimization. [ORT]
* T. Penttila, Cameron–Liebler line classes in $\mathrm{PG}(3,q)$, *Geom. Dedicata* 37 (1991) 245–252. [P91]
* M. Rodgers, *On some new examples of Cameron–Liebler line classes*, PhD thesis, University of Colorado Denver, 2012. [R12]
* M. Rodgers, Cameron–Liebler line classes, *Des. Codes Cryptogr.* 68 (2013) 33–37; arXiv:2006.16352. [R13]
* J. Singer, A theorem in finite projective geometry and some applications to number theory, *Trans. Amer. Math. Soc.* 43 (1938) 377–385. [S38]
* W. C. Waterhouse, Abelian varieties over finite fields, *Ann. Sci. Éc. Norm. Supér. (4)* 2 (1969) 521–560. [W69]
* K. Zsigmondy, Zur Theorie der Potenzreste, *Monatsh. Math. Phys.* 3 (1892) 265–284. [Zs92]
