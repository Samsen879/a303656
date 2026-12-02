# A main-order coprime overlap sector at two large tops

Use the original sharp overlap of [#3113, exact head 3228d51382f0d1e7d4722868ac775edf40dff9b3](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3) after the low-top and shared-anchor reductions of [#3118, exact head 7ba24a8ca6d9dc396f19eade6aebb03e71fb0967](https://github.com/Samsen879/a303656/commit/7ba24a8ca6d9dc396f19eade6aebb03e71fb0967). Keep the phases \(73,181\bmod216\) separately, both frequency signs, \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge GX^{17/20}\), \(G=\log\log X\), \(H=CX^{2/3}\), \(B=H/G\), \(L=1+\log X\), and the split anchor dyad \([X^b,2X^b)\), with \(\beta/2<b<\beta<1/87\). The fixed-rank denominator family must include the original later bin containing \(p=5\). This is an explicit allowed choice for this result. Both the empty selection and the selection of \(5\) in that bin are used. All other later marks in the exhibited subpacket are empty. The #3118 proof SHA-256 is `28c1953b2eb9fd222fc7883d6d540bb968dd3046e3535784e84308e811b934bd`.

For each original address \(i\), use its native row \(\rho_i\), norm \(m_i\), \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\), and the actual signed coefficient
\[
 a_D(i)= y(D)P_D(A_i)\prod_{\ell\mid D}
   \left(\mathbf1_{\ell\mid m_i(m_i+24)}-R_\ell(A_i)/\ell\right),
 \qquad y(d)=\prod_{\ell\mid d}\frac{\ell+1}{2\ell-1}.
\]
The products here use prime divisors \(\ell\); \(P_D\) is the exact original optional Brun extraction.

**Result.** For every such real \(J\) and each phase, there is a specified subpacket of ordered distinct-row overlaps with \(A_i,A_j\asymp X\), distinct anchors \(q\ne q'\) and actual separation \(B<|m_i-m_j|<H-B\). With labels \((q,q')\) its signed contribution \(S_+\) is positive and \(\asymp H^2/L^4\). On precisely the same addresses and cuts, the companion labels \((q,5q')\) give a negative contribution \(S_-\), with
\[
 \frac{2}{7}\,S_+\le -S_-\le \frac{6}{11}\,S_+,
 \qquad S_++S_-\ge \frac{5}{11}\,S_+ .
 \tag{1}
\]
In both cases the two denominators of each pair are coprime. Thus neither sign sector nor this particular two-label grouping is negligible under the actual start average. The theorem concerns these labelled pieces of the signed overlap. The full middle-band sum still has the inherited \(O(H^2/L^4)\) upper bound.

## A positive local supply of true anchor marks on large tops

Take \(g=1\) and positive primitive tops with
\[
 (s,t)\equiv(11,8)\pmod{216},\qquad 0<t<s,\qquad
 X/50000\le A=s^2+t^2\le X/1000 .
\]
There are \(\gg X\) tops in this sector by Möbius inversion on the congruence class. The main lattice area factor is positive, with local product \(\prod_{\ell\nmid216}(1-\ell^{-2})\) and boundary error \(O(\sqrt X\log X)\). For each such top one can choose a bottom origin \((2,2)\bmod216\) with determinant six, since \(sB-tC=(6-2(s-t))/216\) has integer solutions. Shifts \(46\) and \(100\) then realize the actual phases \(73\) and \(181\). For every \(Z\in J\), the row is in the original bulk, since \(a_0=A+36/A-12<X/500\) for large \(X\).

Put \(J_m=(U+2H,V-2H]\), of length \(E=\Delta-4H\asymp\Delta\). For each \(q\) in the anchor dyad, count native addresses on these tops with the selected phase, norm in \(J_m\), and \(5q\mid m(m+24)\). This count is \(\gg E/(5q)\) uniformly. Here are the lower-bound details that are needed beyond a positive upper estimate. Fix the top and its largest pivot \(Q=s\). Write \(x_0=U+2H\), \(x_1=V-2H\). The total bottom-coordinate length of the two disk annuli at those levels is
\[
 w_i=\frac{2Q}{\sqrt A}\bigl(\sqrt{x_1-a_0}-\sqrt{x_0-a_0}\bigr)
       \asymp E/\sqrt X.
\]
CRT gives the genuine phase count modulo \(216\) times \(R_5(A)R_q(A)\) residues on the shift line. The phase count is at least one by the two native shifts above, and the split-prime counts are at least two. Thus the continuous mass per top is \(\gg w_i/(216\cdot5qQ)\). Summing it over the primitive tops gives \(\gg E/(5q)\).

Apply the signed upper/lower count by affine endpoints from [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5) to compare this mass with the actual positive count. In this sector \(x_0-a_0\asymp X\), so even equal angular pieces suffice for the \(O(\sqrt X/K^2)\) affine-boundary width. The radial restriction on the top is an intersection with a bounded union of intervals in the other coordinate at each pivot. Its congruence class has fixed Fourier cost. The strip zero terms are \(O(X/(5qK^2))\). Shared-pivot averaging with the true extra digits gives total completion error \(O_\epsilon(X^{3/4+\epsilon}K(5q))\), also for the strips and both endpoint conventions. Choose \(K=\lceil X^{3/40}\rceil\). These two errors are \(o(E/(5q))\), since \(E\gg GX^{17/20}\), \(q\le2X^b\), and \(3/4+3/40+2/87+1/1024<17/20\). This pays the lower bound on the actual half-open norm cut.

All those addresses satisfy \(I_i=[m_i-H,m_i)\), inside \(J\). Label each one by each actual hit anchor \(q\). Write \(u_{i,q}=|a_q(i)|\) on this pool. The sign and two-sided marked product estimate of [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) give \(a_q(i)<0\) and \(u_{i,q}\gg1/L\). In fact \(P_q\) is negative and bounded below in magnitude by a constant times \(\prod_{\ell\ne q}(1-t_\ell)\), where \(t_\ell=y(\ell)R_\ell(A)/\ell\). Uniformly \(t_\ell\le 2/\ell+O(\ell^{-2})\), \(t_\ell\le8/15\), so the split-prime Mertens lower bound is \(c/L\). The hit factor at \(q\) is bounded below as well. The anchor dyad has reciprocal mass \(\asymp 1/L\), and hence
\[
 \sum_{(i,q)}u_{i,q}\gg \Delta/L^2 .
 \tag{2}
\]

## Turning the local mass into distinct coprime middle-band pairs

Partition \(J_m\) into consecutive half-open norm bins of width \(H/2\) with a possibly shorter last bin. Let \(M_k\) be the total labelled weight \(u_{i,q}\) in bin \(k\). Ordered pairs in one bin overlap for at least \(H/2\). By Cauchy–Schwarz across \(O(\Delta/H)\) bins, their total weighted overlap divided by \(\Delta\) is at least
\[
 \frac{H}{2\Delta}\sum_k M_k^2
 \gg \frac{H^2}{L^4}.
 \tag{3}
\]
This argument uses only the thick local supply in (2). In particular it does not require an equidistribution estimate inside individual bins of width \(H/2\).

Discard pairs with \(|m_i-m_j|\le B\), which cost \(O(HB/L^4)\) by the absolute lower-edge bound of #3113. Discard same-row terms, a power saving by its absolute same-row bound. Discard equal anchors, which cost \(O(H^2/(X^bL^3))\) by the shared-anchor bound of #3118. All three estimates apply to this subset of the denominator-labelled absolute mass. The remaining separations are at most \(H/2<H-B\) for large \(X\). For those pairs the true signed product at \((q,q')\) is \(u_{i,q}u_{j,q'}>0\). Define \(S_+\) as this restricted sum divided by \(\Delta\). Equation (3) and the full absolute pair upper bound used in #3113 give \(S_+\asymp H^2/L^4\).

## Exact matching of the second denominator label

Let \(j_5\) denote the original bin containing \(5\). Its upper endpoint is less than \(25\) by the bin definition, so it has at most three eligible primes and its actual cap is at least thirteen. Its upper polynomial is exactly \(\prod_{\ell\in I_{j_5}}(1-t_\ell)\), and its one-bin correction vanishes. In the whole Brun polynomial this exact bin factor multiplies the product and all the other one-bin corrections. For the actual optional values, extracting \(5\) therefore gives the exact identity
\[
 P_{5q'}(A)=-P_{q'}(A)/(1-t_5(A)),\qquad q'\notin I_{j_5}.
\]
This uses the original signs and cap, irrespective of the other bins. At each right-hand address of \(S_+\) both \(5\) and \(q'\) genuinely hit. Hence
\[
 a_{5q'}(j)=-\gamma(A_j)a_{q'}(j),\qquad
 \gamma(A)=\frac{y(5)(1-R_5(A)/5)}{1-y(5)R_5(A)/5}.
\]
Since \(y(5)=2/3\) and \(R_5(A)\in\{2,3,4\}\), the three possibilities are \(6/11,4/9,2/7\). The replacement of the right label is injective, does not affect its physical support or phase, and leaves the pair of denominators coprime since \(q\ne q'\) and \(q\ne5\). This proves (1) for the signed contribution \(S_-\) on the matched addresses. More generally, before restricting the \(5\) hit,
\[
 a_{q'}(j)+a_{5q'}(j)
 =a_{q'}(j)
   \frac{1-y(5)\mathbf1_{5\mid m_j(m_j+24)}}{1-t_5(A_j)}.
\]
The factor is positive for either result of the true gate. This explains the sign obstruction to cancelling these particular denominator labels even after the actual start average. Other mixed hit/miss sectors are still needed to address the net middle-band total.

## Offline replay

The embedded Python block checks original optional coefficients independently at \(v=337\), two distinct anchors \(29,37\), both phases, and two different large native tops. It puts a \(5\)-hit and a \(5\)-miss right row near a half-window separation from the same left row. The exact optional extraction verifies the right-label sign reversal on the hit and the same-sign control on the miss. Both tests use the actual grouped ratio, half-open physical atoms, and coprime labels. The analytic pooling argument above supplies the aggregate lower bound for every allowed \(J\).

~~~python
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
X, H, DELTA = V**96, V**64, V**84
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for prime in PRIMES:
    k = 0
    while prime**(2**(k+1)) <= V:
        k += 1
    BINS[k].append(prime)


def top(z):
    return 11+216*z, 8+216*z


def norm(z, j):
    s, t = top(z)
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def crt_progression(j, p_hit, anchor):
    base, step = 0, 1
    for p, hit in ((5, p_hit), (29, anchor == 29), (37, anchor == 37)):
        residue = next(z for z in range(p)
                       if (norm(z, j)*(norm(z, j)+24) % p == 0) == hit)
        base += step*((residue-base)*pow(step, -1, p) % p)
        step *= p
    return base, step


def last_below(j, progression, target):
    base, step = progression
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


def original_address(phase, j, z, anchor, p_hit):
    s, t = top(z)
    c, b = 2+j*s, 2+j*t
    a, m = s*s+t*t, norm(z, j)
    assert gcd(s, t) == 1 and 0 < t < s and s*b-t*c == 6
    assert F(X, 50000) <= a <= F(X, 1000)
    assert (s % 216, t % 216, m % 216) == (11, 8, phase)
    assert (s-b)**2+(t+c)**2 == m and (s+b)**2+(t-c)**2 == m+24

    roots = {p: sum(norm(z, u)*(norm(z, u)+24) % p == 0 for u in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    averages = {p: F(roots[p], p) for p in PRIMES}
    optional = {p: y[p]*averages[p] for p in PRIMES}
    hit = {p: int(m*(m+24) % p == 0) for p in PRIMES}
    assert hit[anchor] and hit[5] == p_hit
    assert not hit[37 if anchor == 29 else 29]
    base_value = brun({anchor}, optional)
    tagged_value = brun({5, anchor}, optional)
    assert tagged_value*(1-optional[5]) == -base_value
    original = base_value*y[anchor]*(hit[anchor]-averages[anchor])
    replaced = tagged_value*y[5]*y[anchor]*prod(hit[p]-averages[p] for p in (5, anchor))
    assert original < 0
    assert original+replaced == original*(1-y[5]*hit[5])/(1-optional[5])
    if p_hit:
        assert replaced > 0
        assert F(2, 7) <= -replaced/original <= F(6, 11)
    else:
        assert replaced < 0
    a0 = a+F(36, a)-12
    disp = F((s*c+t*b)**2, a)
    assert disp == m-a0
    def sharp(start):
        return int(disp <= start+H-a0)-int(disp <= start-a0)
    assert sharp(m-H) == 1 and sharp(m) == 0
    return a, m, a0, original, replaced


def norm_overlap(m, n):
    return max(0, H-abs(m-n))


def direct_over_time(u, v, xs, ys, index):
    starts = sorted({u, v, *(z for _, m, *_ in xs+ys for z in (m-H, m))})
    integral = F(0)
    for left, right in zip(starts, starts[1:]):
        mid = F(left+right, 2)
        f = sum(i[3] for i in xs if mid < i[1] <= mid+H)
        g = sum(i[index] for i in ys if mid < i[1] <= mid+H)
        integral += (right-left)*f*g
    return integral/(v-u)


def fixture(phase):
    j = {73: 46, 181: 100}[phase]
    left_class = crt_progression(j, True, 29)
    hit_class = crt_progression(j, True, 37)
    miss_class = crt_progression(j, False, 37)
    m0 = norm(last_below(j, left_class, X//2), j)
    xs = [original_address(phase, j, last_below(j, left_class, m0+H*k//1000), 29, True)
          for k in (0, 1)]
    ys = [original_address(phase, j, last_below(j, hit_class, m0+H*k//1000), 37, True)
          for k in (475, 480)]
    miss = original_address(phase, j, last_below(j, miss_class, m0+482*H//1000), 37, False)
    assert len({i[0] for i in xs+ys+[miss]}) == 5

    nbin = DELTA//H
    u = m0-2*H-F(nbin*H, 2)-F(H, 100)+F(1, 7)
    v = u+DELTA+F(1, 11)
    lo = u+2*H+F(nbin*H, 2)
    assert F(X, 3) < u < v < X
    for _, m, a0, *_ in xs+ys+[miss]:
        assert a0+H < u < m-H < m < v
        assert lo < m < lo+F(H, 2) < v-2*H
    for i in xs:
        for jrow in ys+[miss]:
            assert F(H, 4) < abs(i[1]-jrow[1]) < F(H, 2)
    assert gcd(29, 37) == gcd(29, 5*37) == 1

    plus = sum(i[3]*k[3]*norm_overlap(i[1], k[1]) for i in xs for k in ys)/(v-u)
    minus = sum(i[3]*k[4]*norm_overlap(i[1], k[1]) for i in xs for k in ys)/(v-u)
    control = sum(i[3]*miss[4]*norm_overlap(i[1], miss[1]) for i in xs)/(v-u)
    assert plus == direct_over_time(u, v, xs, ys, 3) and plus > 0
    assert minus == direct_over_time(u, v, xs, ys, 4) and minus < 0
    assert F(2, 7)*plus <= -minus <= F(6, 11)*plus
    assert plus+minus >= F(5, 11)*plus
    assert control == direct_over_time(u, v, xs, [miss], 4) and control > 0
    print(f'phase {phase}: 4 positive and 4 matched negative coprime pairs; p-miss control positive')


fixture(73)
fixture(181)
assert F(3, 4)+F(3, 40)+F(2, 87)+F(1, 1024) < F(17, 20)
print('PASS: large primitive tops, true separations, both atoms and exact Brun label matching')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: 4 positive and 4 matched negative coprime pairs; p-miss control positive
phase 181: 4 positive and 4 matched negative coprime pairs; p-miss control positive
PASS: large primitive tops, true separations, both atoms and exact Brun label matching
~~~
