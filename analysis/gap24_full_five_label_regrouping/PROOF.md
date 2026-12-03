# Exact regrouping of the 5-label on the gap-24 overlap

Use the original complete signed physical family and middle-band reduction in [#3113](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3) and [#3118](https://github.com/Samsen879/a303656/commit/7ba24a8ca6d9dc396f19eade6aebb03e71fb0967), following the preceding two-label result (local proof SHA-256 `21018a59ca85c3a627e9e8fdbe05965fccd316e27c4a5ef6ad4842ed469dcebd`). Use either phase \(73,181\bmod216\) separately, both signs, \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), and real \(J=[U,V]\subset[X/3,X]\) with length \(\Delta\ge GX^{17/20}\). The anchors are the eligible split primes in one dyad \([X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), distinct for the two addresses. The original family has up to two marks per selected later bin. Assume the bin containing \(5\) is selected, with its genuine cap of two on denominator occupancy, and allow arbitrary original selections in the other bins. The Brun polynomial itself always uses its original truncations and correction. The \(5\)-label identity applies to all original tops and addresses.

Write \(m_i\) for the norm, \(A_i\) for the top norm squared, and \(a_{0,i}\) for the bulk threshold of an original determinant address. Its start interval is
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty).
\]
For distinct rows and true middle-band separation \(B<|m_i-m_j|<H-B\), the overlap weight is \(|I_i\cap I_j|/\Delta\), using the upper included and lower excluded physical atoms. The coefficient \(a_D(i)\) is the original signed physical coefficient, including \(y(D)P_D(A_i)\) and all centered prime gates. No part of the regrouping changes the phase, bulk condition or physical overlaps.

## Full family, including capped base labels

Let \(E\) be an original base label with \(5\nmid E\), and let \(e(E)\) be 1 if \(5E\) is also an original label, 0 otherwise. In particular both other primes in the bin of \(5\) may already be marked, giving \(e(E)=0\). This is an unpaired base, even though its Brun extraction is well-defined. Each label in the family belongs uniquely to its base or its allowed \(5\)-extension.

The bin containing \(5\) has upper endpoint less than \(25\). It contains at most three eligible primes, and its polynomial cap is at least thirteen. Its factor in the upper polynomial is therefore exactly \(\prod_{\ell\text{ in the bin}}(1-t_\ell)\), and its one-bin correction is zero. This factor multiplies every correction in the other bins. At the actual optional variables \(t_\ell=y(\ell)R_\ell(A)/\ell\), partial extraction in this bin gives \(P_{5E}=-P_E/(1-t_5)\) when the extension is allowed, independently of all remaining occupancy and signs. Put
\[
 \mu_i=R_5(A_i)/5,\qquad
 z_i=\mathbf1_{5\mid m_i(m_i+24)}-\mu_i,\qquad
 c_i=\frac{y(5)}{1-y(5)\mu_i}.
\]
Then \(a_{5E}(i)=-c_i z_i a_E(i)\) on the allowed branch. This identity includes both outcomes of the true \(5\)-gate.

For every fixed base pair \(E,F\), its unrestricted two-label sum is exactly
\[
 a_E(i)a_F(j)
 \left(1-e(E)c_i z_i-e(F)c_jz_j+e(E)e(F)c_i c_j z_i z_j\right).
 \tag{1}
\]
For a coprime pair require \(\gcd(E,F)=1\) first and omit the last term, since it would add \(5\) on both sides. If the bases have a common prime the coprime group has no terms. Different anchors and any physical restriction on \((i,j)\) are inherited from the bases. These formulas group the entire original denominator family on the stated overlap, including caps, and can be summed with the original signed weights even where those weights change sign. Over independently complete phase periods modulo \(5\), \(\mathbb E z_i=\mathbb E z_j=0\) and \(\mathbb E z_i z_j=0\). The next two sections check the physically conditioned pair sums instead.

## Actual difference cells on large top norm \(2\bmod5\)

Take \(g=1\) and \(A_i,A_j\equiv2\bmod5\). On each of these native rows the norm along its shifts is \(3+2u^2\bmod5\), where \(u\) runs through the field. This follows from \(A+36/A-12+A(x+j)^2\). The possible residues are \(0,1,3\), of multiplicities \(2,2,1\), respectively. The hit residues are \(0,1\). Thus \(\mu=4/5\), \(c=10/7\), and \(z\) is \(1/5\) on a hit or \(-4/5\) on a miss. For two extendible bases, the grouped multipliers relative to the same signed base product are as follows.

| True difference \(m_j-m_i\bmod5\) | Outcomes at \(5\) | Coprime multiplier | All-label multiplier |
|---|---|---:|---:|
| \(0\) | hit, hit | \(3/7\) | \(25/49\) |
| \(0\) | miss, miss | \(23/7\) | \(225/49\) |
| \(\pm2\) | one hit and one miss | \(13/7\) | \(75/49\) |

The final row follows because a difference of \(2\) is possible only as \(1\to3\) or \(3\to0\), and a difference of \(-2\) reverses the orders. On the entire \(\pm2\) cell \(z_i+z_j=-3/5\) and \(z_i z_j=-4/25\), before any averaging. Thus both hit/miss orientations have the same correction. On the actual clipped high-top overlap sum for that cell the multipliers in the table are exact, even for signed base weights. If the base sum is positive, the coprime regrouping increases it by exactly \(6/7\) of that sum. The calculation does not replace the physical pair distribution by the uniform law on two row periods.


The capped cases can be included in a uniform signed envelope. With neither extension the multiplier is one, and with one extension it is \(5/7\) on a hit or \(15/7\) on a miss at that address. Thus on \(\pm2\) every base pair has multipliers between \(5/7\) and \(15/7\), both unrestricted and coprime. At difference \(0\), the coprime ranges are \([3/7,1]\) for two hits and \([1,23/7]\) for two misses. The unrestricted ranges are \([25/49,1]\) and \([1,225/49]\), respectively. For any one such range \([l,u]\), if the positive base mass is \(M_+\) and the absolute negative base mass is \(M_-\), the grouped signed sum lies between \(lM_+-uM_-\) and \(uM_+-lM_-\). This envelope keeps the signs of the other Brun variables.

## The zero-difference residue cell has both outcomes at main order

Here \(m_j-m_i\equiv0\bmod5\), with the actual real norm separation still between \(B\) and \(H-B\). Restrict the bases to \(q,q'\) alone with \(q\ne q'\), and take a true anchor hit on each side. These bases are extendible. On the top sector
\[
 (s,t)\equiv(11,8)\pmod{216},\qquad (s,t)\equiv(4,1)\pmod5,\qquad
 0<t<s,\qquad X/10^6\le A\le X/1000,
\]
take primitive tops and \(g=1\). There are \(\gg X\) such tops by Möbius inversion on the two fixed congruence classes. The area factor is positive with local product over primes not dividing \(1080\), and boundary error \(O(\sqrt X\log X)\). Each top has a bottom origin \((2,2)\bmod216\) on its determinant-six line, since \(sB-tC=(6-2(s-t))/216\) is solvable. Shifts \(46,100\) realize the two phases modulo \(216\). The phase imposes no restriction on the \(5\)-digit by CRT. The entire sector lies in the original bulk for all starts in \(J\).

For each of \(r=1,3\), count actual phase addresses on these tops in \(J_m=(U+2H,V-2H]\) with \(m\equiv r\bmod5\) and \(q\mid m(m+24)\). The count is \(\gg\Delta/(5q)\) uniformly for each split anchor. This is the positive thick-cut lower bound from the preceding high-top argument with one change. At \(5\) select the exact norm residue count, namely two roots at \(r=1\) and one at \(r=3\), rather than the union of hit residues. At \(q\) there are at least two actual roots. CRT with the phase gives these marks independently at a fixed top. The continuous length per pivot in the true annulus is \(\asymp\Delta/\sqrt X\) since \(A\asymp X\) and \(a_0\ll X/1000\). Summing the marked continuous terms over tops gives the claimed positive main size. The strip error is \(O(X/(5qK^2))\) and the marked shared-pivot completion error is \(O_\epsilon(X^{3/4+\epsilon}K(5q))\) from the actual affine cuts of [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5). With \(K=\lceil X^{3/40}\rceil\), both are \(o(\Delta/(5q))\). These errors also cover the real half-open norm endpoints.

At each anchor hit \(a_q<0\) and \(|a_q|\gg1/L\) by the original signed marked estimate in [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) and the lower bound on the optional split-prime product. It follows that the labelled mass in each selected residue is \(\gg\Delta/L^2\). Pool separately for \(r=1\) and \(r=3\) into real norm bins of width \(H/2\) in \(J_m\). Every support is a full half-open interval of length \(H\) inside \(J\), and the overlap of two addresses in a bin is at least \(H/2\). Cauchy–Schwarz over the bins gives \(\gg H^2/L^4\) for each positive base overlap sum. Discard same rows, equal anchors, and separations at most \(B\), using the published absolute bounds in #3113 and #3118. The losses are \(o(H^2/L^4)\), and the upper edge of the middle band is automatic within a bin. This supplies two disjoint positive-weight parts of the actual residue-zero difference cell, one hit/hit and one miss/miss, each of order \(H^2/L^4\).

Within this cell on the stated anchor-hit base pool, write \(S_h,S_m\) for the total hit/hit and miss/miss overlap masses. Both are \(\asymp H^2/L^4\), even if all allowed common hit residues are included. Apply the exact regrouping to these same addresses:
\[
 S_0=S_h+S_m,\quad
 S_{\rm cop}=\frac37 S_h+\frac{23}7 S_m,\qquad
 S_{\rm all}=\frac{25}{49}S_h+\frac{225}{49}S_m.
\]
These are consistent upper and lower bounds for all four \(5\)-labels on this physical cell. The normalized overlap average of the double center is strictly positive, since its unnormalized weighted sum is \(S_h/25+16S_m/25\). The exact shared-\(5\) correction \(S_{\rm all}-S_{\rm cop}=(4S_h+64S_m)/49\) is \(\asymp H^2/L^4\). In particular at least one of the full and coprime groupings differs from its base mass by main order. The linear correction in the entire residue-zero coprime cell would vanish if \(S_h=4S_m\). The bounds here do not determine that ratio. In the separate \(\pm2\) cell the exact factor \(13/7\) settles the linear correction whenever the base mass is nonzero.

## Nonempty mixed cells under the actual bulk cut

Here is a growing native control on the \(\pm2\) cell for either phase and every allowed \(J\). Use \(g=1\), \((s,t)=(11+216k,8+216k)\), bottom origin \((2,2)\), and \(k=3\bmod5\), so \(A=2\bmod5\). Choose a positive fixed shift for the phase with \(m\equiv1\bmod5\) and another with \(m\equiv3\bmod5\). The shifts can be taken as \(262,370\) for phase \(73\) and \(208,100\) for phase \(181\). The phase is unchanged under steps of \(108\) in the shift. Fix two distinct large anchors \(q,q'\) in the dyad. For each shift, impose a true hit at its chosen anchor by solving the norm quadratic in \(k\). The discriminant in \(s+t\) is \(-(3j^2-1)^2\) for shift \(j\), so each sufficiently large eligible split prime has a root. The compatible CRT progression of \(k\) has step \(5q\), or \(5q'\). Its norm mesh near the middle of \(J\) is \(O(X^{1/2+b})=o(H)\).

Choose a norm block of width \(H/100\) in the interior of \(J\) and another displaced by \(H/2\). The two progressions furnish \(\gg H/X^{1/2+b}\) native large rows in their respective blocks. Their top norms are comparable to \(X\) with constants depending on the fixed shift, and their bulk cutoff is earlier than both physical starts. Every cross-block pair has actual separation in the middle band, difference \(2\bmod5\) in one orientation, distinct rows, and positive base coefficient product with labels \((q,q')\). Both orders may be included, giving the two mixed orientations. On this actual average the linear center has mean \(-3/5\), and the coprime regrouping multiplies the whole mass by \(13/7\). This construction certifies nonemptiness and an exact bias on a growing physical subset. The residue-zero calculation above supplies the main-order aggregate obstruction. Cancellation in the total signed high-top middle band remains open.

## Offline control

The embedded replay uses both real phases, original signed coefficients at \(v=337\), and the actual clipped determinant overlap. It checks the complete finite denominator family of one anchor and up to two marks in the original bin containing \(5\). This includes an unpaired base with both \(13\) and \(17\) already selected. Both the unrestricted and coprime regroupings are compared against direct labelled sums. The replay also compares the complete independent phase-period average with the residue-zero and mixed conditional overlap factors.

~~~python
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

V = 337
X, H, DELTA = V**96, V**64, V**84
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    k = 0
    while p**(2**(k+1)) <= V:
        k += 1
    BINS[k].append(p)
ANCHORS = tuple(p for p in PRIMES if 29 <= p < 58)
LATER = tuple(next(ps for ps in BINS.values() if 5 in ps))
FAMILY = tuple((q, *tail) for q in ANCHORS for k in range(3)
               for tail in combinations(LATER, k))
BASES = tuple(d for d in FAMILY if 5 not in d)
assert LATER == (5, 13, 17) and (29, 13, 17) in BASES


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, t = top(k)
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def brun(marked, optional):
    upper, correction = {}, {}
    for k, primes in BINS.items():
        count = len(marked.intersection(primes))
        cap = 13+2*k-count
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p not in marked:
                for i in range(cap, 0, -1):
                    e[i] += optional[p]*e[i-1]
        upper[k] = sum((-1)**(i+count)*e[i] for i in range(cap))
        correction[k] = e[cap]
    return prod(upper.values())-sum(
        value*prod(v for i, v in upper.items() if i != k)
        for k, value in correction.items()
    )


def choose_row(j, q, target):
    residue = next(k for k in range(q) if norm(k, j) % q == 0)
    base = 3+5*((residue-3)*pow(5, -1, q) % q)
    step = 5*q
    low, high = 0, 1
    assert norm(base, j) <= target
    while norm(base+high*step, j) <= target:
        high *= 2
    while high-low > 1:
        mid = (low+high)//2
        if norm(base+mid*step, j) <= target:
            low = mid
        else:
            high = mid
    return base+low*step


def physical_row(phase, residue, q, target):
    j0 = {73: 46, 181: 100}[phase]
    j = next(u for u in range(j0, j0+540, 108) if norm(3, u) % 5 == residue)
    k = choose_row(j, q, target)
    s, t = top(k)
    c, b = 2+j*s, 2+j*t
    a, m = s*s+t*t, norm(k, j)
    assert F(X, 10**6) <= a <= F(X, 1000)
    assert s*b-t*c == 6 and gcd(s, t) == 1
    assert (a % 5, m % 216, m % 5, m % q) == (2, phase, residue, 0)
    assert (s-b)**2+(t+c)**2 == m and (s+b)**2+(t-c)**2 == m+24
    a0 = a+F(36, a)-12
    displacement = F((s*c+t*b)**2, a)
    assert displacement == m-a0 and a0+H < m-H
    def sharp(z):
        return int(displacement <= z+H-a0)-int(displacement <= z-a0)
    assert sharp(m-H) == 1 and sharp(m) == 0

    roots = {p: sum(norm(k, u)*(norm(k, u)+24) % p == 0 for u in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    assert [sum(norm(k, u) % 5 == r for u in range(5)) for r in range(5)] == [2, 2, 0, 1, 0]
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    averages = {p: F(roots[p], p) for p in PRIMES}
    optional = {p: y[p]*averages[p] for p in PRIMES}
    def center(value, p):
        return int(value*(value+24) % p == 0)-averages[p]

    phase_period = [u for u in range(540) if norm(k, u) % 216 == phase]
    assert phase_period and sum(center(norm(k, u), 5) for u in phase_period) == 0
    weights = {d: brun(set(d), optional)*prod(y[p]*center(m, p) for p in d)
               for d in FAMILY}
    theta = y[5]*center(m, 5)/(1-optional[5])
    for d in BASES:
        extended = (d[0], *sorted((5, *d[1:])))
        if extended in weights:
            assert weights[extended] == -theta*weights[d]
        else:
            assert len(d) == 3 and theta*weights[d] != 0
    assert weights[(q,)] < 0
    return a, m, a0, weights, theta


def family_pair(left, right, coprime):
    wl, wr = left[3], right[3]
    direct = sum(wl[d]*wr[e] for d in FAMILY for e in FAMILY
                 if d[0] != e[0] and (not coprime or gcd(prod(d), prod(e)) == 1))
    regrouped = F(0)
    for d in BASES:
        x = left[4] if len(d) < 3 else 0
        for e in BASES:
            if d[0] == e[0] or (coprime and gcd(prod(d), prod(e)) != 1):
                continue
            y = right[4] if len(e) < 3 else 0
            factor = 1-x-y+(0 if coprime else x*y)
            if left[1] % 5 != right[1] % 5:
                assert F(5, 7) <= factor <= F(15, 7)
            elif left[1] % 5 == 1:
                assert (F(3, 7) if coprime else F(25, 49)) <= factor <= 1
            else:
                assert 1 <= factor <= (F(23, 7) if coprime else F(225, 49))
            regrouped += wl[d]*wr[e]*factor
    assert direct == regrouped
    return regrouped


def overlap(u, v, i, j):
    return max(F(0), min(v, i[1], j[1])-max(u, i[1]-H, j[1]-H, i[2]+H, j[2]+H))


def expected_cell(i, j):
    if i[1] % 5 == j[1] % 5:
        return (F(3, 7), F(25, 49)) if i[1] % 5 == 1 else (F(23, 7), F(225, 49))
    return F(13, 7), F(75, 49)


def fixture(phase):
    xs = [physical_row(phase, r, 29, X//2+H*k//1000)
          for r in (1, 3) for k in (0, 1)]
    ys = [physical_row(phase, r, 37, X//2+H*k//1000)
          for r in (1, 3) for k in (479, 480)]
    assert len({i[0] for i in xs+ys}) == 8
    if phase == 73:
        u = X//2-F(H, 3)+F(1, 7)
        v = u+DELTA
    else:
        v = X//2-F(H, 8)+F(1, 11)
        u = v-DELTA
    assert F(X, 3) < u < v < X
    totals = defaultdict(lambda: [F(0), F(0), F(0)])
    for i in xs:
        for j in ys:
            distance = abs(i[1]-j[1])
            assert F(H, 4) < distance < F(H, 2)
            length = overlap(u, v, i, j)
            assert F(0) < length < H-distance
            for coprime in (False, True):
                family_pair(i, j, coprime)
            wi, wj = i[3], j[3]
            base = wi[(29,)]*wj[(37,)]
            only_left = wi[(29, 5)]*wj[(37,)]
            only_right = wi[(29,)]*wj[(37, 5)]
            both = wi[(29, 5)]*wj[(37, 5)]
            cop, all_labels = expected_cell(i, j)
            assert base > 0
            assert base+only_left+only_right == cop*base
            assert base+only_left+only_right+both == all_labels*base
            key = 'mixed' if i[1] % 5 != j[1] % 5 else ('hit' if i[1] % 5 == 1 else 'miss')
            for t, w in enumerate((base, cop*base, all_labels*base)):
                totals[key][t] += length*w/(v-u)
    assert all(totals[key][0] > 0 for key in ('mixed', 'hit', 'miss'))
    mixed = totals['mixed']
    assert mixed[1] == F(13, 7)*mixed[0]
    for key, factor in (('hit', F(4, 49)), ('miss', F(64, 49))):
        s = totals[key]
        assert s[2]-s[1] == factor*s[0]
    print(f'phase {phase}: full and coprime label sums agree; cap, mixed and equal-residue controls passed')


fixture(73)
fixture(181)
print('PASS: independent phase centering and actual clipped high-top cell corrections')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: full and coprime label sums agree; cap, mixed and equal-residue controls passed
phase 181: full and coprime label sums agree; cap, mixed and equal-residue controls passed
PASS: independent phase centering and actual clipped high-top cell corrections
~~~
