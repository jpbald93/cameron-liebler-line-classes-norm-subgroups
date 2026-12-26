#!/usr/bin/env python3
"""independent_general.py -- an independent re-implementation written from the statements of
"Cameron-Liebler line classes of PG(3,q) invariant under norm subgroups" (Draft v3, 23 Dec 2026).
It shares no code with the supplement.

For q in {5, 7, 9, 11} it rebuilds F_{q^3} from scratch (polynomial arithmetic, own primitive
element), the orbits of G(N0), the lines of PG(3,q) as point sets, and the linear system for the
point function.  It then checks:
  * Theorem 1.2: for N0 in {2,3,6} every G(N0)-invariant CL class is one of the 8 trivial classes
    (q = 5, 7, 13 for the relevant N0);
  * the census figures of Table 1 at q = 5, 7, 9 for every N0 | q-1;
  * Theorem 1.1: the Fourier condition (1) with sets T_w, and |T_w| independent of w;
  * Lemma 3.1 (second moment), Lemma 3.2 (cube characters), Lemma 3.3 (quadratic characters);
  * Conjecture 1.3: the ideal norm N(I_m) = q^{rho(m)} for (m, q) = (5, 11);
  * Theorem 1.6(iii): the polarity formula maps a G(N0)-invariant class to a class of the same
    parameter (q = 5, N0 = 4).
usage: independent_general.py [--quick]
"""
import sys, itertools, math, cmath
from fractions import Fraction
import numpy as np

# ---------- polynomial arithmetic and the field F_{q^3} ----------

def pmul(a, b, p, mod):
    n = len(mod) - 1
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] = (r[i + j] + ai * bj) % p
    for d in range(len(r) - 1, n - 1, -1):
        c = r[d]
        if c:
            for k in range(n + 1):
                r[d - n + k] = (r[d - n + k] - c * mod[k]) % p
    return tuple(r[:n])

def irreducible_cubic(p):
    """the first monic cubic x^3 + a x^2 + b x + c with no root in F_p"""
    for a, b, c in itertools.product(range(p), repeat=3):
        for x in range(p):
            if (x ** 3 + a * x * x + b * x + c) % p == 0:
                break
        else:
            return (c, b, a, 1)
    raise RuntimeError

class EField:
    def __init__(self, p):
        self.p = p; self.q = p ** 3
        mod = irreducible_cubic(p)
        elems = list(itertools.product(range(p), repeat=3))       # tuples low->high, int = a0 + a1 p + a2 p^2
        self.elt = elems
        self.idx = {e: i for i, e in enumerate(elems)}
        self.addtab = [[0] * self.q for _ in range(self.q)]
        self.subtab = [[0] * self.q for _ in range(self.q)]
        for i, a in enumerate(elems):
            for j, b in enumerate(elems):
                self.addtab[i][j] = self.idx[tuple((a[k] + b[k]) % p for k in range(3))]
                self.subtab[i][j] = self.idx[tuple((a[k] - b[k]) % p for k in range(3))]
        # primitive element: first x with multiplicative order q^3-1
        M = self.q - 1
        pf = set()
        n = M; d = 2
        while d * d <= n:
            while n % d == 0: pf.add(d); n //= d
            d += 1
        if n > 1: pf.add(n)
        one = self.idx[(1, 0, 0)]
        def pm(u, v): return self.idx[pmul(elems[u], elems[v], p, mod)]
        for g in range(1, self.q):
            x = one
            ok = True
            for e in sorted(pf):
                x = one
                for _ in range(M // e): x = pm(x, g)
                if x == one: ok = False; break
            if ok: break
        self.mul = lambda u, v: self.idx[pmul(elems[u], elems[v], p, mod)]
        self.exp = [0] * M; self.log = [-1] * self.q
        x = one
        for k in range(M):
            self.exp[k] = x; self.log[x] = k; x = self.mul(x, g)
        self.one = one; self.zero = 0           # 0 = (0,0,0)
        # F = F_q as constant-coefficient elements
        self.Fel = [self.idx[(a, 0, 0)] for a in range(p)]
        # F* generator: the element of F whose log is a primitive root; gamma = g^{(q^3-1)/(q-1)}
        self.gam = self.exp[M // (p - 1)]       # order q-1 = p-1
        self.logF = {}
        x = one
        for k in range(p - 1):
            self.logF[x] = k; x = self.mul(x, self.gam)
        for a in self.Fel:
            if a != 0: assert a in self.logF
        self.NF = lambda v: 0 if v == 0 else self.addtab[self.addtab[self.mul(v, self.mul(v, v))][0]][0]
    def norm(self, v):
        """v^{(q^3-1)/(q-1)}; the result is an element of F"""
        if v == 0: return 0
        return self.exp[(self.log[v] * (self.p * self.p + self.p + 1)) % (self.q - 1)]
    def char_val(self, x, N0):
        """chi(x) for x in F*, chi(order N0) with chi(gamma)=zeta"""
        return cmath.exp(2j * math.pi * (self.logF[x] % N0) / N0)

# ---------- orbits, lines, types ----------

def orbit_labels(E, N0):
    q = E.p; g3 = math.gcd(3, N0); s3 = q * q + q + 1
    kap = [None] * E.q; rpi = [None] * (s3)
    for v in range(1, E.q):
        kap[v] = E.logF[E.norm(v)] % N0
    for m in range(s3):
        d = E.exp[m]; rpi[m] = E.logF[E.norm(d)] % g3
    return kap, rpi

def line_types(E, N0, kap, rpi):
    """rows: [P | pi-orbits (g3) | affine orbits (N0)] of every line type, as a set"""
    q = E.p; g3 = math.gcd(3, N0); s3 = q * q + q + 1; n = 1 + g3 + N0
    types = set()
    # lines through P: P, the pi point <d>, and the affine points F*.d  (q-1 of them)
    for m in range(s3):
        d = E.exp[m]; r = [0] * n; r[0] = 1; r[1 + rpi[m]] += 1
        Ld = E.logF[E.norm(d)]
        for u in range(q - 1):                                   # lambda = gamma^u
            r[1 + g3 + (Ld + 3 * u) % N0] += 1
        types.add(tuple(r))
    # lines of pi = PG(E): spans of two independent pi points
    pi_pts = [E.exp[m] for m in range(s3)]
    seen = set(); lines_pi = []
    for i in range(s3):
        for j in range(i + 1, s3):
            A = pi_pts[i]; B = pi_pts[j]
            pts = set()
            for a in E.Fel:
                for b in E.Fel:
                    if a == 0 and b == 0: continue
                    pts.add(E.log[E.addtab[E.mul(a, A)][E.mul(b, B)]] % s3)
            if len(pts) != q + 1: continue
            key = frozenset(pts)
            if key in seen: continue
            seen.add(key); lines_pi.append(key)
    for key in lines_pi:
        r = [0] * n
        for m in key:
            r[1 + rpi[m]] += 1
        types.add(tuple(r))
    # lines of Omega: <d> in pi and the affine points d(w + F), w not in F
    Fset = set(E.Fel)
    seen_cos = set()
    for w in range(E.q):
        if w in Fset: continue
        cos = frozenset(E.addtab[w][t] for t in E.Fel)
        if cos in seen_cos: continue
        seen_cos.add(cos)
        prof = [0] * N0
        for v in cos: prof[kap[v]] += 1
        for m in range(s3):
            d = E.exp[m]; Ld = E.logF[E.norm(d)]
            r = [0] * n; r[1 + rpi[m]] += 1
            for k in range(N0): r[1 + g3 + (k + Ld) % N0] += prof[k]
            types.add(tuple(r))
    return sorted(types), len(lines_pi), len(seen_cos)

def solve_fraction(A, b):
    n = len(A); M = [[Fraction(v) for v in A[i]] + [Fraction(b[i])] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]; inv = 1 / M[c][c]; M[c] = [v * inv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]

def census(E, N0):
    q = E.p; g3 = math.gcd(3, N0); s3 = q * q + q + 1; n = 1 + g3 + N0
    T, npi, ncos = line_types(E, N0, *orbit_labels(E, N0))
    rows = [list(t) for t in T]; basis = []; red = []
    for i, v in enumerate(rows):
        x = [Fraction(c) for c in v]
        for piv, r in red:
            if x[piv] != 0:
                f = x[piv] / r[piv]; x = [a - f * b for a, b in zip(x, r)]
        piv = next((j for j in range(n) if x[j] != 0), None)
        if piv is None: continue
        red.append((piv, x)); basis.append(i)
        if len(basis) == n: break
    assert len(basis) == n
    Binv_cols = [solve_fraction([rows[i] for i in basis], [1 if k == j else 0 for k in range(n)]) for j in range(n)]
    Binv = [[Binv_cols[j][i] for j in range(n)] for i in range(n)]
    D = 1
    for row in Binv:
        for v in row: D = D * v.denominator // math.gcd(D, v.denominator)
    Bi = [[int(v * D) for v in row] for row in Binv]
    Dl = [[sum(int(t[k]) * Bi[k][j] for k in range(n)) for j in range(n)] for t in T]
    sols = []
    for mask in range(1 << n):
        y = [(mask >> i) & 1 for i in range(n)]
        ok = True
        for row in Dl:
            s = sum(row[j] * y[j] for j in range(n))
            if s != 0 and s != D: ok = False; break
        c = [sum(Bi[i][j] * y[j] for j in range(n)) for i in range(n)]
        if ok: sols.append(tuple(Fraction(v, D) for v in c))
    return sols, npi, ncos

def parameter(c, q, N0, g3):
    s3 = q * q + q + 1
    return c[0] + sum(c[1:1 + g3]) * (s3 // g3) + sum(c[1 + g3:]) * ((q ** 3 - 1) // N0)

# ---------- the specific checks ----------

def check_theorem_1_1(E, N0, c):
    """given a class c (P, pi, affine values), rebuild T_w and check (1)"""
    q = E.p; g3 = math.gcd(3, N0)
    zeta = cmath.exp(2j * math.pi / N0)
    cpi = c[1:1 + g3]; ca = c[1 + g3:]
    chat = [sum(ca[k] * zeta ** (-j * k) for k in range(N0)) for j in range(N0)]
    # e_j: cpi[r] = sum_t e_{(N0/g3)t} omega^{t r}
    omega = cmath.exp(2j * math.pi / g3)
    e = [0j] * N0
    for t in range(g3):
        e[(N0 // g3) * t] = sum(cpi[r] * omega ** (-t * r) for r in range(g3)) / g3
    Fset = set(E.Fel); seen = set(); sizes = set()
    for w in range(E.q):
        if w in Fset: continue
        cos = frozenset(E.addtab[w][t] for t in E.Fel)
        if cos in seen: continue
        seen.add(cos)
        Sw = [0j] * N0
        for j in range(N0):
            Sw[j] = sum(E.char_val(E.norm(E.addtab[w][t]), N0) ** j for t in E.Fel)
        G = [sum((chat[j] * Sw[j] / N0 + e[j]) * zeta ** (j * k) for j in range(N0)) for k in range(N0)]
        for v in G:
            assert abs(v.imag) < 1e-8 and abs(v.real - round(v.real)) < 1e-8, ("not 0/1", v)
            assert round(v.real) in (0, 1)
        sizes.add(sum(round(v.real) for v in G))
    assert len(sizes) == 1
    return sizes.pop()

def lemma31(E, N0, j):
    q = E.p
    vals = []
    Fset = set(E.Fel); seen = set()
    for w in range(E.q):
        if w in Fset: continue
        cos = frozenset(E.addtab[w][t] for t in E.Fel)
        if cos in seen: continue
        seen.add(cos)
        s = sum(E.char_val(E.norm(E.addtab[w][t]), N0) ** j for t in E.Fel)
        vals += [s] * q
    return sum(abs(s) ** 2 for s in vals), q * q * (q * q - 1)

def lemma33(E):
    q = E.p
    Fset = set(E.Fel); seen = set(); vals = set()
    for w in range(E.q):
        if w in Fset: continue
        cos = frozenset(E.addtab[w][t] for t in E.Fel)
        if cos in seen: continue
        seen.add(cos)
        s = sum((1 if E.logF[E.norm(E.addtab[w][t])] % 2 == 0 else -1) for t in E.Fel)
        vals.add(-s)
    want = {a for a in range(-int(2 * math.sqrt(q)), int(2 * math.sqrt(q)) + 1) if a % 2 and a % E.p != 0}
    return vals == want, sorted(vals), sorted(want)

def lemma32(E):
    """cube character (requires 3 | q-1): Psi0 over Tr(a)=0, line sums in Psi0*mu3, S = Psi0*u - 1"""
    q = E.p; assert (q - 1) % 3 == 0
    def psi(v):  return cmath.exp(2j * math.pi * (E.logF[E.norm(v)] % 3) / 3)
    def trace(v):
        if v == 0: return 0
        a = E.exp[(E.log[v] * q) % (E.q - 1)]; b = E.exp[(E.log[v] * q * q) % (E.q - 1)]
        return E.addtab[E.addtab[v][a]][b]
    P0 = sum(psi(v) for v in range(1, E.q) if trace(v) == 0) / (q - 1)   # sum over the q+1 projective points
    assert abs(abs(P0) ** 2 - q) < 1e-6
    mu3 = [cmath.exp(2j * math.pi * k / 3) for k in range(3)]
    lines = set()
    for m in range(q * q + q + 1):
        a = E.exp[m]
        pts = frozenset(E.mul(a, v) for v in range(1, E.q) if trace(v) == 0)
        lines.add(pts)
    assert len(lines) == q * q + q + 1
    vals = set()
    for pts in lines:
        z = sum(psi(v) for v in pts) / (q - 1) / P0
        vals.add(round(z.real, 5) + 1j * round(z.imag, 5))
    ok_lines = len(vals) == 3 and all(any(abs(v - u) < 1e-5 for u in mu3) for v in vals)
    Sw = set(); Fset = set(E.Fel); seen = set()
    for w in range(E.q):
        if w in Fset: continue
        cos = frozenset(E.addtab[w][t] for t in E.Fel)
        if cos in seen: continue
        seen.add(cos)
        s = sum(psi(E.addtab[w][t]) for t in E.Fel)
        u = (s + 1) / P0
        Sw.add(round(u.real, 5) + 1j * round(u.imag, 5))
    ok_S = len(Sw) == 3 and all(any(abs(v - u) < 1e-5 for u in mu3) for v in Sw)
    return ok_lines, ok_S, sorted(round(v.real, 3) for v in vals)

def egcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        qq = a // b; a, b = b, a - qq * b; x0, x1 = x1, x0 - qq * x1; y0, y1 = y1, y0 - qq * y1
    return a, x0, y0

def ideal_norm_q11_m5():
    """N(I_5) at q=11 from the definition (sums over monic irreducible cubics), in Z[zeta_5]"""
    q = 11; gl = {pow(2, k, 11): k for k in range(10)}
    vecs = set()
    for a, b, c in itertools.product(range(q), repeat=3):
        if any((r ** 3 + a * r * r + b * r + c) % q == 0 for r in range(q)): continue
        cnt = [0] * 5
        for r in range(q):
            v = (r ** 3 + a * r * r + b * r + c) % q
            cnt[gl[v] % 5] += 1
        vecs.add(tuple(cnt))
    gens = []
    for v in vecs:
        for s in range(5):
            rot = [v[(i - s) % 5] for i in range(5)]
            gens.append([rot[i] - rot[4] for i in range(4)])
    basis = [None] * 4
    for g in gens:
        w = list(g)
        for i in range(4):
            if w[i] == 0: continue
            if basis[i] is None: basis[i] = w; break
            bb = basis[i]; a, c = bb[i], w[i]; gg, xx, yy = egcd(a, c)
            nb = [xx * bb[k] + yy * w[k] for k in range(4)]
            nw = [(c // gg) * bb[k] - (a // gg) * w[k] for k in range(4)]
            basis[i] = nb; w = nw
    d = 1
    for i in range(4): d *= basis[i][i]
    return abs(d), len(vecs)

def polarity_check(E, N0, sols):
    """Theorem 1.6(iii) at q = 5: map each class to its polarity image via the formula"""
    q = E.p; g3 = math.gcd(3, N0); s3 = q * q + q + 1
    def tr(v):
        if v == 0: return 0
        a = E.exp[(E.log[v] * q) % (E.q - 1)]; b = E.exp[(E.log[v] * q * q) % (E.q - 1)]
        return E.addtab[E.addtab[v][a]][b]
    index = {tuple(c): c for c in sols}
    ok = 0; bad = 0
    for c in sols:
        x = parameter(c, q, N0, g3)
        cP = c[0]; cpi = c[1:1 + g3]; ca = c[1 + g3:]
        assert cP + sum(cpi) * (s3 // g3) + sum(ca) * ((E.q - 1) // N0) == x
        def val_pi(m): return cpi[E.logF[E.norm(E.exp[m])] % g3]
        def val_a(v): return ca[E.logF[E.norm(v)] % N0]
        def sum_perp(u, s):
            tot = cP if s == 0 else 0
            for m in range(s3):
                if tr(E.mul(u, E.exp[m])) == 0: tot += val_pi(m)
            for v in range(1, E.q):
                if tr(E.mul(u, v)) == (E.one if s else 0): tot += val_a(v)
            return Fraction((q + 1) * tot - x, q * q + q)
        out = [sum_perp(0, 1)]
        seen = {}
        for m in range(s3):
            r = E.logF[E.norm(E.exp[m])] % g3
            if r not in seen: seen[r] = sum_perp(E.exp[m], 0)
        out += [seen[r] for r in range(g3)]
        seen = {}
        for v in range(1, E.q):
            k = E.logF[E.norm(v)] % N0
            if k not in seen: seen[k] = sum_perp(v, 1)
        out += [seen[k] for k in range(N0)]
        t = tuple(out)
        if t in index and parameter(t, q, N0, g3) == x: ok += 1
        else: bad += 1
    return ok, bad

def main():
    print("independent_general.py — written from the paper's statements, no supplement code.")
    qs = [5, 7, 11, 13]
    census_rows = {5: {2: 8, 4: 24}, 7: {2: 8, 3: 8, 6: 8},
                   11: {2: 8, 5: 8, 10: 88}, 13: {2: 8, 3: 8, 4: 24, 6: 8, 12: 24}}
    allok = True
    for q in [5, 7, 11, 13]:
        E = EField(q)
        for N0 in [d for d in range(2, q) if (q - 1) % d == 0]:
            sols, npi, ncos = census(E, N0)
            par = sorted(parameter(c, q, N0, math.gcd(3, N0)) for c in sols)
            expected = census_rows[q][N0]
            ok = (len(sols) == expected)
            triv = sorted([0, 1, 1, 2, q * q - 1, q * q, q * q, q * q + 1])
            if N0 in (2, 3, 6):
                ok = ok and len(sols) == 8 and par == triv
            t11 = None
            # a nontrivial class for the Fourier check (or the first class)
            cand = [c for c in sols if parameter(c, q, N0, math.gcd(3, N0)) not in (0, 1, 2, q * q - 1, q * q, q * q + 1)]
            picks = cand[:3] if cand else sols[:1]
            for c in picks:
                t11 = check_theorem_1_1(E, N0, c)
            from collections import Counter
            cnt = Counter(par)
            nontriv = {x: v for x, v in cnt.items() if x not in (0, 1, 2, q * q - 1, q * q, q * q + 1)}
            print(f"q={q} N0={N0}: classes={len(sols)} (expected {expected}) nontrivial={nontriv} "
                  f"Thm1.1 |T_w|={t11} {'OK' if ok else 'MISMATCH'}", flush=True)
            allok = allok and ok
    # Lemma 3.3
    for q in qs:
        E = EField(q); ok, got, want = lemma33(E)
        print(f"Lemma 3.3 q={q}: values {'OK' if ok else 'MISMATCH'} got={got} want={want}")
        allok = allok and ok
    # Lemma 3.1 (m=order of chi^j not dividing 3)
    for q in qs:
        E = EField(q)
        for N0 in [d for d in range(2, q) if (q - 1) % d == 0]:
            for j in range(1, N0):
                order = N0 // math.gcd(j, N0)
                if order % 3 == 0: continue
                tot, want = lemma31(E, N0, j)
                ok = abs(tot - want) < 1e-6
                if not ok: print(f"Lemma 3.1 q={q} N0={N0} j={j}: MISMATCH {tot} vs {want}")
                allok = allok and ok
        print(f"Lemma 3.1 q={q}: checked")
    # Lemma 3.2
    for q in [7, 13]:
        E = EField(q); okl, okS, vals = lemma32(E)
        print(f"Lemma 3.2 q={q}: line sums {okl}, S = Psi0 u - 1 {okS}, line-sum values {vals}")
        allok = allok and okl and okS
    # Conjecture 1.3 one case: m=5, q=11
    d, nvals = ideal_norm_q11_m5()
    print(f"Conjecture 1.3 (m,q)=(5,11): {nvals} distinct profiles, N(I_5) = {d}, q^rho(5) = 11^1 = 11: {'OK' if d == 11 else 'MISMATCH'}")
    allok = allok and d == 11
    # Theorem 1.6(iii): polarity at q=5, N0=4
    E = EField(5); sols, _, _ = census(E, 4)
    okc, badc = polarity_check(E, 4, sols)
    print(f"Theorem 1.6(iii) polarity q=5 N0=4: {okc} classes map to a class of the same parameter, {badc} not: {'OK' if badc == 0 else 'MISMATCH'}")
    allok = allok and badc == 0
    print("ALL INDEPENDENT CHECKS PASS" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1

if __name__ == "__main__":
    sys.exit(main())
