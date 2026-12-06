# Narrow normalized bands of the critical complementary spectrum

Use the actual critical \(F_3\) sector and exact common-mode projection of [#3150, exact head 55b1e9a1e56841a721e6e982fd326a1be29ae2c6](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6), proof SHA-256 `2099df57f9ae0d28bfc7360f883b822f445df0b4f124d54baedf0b29d27c03f0`. Thus \(H=CX^{2/3}\), \(L=1+\log X\), \(G=\log\log X\), \(J\subset[X/3,X]\) is a real start interval of length \(\Delta\ge GX^{17/20}\), and \(q\in[X^b,2X^b)\) is a labelled split anchor with \(\beta/2<b<\beta<1/87\). Use the original marked weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\) at a true hit. Retain either phase \(73,181\bmod216\) separately, \(m=3\bmod5\), \(a_0\le Z-H\) and \(Z<m\le Z+H\). In the retained top sector \(g=1\), \(Q=s\), \(u=t\), \(0<u<Q\), \(A=Q^2+u^2\asymp X\), with \(X/10^6\le A\le X/1000\), \(Q\equiv11,u\equiv8\bmod216\), \(Q\equiv4,u\equiv1\bmod5\). In the remaining pairs \(q\ne q'\), \(\gcd(qq',QQ')=1\) and \(d=\gcd(Q,Q')\); they also obey the earlier large-gcd and near-pivot exclusions.

**Result.** Let each anchor have a chosen union of at most \(N\) real bands in the fixed positive critical corridor \([cX^{-1/6},CX^{-1/6}]\) of normalized frequency \(\xi=|h|/(qQ)\), where \(c,C>0\) are fixed. The bands may vary with the anchor. Suppose their total length is at most \(P/(q\sqrt X)\) for that anchor. For a fixed \(\sigma>0\), if
\[
 P\le X^{1/12-b/2-\sigma},\qquad N\le X^{1/12-2b-\sigma},
 \tag{1}
\]
then all terms with one such band on either side of the true complementary covariance may be removed with absolute error \(o(H^2/L^4)\). The bound allows any submask depending on \(Q,q,d,h\), including the required \(Q/d\nmid h\). In particular a single bin of length \(X^{1/16}/(q\sqrt X)\) may be placed anywhere in that corridor. There is no hypothesis avoiding rational centers or multiples of the private anchor in \(h\). For many pivots this single bin contains \(\asymp X^{1/16}\) integer frequencies, even after the exact projection. The repeated reduced fractions in (4) allow rational centers as well. Its width relative to the whole critical corridor is of order \(X^{1/16-1/3}/q\); the result does not bound the whole corridor.

The per-mode completion and weighted-spacing estimates below hold for fixed \(0<b<\beta\). The stated covariance conclusion is kept within the inherited native \(F_3\) range \(\beta/2<b<\beta\); we do not import the original covariance decomposition into a smaller-anchor sector.

## The true curved-endpoint amplitude

In the native marked chart write \(z=z_0+1080z'\) at a fixed true phase digit \(z_0\bmod1080\), and put \(M=qQ\). The anchor gives a true allowed class of \(z'\bmod q\), and \(Qw-uz=6\) gives its inverse class modulo \(Q\). For a real start \(Z\), evaluate the exact count in the two intervals \(\mathcal I(x,Z)\) of \(z'\) from the difference of the closed disks at \(Z+H\) and \(Z\), with \(x=u/Q\). Its residue Fourier coefficient is
\[
 \frac1M\sum_{z'\in \mathcal I(x,Z)\cap\mathbb Z} e(-hz'/M),
 \qquad e(t)=\exp(2\pi i t).
\]
For \(1\le |h|\le M/2\) this is \(a_h(x,Z)+O(1/M)\), where \(a_h=M^{-1}\int_{\mathcal I(x,Z)}e(-h t/M)\,dt\). This uniform bound uses the true endpoint atoms. On one interval, replace each included integer by its unit cell centered at that integer. The two end errors have bounded length. The integral on the union of cells is the geometric sum times \(\sin(\pi h/M)/(\pi h/M)\). Its difference from the original sum is \(O(1)\), by the geometric bound \(O(M/|h|)\) and \(1-\sin(\pi h/M)/(\pi h/M)=O((h/M)^2)\). Summing the two intervals proves the assertion.

For \(|x|\le2\) the disk center and both boundary functions have size and first derivatives \(O(\sqrt X)\); this follows from \(A=Q^2(1+x^2)\), \(a_0=A+36/A-12\), \(Z-a_0\asymp X\) on that extension, and the exact square-root disk ends. The two strip widths and their first \(x\)-derivatives are \(O(H/\sqrt X)\), by differentiating in the real norm parameter. Extend \(a_h\) with a fixed smooth cutoff equal to one on \(|x|\le1\), and use a Fourier series on a fixed real period containing its support. Set \(A_h=\min(H/(qX),1/|h|)\). The amplitude is \(O(A_h)\) and its first derivative is \(O(A_h(1+|h|/q))\). The \(1/|h|\) estimate is obtained from the exact endpoint exponentials. The width estimate follows by parametrizing each interval as its width times an integral on \([0,1]\), which also gives the stated derivative bound. Cauchy–Schwarz below frequency \(1+|h|/q\) and Cauchy–Schwarz with the derivative above it give a real-linear-twist expansion with Fourier norm
\[
 \ll A_h\sqrt{1+|h|/q}.
 \tag{2}
\]
This weight pays the whole curved interval in one row average, with no affine-piece factor.

For a fixed \(h\) sum the true marked term over \(u\) at pivot \(Q\). The joint anchor completion from the native \(F_3\) proof uses the four rational anchor branches, subtracts their collision multiplicities, and keeps the \(u,z_0\bmod1080\) digits and the private anchor digit. Its completed inverse bound with an arbitrary real linear twist is \(O_\epsilon(X^\epsilon\sqrt{qQ(h,qQ)})\). At \(q\) the bound includes \(\sqrt{(h,q)}\), so multiples of \(q\) are retained. At \(Q\) it uses the usual inverse bound for the actual primitive top. The \(w_q(A)\) factor retains the complete optional polynomial with its polylogarithmic Fourier norm from [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5). Applying (2) and that real-twist completion, while bounding the exact endpoint rounding error by the actual absolute weight sum, gives the per-pivot, per-frequency bound
\[
 \ll_\epsilon X^\epsilon A_h\sqrt{1+|h|/q}\sqrt{qQ(h,qQ)}
                  +\frac1{qL}.
 \tag{3}
\]
For the last term use a bounded number of true marks per top, \(M=qQ\), and \(\sum_u W_g(A)\ll\sqrt X\) uniformly at a pivot from [#3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d). The weight was not approximated and both cut atoms are included as prescribed by the disk difference.

## Farey spacing in the actual pivot interval

Here is the arithmetic spacing bound used to average (3). Let \(T\asymp\sqrt X\) and \(Q\asymp T\), \(Q\le T\). For an interval of positive slopes of length \(\omega\) and upper endpoint \(a<1\),
\[
 \sum_{Q}\ \sum_{h:\ h/Q\text{ in the interval}} \sqrt{(h,Q)}
       \ll \omega T^2+T^{3/2}a^{3/2}.
 \tag{4}
\]
Write \(Q=kc,h=kn\) with \((c,n)=1\). A fraction \(n/c\) contributes \(O((T/c)^{3/2})\), the sum of \(\sqrt k\) over its possible repetitions. Distinct fractions with denominator in \([D,2D]\) are separated by \(1/(4D^2)\), so there are \(O(1+\omega D^2)\) in that dyadic block. The positive slopes give \(D\gg1/a\). Summing the two resulting geometric series proves (4). Thus the weighted row bound does not require the centers to avoid rational numbers.

For the critical bands, \(h\asymp qX^{1/3}\). The factor of (3) before \(\sqrt{(h,qQ)}\) is \(O_\epsilon(X^{1/12+\epsilon}/\sqrt q)\). Since \(q\nmid Q\) in the retained pairs, separate \(q\nmid h\) and \(q\mid h\). For \(q\nmid h\), apply (4) to \(h/Q=q\xi\). The total length in that slope is at most \(P/\sqrt X\), the upper endpoint is \(O(qX^{-1/6})\), and the weighted sum is \(O(\sqrt X(P+Nq^{3/2}))\). For \(q\mid h\), write \(h=qk\). Apply (4) to \(k/Q=\xi\), of total width \(P/(q\sqrt X)\). The weighted sum of \(\sqrt{(k,Q)}\) is \(O(\sqrt X(P/q+N))\), now with an extra \(\sqrt q\) in (3). Endpoint rounding uses at most \(O(P+N)\) integer frequencies per pivot. Summing all labels in the dyad gives a uniform bound for the sum over \(Q,q\) of the maximal band magnitudes, even after any permitted complement mask:
\[
 {\cal B}\ll_\epsilon
 X^{7/12+b/2+\epsilon}P+
 X^{7/12+2b+\epsilon}N+
 X^{1/2}(P+N)/L^2.
 \tag{5}
\]
Under (1) this is \(o(H/L^2)\). The estimates apply to the negative frequencies by conjugation. The use of (4) is an average in the true pivot denominators with gcd weights, with actual anchor labels held until the end.

## Removing the band in the actual critical covariance

Write \(R_{Q,q}=F_{Q,q}-\Lambda_{Q,q}\) and \(U^{(d)}_{Q,q}\) for the exact common projection error from #3150. The complementary residual is \(C^{(d)}_{Q,q}=R_{Q,q}-U^{(d)}_{Q,q}\). For a fixed \(Q\), bound the sum of \(|U^{(\gcd(Q,Q'))}_{Q',q'}|\) over its possible partners by grouping \(d\mid Q\). For each such divisor, \(O(\sqrt X/d)\) pivots and the bound \(O(d/L)\) per pivot and anchor give \(O(X^{1/2+b}/L^2)\). The divisor factor is \(X^{o(1)}\), so this is \(o(H/L^2)\) uniformly in \(Q\). Also \(\mathbb E_J\sum_{Q',q'}|R_{Q',q'}|\ll H/L^2\) by the actual first-count mean with the original weight. Thus the total error from a band on either side is \(O({\cal B} H/L^2+{\cal B}^2)\), by bounding the two terms of each covariance and expanding the double subtraction. This is \(o(H^2/L^4)\) under (1). All zero terms and atoms retain their original interpretation.

For comparison (3) also pays the complementary low-index packet \(1\le|h|\le X^{1/6-\sigma}\). Use \(A_h\le H/(qX)\), sum \(\sqrt{(h,Q)}\) over \(Q\) for fixed \(h\) by \(\ll_\epsilon\sqrt X X^\epsilon\), and count the anchor divisibility \(q\mid h\) explicitly from zero. For a cutoff \(K\) the resulting summed bound is
\[
 O_\epsilon\bigl(H X^{-1/4+b/2+\epsilon}K+
                 H X^{-1/4+\epsilon}K^{3/2}+
                 X^{1/2}K/L^2\bigr),
\]
which is \(o(H/L^2)\) in that range. This packet lies below the critical normalized corridor. Neither packet estimate supplies a leading bound on the remaining critical-width variance.

## Offline control

The embedded replay checks the Farey spacing and multiplicity identity on a rational normalized bin, the unit-cell endpoint comparison in a small half-open interval, and a growing critical bin on native high tops in both phases with distinct anchors. It verifies the full optional Brun weight, the actual anchor digit, a genuine complement frequency in the bin and both physical atoms. It does not sample the exponentially large integer frequency ranges.

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H = V**96, V**64
ANCHORS = (29, 37)
P_SHARED, E0 = 13, 1080
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    k = 0
    while p**(2**(k+1)) <= V:
        k += 1
    BINS[k].append(p)


def spacing_control():
    t, q = 2200, 29
    lo, hi = F(1, 11), F(1, 11)+F(5, t)
    multiplicities = defaultdict(list)
    ordinary, private_multiple = Counter(), Counter()
    for pivot in range(t//2, t+1):
        if pivot % q == 0:
            continue
        for h in range(ceil(lo*pivot), floor(hi*pivot)+1):
            k = gcd(pivot, h)
            multiplicities[F(h, pivot)].append(k)
            if h % q:
                ordinary[k] += 1
            else:
                assert gcd(h, q*pivot) == q*gcd(h//q, pivot)
                private_multiple[k] += 1
    reconstructed = Counter()
    by_dyad = defaultdict(set)
    for rational, repeated in multiplicities.items():
        reconstructed.update(repeated)
        assert sorted(repeated) == [
            k for k in range(1, t//rational.denominator+1)
            if t//2 <= k*rational.denominator and k*rational.denominator % q
        ]
        d0 = 2**(rational.denominator.bit_length()-1)
        by_dyad[d0].add(rational)
    assert reconstructed == ordinary+private_multiple
    assert len(multiplicities[lo]) > 50  # zero-width rational center retains repeats
    for d0, fractions in by_dyad.items():
        ordered = sorted(fractions)
        assert all(b-a >= F(1, 4*d0*d0) for a,b in zip(ordered, ordered[1:]))
        assert len(ordered) <= 1+4*(hi-lo)*d0*d0


def atom_control():
    lo, hi = F(-17, 2), F(71)
    integers = [n for n in range(-30, 118) if lo < n <= hi]
    cells_lo, cells_hi = integers[0]-F(1,2), integers[-1]+F(1,2)
    assert abs(lo-cells_lo)+abs(hi-cells_hi) <= 2
    m, h = 108, 11
    included = Counter(-h*n % m for n in integers)
    excluded = Counter(-h*n % m for n in integers if n != hi)
    assert included-excluded == {-h*int(hi) % m: 1}


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, t = top(k)
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def anchor_weight(k, j, q):
    a = sum(v*v for v in top(k))
    roots = {p: sum(norm(k,u)*(norm(k,u)+24) % p == 0 for u in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for k0, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*k0-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for i in range(cap,0,-1):
                    e[i] += variables[p]*e[i-1]
        upper[k0] = sum((-1)**(i+marked)*e[i] for i in range(cap))
        correction[k0] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(v for k0,v in upper.items() if k0 != i)
        for i,value in correction.items()
    )
    assert brun < 0 and norm(k,j) % q == 0
    return -y[q]*brun*(1-F(roots[q],q))


def choose(j, q, other, target):
    k, stride = 3, 5
    at_p = next(r for r in range(P_SHARED) if top(r)[0] % P_SHARED == 0)
    at_q = next(r for r in range(q) if norm(r,j) % q == 0 and top(r)[0] % q)
    for residue, modulus in ((at_p,P_SHARED),(at_q,q),(0,other)):
        k += stride*((residue-k)*pow(stride,-1,modulus) % modulus)
        stride *= modulus
    lo, hi = 0, 1
    while norm(k+hi*stride,j) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if norm(k+mid*stride,j) <= target:
            lo = mid
        else:
            hi = mid
    return k+lo*stride


def native(phase, j, k, q):
    s,t = top(k)
    z,w = 2+j*s, 2+j*t
    a,m = s*s+t*t, norm(k,j)
    assert s*w-t*z == 6 and gcd(s,t) == 1
    assert F(X,10**6) <= a <= F(X,1000)
    assert (m % 216,m % 5,m % q) == (phase,3,0)
    assert m == (s-w)**2+(t+z)**2 and m+24 == (s+w)**2+(t-z)**2
    assert anchor_weight(k,j,q) > 0
    z0 = z % E0
    zeta = (z-z0)//E0
    assert zeta % s == (-6*pow(t,-1,s)-z0)*pow(E0,-1,s) % s
    roots_q = set()
    for zq in range(q):
        wq = (6+t*zq)*pow(s,-1,q) % q
        mq = a+zq*zq+wq*wq-12
        if mq*(mq+24) % q == 0:
            roots_q.add((zq-z0)*pow(E0,-1,q) % q)
    assert zeta % q in roots_q and len(roots_q) <= 4
    miss_q = next(r for r in range(q) if r not in roots_q)
    wrong = zeta + s*((miss_q-zeta)*pow(s,-1,q) % q)
    assert (wrong-zeta) % s == 0 and wrong % q == miss_q
    a0 = a+F(36,a)-12
    displacement = F((s*z+t*w)**2,a)
    assert displacement == m-a0 and a0+H < m-H
    def disk(endpoint):
        return int(displacement <= endpoint-a0)
    assert disk(m)-disk(m-H) == 1 and disk(m+H)-disk(m) == 0
    return s,m,zeta,wrong


def verify_band(pivot, q, d, zeta, wrong):
    modulus = q*pivot
    lo = F(1,V**16)
    hi = lo+F(V**6,q*V**48)
    first,last = ceil(lo*modulus),floor(hi*modulus)
    assert 0 < first < last < modulus//2
    quotient = pivot//d
    deleted = last//quotient-(first-1)//quotient
    assert last-first+1-deleted > V**6//10**5
    h = next(h for h in range(first,first+4) if h % q and h % quotient)
    hp = next(h for h in range(first,first+2*q) if h % q == 0 and h % quotient)
    assert lo <= F(h,modulus) <= hi and lo <= F(hp,modulus) <= hi
    assert gcd(hp,q*pivot) == q*gcd(hp//q,pivot)
    assert h*(wrong-zeta) % modulus != 0
    assert hp*(wrong-zeta) % modulus == 0


def fixture(phase):
    j = {73:370,181:100}[phase]
    k = choose(j,29,37,X//2)
    left,m1,z1,bad1 = native(phase,j,k,29)
    k = choose(j,37,29,m1+H//2)
    right,m2,z2,bad2 = native(phase,j,k,37)
    assert gcd(left*right,29*37) == 1 and left != right
    assert F(49,100)*H < m2-m1 < F(51,100)*H
    d = gcd(left,right)
    assert d % P_SHARED == 0
    verify_band(left,29,d,z1,bad1)
    verify_band(right,37,d,z2,bad2)
    print(f'phase {phase}: native critical bin, private-anchor modes and both atoms')


spacing_control()
atom_control()
fixture(73)
fixture(181)
assert F(7,12)+F(1,16)+F(1,2*87) < F(2,3)
assert F(7,12)+F(2,87) < F(2,3)
print('PASS: Farey weighted spacing and critical complementary band controls')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: native critical bin, private-anchor modes and both atoms
phase 181: native critical bin, private-anchor modes and both atoms
PASS: Farey weighted spacing and critical complementary band controls
~~~
