# Full rejected leaves at a common physical atom

Use the original critical gap-24 \(F_3\) chart, separately in phase \(73\) or \(181\bmod216\), with \(m=3\bmod5\), determinant \(Qw-uz=6\), primitive positive \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), \(a_0=A+36/A-12\). Put \(H=CX^{2/3}\), \(K=X^{1/3}\), \(E=1080\), \(L=1+\log X\). Use distinct split anchors \(q,q'\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), coprime to both pivots, with the original positive marked optional Brun coefficients and true hits \(q\mid m(m+24)\). Use the literal physical window \((Z,Z+H]\) and the common positive projected geometric edge, so on each side the signed upper-time coefficient is subtracted by the lower-time coefficient. The right factor is conjugated. Keep all pivot masks and the exact mode deletions \(q\mid h,\ q'\mid h',\ Q/d\mid h,\ Q'/d\mid h'\), \(d=(Q,Q')\), together with any earlier narrow-band deletions. [Brun weights #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) · [Quotient mask #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Old bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345) · [Sharp prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

## Result and scope

Suppose two such rows share the same true marked physical atom \(m\sim X/2\), on the positive projected edge of each row. Assume \(a'_0-a_0\asymp X\), separated pivots \(|Q'-Q|\asymp\sqrt X\), and \(d=O(1)\). Take \(J\) centered at \(m\) with length \(\Delta=X^{7/8}\), and the exact rejected terminal leaves at \(\lambda=X^{-1/16}\) from the preceding dyadic construction for each of the four time choices separately. Their slope is \(r_*=\sqrt{A(m+iH-a_0)/(A'(m+i'H-a'_0))}\). Their common terminal side is \(\ell\in[\lambda,2\lambda)\), since the motion is \(O(\Delta/X)=O(X^{-1/8})\). Their masks are frozen from \(J\) in the independent-start product of means. [Separated tiles](https://github.com/Samsen879/a303656/pull/3185) · [Exact rejected leaves](https://github.com/Samsen879/a303656/pull/3193)

For each row let \(I\) be its fixed positive critical frequency corridor expressed in physical linear frequency
\[
 \omega_h=\frac{h}{2E q\sqrt{A(m-a_0)}} .
\]
Write \(I'\) for the partner's. The full signed centered sum of **all literal rejected leaves at this native row pair**, with all true lifts and all four time signs, is
\[
 \boxed{\displaystyle
 \frac{w_q(A)w_{q'}(A')}{4\pi^2\Delta}
       \int_{I\cap I'}\frac{|e(H\omega)-1|^2}{\omega^2}\,d\omega
       +o\bigl(w_q(A)w_{q'}(A')H/\Delta\bigr) .}
 \tag{1}
\]
Here \(e(t)=\exp(2\pi i t)\). The example below realizes both phases and an overlap containing \(H\omega\in[2/5,1/2]\), with a main term \(\asymp w_q(A)w_{q'}(A')H/\Delta>0\).

The isolated matched harmonic from the macroscopic coherence argument has scale \(w_q(A)w_{q'}(A')\sqrt{HX}/(q q' K^2\Delta)\) on this pair. Its complement in the full leaves therefore has the same positive main term (1), larger by order \(q q' X^{1/2}\). This full-leaf evaluation applies to the common-atom pairs. The earlier many-row coherent packet remains a separate sum. The latter need not have any common hit. Its exact outstanding signed sum is specified below.

## Isolating the matched harmonic

For any row choose a determinant-six origin \((z_{\rm o},w_{\rm o})\equiv(2,2)\bmod216\), and let \(\mathcal R_q\) be its actual bottom-shift roots modulo \(q\). For \(h=E h^\flat>0\), put
\[
 c_h=\frac{4w_q(A)}{2\pi i h}
      e\!\left(\frac{h(z_{\rm o}+6u/A)}{E qQ}\right)
      \sum_{j\in\mathcal R_q}e(h^\flat j/q),
 \qquad
 \psi_h(Z)=\frac{h}{E q\sqrt A}\sqrt{Z-a_0}.
\]
There are four base digits in each phase, and the private sum is independent of the base digit because \(E\mid h\). At each row choose a nonzero residue \(h^\flat\bmod q\) with mark sum of modulus at least 1 by Parseval. Along that progression match \(\psi_h'(m)=\mu/H+O(X^{-11/12})\) for a fixed \(\mu\in(2/5,1/2)\); there are enough choices within \(O(qX^{1/12})\) of the target to avoid the old bands. For bounded \(d\) the quotient moduli exceed the whole critical bands by a power. The motion of the four time versions of the derivative ratio is smaller than \(\lambda\); these harmonics lie in their rejected leaves.

Write \(\Phi=-(\psi_h-\widetilde\psi_{h'})\), where the tilde denotes the partner phase. The exact signed centered contribution of these two harmonics is \(S+o(|S|)\), where
\[
 S=\frac{c_h\overline{c_{h'}}\,|e(-\mu)-1|^2}
          {\Delta\sqrt{|\Phi''(m)|}}\,
       e\bigl(\Phi(m)+\operatorname{sgn}(\Phi'')/8\bigr).
 \tag{2}
\]
This is exactly the stationary main term of the earlier coherent subpacket, with the physical time signs already combined. Indeed \(|\Phi''(m)|\asymp1/(HX)\), and the two first derivatives agree to \(O(X^{-11/12})\). Taylor expansion within \(X^{1/200}\sqrt{HX}\) of \(m\), the first-derivative bound on the tails, and the Fresnel integral give (2). The prefix-rounding relative error \(O(X^{-1/6})\), time-shift relative error \(O(X^{-1/8})\), and independent product of means are smaller than \(\sqrt{HX}/\Delta\). The same reasoning gives the exact selected-piece split on the earlier clusters, where the unresolved complement uses the same literal leaves. [Coherence antecedent](https://github.com/Samsen879/a303656/pull/3198), SHA-256 2b78bdf87a59dc7b33e09d83fa48715661d269a8c69b7d8de27e19972bda5e6b.

## A uniform full-leaf approximation at the common hit

Fix one row, time \(i\), and a leaf coordinate interval of width \(\ell\) in \(|h|/(qK)\), clipped by the original corridor. Its literal integer interval, before holes, has \(O(qK\ell)\) entries. At a base digit \(z_0\bmod E\) with actual anchor lift \(\zeta\bmod qQ\), its exact coefficient of each \(h\) is
\[
 \frac{w_q(A)}{qQ}\frac{e(h(\zeta-M_i(Z))/(qQ))}{e(h/(qQ))-1},\qquad
 f_i(Z)=\frac{-6u/A+Q\sqrt{(Z+iH-a_0)/A}-z_0}{E}.
 \tag{3}
\]
Use the exact included prefix \(M_i=\lfloor f_i\rfloor\) or the excluded-prefix convention where appropriate, and keep the literal disk signs externally. At \(Z=m-iH\) the true-hit lift has \(f_i=\zeta\) for an appropriate integer representative. Every other marked lift is at circular distance \(\gg Q\) in the \(t=(z-z_0)/E\) coordinate throughout \(J\). In fact distinct determinant bottoms differ by integer shifts of \((Q,u)\), and the positive projected disk edge traverses \(o(1)\) such shifts during \(J+ [0,H]\). The distance assertion has constant depending on fixed \(E\).

For the true hit, geometric summation with the exact integer endpoints gives the pointwise bound
\[
 \ll w_q(A)\min\{\ell,H/(1+|Z+iH-m|)\}.
 \tag{4}
\]
Here the distance from \(M_i\) to the hit is comparable to \(|Z+iH-m|/\sqrt X\) once this exceeds a fixed constant; the bound \(\ell\) covers the exact atom. The amplitude in (3) has size and variation \(O(w_q(A)/(qK))\). Every other lift gives \(O(w_q(A)/K)\) by the same summation at distance \(\gg Q\). Neutral indices \(h=qk\) must be subtracted. Their exact reduction to the base lift makes their total at most \(O(1/q)\) times the envelope in (4) plus \(O(w_q(A)/(qK))\), with the bounded private multiplicity included. The old optional narrow holes contribute in supremum \(O(w_q(A)X^{-1/4}/q)\), by their literal \(O(X^{1/12})\) index count. The quotient deletion is empty here because \(Q/d\gg\sqrt X\) and \(d=O(1)\). These are estimates of the actual discarded Fourier labels after the algebraic splitting.

Set \(B=H/\ell\) and \(R=X^{1/200}\). The true-hit part outside \(|Z-m|\le RB\) has squared \(L^2(J)\) norm \(O(w_q(A)^2 H\ell/R)\) by (4). The linearized continuum function has this same bound on the entire real-line tail by integration by parts in \(\omega\). On \(|Z-m|\le RB\), use the exact identity at the hit, Taylor expand the real disk edge there and use \(|M_i-f_i|\le1\) only in estimating the error. The linear phase is \(-\omega_h(Z+iH-m)\). The quadratic error per critical harmonic is \(O(HR^2/(X\ell^2)+X^{-1/6})\) including the prefix floor. Expansion of the denominator in (3) has the same relative \(O(X^{-1/6})\) allowance. Summing those errors in the interval gives a supremum error at most \(w_q(A)\ell\) times that bound.

Replacing the linearized frequency lattice by its integral incurs supremum \(O(w_q(A)(1+R)/(qK))\): the integrand in \(h\) is \(h^{-1}e(-\omega_h(Z+iH-m))\), and total variation plus two endpoint weights on this interval are \(O((1+R)/(qK))\). Thus the exact full-leaf factor, including the literal holes, is approximated on \(J\) by
\[
 G_i(Z)=\frac{w_q(A)}{2\pi i}
        \int_{I_{\rm leaf}} e(-\omega(Z+iH-m))\frac{d\omega}{\omega},
 \tag{5}
\]
with \(L^2(J)\) error \(o(w_q(A)\sqrt{H\ell})\), uniformly over every leaf interval, even a clipped one. In detail, the local supremum allowances divided by \(w_q(A)\ell\) are multiplied by \(O(\sqrt R)\) in this norm and tend to zero. The neutral part uses (4), and the other marks and old holes are bounded in \(L^2\) using their suprema times \(\sqrt\Delta\). The last two relative factors are \(O(\sqrt{\Delta/(H\ell)}/K)\) and \(O(\sqrt{\Delta/(H\ell)}X^{-1/4}/q)\), both tending to zero. This proves the approximation for the original sharp prefixes, including equality atoms.

## Summing the literal rejected leaves

For a fixed time pair and one literal leaf use (5) for both factors and extend their product integral to the real line by the \(L^2\) tail bound. Plancherel gives its normalized main term
\[
 \frac{w_q(A)w_{q'}(A')}{4\pi^2\Delta}
 \int_{I_{\rm leaf}\cap I'_{\rm leaf}}
        e((i'-i)H\omega)\frac{d\omega}{\omega^2}.
\]
The error is \(o(w_q(A)w_{q'}(A')H\ell/\Delta)\) per leaf. For independent-start centering each exact factor has \(L^1(J)/\Delta\ll w_q(A) H\log X/\Delta\) by (4) and the other-lift and hole bounds. The product of means is within that same leaf error since \(H(\log X)^2/(\ell\Delta)\to0\).

For every physical frequency \(\omega\in I\cap I'\), the corresponding point of the two reduced frequency coordinates is on the exact linear-frequency equality line at the common hit \(m\). It differs from the reference line of any time pair at \(Z_*=m\) by \(O(H/X)=o(\lambda)\) in the normalized coordinates. Consequently the square containing it and every ancestor fail the acceptance test for each time pair. Each time's rejected half-open leaves cover that diagonal once, up to endpoints of measure zero for the integrals. Actual integer endpoints and their holes have already been included in the per-leaf error. There are \(O(1/\ell)\) leaves, so their uniform errors sum to \(o(w_q(A)w_{q'}(A')H/\Delta)\). Finally the four original time signs give \(|e(H\omega)-1|^2\). This proves (1) with independent-start centering.

## Native construction with one sharp atom in both pivots

Use \(u=Q-3\), \(z=2+jQ,\ w=2+j(Q-3)\) with \(j=370\) for phase 73 and \(j=100\) for phase 181. The signed two-square representations of \(m,m+24\) are
\[
 a+ib=(Q-w)+i(u+z),\qquad c+id_2=(Q+w)+i(u-z).
\]
Let \(\xi=g+iB_g\), \(g=2162161,\ B_g=2160\), \(N_g=g^2+B_g^2\). Impose \(\xi\mid a+ib\) by the linear congruence in \(Q\bmod N_g\) obtained from \(i=-g/B_g\bmod N_g\). The two linear coefficients are units, checked exactly in the replay. Replace \(a+ib\) by \(\bar\xi(a+ib)/\xi\) and keep \(c+id_2\). The new top and bottom are obtained by half-sums and half-differences. Since \(\xi\equiv\bar\xi\equiv1\bmod2160\), these are integers with the original top residues. The new determinant is six and its primitive top follows from those residues. The sign of \(Q'-u'\) is positive for large \(Q\), since its leading coefficient is \(2(B_g^2j+gB_g)/N_g>0\). Both bottom projections are positive. The affine pivot \(Q'\) has slope greater than 1 and intercept \(-B_g(B_g(3j-2)+g)/N_g\ne0\), so \(d=O(1)\) and the pivots are separated.

Choose \(Q\equiv659\bmod1080\); the prescribed \(j\) gives the required phase and residue at 5. At a split anchor the old representation imposes a product of two linear factors in \(Q\), with at least one root modulo the anchor. Exclude the finitely many primes dividing the fixed resultants with \(Q=0\) or \(Q'=0\); the resultants are nonzero because \(a,b\) are real affine functions with no common zero. Specify such roots for two distinct anchors, and combine by CRT with the Gaussian and native congruences. The mesh is \(O(qq')=o(\sqrt X)\), so one can place \(m\sim X/2\). Then both norm ranges hold, and the difference of top norms is a fixed positive multiple of \(X\). For the explicit critical corridor \([700,1100]X^{-1/6}\) the resulting physical overlap contains \(H\omega\in[2/5,1/2]\) for both phases. The replay checks this by squaring the endpoint comparisons, and checks the exact shared atom for both true anchors.

The proof of (1) keeps the endpoints of any prescribed critical corridor. For a narrower fixed common corridor, enlarge \(g\) in its residue class modulo \(2160\cdot 2(100^2+1)\cdot 2(370^2+1)\). The divisor congruence remains soluble: every prime that could divide its linear coefficient and \(N_g\) must divide \(2(j^2+1)\), and the residue class preserves the verified nonvanishing there. The two physical frequency scales then approach each other, since the rotation angle tends to zero, with a fixed nonzero macroscopic offset once \(g\) is frozen. This gives an open overlap inside the prescribed corridor and hence a subinterval at positive distance from the zeros \(H\omega\in\mathbb Z\). The replay uses the explicit fixed corridor given above.

## The no-hit part of the earlier barrier reduces to band boundaries

There is also an isolation at the scale of (2) for a different subcase of the earlier macroscopic clusters. Assume \(d=O(1)\), and that on the chosen positive edge of each row no base phase mark lies within a fixed positive fraction of one determinant-bottom shift of the real disk targets over \(J+[0,H]\). This holds on the earlier concrete \(Q\sim\sqrt X/100,\ Q'\sim\sqrt X/50,\ u=Q-3,\ u'=Q'-3\) runs at \(J\) centered \(X/2\): the targets in the shift coordinate approach \(50\) and \(25\), while neither is a base phase root in either phase. Below and above those two integers, all other possible shifts stay at distance at least a fixed positive constant. The replay checks native separated pivots with bounded gcd in this subcase.

For each time, true lifted mark, and retained continuous interval, set \(\theta=(\zeta-M_i)/(qQ)\) with the actual integer prefix. Split nonneutral sums as full minus multiples of \(q\). In either arithmetic interval \(h=h_0+gt\), \(g=1\) or \(q\), use \(z=e(g\theta)\), \(a_t=w_q(A)/(qQ(e(h/(qQ))-1))\), with the fixed common factor \(e(h_0\theta)\) carried along. The exact first summation by parts is
\[
 \sum_{t=l}^u a_t z^t
 =\frac{a_l z^l-a_u z^{u+1}}{1-z}
    +\frac{1}{1-z}\sum_{t=l+1}^u(a_t-a_{t-1})z^t.
\]
The first term is the boundary waveform. There are at most \(P=N+1\) intervals per tile side when the old \(\#3155\) bands have at most \(N\) components. The no-hit assumption gives \(\|q\theta\|\gg1\) and \(\|\theta\|\gg1/q\) along the entire real start range, including the sharp prefix values. A second summation by parts and the first and second derivatives of \(a_h\) then bound the remainder by \(O(w_q(A)/K^2)\) for \(g=1\), and \(O(w_q(A)/(qK^2))\) for \(g=q\). Indeed the first differences and their total variation are \(O(w_q(A)/(q^2K^2))\) for \(g=1\), and \(O(w_q(A)/(qK^2))\) for \(g=q\). The leading boundary suprema are respectively \(O(w_q(A)/K)\) and \(O(w_q(A)/(qK))\).

Define \(\mathcal B\) as the exact centered cross-covariance of these boundary waveforms on all the time-signed rejected leaves, with the actual endpoint frequencies and all marks. This symbol includes the neutral subtractions and old-band interval boundaries, and the quotient deletion is empty for bounded \(d\). The per-tile product error is \(O(P^2w_q(A)w_{q'}(A')/K^3)\) at both same and independent starts. Hence the full error is \(O(P^2 w_q(A)w_{q'}(A')/(K^3\ell))\). Its ratio to the matched scale \(|S|\) in (2) is \(O(P^2 qq'X^{-11/48})=o(1)\) even at the earlier cap \(P\ll1+X^{1/12-2b-\sigma}\) for any fixed \(\sigma>0\). We obtain the precise signed reduction
\[
 C_{\rm complement}=-S+\mathcal B+o(|S|).
 \tag{6}
\]
Thus the boundary covariance, not an uncontrolled absolute interior error, decides the cancellation on these bounded-gcd no-hit pairs. In particular the precise remaining estimate for cancellation is \(\mathcal B=o(|S|)\). Individual waveforms in \(\mathcal B\) have sharp floors and piecewise frequency endpoints; establishing their signed sum at that scale remains open. The common-atom evaluation above supplies a genuine adverse to extending the no-hit denominator bound uniformly.

## Exact algebra for the unresolved general complement

An exact jump transform locates the outstanding estimate for row pairs outside the common-atom calculation. On the positive edge (3), for every base digit and every integer tick \(n\) in the real-start interval, the \(Z\)-location is
\[
 u_n=a_0-iH+\frac{A}{Q^2}(En+z_0+6u/A)^2 .
\]
A lift's jump is \(-w_q(A)e(h(\zeta-n)/(qQ))/(qQ)\) up to the literal edge sign. This follows by differencing the exact two consecutive integer prefixes, including the chosen equality convention. For \(J=[a,b]\), the centered inner product of the two corresponding step functions is exactly
\[
 K_J(u,v)=\frac{(\min(u,v)-a)(b-\max(u,v))}{\Delta^2},\qquad u,v\in J .
\]
Initial constants disappear in centering. Thus for each time pair and tile, the full signed covariance equals this kernel summed against the two literal finite jump polynomials. For example the first polynomial is \(-w_q(A)/(qQ)\sum_{h\text{ retained in the tile}} e(h(\zeta-n)/(qQ))\). Sum over all retained marks, ticks, tiles, and time signs. The exact complement of any isolated harmonic pair is given by subtracting its one exponential product in this formula. It uses the literal bands and independent means, including when the two rows have no common atom.

For the native common atom, a tile containing the matched line in its interior has a true-hit diagonal in the jump formula from the two atoms \(m-H,m\) on each side. This diagonal alone contributes
\[
 \frac{w_q(A)w_{q'}(A')}{qQ\,q'Q'}\,
  N_1N_2\,\frac{H}{\Delta}(1-H/\Delta),
\]
where \(N_1,N_2\) are its exact retained frequency counts. Removing the selected pair replaces \(N_1N_2\) by \(N_1N_2-1\). With \(N_1\asymp qK\ell,\ N_2\asymp q'K\ell\), this one sharp term already exceeds the scale in (2) by order \(qq'X^{1/24}\). Formula (1) evaluates the full sum in this case. For the previous macroscopic cluster packet, an estimate that its complement is smaller than the selected main requires the aggregate of the exact jump polynomials with the selected products removed to be \(o(|\sum S|)\), with \(S\) as in (2); cancellation of the selected main instead requires that aggregate to equal \(-\sum S+o(|\sum S|)\). Neither aggregate bound is established here. The common-atom calculation rules out a uniform claim of a smaller complement on general native row pairs.

## Exact offline replay

~~~python
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H, K = V**96, V**64, V**32
Q1, Q2, E = 29, 37, 1080
# beta = 1/96 and b = 1/176 put both anchors in [X^b, 2 X^b).
assert Q2**11 < 2**11*V**6 < (2*Q1)**11
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2,isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def crt(base, step, value, modulus):
    return base+step*((value-base)*pow(step,-1,modulus) % modulus)


def last_below(base, step, value, target):
    lo, hi = 0, 1
    assert value(base) <= target
    while value(base+hi*step) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if value(base+mid*step) <= target:
            lo = mid
        else:
            hi = mid
    return base+lo*step


def optional_weight(s, t, q):
    a = s*s+t*t
    roots = {p: 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
             for p in PRIMES}
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += variables[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k,u in upper.items() if k != i)
        for i,value in correction.items()
    )
    assert brun < 0
    return -y[q]*brun*(1-F(roots[q],q))


def threshold(row, endpoint):
    s,t,a,_,_,z0,_ = row
    radius = isqrt(s*s*(a*(endpoint+12-a)-36))
    return ((radius-6*t)//a-z0)//E

def ge_linear(x, y, threshold, ratio2):
    # Compare x - sqrt(ratio2)*y with threshold for y >= 0.
    shifted = x-threshold
    return shifted >= 0 and shifted**2 >= ratio2*y*y


def le_linear(x, y, threshold, ratio2):
    shifted = x-threshold
    return shifted <= 0 or shifted**2 <= ratio2*y*y


def tile_sign(a,b,width,ratio2,margin):
    if ge_linear(a,b+width,margin,ratio2):
        return 1
    if le_linear(a+width,b,-margin,ratio2):
        return -1
    return 0


def rejected_leaf(x,y,ratio2,eta):
    assert 0 <= x < 16 and 0 <= y < 16
    a,b,width = F(0),F(0),F(16)
    while True:
        if tile_sign(a,b,width,ratio2,32*width):
            return None
        if width < 2*eta:
            assert width >= eta
            return a,b,width
        width /= 2
        if x >= a+width:
            a += width
        if y >= b+width:
            b += width


def multiple_count(lo,hi,m):
    return hi//m-(lo-1)//m if lo <= hi else 0


G, BG = 2162161, 2160
NG = G*G+BG*BG


def old_coordinates(Q,j):
    u = Q-3
    z,w = 2+j*Q,2+j*u
    return Q-w,u+z,Q+w,u-z


def rotated_numerators(a,b):
    return (G*G-BG*BG)*a+2*G*BG*b,(G*G-BG*BG)*b-2*G*BG*a


def anchor_root(j,q):
    for Q in range(1,q):
        a,b,c,_ = old_coordinates(Q,j)
        num,_ = rotated_numerators(a,b)
        pivot_prime = (num+NG*c)*pow(2*NG,-1,q) % q
        if pivot_prime and (a*a+b*b) % q == 0:
            return Q
    raise AssertionError("no legal split anchor root")


def row(phase,Q,u,z,w,q,m):
    A = Q*Q+u*u
    assert 0<u<Q and gcd(Q,u) == 1 and Q*w-u*z == 6
    assert (Q % E,u % E) == (659,656)
    assert (Q-w)**2+(u+z)**2 == m
    assert (Q+w)**2+(u-z)**2 == m+24
    assert (m % 216,m % 5,m*(m+24) % q) == (phase,3,0)
    assert X//10**6 <= A <= X//1000
    assert Q*z+u*w > 0 and optional_weight(Q,u,q) > 0
    a0 = A+F(36,A)-12
    return Q,u,A,a0,m,z % E,(z-z % E)//E


def construct(phase):
    j = {73:370,181:100}[phase]
    complex_i = -G*pow(BG,-1,NG) % NG
    coeff = (1-j+complex_i*(1+j)) % NG
    gaussian_root = (complex_i-(3*j-2))*pow(coeff,-1,NG) % NG
    a,step = 659,1080
    for residue,mod in ((gaussian_root,NG),(anchor_root(j,Q1),Q1),
                        (anchor_root(j,Q2),Q2)):
        a,step = crt(a,step,residue,mod),step*mod

    def norm(Q):
        x,y,_,_ = old_coordinates(Q,j)
        return x*x+y*y

    Q = last_below(a,step,norm,X//2)
    m = norm(Q)
    a,b,c,d2 = old_coordinates(Q,j)
    an,bn = rotated_numerators(a,b)
    assert an % NG == bn % NG == 0
    ap,bp = an//NG,bn//NG
    assert (ap-a) % 2160 == (bp-b) % 2160 == 0
    Qp,up,zp,wp = (ap+c)//2,(bp+d2)//2,(bp-d2)//2,(c-ap)//2
    left = row(phase,Q,Q-3,2+j*Q,2+j*(Q-3),Q1,m)
    right = row(phase,Qp,up,zp,wp,Q2,m)
    d = gcd(Q,Qp)
    assert BG*(BG*(3*j-2)+G) % d == 0
    assert Qp-Q > V**46 and gcd(Q*Qp,Q1*Q2) == 1
    return left,right,d


def mu_squared(row,h,q):
    Q,u,A,a0,m,_,_ = row
    return F((H*h)**2,4*E*E*q*q)/(A*(m-a0))


def h_near(row,mu,q,n):
    guess = F(4*E*E*q*q)*mu*mu*row[2]*(row[4]-row[3])/H**2
    h0 = isqrt(floor(guess))
    return next(h for h in range(h0,h0+5) if h % q and h % n)


def phi_line_square(row,mu):
    Q,u,A,a0,m,_,_ = row
    return F((2*E*V**16)**2)*mu*mu*A*(m-a0)/(H*H*Q*Q)


def verify_atoms(row,q,h):
    Q,u,A,a0,m,z0,t = row
    assert threshold(row,m) == t and threshold(row,m-1) == t-1
    counts = (int(t <= threshold(row,m))-int(t <= threshold(row,m-H)),
              int(t <= threshold(row,m+H))-int(t <= threshold(row,m)))
    assert counts == (1,0)
    assert (h*(t-t)) % (q*Q) == 0
    assert (h*(t-(t-1))) % (q*Q) == h


def cases(phase):
    left,right,d = construct(phase)
    m = left[4]
    assert right[4] == m
    length = V**84
    early,late = F(m)-F(length,2),F(m)+F(length,2)
    assert X//3 < early < m-H < m < late < X
    assert F(X,10**8) < right[3]-left[3] < F(X,1000)

    # The continuous overlap [2/5, 1/2] in units of H*omega.
    for side in (left,right):
        assert 700**2 < phi_line_square(side,F(2,5))
        assert phi_line_square(side,F(1,2)) < 1100**2

    lam = F(1,V**6)
    Q,Qp = left[0],right[0]
    n,np = Q//d,Qp//d
    assert n > F(1100*Q1*Q,V**16) and np > F(1100*Q2*Qp,V**16)
    h = h_near(left,F(9,20),Q1,n)
    hp = h_near(right,F(9,20),Q2,np)
    assert h % Q1 and hp % Q2 and h % n and hp % np
    x,y = F(h,Q1*K),F(hp,Q2*K)
    leaves = []
    for i in (0,1):
        for ip in (0,1):
            tau,taup = left[3]-i*H,right[3]-ip*H
            def r2(z):
                return F(left[2]*(z-tau),right[2]*(z-taup))
            r = r2(m)
            r0,r1 = r2(early),r2(late)
            assert min(r,r0,r1) > F(1,16)
            assert max(2*abs(r0-r),2*abs(r1-r),F(length)*abs(taup-tau)/X**2) < lam
            assert ge_linear(x,y,-lam/10,r) and le_linear(x,y,lam/10,r)
            leaves.append(rejected_leaf(x,y,r,lam))
    assert leaves[0] is not None and all(leaf == leaves[0] for leaf in leaves)
    a,b,ell = leaves[0]

    # Literal frequency interval counts, including a #3155 band in the left leaf.
    for pivot,q,lower,chosen in ((Q,Q1,a,h),(Qp,Q2,b,hp)):
        low,high = ceil(lower*q*K),ceil((lower+ell)*q*K)-1
        assert low <= chosen <= high
        assert F(700,V**16) < F(low,q*pivot) <= F(high,q*pivot) < F(1100,V**16)
        if q == Q1:
            mid = max((low+(high-low)//4,low+3*(high-low)//4),
                      key=lambda x: abs(x-chosen))
            half = F(pivot,2*V**42)
            band_lo,band_hi = ceil(mid-half),floor(mid+half)
            assert low < band_lo < band_hi < high and not band_lo <= chosen <= band_hi
            removed = multiple_count(band_lo,band_hi,1)-multiple_count(band_lo,band_hi,q)
            assert removed > V**4
        else:
            removed = 0
        kept = multiple_count(low,high,1)-multiple_count(low,high,q)-removed
        assert kept > q*K*ell/3

    verify_atoms(left,Q1,h)
    verify_atoms(right,Q2,hp)
    s,t = m-H,m
    def bridge(u,v):
        return (min(u,v)-early)*(late-max(u,v))/length**2
    assert bridge(s,s)-2*bridge(s,t)+bridge(t,t) == F(H,length)*(1-F(H,length)) > 0


assert F(2,3)-F(7,8) == -F(5,24)
assert F(5,6)-F(2,3) == F(1,6)
assert F(4,3)-1-F(2,16)-F(1,6) == F(1,24)
def nohit_control(phase):
    # Concrete pivot centers from the earlier coherence replay.
    a,step = crt(crt(659,1080,1,Q1),1080*Q1,1,Q2),1080*Q1*Q2
    Q = a+step*((V**48//100-a)//step)
    Qp = 2*Q-659
    assert gcd(Q,Qp) <= 659 and gcd(Q*Qp,Q1*Q2) == 1
    center = F(X,2)
    delta = V**84
    for p,j in ((Q,50),(Qp,25)):
        def norm(k):
            a,b,_,_ = old_coordinates(p,k)
            return a*a+b*b
        assert norm(j-F(1,4)) < center-F(delta,2)
        assert norm(j+F(1,4)) > center+F(delta,2)+H
        assert (181+76*j+185*j*j) % 216 != phase


def abel_identity():
    a = [F(1,3),F(2,7),F(-5,13),F(1,11)]
    direct = [a[0]]+[a[j]-a[j-1] for j in range(1,len(a))]+[-a[-1]]
    expected = [F(0)]*(len(a)+1)
    for j,a_j in enumerate(a):
        expected[j] += a_j
        expected[j+1] -= a_j
    assert direct == expected


abel_identity()
for phase in (73,181):
    cases(phase)
    nohit_control(phase)
    print(f"phase {phase}: true shared atom, full overlap and four identical rejected leaves")
print("PASS: marked signs, genuine holes, exact jump covariance and no-hit boundaries")
~~~

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: true shared atom, full overlap and four identical rejected leaves
phase 181: true shared atom, full overlap and four identical rejected leaves
PASS: marked signs, genuine holes, exact jump covariance and no-hit boundaries
~~~
