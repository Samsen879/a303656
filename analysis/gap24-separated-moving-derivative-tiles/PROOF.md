# Signed dyadic tiles away from the moving derivative match

Use the original critical \(F_3\) gap-24 chart. The phase is \(73\) or \(181\bmod216\), separately. Keep \(m=3\bmod5\), \(Qw-uz=6\), the positive primitive top \(0<u<Q\), \((Q,u)\equiv(659,656)\bmod1080\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and \(a_0=A+36/A-12\). Use the true anchor gate \(q\mid m(m+24)\) and the original marked Brun weight \(w_q(A)\). Set \(H=CX^{2/3}\), \(K=X^{1/3}\), \(E=1080\), \(L=1+\log X\), and take \(J\subset[X/3,X]\) with real length \(\Delta\ge(\log\log X)X^{17/20}\). The original half-open window is \((Z,Z+H]\). For sufficiently large \(X\), \(a_0\le Z-H\) holds on every such top at every \(Z\in J\). Anchors \(q,q'\in[X^b,2X^b)\) are distinct split primes, \(\beta/2<b<\beta<1/87\), coprime to both pivots. Keep all earlier pivot masks, in particular \(d=(Q,Q')\le D_0=X^{1/6+\delta}\), \(\delta<1/6-2b\). The exact frequency masks in this proof are \(q\nmid h,\ q'\nmid h',\ Q/d\nmid h,\ Q'/d\nmid h'\). [Pair masks #3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d) · [Quotient projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Sharp endpoints #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

## Sector and bound

Fix any pair \(i,i'\in\{0,1\}\) of endpoint times and any two signed disk edges with opposite principal phase signs. Put \(\tau=a_0-iH,\ \tau'=a'_0-i'H,\ s=\tau'-\tau\). Use the entire fixed critical corridor on each side, \(|h|/(qQ),|h'|/(q'Q')\asymp X^{-1/6}\), in the coordinates
\[
 x=\frac{|h|}{qK},\qquad y=\frac{|h'|}{q'K},\qquad
 r(Z)=\sqrt{\frac{A(Z-\tau)}{A'(Z-\tau')}} .
\]
These coordinates lie in a fixed compact positive rectangle. For \(Z_*\) the midpoint of \(J\) let \(r_*=r(Z_*)\), and set
\[
 \nu=\frac{\Delta |s|}{X^2},\qquad
 \eta=\max\bigl(\lambda,\nu,\sup_{Z\in J}|r(Z)-r_*|\bigr),
 \qquad 0<\lambda\le1.
\]
The mask for a row pair is the following exact union of dyadic squares in \((x,y)\). Begin with a fixed half-open bounding square. Accept a square of side \(\ell\) if the minimum of \(|x-r_*y|\) over its closure is at least \(C_0\ell\), where \(C_0\) is fixed and sufficiently large for the corridor. Subdivide only unaccepted squares. Stop with the smallest side in \([\eta,2\eta)\); if \(\eta\) exceeds the initial side the mask is empty. The edges of the accepted squares use their original half-open convention. Intersect separately with the two true critical corridors and quotient masks. Every point of the original product corridor with \(|x-r_*y|\ge C_1\eta\) belongs to an accepted square, whenever such points exist. There is no upper bound on \(|s|\) beyond the native rows. Any mask depending only on the row pair, such as a dyadic bound on \(|s|\), can be imposed throughout.

In addition, allow the earlier #3155 optional narrow bands to be deleted literally. Let \(P\ge1\) bound the number of remaining intervals on each side after intersecting a tile with the corridor and making these deletions, before the congruence masks. One can take \(P=N+1\) if at most \(N\) narrow intervals per anchor were deleted. [Earlier bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345)

The exact signed centered covariance on this tile union satisfies
\[
 \ll_\epsilon \frac{P^2 X^{4/3+\epsilon}}{L^4}
 \left(\frac{H}{\Delta\lambda^2}+\frac{X^{-1/6}}{\lambda}\right).
 \tag{1}
\]
With \(P=O(1)\), take \(\lambda=X^{-\gamma}\) for any fixed \(0<\gamma<11/120\) to obtain \(o(H^2/L^4)\). If \(P\ll X^p\), the two sufficient strict inequalities are \(2p+\gamma<1/6\) and \(2p+2\gamma<11/60\). With the full #3155 interval-count allowance, one may take \(p=\max(0,1/12-2b-\sigma)\) from that proof. For example \(\gamma=b\) works throughout the inherited \(b\) range. This is a signed full-sum estimate for the stated mask, including some \(|s|\asymp X\) and \(\bigl||h|/q-|h'|/q'\bigr|\asymp K\) sectors. In that example \(T\) and \(D\) in the preceding \(TD\) bound would both have order \(X^{1/3}\). A moving derivative neighborhood of width \(O(\max(\lambda,\nu))\) remains, since \(r\) changes by \(O(\nu)\).

## Uniform single-side interval envelopes with the exact masks

Fix a true base phase digit \(z_0\bmod E\). Write \(z=z_0+Et\), with a genuine inverse digit \(\zeta_0\bmod Q\) and its allowed anchor lifts \(\zeta_q\bmod qQ\). For a chosen real disk edge let
\[
 f=\bigl(-6u/A+\sigma_e Q\sqrt{Z-\tau}/\sqrt A-z_0\bigr)/E .
\]
The exact prefix \(M\) is \(\lfloor f\rfloor\) for an included edge or \(\lceil f\rceil-1\) for an excluded edge, with its literal disk sign. Thus \(|M-f|\le1\). With \(e(x)=\exp(2\pi i x)\), the exact coefficient is the exponential \(e(h(\zeta_q-M)/(qQ))\) times \(w_q(A)/(qQ(e(h/(qQ))-1))\). The continuous coefficient uses the exponential with \(f\) and amplitude \(w_q(A)/(2\pi i h)\). These are formulas for the same marked edge.

For a whole or partial interval let \(t_q\equiv\zeta_q\bmod qQ\) be nearest \(f\), and \(t_0\equiv\zeta_0\bmod Q\) nearest \(f\). Define
\[
 b_q=\min(1,Q/(K|t_q-f|)),\qquad
 B=\min(1,Q/(K|t_0-f|)).
\]
At zero distance the corresponding value is 1. The full signed geometric interval has envelope \(b_q\), after normalizing its length by \(qK\). The excluded neutral interval \(h=qk\) has envelope \(B/q\) after that same normalization. This follows from summing the actual \(k\)-phases; the private anchor digit is constant modulo \(Q\) in that sum. Use the difference for \(q\nmid h\). For the deletion \(n=Q/d\mid h\), the entire positive or negative critical corridor contains at most \(O(qK/n)\) multiples of \(n\). There is no \(+1\) loss, since the interval is away from zero and the literal magnitudes are bounded by \(CqK\). Restricting to the nonneutral indices only removes terms from this absolute count. After permitting \(P\) pieces for the old bands, the normalized envelope for any partial interval is bounded by
\[
 E_q(Z;d)=P(b_q+B/q)+d/Q.
 \tag{2}
\]
The estimate applies with the true marked lift and with all original integer deletions. It holds for geometric partial sums and, by one-dimensional Abel summation, with the factor \(w_q(A)/(2\pi i h)\) once multiplied by \(|w_q(A)|\). No smooth cutoff replaces those deletions.

The sharp prefix can be compared to the continuous one by an envelope **before** the product is integrated. Factor out the continuous exponential and put \(v=f-M,\ \theta=h/(qQ)\). The difference of amplitudes is
\[
 \frac{w_q(A)}{qQ}
 \left(\frac{e(v\theta)}{e(\theta)-1}-\frac{1}{2\pi i\theta}\right).
 \tag{3}
\]
For \(0\le v\le1\), the expression in parentheses and its first derivative are bounded uniformly near \(0\), by removing the common pole. Its supremum and one-variable total variation cost \(O(|w_q(A)|/(qQ))\) on the corridor. Thus (2) holds for the rounding difference with the extra factor \(K/Q=O(X^{-1/6})\). This comparison uses the actual \(v\) at each real start, including exact integer equality.

### Global envelope for two marked sides

Let \(W_*\ll(1+\log L)/L\) bound \(|w_q(A)|\). The genuine label correlation helps even before integrating. At fixed row and base mark all \(t_q=t_0+jQ\), \(|j|\ll X^b\). At a fixed such integer there is a unique actual determinant bottom and an integer \(m\gg X\) with \(m\ll X^{1+2b}\). Only \(O_b(1)\) anchors can divide \(m(m+24)\); for any such anchor the lift at that integer is unique. Consequently
\[
 \sum_{q,\mathrm{lifts}}(b_q+B/q)\ll_b B+\log(2X)/K .
\]
For the outer row sum, \(|t_0-f|\le RQ/K\) implies \(|m-(Z+iH)|\ll RH\) for \(1\le R\le K\), using \(m=a_0+(Qz+uw)^2/A\). The selected address injects into the signed ordered representations \((Q-w,u+z)\), \((Q+w,u-z)\) of \(m,m+24\). Each integer has \(O_\epsilon(X^\epsilon)\) such pairs by the two-square divisor bound. Dyadic summation gives a total of \(O_\epsilon(HX^\epsilon)\) for \(B+\log(2X)/K\) on all true rows and base marks. This bound is uniform in the literal real start. [Marked Brun bound #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd)

For one \(d/Q'\) factor in (2), fix the other row. Grouping \(d\mid Q\), there are \(O(X/d)\) partner tops whose pivot is divisible by \(d\). Their \(d/Q'\) sum is \(O_\epsilon(\sqrt X X^\epsilon)\). Include the \(O(X^b/L)\) prime anchor labels and the mark bounds on both sides. This mixed term costs \(O_\epsilon(P X^{7/6+b+\epsilon}/L^4)\). For two such factors there are \(O(X^2/d^2)\) pairs at each \(d\), and the product is \(O(d^2/X)\). The total cost is \(O_\epsilon(X^{7/6+\delta+2b+\epsilon}/L^4)\) after the anchors. This is within \(O_\epsilon(X^{4/3+\epsilon}/L^4)\) by the strict inherited \(\delta\) bound. The unrestricted product of the two main envelope terms uses the two outer sums just proved. Combining all terms gives
\[
 \sum_{\mathrm{row\ pairs,labels,lifts}}
   |w_q(A)w_{q'}(A')| E_q(Z;d)E_{q'}(Z';d)
 \ll_\epsilon P^2 X^{4/3+\epsilon}/L^4 .
 \tag{4}
\]
Here \(Z,Z'\) are any two allowed real starts. The distinct-label condition and any extra row mask can only decrease this envelope. All logarithms displaced by the prime and Brun bounds are absorbed in \(\epsilon\). No determinant coupling at a false projected bottom was used.

## Two-dimensional summation after integration by parts

The accepted squares of any one dyadic side \(\ell\) number \(O(1/\ell)\) per row pair. In fact an accepted square whose parent failed lies within \(O(\ell)\) of the line, and the root square is a bounded exception. The strip has area \(O(\ell)\) in the fixed box. The coverage claim follows by taking the lowest-level square through a point and using the Lipschitz bound on \(x-r_*y\). All accepted rectangles have \(|x-r(Z)y|\gg\ell\) with fixed sign throughout \(J\) because \(\ell\ge\eta\). This also holds after intersecting with the individual frequency bands.

Apart from a common sign the principal derivative on a tile is
\[
 \Phi'(Z)=\frac{\alpha(Z)}{H}(x-r(Z)y),
 \qquad
 \alpha(Z)=\frac{HK}{2E\sqrt A\sqrt{Z-\tau}} .
\]
Thus \(\alpha\asymp1\), \(\alpha'/\alpha=O(1/X)\), and \(r'(Z)=O(|s|/X^2)\) by direct differentiation. For a smooth multiplier on a frequency rectangle use the supremum plus one-variable edge variations and the integral of the absolute mixed derivative as its variation bound. For \([a,b]\times[c,d]\) one such norm is
\[
 |F(b,d)|+\int_a^b|\partial_xF(x,d)|\,dx
 +\int_c^d|\partial_yF(b,y)|\,dy
 +\int_a^b\int_c^d|\partial_x\partial_yF(x,y)|\,dy\,dx .
\]
Applying one-dimensional partial summation twice bounds the weighted sum by this norm times the two maximal partial sums. In particular it applies to prefixes with holes and exact integer endpoints.

On a tile of diameter \(O(\ell)\), the multiplier \(1/\Phi'\) has that variation bound \(O(H/\ell)\). Each differentiation of the reciprocal linear form in \(x,y\) costs one inverse \(\ell\), canceled by the corresponding interval length in the variation norm. Likewise
\[
 \left\|\Phi''/(\Phi')^2\right\|_{\mathrm{var}}
 \ll \frac{H}{X\ell}+\frac{H|s|}{X^2\ell^2}.
\]
Indeed differentiate \(\alpha(Z)(x-r(Z)y)/H\) in \(Z\); the \(\alpha'\) term has a single reciprocal and the \(r'\) term has a squared reciprocal. Integration by parts on the actual \(J\) gives two products at its real endpoints with multiplier \(1/(2\pi i\Phi')\), plus the integral with multiplier \(\Phi''/(2\pi i(\Phi')^2)\). Apply the two-dimensional Abel inequality **to the signed frequency sum** on each tile, using the exact partial-interval envelopes (2). The boundary multiplier, divided by \(\Delta\), costs \(O(H/(\Delta\ell))\). The mean of the interior multiplier costs the same since \(\Delta\le X\) and \(\nu\le\ell\). These constants are uniform in the start, row, marks and labels.

By (4), the \(O(1/\ell)\) rectangles at this resolution, even though their positions depend on the row pair, cost at most
\[
 \ll_\epsilon \frac{P^2X^{4/3+\epsilon}}{L^4}\frac{H}{\Delta\ell^2}.
\]
Only the uniform bound per rectangle is used when summing their number for each fixed row pair. The total over dyadic \(\ell\ge\lambda\) is the first term of (1). This retains cancellation between the harmonics inside each rectangle; a termwise derivative bound in the corridor would still carry the full row-pair census.

The sharp rounding contribution uses (3), then (4), at any two starts. The same tile count gives the \(X^{-1/6}/\lambda\) term of (1). For centering, average the two continuous factors separately for each rectangle. The derivative on each individual side is of size \(1/H\) and has relative derivative \(O(1/X)\). The identical integration by parts and one-variable Abel bound gives \(H/\Delta\) on each side, with the envelope at its actual endpoints plus its average. Apply (4) to independent starts and sum \(O(1/\ell)\) tiles at each scale. The resulting factor \((H/\Delta)^2/\lambda\) is within the first term of (1); the sharp mean corrections are covered by (3). Hence (1) is an estimate for the original centered contribution.

## Native controls

For asymptotic nonemptiness use the progression \(y=656\bmod1080,\ y=1\bmod653,\ y=0\bmod(4321^2+1080^2)\) in the rotated construction below. It gives both fixed top digits. Primitivity follows from that of \(2y-653+iy\) away from divisors of the rotation norm; at those divisors the preimage is \(-653\) and the rotated coordinates cannot both vanish. Place the first norm near \(X/10000\) and the other near twice the first, with mesh \(O(\sqrt X)\). Vary \(y'\) through \(X^{1/100}\) progression steps to obtain \(d<X^{1/100}\), since each divisor of \(Q\) of size at least \(X^{1/100}\) excludes \(O(1+X^{1/100}/d)\) values by the linear pivot formula, and there are \(X^{o(1)}\) such divisors. The two pivots stay separated by \(\asymp\sqrt X\). The genuine split anchor roots exist by \(Am=(Qz+uw)^2+(A-6)^2\), with a nonconstant linear bottom-shift residue when \(q\mid A\). The two base phase marks follow from a determinant-six origin \((2,2)\bmod216\) and the original residue-\(3\) restriction. Choose distinct anchors avoiding both pivots, which exclude only \(O_b(1)\) primes in the dyad.

Take nearly equal normalized \(\xi,\xi'\) strictly inside the prescribed critical band on a short admissible \(J\), for instance \(\Delta=X^{7/8}\). The two limiting values \(Q/\sqrt A\) and \(Q'/\sqrt{A'}\) differ, so the derivative gap in normalized coordinates is bounded away from zero on this example. The centered motion in the derivative ratio tends to zero, and these pairs eventually belong to accepted tiles. The prescribed approximate ratios can avoid the exact congruence masks and the old bands by shifting indices by \(O(X^{1/12})\), negligible on the \(qK\) scale. Thus the sector is genuinely present at macroscopic offsets.

The replay uses primitive determinant-six tops of the form \((2y-653+iy)(4321\pm1080i)\) with the actual top residues. It places \(A\sim X/10000\) and \(A'\sim2A\), uses distinct private anchors 29 and 37 in the same inherited dyad, and checks both phases, the positive marked coefficients and both literal integer cuts. It verifies exact gcd deletions separately on a native pair with nontrivial deleted critical frequencies. On the macroscopic-offset pair, a genuine nonneutral mode pair at almost equal \(\xi=|h|/(qQ)\) lies inside an accepted tile although its two reduced magnitudes differ by order \(K\). For the same two true rows, tuning the reduced index to the actual derivative ratio produces a second genuine pair with wide reduced difference that stays in the excluded midpoint strip. This is a negative control to a cutoff based only on the reduced-frequency difference. Neither the native control nor (1) estimates the signed contribution of the omitted moving derivative neighborhood.

## Exact offline replay

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import floor, gcd, isqrt, prod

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


def address(phase, top, bottom, q):
    s,t = top
    z,w = bottom
    a = s*s+t*t
    m = (s-w)**2+(t+z)**2
    assert gcd(s,t) == 1 and s*w-t*z == 6
    assert (s % 1080,t % 1080,m % 216,m % 5,m*(m+24) % q) == (659,656,phase,3,0)
    assert m+24 == (s+w)**2+(t-z)**2
    assert F(X,10**6) <= a <= F(X,1000)
    assert optional_weight(s,t,q) > 0
    a0 = a+F(36,a)-12
    disp = F((s*z+t*w)**2,a)
    assert disp == m-a0
    assert int(disp <= m-a0)-int(disp <= m-H-a0) == 1
    assert int(disp <= m+H-a0)-int(disp <= m-a0) == 0
    return s,t,a,a0,m,z % E,(z-z % E)//E


def affine_row(phase, q, other, target):
    j = {73:370,181:100}[phase]
    def top(k):
        return 11+216*k,8+216*k
    def norm(k):
        s,t = top(k)
        return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12
    base, step = 3,5
    for r,mod in (
        (next(k for k in range(13) if top(k)[0] % 13 == 0),13),
        (next(k for k in range(q) if norm(k) % q == 0 and top(k)[0] % q),q),
        (0,other),
    ):
        base,step = crt(base,step,r,mod),step*mod
    k = last_below(base,step,norm,target)
    s,t = top(k)
    return address(phase,(s,t),(2+j*s,2+j*t),q)


def threshold(row, endpoint):
    s,t,a,_,_,z0,_ = row
    radius = isqrt(s*s*(a*(endpoint+12-a)-36))
    return ((radius-6*t)//a-z0)//E

def gaussian_top(y, sign):
    x = 2*y-653
    return 4321*x-sign*1080*y, 4321*y+sign*1080*x


def private_addresses(phase, top, q):
    s,u = top
    k = (6-2*(s-u))//216
    c = -k*pow(u,-1,s) % s
    b = (k+u*c)//s
    c0,b0 = 2+216*c,2+216*b
    a = s*s+u*u

    def norm(j):
        return a+(c0+j*s)**2+(b0+j*u)**2-12

    start = {73:46,181:100}[phase]
    start = next(j for j in range(start,start+540,108) if norm(j) % 5 == 3)
    rows = [address(phase,top,(c0+j*s,b0+j*u),q)
            for j in range(start,start+E*q,E)
            if norm(j)*(norm(j)+24) % q == 0]
    assert len(rows) == 4-2*(a % q == 0)-((a-6) % q == 0)-((a+6) % q == 0)
    assert len({(row[5],row[6] % (q*s)) for row in rows}) == len(rows)
    return rows


def common_pivot_control(phase):
    stride = 1080*Q1*Q2
    d = V**16-((V**16-1) % stride)
    n = (V**48//(100*d))-((V**48//(100*d)-659) % 1080)
    while gcd(n*(n+1080),Q1*Q2) != 1:
        n += 1080
    p1,p2 = d*n,d*(n+1080)
    assert gcd(p1,p2) == d and p2-p1 == 1080*d
    assert V**16//2 < d <= V**16
    left = [private_addresses(phase,(p1,p1-3),q) for q in (Q1,Q2)]
    right = private_addresses(phase,(p2,p2-3),Q2)
    assert 0 < right[0][2]-left[0][0][2] < H*100

    mark = left[0][0]
    t1,t2 = left[0][0][-1],left[0][1][-1]
    t_other = left[1][0][-1]
    assert t1 % p1 == t2 % p1 == t_other % p1
    prefix = threshold(mark, X//2)
    k = n+1
    assert (F(k*(t1-prefix),p1)-F(k*(t_other-prefix),p1)).denominator == 1
    assert F(k*(t2-t1),p1).denominator == 1
    assert F((Q1*k+1)*(t2-t1),Q1*p1).denominator == Q1
    assert k % n and (Q1*k) % n and (Q2*k) % n

    # Both inclusion-exclusion deletions are active in real critical bands.
    for q in (Q1,Q2):
        for center, kind in ((q*n,0),((q+1)*n,1)):
            low,high = center-2*q,center+2*q
            assert F(1,2*V**16) < F(low,q*p1) < F(high,q*p1) < F(4,V**16)
            exact = lambda g: high//g-(low-1)//g
            neutral = [h for h in range(low,high+1) if h % q == 0 and h % n]
            other = [h for h in range(low,high+1) if h % q and h % n]
            assert len(neutral) == exact(q)-exact(q*n)
            assert len(other) == exact(1)-exact(q)-exact(n)+exact(q*n)
            assert center % n == 0 and (center % q != 0) == bool(kind)
            assert center not in neutral+other

    # Two true anchor labels can charge one shared physical norm.
    base = t1 % p1
    shift1,shift2 = (t1-base)//p1,(t_other-base)//p1
    t_both = base+p1*crt(shift1 % Q1,Q1,shift2 % Q2,Q2)
    z = mark[5]+E*t_both
    w = (6+(p1-3)*z)//p1
    m = (p1-w)**2+(p1-3+z)**2
    assert p1*w-(p1-3)*z == 6 and (m % 216,m % 5) == (phase,3)
    assert m*(m+24) % (Q1*Q2) == 0


def check_atom(phase):
    row = affine_row(phase,Q1,Q2,X//2)
    m,j = row[4],row[-1]
    assert X//3 < m-H < m < X
    assert threshold(row,m) == j
    assert threshold(row,m-1) == j-1
    assert threshold(row,m-H) < j <= threshold(row,m)
    upper = int(j <= threshold(row,m))-int(j <= threshold(row,m-H))
    lower = int(j <= threshold(row,m+H))-int(j <= threshold(row,m))
    assert (upper,lower) == (1,0)
    # At equality the included prefix is j and the excluded prefix is j-1.
    assert int(j <= j)-int(j <= j-1) == 1

    modulus = Q1*row[0]
    k = row[0]//V**16
    for h in (Q1*k,Q1*k+1):
        a,b = j-3,j
        product = Counter()
        for t in range(a,b+1):
            product[(h*(1-t)) % modulus] += 1
            product[(-h*t) % modulus] -= 1
        edges = Counter()
        edges[(-h*(a-1)) % modulus] += 1
        edges[(-h*b) % modulus] -= 1
        assert +product == +edges and -product == -edges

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


def accepted_tile(x,y,ratio2,eta):
    assert 0 <= x < 4 and 0 <= y < 4
    a,b,width = F(0),F(0),F(4)
    while width >= eta:
        sign = tile_sign(a,b,width,ratio2,8*width)
        if sign:
            return a,b,width,sign
        width /= 2
        if x >= a+width:
            a += width
        if y >= b+width:
            b += width
    return None


def discrete_abel_control():
    # Unequal signed sides with holes and a nonseparable reciprocal multiplier.
    left,right = [2,0,-3,1,5],[-1,4,0,-2]
    n,m = len(left),len(right)
    ps = [sum(left[:i+1]) for i in range(n)]
    qs = [sum(right[:j+1]) for j in range(m)]
    def f(i,j):
        return F(1,17+2*i-3*j) if i < n and j < m else F(0)
    direct = sum(left[i]*right[j]*f(i,j) for i in range(n) for j in range(m))
    completed = sum(ps[i]*qs[j]*(f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1))
                    for i in range(n) for j in range(m))
    assert direct == completed != 0


def native_tiles(phase):
    gauss = 4321**2+1080**2
    base,step = 656,1080
    for residue,mod in ((1,653),(0,gauss),(1,Q1),(1,Q2)):
        base,step = crt(base,step,residue,mod),step*mod

    def norm(y):
        return gauss*((2*y-653)**2+y*y)

    y1 = last_below(base,step,norm,X//10000)
    p1 = gaussian_top(y1,1)[0]
    y2 = last_below(base,step,norm,2*norm(y1))
    for j in range(50):
        right_top = gaussian_top(y2+j*step,-1)
        d = gcd(p1,right_top[0])
        if d < V**8:
            break
    else:
        raise AssertionError("large pivot gcd")
    left = private_addresses(phase,gaussian_top(y1,1),Q1)[0]
    right = private_addresses(phase,right_top,Q2)[0]
    p2,a1,a2 = right[0],left[2],right[2]
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**46
    assert F(199,100) < F(a2,a1) < F(201,100)
    center,length = F(X,2),V**84
    starts = (center-F(length,2),center+F(length,2))
    assert F(X,3) < starts[0] < starts[1] < X
    lam = F(1,V**4)
    critical_low,critical_high = F(60,V**16),F(105,V**16)
    h = Q1*(91*p1//V**16)+1
    hp = Q2*(91*p2//V**16)+1
    assert h % Q1 and hp % Q2 and h % (p1//d) and hp % (p2//d)
    assert critical_low < F(h,Q1*p1) < critical_high
    assert critical_low < F(hp,Q2*p2) < critical_high
    x,y = F(h,Q1*K),F(hp,Q2*K)
    assert F(1,10) < abs(x-y) < 2
    assert abs(F(h,Q1*p1)-F(hp,Q2*p2)) < F(1,V**40)

    # A literal optional bin with the length allowed by #3155.
    for q,pivot,chosen in ((Q1,p1,h),(Q2,p2,hp)):
        center_xi = F(100,V**16)
        width = F(1,q*V**42)
        deleted = floor(center_xi*q*pivot)
        assert abs(F(deleted,q*pivot)-center_xi) < width/2
        assert abs(F(chosen,q*pivot)-center_xi) > width/2

    for i in (0,1):
        for ip in (0,1):
            tau,taup = left[3]-i*H,right[3]-ip*H
            assert F(X,20000) < taup-tau < F(X,5000)

            def r2(z):
                return F(a1*(z-tau),a2*(z-taup))

            mid = r2(center)
            e0,e1 = (r2(z) for z in starts)
            assert min(mid,e0,e1) > F(1,16)
            # r+r_* > 1/2 throughout the true interval.
            eta = max(lam,F(length)*(taup-tau)/X**2,2*abs(e0-mid),2*abs(e1-mid))
            tile = accepted_tile(x,y,mid,eta)
            assert tile is not None
            a,b,width,sign = tile
            assert eta <= width and a <= x < a+width and b <= y < b+width
            assert all(tile_sign(a,b,width,rr,width) == sign for rr in (e0,e1))

            # Match the actual curved derivative on the same native pair.
            kstar = isqrt(floor(F(h,Q1)**2/mid))
            hp_match = next(Q2*k+1 for k in range(kstar,kstar+4)
                            if (Q2*k+1) % (p2//d))
            ym = F(hp_match,Q2*K)
            assert hp_match % Q2 and hp_match % (p2//d)
            assert critical_low < F(hp_match,Q2*p2) < critical_high
            assert F(1,10) < abs(x-ym) < 2
            assert ge_linear(x,ym,-lam/10,mid) and le_linear(x,ym,lam/10,mid)
            assert accepted_tile(x,ym,mid,eta) is None


discrete_abel_control()
assert F(1,6) > F(1,24) and F(11,60) > F(2,24)
b,sigma = F(1,176),F(1,1000)
p = F(1,12)-2*b-sigma
assert 2*p+b < F(1,6) and 2*p+2*b < F(11,60)
for phase in (73,181):
    check_atom(phase)
    common_pivot_control(phase)
    native_tiles(phase)
    print(f"phase {phase}: sharp atoms, true deletions, macroscopic tiles and wide stationary exclusion")
print("PASS: exact two-variable summation and all four native endpoint pairs")
~~~

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: sharp atoms, true deletions, macroscopic tiles and wide stationary exclusion
phase 181: sharp atoms, true deletions, macroscopic tiles and wide stationary exclusion
PASS: exact two-variable summation and all four native endpoint pairs
~~~
