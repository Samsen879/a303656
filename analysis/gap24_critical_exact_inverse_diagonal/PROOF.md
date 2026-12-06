# Peeling the exact inverse-frequency diagonal at the critical gap-24 window

Use the native \(F_3\) sector and critical residual covariance from [#3145, exact head 879ae7b229c4e38abbaaadb4b91383475042ea5d](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d). Its proof SHA-256 is `083712148c1d25c378e3f1a51af275ddfbf863131ea4f90a26cf0eb33f48f3cd`. Keep \(g=1\), the native primitive positive top \((Q,u)\), \(0<u<Q\), \(X/10^6\le A=Q^2+u^2\le X/1000\), \((Q,u)\equiv(11,8)\bmod216\) and \((Q,u)\equiv(4,1)\bmod5\). Keep each actual phase \(73,181\bmod216\) separately, the norm residue \(m=3\bmod5\), the true labelled anchor \(q\mid m(m+24)\) in a split dyad \([X^b,2X^b)\), and the exact hit coefficient \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\). Nothing is frozen in \(P_q\). Write \(H=CX^{2/3}\), \(G=\log\log X\), \(L=1+\log X\), and take a real start interval \(J\subset[X/3,X]\) of length \(\Delta\ge GX^{17/20}\). The critical count uses the original bulk and \(Z<m\le Z+H\).

Let \(F_{Q,q}\) be the sharp native mass and \(\Lambda_{Q,q}\) its actual continuous disk mass, with residual \(R_{Q,q}=F_{Q,q}-\Lambda_{Q,q}\). Retain the pair domain of #3145 after its exclusions: \(q\ne q'\), \(\gcd(qq',QQ')=1\), \(|Q-Q'|>X^{1/6-\eta}\), and \(d=\gcd(Q,Q')\le D=X^{1/6+\delta}\), where \(0<\eta<1/6\) and \(0<\delta<1/6-2b\) are fixed.

**Result.** There is an exact residue projection of each real endpoint count that contains every opposite globally normalized pivot-inverse frequency, even with nonzero private anchor frequencies. On the stated pair domain all terms with this projection on at least one side can be removed, with an absolute covariance-sum allowance
\[
 O\!\left(\frac{H X^{1/2+b}\log(2D)+D X^{1+2b}}{L^4}\right)
    = o(H^2/L^4).
 \tag{1}
\]
The remaining factor on each side has zero conditional mean over the unshared pivot residues with its actual anchor digit fixed. Local resonances at a shared prime can still occur when the two full pivot frequencies are not opposite. A native control below realizes this distinction and an actual nonzero complementary row correlation. The critical sum over all complementary pivot factors remains open.

## Exact finite projection with the anchor digit kept

At an actual primitive top \((Q,u)\), write \(z,w\) for the bottom coordinates, so \(Qw-uz=6\). The top \(Q\) is a unit modulo \(1080\). The phase and \(m=3\bmod5\) select a bounded list of actual marks \(z_0\bmod e_0\), \(e_0=1080\), since \(w=(6+uz)/Q\) modulo \(1080\). Write \(z=z_0+e_0 z'\). Each distinct allowed root \(z\bmod q\) of the actual anchor gate then specifies one inverse class \(\zeta\bmod M\), \(M=qQ\), of \(z'\). Its \(Q\)-digit is
\[
 \zeta\equiv \gamma\,\bar u-z_0/e_0\bmod Q,\qquad \gamma=-6/e_0\bmod Q.
\]
All divisions modulo \(Q\) are by units in the retained domain. The \(q\)-digit is the genuine marked root and can be arbitrary within those actual roots. The bounded number of marks and at most four distinct root classes allow constants uniform in \(Q,q,u\).

Let \(\mathcal I_Z\) be the one or two intervals of real \(z'\) defined by the true difference of closed disks at \(Z+H\) and \(Z\). Keep its exact included and excluded endpoints. The bulk cutoff in this sector is automatic on \(J\). Define the exact residue count and length by
\[
 D_Z(r)=\#\{z'\in\mathcal I_Z\cap\mathbb Z:z'\equiv r\bmod M\},
 \qquad \ell_Z=|\mathcal I_Z|.
\]
Thus this mark contributes \(w_q(A) D_Z(\zeta)\) to the sharp mass and \(w_q(A)\ell_Z/M\) to the continuous part. For \(d\mid Q\), project onto the residue modulo \(q d\) by averaging over the other \(Q/d\) lifts:
\[
 {\cal P}_d D_Z(\zeta)
 =\frac{d}{Q}\sum_{\substack{r\bmod M\\ r=\zeta\bmod qd}}D_Z(r)
 =\frac{d}{Q}\#\{z'\in\mathcal I_Z\cap\mathbb Z:z'\equiv\zeta\bmod qd\}.
 \tag{2}
\]
In particular
\[
 |{\cal P}_d D_Z(\zeta)-\ell_Z/M|\ll d/Q
\]
by endpoint rounding on at most two intervals. No smoothing or large-height Fourier truncation is needed for this projection.

In the exact finite Fourier expansion in \(r\bmod M\), (2) keeps exactly \(h\) with \(Q/d\mid h\), including \(h=0\). The \(Q\)-component of the inverse frequency for a general \(h\) is \(h\bar q\gamma\bmod Q\), normalized by \(Q\). Because \(\bar q\gamma\) is a unit, its reduced denominator divides \(d\) precisely when \(Q/d\mid h\). If two full pivot-inverse frequencies are opposite modulo one, their common reduced denominator divides \(\gcd(Q,Q')\). Both are therefore in this projection. In particular the pure shared modes \(h=M a/d,\ h'=-M'a/d\) are removed, and the projection also pays such pivot diagonals when the two private anchor frequencies are nonzero. A congruence between their restrictions modulo only one prime of \(d\) is a weaker condition.

For each \(d\) let \(U^{(d)}_{Q,q}\) be the sum over true marks and tops of \(w_q(A)({\cal P}_d D_Z-\ell_Z/M)\), and let \(C^{(d)}_{Q,q}=R_{Q,q}-U^{(d)}_{Q,q}\). The latter is the exact original mass minus its projected counts, not a new weighted count. Before inserting the actual inverse classes, each component has zero average in \(r\) on every class modulo \(qd\). Its evaluation at the true \(r=\zeta\) uses the original full marked weights.

## Critical absolute allowance after summing the anchors

At each fixed pivot \(\sum_u W_g(Q^2+u^2)\ll\sqrt X\) by the fixed-pivot bound in #3145, \(Q\asymp\sqrt X\), and \(w_q\ll W_g/L\) by the true marked product estimate of [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd). Equation (2) gives
\[
 \sup_{Z\in J}|U^{(d)}_{Q,q}(Z)|\ll d/L,\qquad
 \sum_{Q:\,d\mid Q}\sum_q \sup_Z |U^{(d)}_{Q,q}(Z)|
 \ll \frac{X^{1/2+b}}{L^2}.
 \tag{3}
\]
The second bound uses \(O(\sqrt X/d)\) pivots and \(O(X^b/L)\) anchors. The true averaged positive mass bound of #3145 is
\[
 \mathbb E_J\sum_{Q:\,d\mid Q}\sum_q |R_{Q,q}|
 \le \mathbb E_J(F_d+\Lambda_d)\ll H/(dL^2).
 \tag{4}
\]
There is no change in the asserted start range of that bound.

For each \(d\), overcount the absolute covariance terms after imposing \(d=\gcd(Q,Q')\) by all pairs of pivots divisible by \(d\). For one projected side and one original residual side use (3) and (4). The product of means and the mean of the product are each \(O(HX^{1/2+b}/(dL^4))\). For two projected sides the bound is \(O(X^{1+2b}/L^4)\). Use the exact identity
\[
 \operatorname{Cov}(R,R')-\operatorname{Cov}(C^{(d)},C'^{(d)})
 =\operatorname{Cov}(U^{(d)},R')+\operatorname{Cov}(R,U'^{(d)})
       -\operatorname{Cov}(U^{(d)},U'^{(d)})
\]
for each pair. Summing \(d\le D\) proves (1); \(b<1/87\) and \(\delta<1/6-2b\) give the two power savings. In particular, after the earlier exclusions, the same critical variance equals the actual continuous drift variance plus the ordered sum of \(\operatorname{Cov}_J(C^{(d)}_{Q,q},C^{(d)}_{Q',q'})\), with error \(o(H^2/L^4)\). This assertion includes the case \(d=1\), where the projection removes all anchor-only frequencies and the zero rounding term.

## Local resonance and a surviving native row-pair control

Let \(p=13\) divide each pivot exactly once and be different from both anchors. Write \(M_1=qQ\), \(M_2=q'Q'\), and \(k_i=M_i/p\). Choose small positive \(h\equiv k_1\bmod p\), \(h'\equiv-k_2\bmod p\) in \([1,p-1]\). At the shared digit \(u=u'\bmod p\) the inverse phases in the two \(p\)-components are opposite, because their \(p\)-coefficients are \(\gamma h\overline{k_1}\) and \(\gamma h'\overline{k_2}\). The joint local trace over equal unit digits is \(p-1\), after removing the fixed digit phases. With the same sign the local trace is instead \(-1\). Neither small frequency belongs to the removed projection when \(Q/d,Q'/d>p\). Thus a resonance in a shared prime alone need not lie in the exact inverse diagonal just paid.

For native realizability use \((Q,u)=(11+216k,8+216k)\), bottom origin \((2,2)\), \(k=3\bmod5\), and shifts \(370,100\) in phases \(73,181\), respectively. Force \(Q=p\bmod p^2\) on both sides. For distinct large eligible anchors, impose the true hit on its own side and avoid both anchor divisibilities of each pivot. These conditions are soluble by CRT as in #3145: for the fixed shift the norm quadratic has split nonzero discriminant at the growing anchor, and at most one of its roots has \(Q=0\). The stride \(5p^2qq'\) gives norm mesh \(O(X^{1/2+2b})=o(H)\) for fixed \(p\). Place the two actual norms near \(X/2\) and \(X/2+H/2\). Then the shared digit is \(u=u'=-3\bmod p\), \(Q'-Q\asymp H/\sqrt X\), and \(d=\gcd(Q,Q')\ll H/\sqrt X\). Both nonpure frequencies above really survive. Replacing the right congruence by \(Q'=1\bmod p^2\) gives a native control with no shared \(p\)-digit.

Take any allowed real start length \(\Delta\le c_0X\) for sufficiently small fixed \(c_0\), and center \(J\) between the two norms. In each selected row the only true phase address contributing to the sharp window over \(J\) is its designated shift. Indeed the opposite shift has a different phase, and the other norm levels have distance \(\gg X\), with constants depending on the fixed shift. This window is in the true bulk. The unprojected row profile is \(w_i\mathbf1_{[m_i-H,m_i)}\). The projected count of that row is bounded on all \(J\) by
\[
 O\left(w_i\left(\frac{H}{q_i X}+\frac{d}{Q_i}\right)\right)
   =O\left(w_i\frac{H}{X}\right)
\]
by (2) and the actual widths of the bottom-coordinate strips. Subtracting it on both sides changes the row covariance by at most
\[
 O\left(w_1w_2\left[
   \frac{H}{\Delta}\frac{H}{X}+\frac{H^2}{X^2}\right]\right)
 =o(w_1w_2H/\Delta).
\]
The complementary row covariance thus remains positive, of order \(w_1w_2H/\Delta\), since the actual norm difference is \((1/2+o(1))H\). This is an overlap control on distinct native rows with actual anchors and endpoint atoms. It is not a lower bound on pivot-aggregated complementary covariance. That remaining signed average, including local-only resonances and nonresonant pairs, is still needed at the critical scale.

## Offline control

The embedded replay checks the exact finite residue projection on an interval with endpoint atoms, and checks native phase \(73\) and \(181\), residue \(3\), distinct anchors \(29,37\), shared \(13\) exactly once and a nonshared control. It computes the true and projected row counts at a real overlap endpoint with the actual \(1080q\) marks. Both the opposite common character and the surviving local-only resonance are checked without a floating point exponential.

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H, DELTA = V**96, V**64, V**84
P, Q1, Q2, E0 = 13, 29, 37, 1080
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, t = top(k)
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def crt(a, step, z, modulus):
    return a+step*((z-a)*pow(step, -1, modulus) % modulus)


def choose(j, q, other, target, shared=True):
    k, stride = 3, 5
    at_p = next(r for r in range(P*P) if top(r)[0] % (P*P) == (P if shared else 1))
    at_q = next(r for r in range(q) if norm(r, j) % q == 0 and top(r)[0] % q)
    for residue, modulus in ((at_p, P*P), (at_q, q), (0, other)):
        k, stride = crt(k, stride, residue, modulus), stride*modulus
    lo, hi = 0, 1
    assert norm(k, j) <= target
    while norm(k+hi*stride, j) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if norm(k+mid*stride, j) <= target:
            lo = mid
        else:
            hi = mid
    return k+lo*stride


def anchor_weight(k, j, q):
    a = sum(v*v for v in top(k))
    roots = {p: sum(norm(k, u)*(norm(k, u)+24) % p == 0 for u in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p], p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap, 0, -1):
                    e[r] += variables[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k, u in upper.items() if k != i)
        for i, value in correction.items()
    )
    assert brun < 0 and norm(k, j) % q == 0
    return -y[q]*brun*(1-F(roots[q], q))


def address(phase, j, k, q, shared=True):
    s, t = top(k)
    z, w = 2+j*s, 2+j*t
    a, m = s*s+t*t, norm(k, j)
    assert s*w-t*z == 6 and gcd(s, t) == 1
    assert gcd(s, Q1*Q2) == 1 and s % (P*P) == (P if shared else 1) and gcd(s, E0) == 1
    assert (m % 216, m % 5, m % q) == (phase, 3, 0)
    assert F(X, 10**6) <= a <= F(X, 1000)
    assert m == (s-w)**2+(t+z)**2
    assert m+24 == (s+w)**2+(t-z)**2
    return s, t, m, F(a)+F(36, a)-12, anchor_weight(k, j, q)


def count_interval(lo, hi, residue, modulus):
    return max(0, (hi-residue)//modulus-(lo-1-residue)//modulus)


def disk_bounds(s, t, endpoint):
    a = s*s+t*t
    radius2 = s*s*(a*(endpoint+12-a)-36)
    if radius2 < 0:
        return 1, 0
    radius = isqrt(floor(radius2))
    return ceil(F(-radius-6*t, a)), floor(F(radius-6*t, a))


def row_counts(row, phase, q, d, start):
    s, t, *_ = row
    a, modulus = s*s+t*t, q*s
    q_roots = []
    for z in range(q):
        w = (6+t*z)*pow(s, -1, q) % q
        m = a+z*z+w*w-12
        if m*(m+24) % q == 0:
            q_roots.append(z)
    total, projected, marks = 0, 0, 0
    for z0 in range(E0):
        w0 = (6+t*z0)*pow(s, -1, E0) % E0
        m0 = a+z0*z0+w0*w0-12
        if (m0 % 216, m0 % 5) != (phase, 3):
            continue
        root_s = (-6*pow(t, -1, s)-z0)*pow(E0, -1, s) % s
        for zq in q_roots:
            root_q = (zq-z0)*pow(E0, -1, q) % q
            zeta = crt(root_s, s, root_q, q)
            marks += 1
            for y, sign in ((start+H, 1), (start, -1)):
                lo, hi = disk_bounds(s, t, y)
                if lo <= hi:
                    lo, hi = ceil(F(lo-z0, E0)), floor(F(hi-z0, E0))
                    total += sign*count_interval(lo, hi, zeta, modulus)
                    projected += sign*count_interval(lo, hi, zeta, q*d)
    return total, F(d*projected, s), marks


def replay_projection_identity():
    m, qd = 156, 39
    # A lower closed disk boundary is excluded here and an upper one included.
    interval = [n for n in range(-30, 118) if F(-17, 2) < n <= 71]
    for zeta in range(m):
        actual = F(sum(sum(n % m == r for n in interval)
                       for r in range(zeta % qd, m, qd)), m//qd)
        projected = F(qd, m)*sum(n % qd == zeta % qd for n in interval)
        assert actual == projected


def fixture(phase):
    j = {73: 370, 181: 100}[phase]
    left = address(phase, j, choose(j, Q1, Q2, X//2), Q1)
    right = address(phase, j, choose(j, Q2, Q1, left[2]+H//2), Q2)
    q1, q2 = left[0], right[0]
    d = gcd(q1, q2)
    assert d % P == 0 and d % (P*P) != 0
    assert F(49, 100)*H < right[2]-left[2] <= F(1, 2)*H
    assert F(H*H, 10**12) < (q2-q1)**2*X < H*H
    u = F(left[2])-F(DELTA, 2)+F(1, 13)
    v = u+DELTA
    assert F(X, 3) < u < v < X

    overlap_start = right[2]-H
    projections = []
    for row, q in ((left, Q1), (right, Q2)):
        s, t, m, a0, weight = row
        assert a0+H < u < m-H < m < v and weight > 0
        assert row_counts(row, phase, q, d, m-H)[0] == 1
        assert row_counts(row, phase, q, d, m)[0] == 0
        actual, projected, marks = row_counts(row, phase, q, d, overlap_start)
        assert actual == 1 and 0 <= projected < F(1, 1000)
        # Bound the projected row mass uniformly on J by the strip length.
        eps = marks*(F(4*H, E0*q*s*isqrt(X))+F(2*d, s))
        assert projected <= eps
        projections.append(eps)
    gap = right[2]-left[2]
    pure_pair = F(H-gap, v-u)-F(H*H, (v-u)**2)
    eps1, eps2 = projections
    error = 2*(F(H, v-u)*(eps1+eps2)+eps1*eps2)
    assert pure_pair > error > 0

    m1, m2 = Q1*q1, Q2*q2
    a1, a2 = m1//P, m2//P
    h, hprime = a1 % P, (-a2) % P
    assert h and hprime and h % (q1//d) and hprime % (q2//d)
    gamma = -6*pow(E0, -1, P)
    assert left[1] % P == right[1] % P == -3 % P
    local = gamma*(h*pow(a1,-1,P)*pow(left[1],-1,P)
                   +hprime*pow(a2,-1,P)*pow(right[1],-1,P))
    assert local % P == 0 and (h*m2+hprime*m1) % (m1*m2) != 0
    unshared = address(phase, j, choose(j, Q2, Q1, left[2]+H//2, False), Q2, False)
    control_d = gcd(q1, unshared[0])
    assert control_d % P != 0
    assert F(49, 100)*H < unshared[2]-left[2] <= H//2
    assert row_counts(unshared, phase, Q2, control_d, unshared[2]-H)[0] == 1
    print(f'phase {phase}: true projection atoms, complementary covariance, nonpure shared resonance')


replay_projection_identity()
fixture(73)
fixture(181)
gamma = -6*pow(E0, -1, P)
assert Counter(gamma*pow(u, -1, P) % P for u in range(1, P)) == {
    u: 1 for u in range(1, P)}
assert F(1, 6)-2*F(1, 87)-F(1, 100) > 0
print('PASS: exact common-mode projection and native residual controls')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: true projection atoms, complementary covariance, nonpure shared resonance
phase 181: true projection atoms, complementary covariance, nonpure shared resonance
PASS: exact common-mode projection and native residual controls
~~~
