# Signed cancellation in a sector of the gap-24 middle band

Take the precise setup of [#3113, exact head 3228d51382f0d1e7d4722868ac775edf40dff9b3](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3), including either original phase \(73,181\bmod216\), both frequency signs, \(J=[U,V]\subset[X/3,X]\) of length \(\Delta\ge GX^{17/20}\), \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), and \(L=1+\log X\). The denominator family has one split anchor \(q\in[X^b,2X^b)\) with \(0<b<\beta<1/87\), and bounded occupancy in a fixed number of later bins below \(L^\eta\). Thus \(\#\{D\}\) and \(D\) are at most \(X^{b+o(1)}\). Use the sharp overlap in the reduction from the smoothed variance and its already proved \(O(H^2/(L^4G))\) error. The pinned #3113 proof SHA-256 is `088b8733bbb88ae0a72a6e080fd94a1b422cfe1b1a03088d61971e981b9cfad2`.

For an address \(i\), write \(m_i\) for the norm, \(\rho_i\) for its row, \(A_i\) for the top norm squared in the determinant chart, and \(a_{0,i}\) for the bulk threshold. Keep
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad
 a_D(i)=b_{\rho_i,D}
      \prod_{p\mid D}\bigl(\mathbf1_{p\mid m_i(m_i+24)}-R_p(A_i)/p\bigr),
 \qquad b_{\rho,D}=y(D)P_D(A_\rho).
\]
The coefficient here is the actual signed Brun extraction from [#3099](https://github.com/Samsen879/a303656/commit/90f3e59a754a63cb30f8ba5b6c45889c35ba321b), with the original optional variables. These definitions retain the upper included physical atom \(Z=m_i-H\) and the lower excluded one \(Z=m_i\), subject to the bulk cutoff.

**Result.** In the signed distinct-row overlap sum of #3113, the sector \(\min(A_i,A_j)\le X^{1/4}\) has a uniform saving \(O(X^{-1/40})\) relative to its denominator-labelled absolute overlap mass. Its signed size is \(O(H X^{1/4+b+o(1)}/L^3)\). The saving holds separately for each fixed outer address, inner row of this size, and inner denominator. It uses the actual separation \(B<|m_i-m_j|<H-B\) and the exact clipped overlap. A second removable sector is the labelled contribution where both denominators have the same anchor. Its absolute bound is \(O(H^2/(X^b L^3))\). Shared later primes above any growing cutoff can also be removed by an absolute estimate given below. After these removals, the possible leading contribution has both top norms above \(X^{1/4}\) and distinct anchors. The full \(O(H^2/L^4)\) bound is inherited from #3113.

## Conditional pairing over the true norm separation

Fix an outer address \(i\) and a different inner row \(\sigma\) of top norm \(A\). On that row write \(m(j)=a_0+A(x+j)^2\) and set \(h_D(j)\) to the product in \(a_D(j)\) with the indicator of the actual phase included. At each fixed \(D\), the row factor \(b_{\sigma,D}\) is constant in \(j\). The phase has period \(108\), since the integer quadratic satisfies \(m(j+108)\equiv m(j)\pmod{216}\). Let \(M_\alpha\) be its number of phase residues modulo \(108\). The centered product on this phase has period \(P=108D\). Its sum over a full period is exactly zero by CRT. Its absolute sum over that period is exactly
\[
 C_{\alpha,D}
 =M_\alpha\prod_{p\mid D}2R_p(A)\bigl(1-R_p(A)/p\bigr).
 \tag{2}
\]
The \(p\)-factor follows by summing the two absolute values on the \(R_p(A)\) hit residues and the other \(p-R_p(A)\) residues. The genuine count satisfies \(2\le R_p(A)\le4<p\) for eligible split primes, as in #3106. Thus \(C_{\alpha,D}\asymp1\) with fixed-rank constants whenever \(M_\alpha>0\). If \(M_\alpha=0\) the whole row contribution is zero. In any consecutive integer interval the centered signed sum is bounded by \(C_{\alpha,D}\), by removing complete periods and bounding the final remainder. This works for every choice of the real endpoints of that interval.

Let \(\mathcal B_i=\{m:B<|m-m_i|<H-B\}\) and \(I=I_i\cap[a_0+H,\infty)\). Conditional on the outer address, the actual signed inner sum is
\[
 S(i,\sigma,D)
 =b_{\sigma,D}\int_I
    \sum_{\substack{j\\ m(j)\in (Z,Z+H]\cap\mathcal B_i}} h_D(j)\,dZ.
 \tag{3}
\]
This is Fubini for the overlap \(|I_i\cap I_j|\) with both bulk cutoffs and the actual real \(J\). For any such \(Z\) the intersection in norm space has at most two intervals. The two monotone branches of the actual determinant quadratic pull it back to at most four integer intervals, with the specified open and closed endpoints. The complete periods cancel within each interval. Consequently
\[
 |S(i,\sigma,D)|\ll |b_{\sigma,D}|\,C_{\alpha,D}\,|I|.
 \tag{4}
\]
This bound also works for a fixed finite union of separation bands with the corresponding interval-count factor.

The comparison with absolute mass uses the same clipped supports. For \(Z\in I\), the norm \(m_i\) lies in \((Z,Z+H]\). At least one side of this window relative to \(m_i\) has length at least \(H/2\). Intersecting that side with \(\mathcal B_i\) leaves length at least \(H/2-2B\), hence \(\gg H\). If \(A\le X^a\) for any fixed \(a<1/3-2b\), then \(a_0\ll X^a\). For norms at the selected levels, the positive inverse branch of the quadratic has derivative \(1/(2\sqrt{A(m-a_0)})\asymp1/\sqrt{AX}\). Its interval therefore contains \(\gg H/(D\sqrt{AX})\) complete periods of length \(108D\), uniformly in the real start. The quotient tends to infinity on this sector. Integrating in \(Z\) and using (2) proves that the actual absolute counterpart of (3) is at least a constant times
\[
 |b_{\sigma,D}|\,C_{\alpha,D}\,|I|\frac{H}{D\sqrt{AX}}.
\]
Zero coefficients and empty supports require no division. In every other case the ratio of the signed bound to this same absolute mass is \(O(D\sqrt{AX}/H)\), a power saving. With \(A\le X^{1/4}\) it is \(O(X^{-1/40})\), since \(1/24-1/87>1/40\). This comparison is conditional on the exact outer support and uses no first-moment approximation. In particular it applies even if the outer address is clipped by a physical endpoint or its own bulk threshold.

The low-top sector contains a growing family in either phase. For \(g=1\), any positive primitive top \((s,t)\equiv(11,8)\pmod{216}\) permits a bottom origin \((2,2)\pmod{216}\) with determinant six. To see this, solve \(sB-tC=(6-2(s-t))/216\) and use bottom \((2+216C,2+216B)\). The shifts \(46,100\) have the two prescribed phase residues. In an annulus \(R/2\le s^2+t^2\le R\) there are \(\gg R\) such tops as \(R\to\infty\). Primitive lattice counting by Möbius inversion gives the positive annular area factor times \(\prod_{p\nmid216}(1-p^{-2})\), with error \(O(\sqrt R\log R)\). The phase condition therefore allows rows through the full claimed scale.

## Aggregation and the role of the conductor

From #3113 and its use of the #3106 graded-affine positive count, the averaged absolute outer expansion satisfies
\[
 \frac1\Delta\sum_i\sum_{D'} |a_{D'}(i)|\,|I_i|\ll H/L^2.
\]
On low tops \(\sum_{A\le R}W_g(A)\ll R\) for \(R=X^{1/4}\), by the same positive top-envelope lattice count. The actual row coefficient obeys \(|b_{\sigma,D}|\ll W_g(A)/L\). Summing (4) over the inner row and denominator gives \(O(RX^{b+o(1)}/L)\) per unit \(|I_i|\). Multiplying by the outer bound proves the asserted signed size. To cover the union where either top is low, split by which one is low and swap the two addresses in the part where only the first is low. This keeps both orders and avoids duplicate terms. The conditional absolute comparison also sums by the triangle inequality, with the original denominator labels retained.

For the shared-anchor sector, let \(\mathcal M_q=\sum_{D:\,\mathrm{anchor}(D)=q}1/D\ll1/q\) by the fixed later-bin reciprocal masses. The positive survivor-pair estimate of #3113 gives \(O(H^2\mathcal M_q^2/L^2)\) on the full middle band. Explicitly, the overlap cost is at most \(H\), the first weighted local count in \([U-H,V+2H]\) is \(O(\Delta/r)\), and the second unweighted count within distance \(H\) of its true norm is \(O(H/r')\). The inequality \(2W_g(A_i)W_g(A_j)\le W_g(A_i)^2+W_g(A_j)^2\) permits that assignment to either address. Summing the projected factors \(rr'/(L^2DD')\) gives the estimate. Then \(\sum_q \mathcal M_q^2\ll \sum_q q^{-2}\ll X^{-b}/L\). This removal uses absolute mass. It can be applied after removing the low-top sector, without accounting for any pair twice.

More generally the labelled sector with a shared later prime \(p\ge Y\), \(Y\ge2\), has absolute bound \(O(H^2/(Y L^4))\). Indeed \(\sum_{D:p\mid D}1/D\ll 1/(pL)\), by the anchor reciprocal sum and the uniformly bounded masses in the occupied later bins. Apply the same positive pair bound and sum squares in \(p\), using \(\sum_{n\ge Y}n^{-2}=O(1/Y)\). This is a positive union bound over the actual common primes and remains valid after imposing distinct anchors and two large tops. If all selected later bins lie above a growing \(Y\), the possible leading sector can thus be restricted to coprime denominators. In the general #3113 family it may still contain small shared later primes.

The conditional period argument needs many genuine shifts. Its sufficient parameter is \(H/(D\sqrt{AX})\) on low tops, and it does not give a saving when both tops are large and the shorter inverse intervals fail this test. No little-\(o(H^2/L^4)\) estimate for the entire signed middle band follows.

## Offline replay

The command below extracts the Python block for an offline replay. The replay keeps the complete signed optional extraction at \(v=337\), distinct anchors \(29,37\), two primitive determinant rows, and the true half-open physical cuts for both phases. It computes the enormous shift sums by progression formulas rather than sampling. The tested strict band \(H/4<|m_i-m_j|<3H/4\) is contained in the real original middle band because \(\log\log(337^{96})>4\). The survivor-only comparison drops the centered factors and has no comparable cancellation.

~~~python
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H, DELTA = V**96, V**64, V**84
INNER, OUTER = (5, 29), (13, 37)
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    k = 0
    while p**(2**(k+1)) <= V:
        k += 1
    BINS[k].append(p)


def quadratic(z):
    s, t = 11+216*z, 8+216*z
    assert gcd(s, t) == 1 and 2*(s-t) == 6
    a = s*s+t*t
    return a, 4*(s+t), a-4


def norm(row, j):
    a, c, e = row
    return a*j*j+c*j+e


def roots(row, p):
    return sum(norm(row, j)*(norm(row, j)+24) % p == 0 for j in range(p))


def signed_bruns(row, marks):
    a, _, _ = row
    actual = {p: roots(row, p) for p in PRIMES}
    assert all(actual[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    optional = {p: F((p+1)*actual[p], (2*p-1)*p) for p in PRIMES}
    upper, correction = {}, {}
    for k, primes in BINS.items():
        count = len(set(marks).intersection(primes))
        cap = 13+2*k-count
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p not in marks:
                for j in range(cap, 0, -1):
                    e[j] += optional[p]*e[j-1]
        upper[k] = sum((-1)**(j+count)*e[j] for j in range(cap))
        correction[k] = e[cap]
    exact = prod(upper.values()) - sum(
        correction[k]*prod(value for i, value in upper.items() if i != k)
        for k in BINS
    )
    return exact*prod(F(p+1, 2*p-1) for p in marks)


def planted_outer(j):
    base, step = 0, 1
    for p in OUTER:
        residue = next(z for z in range(p)
                       if norm(quadratic(z), j)*(norm(quadratic(z), j)+24) % p == 0)
        base += step*((residue-base)*pow(step, -1, p) % p)
        step *= p
    low, high = 0, 1
    while norm(quadratic(base+high*step), j) <= X//2:
        high *= 2
    while high-low > 1:
        middle = (low+high)//2
        if norm(quadratic(base+middle*step), j) <= X//2:
            low = middle
        else:
            high = middle
    return quadratic(base+low*step)


def disk_indices(row, cutoff):
    a, c, e = row
    discriminant = 4*a*(cutoff-e)+c*c
    if discriminant < 0:
        return None
    bound = isqrt(discriminant)
    lo = -((bound+c)//(2*a))
    hi = (bound-c)//(2*a)
    return (lo, hi) if lo <= hi else None


def norm_intervals(row, lower, upper):
    outside = disk_indices(row, upper)
    if outside is None or lower > upper:
        return []
    inside = disk_indices(row, lower-1)
    if inside is None:
        return [outside]
    return [(lo, hi) for lo, hi in
            ((outside[0], inside[0]-1), (inside[1]+1, outside[1])) if lo <= hi]


def sum_first(n):
    return n*(n+1)//2


def sum_second(n):
    return n*(n+1)*(2*n+1)//6


def progression_moments(row, lo, hi, residue, period):
    a, c, _ = row
    first = -((residue-lo)//period)
    last = (hi-residue)//period
    if first > last:
        return 0, 0
    count = last-first+1
    total = (a*period*period)*(sum_second(last)-sum_second(first-1))
    total += (2*a*residue+c)*period*(sum_first(last)-sum_first(first-1))
    return count, total+count*norm(row, residue)


def overlap_sums(row, phase, m0, left, right, height, quarter):
    d = prod(INNER)
    period = 108*d
    r = {p: roots(row, p) for p in INNER}
    weights = []
    for j in range(period):
        m = norm(row, j)
        if m % 216 != phase:
            continue
        hit = {p: int(m*(m+24) % p == 0) for p in INNER}
        signed = prod(p*hit[p]-r[p] for p in INNER)
        weights.append((j, signed, abs(signed), d*prod(hit.values())))
    phase_count = sum(norm(row, j) % 216 == phase for j in range(108))
    assert sum(w for _, w, _, _ in weights) == 0
    assert sum(w for _, _, w, _ in weights) == phase_count*prod(
        2*r[p]*(p-r[p]) for p in INNER)
    totals = [F(0), F(0), F(0)]
    bands = ((m0-3*quarter, m0-quarter), (m0+quarter, m0+3*quarter))
    for lower, upper in bands:
        for knot, sign in ((left, 1), (right, -1), (left+height, -1), (right+height, 1)):
            start, stop = floor(max(lower, knot))+1, ceil(upper)-1
            for lo, hi in norm_intervals(row, start, stop):
                for residue, *multipliers in weights:
                    count, m_sum = progression_moments(row, lo, hi, residue, period)
                    val = sign*(m_sum-count*knot)
                    for k, multiplier in enumerate(multipliers):
                        totals[k] += multiplier*val
    return tuple(total/d for total in totals)


def check_primitive_atoms(z, row, j):
    s, t = 11+216*z, 8+216*z
    c, b = 2+j*s, 2+j*t
    a, _, _ = row
    m = norm(row, j)
    a0 = a+F(36, a)-12
    displacement = F((s*c+t*b)**2, a)
    assert s*b-t*c == 6 and m == (s-b)**2+(t+c)**2
    assert m+24 == (s+b)**2+(t-c)**2 and displacement == m-a0
    def sharp(start):
        return int(displacement <= start+H-a0)-int(displacement <= start-a0)
    assert a0+H < m-H
    assert sharp(m-H) == 1 and sharp(m) == 0


def check_phase(phase):
    j_outer = {73: 46, 181: 100}[phase]
    outer = planted_outer(j_outer)
    m0 = norm(outer, j_outer)
    assert m0 % 216 == phase
    assert all(m0*(m0+24) % p == 0 for p in OUTER)
    outer_weight = signed_bruns(outer, OUTER)*prod(
        1-F(roots(outer, p), p) for p in OUTER)
    assert outer_weight > 0
    if phase == 73:
        u = m0-F(H, 3)+F(1, 7)
        v = u+DELTA
        left, right = u, m0
    else:
        v = m0-F(H, 4)+F(1, 11)
        u = v-DELTA
        left, right = m0-H, v
    assert F(X, 3) < u < v < X
    outer_a0 = outer[0]+F(36, outer[0])-12
    assert outer_a0+H <= left == max(u, m0-H, outer_a0+H)
    assert right == min(v, m0) and 0 < right-left < H

    z = V**12//432
    inner = quadratic(z)
    assert inner[0] < V**24 and inner[0] != outer[0]
    assert inner[0]+F(36, inner[0])-12+H < u
    direction = 1 if phase == 73 else -1
    candidate = disk_indices(inner, m0+direction*(H//2))[1]
    j_inner = next(j for j in range(candidate, candidate+108) if norm(inner, j) % 216 == phase)
    m_inner = norm(inner, j_inner)
    assert F(H, 4) < abs(m_inner-m0) < F(3*H, 4)
    assert max(left, m_inner-H) < min(right, m_inner)
    check_primitive_atoms(z, inner, j_inner)

    signed, absolute, positive = overlap_sums(inner, phase, m0, left, right, H, F(H, 4))
    weight = outer_weight*signed_bruns(inner, INNER)
    assert weight != 0 and 0 < absolute
    assert 0 < 10**6*abs(weight*signed) < abs(weight)*absolute
    assert 8*abs(weight)*positive >= abs(weight)*absolute
    print(f'phase {phase}: exact clipped band, signed/absolute < 1e-6, survivor-only >= 1/8')


def check_short_direct(phase):
    row = quadratic(0)
    m0 = norm(row, {73: 46, 181: 100}[phase])
    height, quarter = 5000, 1250
    left, right = m0-F(4*height, 7), m0-F(height, 5)
    fast = overlap_sums(row, phase, m0, left, right, height, quarter)
    direct = [F(0), F(0), F(0)]
    lo, hi = disk_indices(row, m0+3*quarter)
    for j in range(lo, hi+1):
        m = norm(row, j)
        if m % 216 != phase or not quarter < abs(m-m0) < 3*quarter:
            continue
        amount = max(F(0), min(right, m)-max(left, m-height))
        hit = int(m*(m+24) % 5 == 0), int(m*(m+24) % 29 == 0)
        weight = prod(value-F(roots(row, p), p) for value, p in zip(hit, INNER))
        direct[0] += weight*amount
        direct[1] += abs(weight)*amount
        direct[2] += prod(hit)*amount
    assert fast == tuple(direct)


for phase in (73, 181):
    check_short_direct(phase)
    check_phase(phase)
assert F(1, 24)-F(1, 87) > F(1, 40)
print('PASS: true norm separation, full Brun coefficients and labelled conditional overlap')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~
