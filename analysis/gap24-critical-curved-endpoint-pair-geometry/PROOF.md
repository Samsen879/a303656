# Pair geometry for the curved critical endpoints

Use the native \(F_3\) covariance of [#3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d), the exact complement in [#3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6), and the narrow removals of [#3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345), proof SHA-256 `128aca6bad4b120ec9c5b0ce8bc6647e528014fdd44c8a7be15b2b091101a31a`. Its [scope-corrected head](https://github.com/Samsen879/a303656/commit/d2d8a157f5fbbc8291f714800bba4999ac0cdcdd) records the same inherited range. Keep the two phases \(73,181\bmod216\) separately, residue \(m=3\bmod5\), both signs, critical \(H=CX^{2/3}\), real starts \(J\subset[X/3,X]\), \(\Delta=|J|\ge GX^{17/20}\), \(G=\log\log X\), \(L=1+\log X\). The native top \((Q,u)\) has \(Q>u>0\), \(A=Q^2+u^2\) in \([X/10^6,X/1000]\), and the prescribed congruences modulo \(216\) and \(5\). All comparisons maintain the original bulk \(a_0\le Z-H\) and the optional Brun weights. Distinct anchors \(q,q'\asymp X^b\), \(\beta/2<b<\beta<1/87\), in the inherited native covariance sector,, are coprime to the two pivots in the remaining pairs. The complementary mask at \(d=\gcd(Q,Q')\le X^{1/6+\delta}\), \(\delta<1/6-2b\), is \(Q/d\nmid h\) at modulus \(M=qQ\).

**Results.** The integer-endpoint rounding part of the whole contiguous critical corridor is negligible in the full complementary covariance, with both sharp atoms retained in the exact decomposition. For the continuous endpoint phases that remain, the near-stationary set in real start has an affine numerator. This gives a quantitative off-stationary estimate, a length bound and integer multiplicity bounds below, for all four endpoint choices. There are surviving native opposite-edge (or opposite-frequency) pairs with different large top norms and no saving from real-start integration alone. Their effective norm offset is of order \(H\), and the private anchor frequencies can be nontrivial. The estimates do not give a bound for the entire signed critical covariance.

## The integer-endpoint term

For a fixed marked row and anchor put \(E=1080\), \(z=z_0+Et\), \(M=qQ\), and let \(\zeta\bmod M\) be the actual inverse class of the marked residue \(t\). For each disk edge, \(t=f\) is a real endpoint. The integer prefix threshold is \(T=\lfloor f\rfloor\) for an included atom or \(T=\lceil f\rceil-1\) for an excluded one. The coefficient of that endpoint in the exact residue Fourier count, up to its endpoint sign, is \(e(-hT/M)/(M(e(h/M)-1))\), where \(e(x)=\exp(2\pi i x)\). This follows by subtracting finite geometric sums for the disk difference. For \(\theta=h/M\ne0\), \(|\theta|\asymp X^{-1/6}\), subtract the continuous coefficient \(e(-\theta f)/(2\pi i h)\). The difference is
\[
 \frac{e(-\theta f)}M
 \left(\frac{e(\theta r)}{e(\theta)-1}-\frac1{2\pi i\theta}\right),
 \qquad r=f-T\in[0,1].
 \tag{1}
\]
The parenthesis and its first \(\theta\)-derivative are uniformly bounded in \(r\), by analytic removal of the pole at zero. In particular \(r=0\) and \(r=1\) retain the two different integer endpoints.

For the full contiguous critical corridor, Abel summation of (1) after multiplying by the actual inverse character \(e(h\zeta/M)\) gives the bound
\[
 \ll \min\left(X^{-1/6},\ \operatorname{dist}(f,\zeta+M\mathbb Z)^{-1}\right).
 \tag{2}
\]
The two frequency signs give two such intervals. The nearest marked integer is an actual phase, residue-\(3\), true-anchor address. If its distance in the \(t\)-coordinate is at most \(c_0\sqrt X\), with a sufficiently small fixed \(c_0>0\), it lies on the same monotone disk branch near the boundary. Its norm difference from the real endpoint \(Y=Z\) or \(Z+H\) is comparable to \(\sqrt X\) times that distance. Use the true short survivor count \(O(D/q)\) on physical strips of width \(D\ge H\), with the actual weight bounded in magnitude by \(O((1+\log L)/L)\). Such candidates are counted once per sign and true mark, since a physical address determines its row and mark. Over \(|m-Y|\le H\), (2) costs \(O(\sqrt X(1+\log L)/(qL))\); the same bound holds for each dyadic shell \(H<|m-Y|\le O(X)\). If the nearest marked integer in \(t\) is farther than \(c_0\sqrt X\), (2) costs \(O(X^{-1/2})\) per mark. The actual sum of weights at each anchor is \(O(X/L)\), by the native weighted top count. Thus the summed rounding envelope is
\[
 O\!\left(\frac{\sqrt X(1+\log L)}{L}
          +\frac{X^{1/2+b}}{L^2}\right).
\]

To restore the complementary mask, subtract the rounding on \(Q/d\mid h\). The number of these frequencies in the corridor is \(O(1+q d X^{-1/6})\) per pivot and anchor. The \(O(1/M)\) bound in (1) and the actual per-pivot weight sum \(O(\sqrt X/L)\) give \(O((1/q+dX^{-1/6})/L)\). Uniformly in \(d\le X^{1/6+\delta}\) their total is \(O(X^{1/2+b+\delta}/L^2)\). If narrow bands of #3155 have already been removed, their rounding is paid by their integer-frequency count and the same \(O(1/M)\) bound, within the earlier narrow-band allowance. All these rounding errors have total supremum \(o(H/L^2)\). To remove them from the *full* covariance, pair this bound with the actual residual envelope. The latter has averaged mass \(O(H/L^2)\), and its common projection part over the partners of a fixed pivot is \(O(X^{1/2+b+o(1)}/L^2)\) by grouping its divisors, as in #3150. The resulting covariance allowance is \(o(H^2/L^4)\). This argument does not estimate the absolute covariance of arbitrary pairs of partial spectral packets. It justifies passing to smooth endpoint phases in this corridor while retaining the integer endpoint contribution as a controlled error in the full covariance. [True short survivor counts](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

## The four endpoint offsets

For the two genuine marked rows let \(A=Q^2+u^2\), \(a_0=A+36/A-12\), and use primes for the other side. The two disk edges in bottom coordinate are
\[
 z_\sigma(Y)=-6u/A+\sigma\, Q\sqrt{Y-a_0}/\sqrt A ,
 \qquad \sigma=\pm1.
\]
For \(Y=Z+iH\), \(Y'=Z+i'H\) with \(i,i'\in\{0,1\}\), the nonconstant real-start phases in the principal endpoints have coefficients \(\beta=\pm h/(1080q\sqrt A)\) and \(\beta'=\pm h'/(1080q'\sqrt{A'})\), with sign fixed by the actual disk edge and frequency. All factors from the marked inverse class, center, and phase digit are independent of \(Z\). The inverse classes, distinct private anchors and original Brun weights are left in the amplitude. Because \(Q/\sqrt A\asymp1\), the critical corridor gives \(|\beta|,|\beta'|\asymp X^{-1/6}\). Put
\[
 \tau=a_0-iH,\qquad \tau'=a_0'-i'H,\qquad s=\tau'-\tau .
\]
For \((i,i')=(0,0),(0,1),(1,0),(1,1)\) the true \(s\) values are \(a_0'-a_0,\ a_0'-a_0-H,\ a_0'-a_0+H,\ a_0'-a_0\), respectively. The results below apply to both signs of each of those literal edges. They use \(Z-\tau,Z-\tau'\asymp X\), since the original sector is far inside the bulk.

Take \(\Phi(Z)=\beta\sqrt{Z-\tau}+\beta'\sqrt{Z-\tau'}\). With the same signs the derivative is bounded below in magnitude by a constant times \(1/H\), is monotone, and the normalized integral is \(O(H/\Delta)\). In the opposite-sign case flip the common sign if needed and let \(r=|\beta'/\beta|\), \(t=Z-\tau\). The exact identity is
\[
 \Phi'(Z)=
 \frac{|\beta|^2((1-r^2)t-s)}
 {2\sqrt t\,\sqrt{t-s}
      (|\beta|\sqrt{t-s}+|\beta'|\sqrt t)} .
 \tag{3}
\]
Consequently the derivative is comparable in magnitude to \(|(1-r^2)t-s|/(HX)\). At most one zero exists unless \(r=1,s=0\), when it is identically zero. Its location for \(r\ne1\) is \(Z=\tau+s/(1-r^2)\), with a stationary point in \(J\) exactly when this real number lies in \(J\). The derivative itself has at most two monotonicity intervals, since a critical point of the derivative would require \((t-s)/t=r^{2/3}\).

Outside \(|\Phi'|\le\epsilon/H\), the integral is \(O(H/\epsilon)\) by the first-derivative bound on a bounded number of intervals. If \(s\ne0\) and \(\epsilon\le c_1|s|/X\) with \(c_1\) sufficiently small, nonemptiness of the omitted interval forces \(|1-r^2|\asymp |s|/X\). The length omitted is at most \(O(\epsilon X^2/|s|)\) by (3). For \(|s|\gg H\), balancing these bounds gives a normalized integral
\[
 \ll \min\!\left(1,\frac{X\sqrt H}{\Delta\sqrt{|s|}}\right).
 \tag{4}
\]
For covariance one subtracts the product of the two single endpoint means; each is \(O(H/\Delta)\) by monotonicity of its own derivative. Thus (4) is also a pair bound up to \(O((H/\Delta)^2)\). This is a bound on each literal pair of marked terms, before any estimate on their arithmetic sum.

## Integer multiplicities of the near-stationary set

Fix one actual \((Q,u,q,h)\) and the other top and anchor \((Q',u',q')\). At a fixed real \(Z\), the exact condition \(|\Phi'|\le\epsilon/H\) is an interval in \(|h'|\) centered at
\[
 |h|\frac{q'\sqrt{A'}}{q\sqrt A}
       \sqrt{\frac{Z-\tau'}{Z-\tau}}
\]
of radius \(2\epsilon\,1080q'\sqrt{A'}\sqrt{Z-\tau'}/H\). Truncate by the original corridor and the complement mask. The number of remaining integers is at most \(O(1+\epsilon q'X^{1/3})\), including the endpoints. Over all \(Z\in J\), the center moves by \(O(q'X^{1/3}\Delta |s|/X^2)\), by differentiating the displayed ratio. Therefore the total number of possible \(|h'|\) is at most
\[
 O\!\left(1+q'X^{1/3}(\epsilon+\Delta |s|/X^2)\right).
 \tag{5}
\]
If the second anchor also varies with the other top held fixed, the fraction \(|h'|/q'\) lies in an interval of length \(W_*=O(X^{1/3}(\epsilon+\Delta|s|/X^2))\). For \(q'\nmid h'\) the fractions are distinct reduced fractions at spacing \(\gg X^{-2b}\), giving \(O(1+X^{2b}W_*)\) choices of labelled fractions. For \(q'\mid h'\) the integer fractions can repeat across anchors and have bound \(O((1+W_*)X^b/L)\). This retains the genuinely exceptional anchor-neutral frequencies.

There is a second counting direction at fixed \(Q',q',h'\). For a dyadic sector \(|s|\le S\), square the near-stationary condition to obtain
\[
 \left| A'(Z+i'H+12-A')-36
  - \kappa\{A(Z+iH+12-A)-36\}\right|
       \ll \epsilon X^2,\qquad
 \kappa=(h'q/(hq'))^2.
\]
At any satisfying start this implies \(|A'-\kappa A|\ll S+\epsilon X\). Evaluating at a fixed endpoint of \(J\) enlarges the error by at most \(O(\Delta(S+\epsilon X))\), by the affine dependence on \(Z\). The derivative of the expression in \(A'\) at that endpoint is comparable to \(X\). Thus the possible \(A'\) lie in one interval of length \(O(\epsilon X+\Delta S/X)\). Since \(A'=Q'^2+u'^2\), the number of actual \(u'\) is bounded by
\[
 O\bigl(1+\sqrt{\epsilon X+\Delta S/X}\bigr),
\]
or \(O(1+(\epsilon X+\Delta S/X)/\sqrt X)\) when \(u'\asymp\sqrt X\). The true congruences restrict that integer interval further. These counts make no independence claim for its inverse phases.

## Native near-resonance outside a removable coincident-center sector

One may discard row pairs with \(|s|\le X^{2/3-\eta}\) for any one of the four endpoint offsets, with absolute error \(o(H^2/L^4)\) in the actual sharp row covariance. Indeed at fixed first top these conditions restrict \(A'\) to a bounded union of intervals of length \(O(X^{2/3-\eta})\), since \(a_0(A')\) has derivative bounded away from zero. Each \(A'\) has \(X^{o(1)}\) representations and each such high row contributes \(O_b((1+\log L)/L)\) actual mass pointwise in the critical window. Multiply the partner bound by the averaged total \(O(H/L^2)\). The continuous mass has the same upper bound there. The projection comparison of #3150 was absolute and extends to row terms with this mask. This handles exact equal centers in the sharp row decomposition without imposing transversality. It is an absolute row-covariance estimate, with no analogous claim for separately selected Fourier pairs.

Nevertheless \(|s|\asymp H\) admits native near-resonance with both private anchor frequencies active. Let \(a=4321,b_0=1080,c=653\), \(x=2y-c\). Form the two integer top directions by multiplying \(x+iy\) by \(a+ib_0\) and by \(a-ib_0\). Impose \(y=656\bmod1080\), \(y=1\bmod c\), \(y=0\bmod(a^2+b_0^2)\). The moduli are compatible. Both products have top congruences \((659,656)\bmod1080\) and primitive coordinates: away from primes dividing \(a^2+b_0^2\) the transformation is invertible, and at those primes \(y=0,x=-c\ne0\). For large \(y\) both directions satisfy \(0<u<Q\). Place the first top with \(A\sim X/10000\), and use a new parameter \(y'\) in the same progression for the other direction with \(A'-A=H/2+O(\sqrt X)\). This is possible since the norm mesh is \(O(\sqrt X)\). Then \(Q'-Q\asymp\sqrt X\) and \(\gcd(Q,Q')=O(H/\sqrt X)\). For the latter subtract the two linear pivot equations after multiplying by \(2a-b_0\) and \(2a+b_0\); the common divisor divides \((2a-b_0)(2a+b_0)(y'-y)+2b_0ac\).

Pick distinct split anchors not dividing either pivot. Both tops admit the actual two phases and \(m=3\bmod5\), with a true private anchor digit by the determinant root count and CRT. For example the bottom origin can be chosen \((2,2)\bmod216\) by Bézout, then the phase, residue \(3\), and actual anchor hit are imposed on the shift. This is a nonempty marked branch condition and does not assert that its integer hit is at a disk edge. Choose \(r_0,r'_0\) with \(r_0q'-r'_0q=1\), \(0<r_0<q\), and take \(h=qk+r_0,\ |h'|=q'k+r'_0\) with \(k\asymp X^{1/3}\). Neither anchor divides its frequency. The normalized frequencies lie in a fixed critical corridor. A fixed positive-width corridor can also be used by choosing the rotation angle smaller, increasing \(a\) in its residue class, and choosing the constant range of \(k/X^{1/3}\) accordingly. The complement progression \(Q/d\mid h\) deletes \(O(1+X^{1/3}d/Q)=O(1)\) choices of \(k\), and similarly on the other side. The sparse narrow bands of #3155 delete \(o(X^{1/3})\) choices. Thus genuinely complementary critical frequencies remain.

With opposite signed phases these choices give \(|1-r^2|=O(H/X)\) and \(s=(1/2+i-i'+o(1))H\) for the four endpoint choices, with \(s\) bounded away from zero on the \(H\) scale. Equation (3) gives \(\sup_J|\Phi'|\ll 1/X\). On a real start interval of length \(\Delta=X^{7/8}\), which is allowed, the normalized oscillatory integral has modulus \(1-o(1)\), since the phase changes by \(o(1)\). This is a surviving native principal endpoint obstruction to a uniform saving term by term. It involves actual private digits in the complete marked terms and both literal pivots. It does not give a lower bound for the covariance after summing the other edges or inverse phases.

At the shortest allowed \(\Delta\), (4) gives a power saving for \(|s|\ge X^{29/30+\epsilon_0}\) with fixed \(\epsilon_0>0\); the threshold is from \(X\sqrt H/\Delta\). After discarding the small row sectors above, the remaining dyadic near-resonance includes offsets of size \(H\) and can extend to \(X^{29/30}\) at this start length, with frequency matching governed by (5). Summing the completed signed pair amplitudes on that region is still open. Neither this pairwise geometry nor the integer-endpoint reduction gives the critical \(F_3\) variance bound or a Boolean bound.

## Replay

The embedded replay checks actual top congruences, primitive determinant origins, true private anchor digits for both phases, and the sharp atom convention. It verifies the four effective offsets at unequal top norms, matching nontrivial anchor frequencies in the complementary corridor, and a same-sign off-stationary control. The integer rounding part uses the exact finite geometric-sum convention at a closed and an open boundary.

~~~python
from collections import Counter
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt

V = 337
X, H, DELTA = V**96, V**64, V**84
A_GAUSS, B_GAUSS, C_LINE = 4321, 1080, 653
D_GAUSS = A_GAUSS**2+B_GAUSS**2


def crt(s, mod, value, p):
    return s+mod*((value-s)*pow(mod,-1,p) % p)


def top(y, sign):
    x = 2*y-C_LINE
    return A_GAUSS*x-sign*B_GAUSS*y, A_GAUSS*y+sign*B_GAUSS*x


def real_origin(s, t):
    k = (6-2*(s-t))//216
    c = -k*pow(t,-1,s) % s
    b = (k+t*c)//s
    return 2+216*c, 2+216*b


def anchor_mark(s, t, phase, q):
    assert gcd(s,t) == 1 and s > t > 0
    assert (s % 1080,t % 1080) == (659,656)
    assert s % 29 and s % 37
    c0,b0 = real_origin(s,t)
    a = s*s+t*t
    assert s*b0-t*c0 == 6
    def norm(j):
        return a+(c0+j*s)**2+(b0+j*t)**2-12
    initial = {73:46,181:100}[phase]
    j0 = next(j for j in range(initial,initial+540,108) if norm(j) % 5 == 3)
    j = next(j for j in range(j0,j0+540*q,540) if norm(j)*(norm(j)+24) % q == 0)
    m = norm(j)
    c,b = c0+j*s,b0+j*t
    assert (m % 216,m % 5) == (phase,3)
    assert m == (s-b)**2+(t+c)**2 and m+24 == (s+b)**2+(t-c)**2
    z0 = c % 1080
    digit = (c-z0)//1080
    assert digit % s == (-6*pow(t,-1,s)-z0)*pow(1080,-1,s) % s
    zq = (z0+1080*(digit % q)) % q
    wq = (6+t*zq)*pow(s,-1,q) % q
    mq = a+zq*zq+wq*wq-12
    assert mq*(mq+24) % q == 0
    a0 = a+F(36,a)-12
    displacement = F((s*c+t*b)**2,a)
    assert displacement == m-a0
    def disk(y):
        return int(displacement <= y-a0)
    assert disk(m)-disk(m-H) == 1 and disk(m+H)-disk(m) == 0
    return a


def last_parameter(first, step, target):
    def a(y):
        return D_GAUSS*((2*y-C_LINE)**2+y*y)
    lo,hi = 0,1
    assert a(first) <= target
    while a(first+hi*step) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if a(first+mid*step) <= target:
            lo = mid
        else:
            hi = mid
    return first+lo*step


def geometric_atom():
    # Verify both integer thresholds by the exact polynomial identity
    # (e(theta)-1) sum e(-theta*n) = e(-theta*A)-e(-theta*B).
    a,b,m,h = 7,36,91,17
    for left_closed,right_closed in ((False,True),(True,False)):
        left = ceil(F(a))-1 if left_closed else floor(F(a))
        right = floor(F(b)) if right_closed else ceil(F(b))-1
        terms = [n for n in range(a,b+1)
                 if (a < n or left_closed) and (n < b or right_closed)]
        assert terms == list(range(left+1,right+1))
        lhs = Counter((h-h*n) % m for n in terms)
        lhs.subtract((-h*n) % m for n in terms)
        rhs = Counter({-h*left % m:1})
        rhs.subtract([(-h*right) % m])
        assert lhs == rhs


def fixture(phase):
    q,qp = 29,37
    assert gcd(D_GAUSS,1080*C_LINE*q*qp) == 1
    y,step = 656,1080
    for value,modulus in ((1,C_LINE),(0,D_GAUSS),(1,q),(1,qp)):
        y = crt(y,step,value,modulus)
        step *= modulus
    y1 = last_parameter(y,step,X//10000)
    Q,u = top(y1,1)
    a = anchor_mark(Q,u,phase,q)
    y2 = last_parameter(y,step,a+H//2)
    Qp,up = top(y2,-1)
    ap = anchor_mark(Qp,up,phase,qp)
    assert F(49,100)*H < ap-a <= F(1,2)*H
    assert gcd(Q*Qp,q*qp) == 1
    assert gcd(Q,Qp) <= F(H,isqrt(X))
    assert (Qp-Q)**2 > X//10**7

    r0 = pow(qp,-1,q)
    rp0 = (r0*qp-1)//q
    d = gcd(Q,Qp)
    k = next(k for k in range(V**32,V**32+4)
             if (q*k+r0) % (Q//d) and (qp*k+rp0) % (Qp//d))
    h,hp = q*k+r0,qp*k+rp0
    assert h % q and hp % qp and F(h,q)-F(hp,qp) == F(1,q*qp)
    assert all(F(50,V**16) < f < F(200,V**16)
               for f in (F(h,q*Q),F(hp,qp*Qp)))
    tau,taup = a+F(36,a)-12, ap+F(36,ap)-12
    r2 = F((hp*q)**2,(h*qp)**2)*F(a,ap)
    J = (F(X,2)+F(1,7), F(X,2)+F(1,7)+V**84)
    assert J[1] < X and tau+H < J[0] and taup+H < J[0]
    for i in (0,1):
        for ip in (0,1):
            s = taup-tau+(i-ip)*H
            assert F(H,3) < abs(s) < 2*H
            numerators = [(1-r2)*(Z-tau+i*H)-s for Z in J]
            assert max(map(abs,numerators)) < 10**5*H
            # Each individual derivative has order H^-1. Their sum with
            # matching signs is a genuine off-stationary control.
            assert all(F(h*h, (1080*q)**2*a)*(H*H)/(Z-tau+i*H) > F(1,10000)
                       for Z in J)
    print(f'phase {phase}: actual anchors, both atoms, four near-resonant offsets and same-sign control')


geometric_atom()
fixture(73)
fixture(181)
assert F(8,3)-2*F(17,20) == F(29,30)
print('PASS: curved endpoint geometry and surviving private-anchor near-resonance')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: actual anchors, both atoms, four near-resonant offsets and same-sign control
phase 181: actual anchors, both atoms, four near-resonant offsets and same-sign control
PASS: curved endpoint geometry and surviving private-anchor near-resonance
~~~
