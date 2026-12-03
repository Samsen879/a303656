# The exact moving strip on short offset intervals

Use the critical nonneutral gap-24 \(F_3\) setup. Keep the primitive top \((Q,u)\), \(0<u<Q\), \((Q,u)\equiv(659,656)\bmod1080\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), determinant \(Qw-uz=6\), and \(a_0=A+36/A-12\). Work separately with phase \(73\) or \(181\bmod216\), \(m=3\bmod5\), and the true labelled gate \(q\mid m(m+24)\), with the original marked optional Brun coefficient \(w_q(A)\). Let \(H=CX^{2/3}\), \(K=X^{1/3}\), \(E=1080\), \(L=1+\log X\), and \(J\subset[X/3,X]\) have length \(\Delta\ge(\log\log X)X^{17/20}\). The physical cut is \((Z,Z+H]\). For sufficiently large \(X\), every top here satisfies \(a_0\le Z-H\) at every allowed start. Distinct split anchors in \([X^b,2X^b)\) obey \(\beta/2<b<\beta<1/87\) and are coprime to both pivots. Keep all inherited pivot-pair masks and \(d=(Q,Q')\le D_0=X^{1/6+\delta}\), \(\delta<1/6-2b\). Keep exactly \(q\nmid h,\ q'\nmid h',\ Q/d\nmid h,\ Q'/d\nmid h'\). [Pivot masks #3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d) · [Quotient projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Integer prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

## The exact sector

Fix endpoint times \(i,i'\in\{0,1\}\) and opposite signed curved endpoints. Put \(\tau=a_0-iH,\ \tau'=a'_0-i'H,\ s=\tau'-\tau\), and use the original critical product corridor \(|h|/(qQ),|h'|/(q'Q')\asymp X^{-1/6}\) in coordinates
\[
 x=|h|/(qK),\quad y=|h'|/(q'K),\quad
 r(Z)=\sqrt{A(Z-\tau)/(A'(Z-\tau'))}.
\]
At the midpoint \(Z_*\) of \(J\) put \(r_*=r(Z_*)\), \(\nu=\Delta|s|/X^2\), and \(\eta=\max(\lambda,\nu,\sup_{Z\in J}|r(Z)-r_*|)\). The separated-tiles antecedent accepted a dyadic square of side \(\ell\) when \(\min|x-r_*y|\ge C_0\ell\) on its closure, using a fixed half-open bounding square and stopping at \(\ell\in[\eta,2\eta)\). Here take all its rejected terminal squares, intersected with the original critical bands and literal deleted-frequency masks. If the antecedent has no admissible scale, the bounding square is its one rejected leaf. Freeze this row-dependent mask from \(J\) and preserve it when evaluating the two factors at independent starts. [Exact separated-tiles antecedent](https://github.com/Samsen879/a303656/commit/f78dc340fb36b0268f9e74a6511023e11e9dfb37), SHA-256 65db2fc47acbe6eec02dc6b31f88208078a15409ff816afde2cb5042d6d094d2.

**Theorem.** Take \(\lambda=X^{-\gamma}\) with fixed \(0<\gamma<1/6\). For any real \(S_0\) and \(T\ge1\), impose the row-pair restriction \(|s-S_0|\le HT\). The signed sum on these exact rejected leaves, evaluated at any two independent real starts \(Z,Z'\in[X/3,X]\), and its centered covariance on \(J\), satisfy
\[
 \ll_\epsilon \frac{T X^{19/15+\epsilon}}{L^4}\lambda^{-2/5}.
 \tag{1}
\]
This is \(o(H^2/L^4)\) for \(T\le X^{1/15-2\gamma/5-\rho}\) with fixed \(\rho>0\). With \(\gamma=1/16\) this covers an interval of length comparable to \(X^{17/24-\rho}\), including around a macroscopic offset. In (1) one can replace \(\lambda\) by any common lower bound for the terminal sides capped at 1, for example \(\max(\lambda,\min(1,\inf\nu))\) on the selected rows. For a union of offset intervals add their bounds. This proof uses signed sums at their actual leaf widths and does not sum the remainder over a macroscopic range of offset centers.

## Signed width envelopes with sharp atoms

At a true base phase digit \(z_0\bmod E\), write \(z=z_0+Et\), \(\zeta_0\bmod Q\) for its determinant inverse digit and \(\zeta_q\bmod qQ\) for a true anchor lift. For a fixed edge
\[
 f=\bigl(-6u/A+\sigma_e Q\sqrt{Z-\tau}/\sqrt A-z_0\bigr)/E .
\]
Use \(M=\lfloor f\rfloor\) for the included edge and \(M=\lceil f\rceil-1\) for the excluded edge. The exact integer Fourier term with its disk sign carried separately is
\[
 w_q(A)\frac{e(h(\zeta_q-M)/(qQ))}{qQ(e(h/(qQ))-1)} ,
 \qquad e(v)=\exp(2\pi i v).
 \tag{2}
\]

In a leaf of side \(\ell\), put \(l=\min(1,\ell)\). The full interval has \(O(qKl)\) integers since \(Kl\gg1\). Let \(t_q,t_0\) be the nearest representatives of \(\zeta_q\bmod qQ,\zeta_0\bmod Q\) to \(M\), and put
\[
 b_{q,l}=\min\{l,Q/(K|t_q-M|)\},\qquad
 B_l=\min\{l,Q/(K|t_0-M|)\}.
\]
Use \(l\) at distance zero. The amplitude in (2) has supremum and variation \(O(|w_q(A)|/(qK))\). Abel summation of the signed geometric sum gives the full interval bound \(O(|w_q(A)|b_{q,l})\). In the neutral subset \(h=qk\) the phase exactly equals \(e(k(\zeta_0-M)/Q)\); the bound is \(O(|w_q(A)|B_l/q)\). Subtract this subset for the actual nonneutral interval.

At one base digit the \(t_q=t_0+jQ\) with \(|j|\ll X^b\) give genuine determinant bottoms and integers \(m\gg X,\ m\ll X^{1+2b}\). Each integer has at most \(O_b(1)\) anchors \(q\mid m(m+24)\), and one corresponding lift per anchor. The \(j=0\) bound is \(O_b(B_l)\), and the other \(j\)'s give \(O_b(\log(2X)/K)\). Including the neutral subtractions, the signed interval envelopes sum over labels and lifts to
\[
 O_b\bigl(W_*[B_l+\log(2X)/K]\bigr),\qquad
 W_*\ll(1+\log L)/L .
 \tag{3}
\]
Use the inherited bound \(W_*\) on the original marked coefficient only after signed summation. [Marked Brun estimate #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd)

Over all outer rows and base digits the sum of \(B_l+\log(2X)/K\) is \(O_\epsilon(HX^\epsilon)\), uniformly in the real start. Indeed \(B_l\le B_1\), and \(|t_0-M|\le RQ/K\) puts the norm within \(O(RH)\) of the real endpoint by \(|M-f|\le1\) and the identity \(m=a_0+(Qz+uw)^2/A\). The address injects into the signed ordered representations \((Q-w,u+z)\), \((Q+w,u-z)\) of \(m,m+24\). The two-square divisor bound followed by dyadic summation with weight \(1/R\) gives the result. The harmonic term is \(O(X\log(2X)/K)\).

## A short-width partner estimate

At fixed scale \(l\) and fixed outer row, \(|s-S_0|\le HT\) confines the partner \(A'\) to \(O(T)\) cells of length \(H\), since the partner intercept \(A'+36/A'-12\) has derivative bounded away from zero. Swap the two sides when needed to take the larger angular coordinate as partner, replacing \(S_0\) by \(-S_0\). Use this regular sector when either angle is at least
\[
 U_* = X^{1/2-1/15}l^{-2/5}.
\]
At fixed \(Q'\) and \(z'_0\) in a cell, its \(u'\)-interval has length \(O(H/U_*)=O(X^{7/30}l^{2/5})\). The inverse target \(M'/Q'\) moves by \(O(1/K)\) in the cell, uniformly in the literal partner start. The square-root term in \(f'/Q'\) has derivative \(O(1/X)\) in \(A'\), the center correction is \(O(X^{-1})\), and the exact integer prefix is within \(1/Q'\) of \(f'/Q'\) for this target estimate. The signed sum itself uses the exact prefix.

The shell \(|t'_0-M'|\le RQ'/(Kl)\) restricts the inverse digit to \(O(R)\) intervals of length \(O(X^{1/6}/l)\) modulo \(Q'\). Translate by \(z'_0/E\) in the condition \(u'(\zeta'_0+z'_0/E)\equiv-6/E\bmod Q'\), preserving those lengths. For a unit inverse modulo \(n\) the rectangular bound is \(O_\epsilon(n^\epsilon(1+(UV)^{2/3}n^{-1/3}))\) on sides \(U,V<n\) with \(U^2\le nV,\ V^2\le nU\). To see this, translate and pigeonhole the two linear coefficients in grids of sizes \(\lceil(nU/V^2)^{1/3}\rceil,\lceil(nV/U^2)^{1/3}\rceil\). The resulting index difference puts the bilinear expression in an interval of length \(O(n^{2/3}(UV)^{2/3})\) in one congruence class. Each integer level factors, giving \(n^{O(\epsilon)}\) divisor choices. A zero product fixes one coordinate, which must be a unit in the original inverse equation, so that level gives at most two points. This includes composite pivots.

Here \(U=O(X^{7/30}l^{2/5})\), \(V=O(X^{1/6}/l)\), \(n\asymp X^{1/2}\). Both inequalities hold with room because \(l\ge X^{-\gamma}\), \(\gamma<1/6\); the tighter ratio \(V^2/(nU)=O(X^{-2/5}l^{-12/5})\) tends to zero. Each box costs \(O_\epsilon(X^{1/10+\epsilon}l^{-2/5})\). The factor \(l/R\) in the envelope pays the \(O(R)\) boxes. Sum the dyadic shells, the \(O(\sqrt X)\) pivots and the \(O(T)\) cells for a partner bound \(O_\epsilon(TX^{3/5+\epsilon}l^{3/5})\). When both angular coordinates are \(<U_*\), fix \(u'\) and count \(Q'\) in its \(O(HT/\sqrt X)\)-length interval. The count times \(B_l\le l\) gives the same bound. The harmonic term in (3) costs \(O_\epsilon(HTX^\epsilon/K)\), within it.

At each scale there are \(O(1/l)\) rejected leaves per row pair, since each rejected closure meets an \(O(\ell)\) strip about \(x=r_*y\). The bounding square exception has bounded size. Each leaf is a genuine product of two frequency intervals with the actual half-open edges. Combining the signed envelopes before the row sums gives a scale bound
\[
 O_\epsilon(TX^{19/15+\epsilon}l^{-2/5}/L^4).
 \tag{4}
\]
Using the full-frequency envelope on every leaf would pay \(l^{-1}\). The scale-dependent inverse boxes and the cap \(B_l\le l\) give the stated \(l^{-2/5}\). At \(\gamma=1/16\) this raises the allowed exponent for \(T\) from \(1/240\) to \(1/24\), before the strict saving margin.

## Quotient and old-band corrections

The deletion \(n=Q/d\mid h\) costs \(O(|w_q(A)|d/Q)\) in a leaf. The full critical band has positive magnitudes at most \(CqK\), so the number of multiples of \(n\) is at most \(CqK/n\), with no \(+1\) term. The optional #3155 bands remove \(O(X^{1/12})\) literal indices per pivot and anchor by its two cut conditions. Charge their amplitude by \(O(|w_q(A)|X^{-1/4}/q)\) within a leaf. This prices the union of deleted labels, including any overlap, and avoids a factor from the number of surviving intervals. [Earlier bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345)

For one correction, the raw partner count at fixed first row is \(O_\epsilon(HTX^\epsilon)\). For each \(d\mid Q\), there are \(O(\sqrt X+HT/d)\) partners whose pivot is divisible by \(d\), by fixing \(u'\) and counting multiples in the narrow pivot interval. The partner sum of \(d/Q'\) is \(O_\epsilon(X^\epsilon(D_0+HT/\sqrt X))\). With the other side's outer signed bound, the quotient correction costs \(O_\epsilon(X^\epsilon H X^b(D_0+HT/\sqrt X)/L^4)\); the old-band correction costs \(O_\epsilon(X^\epsilon H(HT)X^{-1/4}/L^4)\), since \(1/q'\) pays the anchor sum. Both are within \(O_\epsilon(TX^{7/6+\epsilon}/L^4)\) before the leaf factor.

For two corrections the row-pair count at exact \(d\) is \(O(X^{3/2}/d+XHT/d^2)\), by fixing \(u,u'\) and counting \(Q,Q'\) divisible by \(d\). Two quotient corrections cost \(O_\epsilon(X^{2b+\epsilon}(\sqrt X D_0^2+HTD_0)/L^4)\). A quotient paired with an old-band correction costs \(O_\epsilon(X^{b+\epsilon}(X^{3/4}D_0+HTX^{1/4})/L^4)\), absorbing the divisor harmonic sum. Two old-band corrections cost \(O_\epsilon(TX^{7/6+\epsilon}/L^4)\), using \(O(XHT)\) raw row pairs and the anchor reciprocals. These are all \(O_\epsilon(TX^{7/6+\epsilon}/L^4)\) under \(\delta<1/6-2b\). Applying the leaf factor fits (4) because \(X^{-1/10}l^{-3/5}\le1\).

Every bound is uniform at two independent real starts using the same frozen mask. Centering takes a difference of the same-start average and the average over independent starts. Both are bounded by the sum of (4) over dyadic \(l\ge\lambda\), proving (1).

## A native entire leaf with active deletions

The replay uses macroscopic pivots \(Q=dn,\ Q'=dn'\) with \(d\asymp X^{1/6}\), \(n'=2n-659\), \((n,n')=1\), and \(u=Q-3,\ u'=Q'-3\). It places a nonneutral index divisible by \(Q/d=n\) in a genuinely rejected leaf, counts the remaining two integer intervals exactly, and applies a literal optional narrow band inside the same leaf. The two split anchors have their original phase, CRT marks and full optional Brun values. For both phases and all four endpoint choices the leaf contains many surviving nonneutral indices on both sides.

The pivots are \(Q\sim\sqrt X/100,\ Q'\sim\sqrt X/50\), hence \(s\sim6X/10000\). Take the offset center \(A'-A\), the same for all four endpoint choices, with \(T=2\). This witnesses an entire masked frequency rectangle with reduced difference of order \(K\) in the proved macroscopic-offset subregion.

The same construction gives a growing family. Take two eligible split anchors in the native dyad and place \(d\equiv1\bmod1080qq'\) within \(O(qq')\) of \(X^{1/6}\). Choose \(n=659\bmod1080\), \(n=1\bmod659\), and avoid the two pivot-zero residues \(n(2n-659)=0\) at each anchor. The CRT mesh in \(n\) is \(O(qq')=o(K)\), so \(Q=d n\sim\sqrt X/100\) is possible. Both phase lifts have the prescribed congruences and their true split roots follow from \(Am=(Qz+uw)^2+(A-6)^2\). If \(q\mid A\), the projection \(Qz+uw\) is nonzero mod \(q\), so \(m\) varies nontrivially and linearly along the bottom shift. At \(J\) of length \(X^{7/8}\), the motion term is \(O(X^{-1/8})\), smaller than \(X^{-1/16}\). Choose \(h=(q+1)n\) and match \(h'/q'\) to \(h/(q r_*)\) within \(O(1)\) while avoiding \(q'\mid h'\). This locates a rejected terminal leaf around the marked deleted index. Its width gives \(\asymp qK l\) and \(\asymp q'K l\) integers. The \(Q/d\) and \(Q'/d\) spacings are of order \(K\) and the old bands remove \(O(X^{1/12})\) indices, so both intervals retain those orders of magnitude after the exact masks.

## Offline replay

~~~python
from collections import Counter, defaultdict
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


def rejected_leaf(x,y,ratio2,eta):
    assert 0 <= x < 4 and 0 <= y < 4
    a,b,width = F(0),F(0),F(4)
    while True:
        if tile_sign(a,b,width,ratio2,8*width):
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


def remaining(lo,hi,q,n):
    return (multiple_count(lo,hi,1)-multiple_count(lo,hi,q)
            -multiple_count(lo,hi,n)+multiple_count(lo,hi,q*n))


def nonneutral_interval(a,width,q):
    return ceil(a*q*K),ceil((a+width)*q*K)-1


def active_leaf(phase):
    d_stride = 1080*Q1*Q2
    d = V**16-((V**16-1) % d_stride)
    n_seed,n_stride = crt(659,1080,1,659),1080*659
    target = V**48//(100*d)
    n = n_seed+((target-n_seed)//n_stride)*n_stride
    while gcd(n*(2*n-659),Q1*Q2) != 1:
        n += n_stride
    np = 2*n-659
    p1,p2 = d*n,d*np
    assert gcd(p1,p2) == d and gcd(p1*p2,Q1*Q2) == 1
    assert V**16//2 < d <= V**16 and p2-p1 > V**46

    left = private_addresses(phase,(p1,p1-3),Q1)[0]
    right = private_addresses(phase,(p2,p2-3),Q2)[0]
    a1,a2 = left[2],right[2]
    S0 = a2-a1
    assert F(5*X,10000) < S0 < F(7*X,10000)
    midpoint,length = F(X,2),V**84
    early,late = midpoint-F(length,2),midpoint+F(length,2)
    assert F(X,3) < early < late < X
    lam = F(1,V**6)

    h_deleted = (Q1+1)*n
    x = F(h_deleted,Q1*K)
    assert h_deleted % Q1 and h_deleted % n == 0
    for i in (0,1):
        for ip in (0,1):
            tau,taup = left[3]-i*H,right[3]-ip*H
            offset = taup-tau
            assert abs(offset-S0) < 2*H

            def r2(z):
                return F(a1*(z-tau),a2*(z-taup))

            r_mid = r2(midpoint)
            r_edges = (r2(early),r2(late))
            assert min(r_mid,*r_edges) > F(1,16)
            motion_upper = max(2*abs(r-r_mid) for r in r_edges)
            assert max(F(length)*abs(offset)/X**2,motion_upper) < lam

            ideal = F(h_deleted,Q1)**2/r_mid
            k0 = isqrt(floor(ideal))
            hp = next(Q2*k+1 for k in range(k0,k0+4) if (Q2*k+1) % np)
            y = F(hp,Q2*K)
            assert F(1,1000) < abs(x-y) < F(1,10)
            assert hp % Q2 and hp % np
            assert ge_linear(x,y,-lam/10,r_mid) and le_linear(x,y,lam/10,r_mid)
            leaf = rejected_leaf(x,y,r_mid,lam)
            assert leaf is not None
            u,v,width = leaf
            assert u <= x < u+width and v <= y < v+width
            lo,hi = nonneutral_interval(u,width,Q1)
            lop,hip = nonneutral_interval(v,width,Q2)
            assert lo <= h_deleted <= hi and lop <= hp <= hip
            assert multiple_count(lo,hi,n)-multiple_count(lo,hi,Q1*n) == 1
            assert F(9,10*V**16) < F(lo,Q1*p1) <= F(hi,Q1*p1) < F(6,5*V**16)
            assert F(9,10*V**16) < F(lop,Q2*p2) <= F(hip,Q2*p2) < F(6,5*V**16)

            # One physical #3155 band inside the left leaf, away from h_deleted.
            a,b = lo+(hi-lo)//4,lo+3*(hi-lo)//4
            band_mid = max((a,b),key=lambda h: abs(h-h_deleted))
            xi_width = F(1,Q1*V**42)
            h_half_width = xi_width*Q1*p1/2
            blo,bhi = ceil(band_mid-h_half_width),floor(band_mid+h_half_width)
            assert lo < blo <= bhi < hi and not blo <= h_deleted <= bhi
            clipped = remaining(blo,bhi,Q1,n)
            assert clipped > V**5
            left_count = remaining(lo,hi,Q1,n)-clipped
            right_count = remaining(lop,hip,Q2,np)
            assert left_count > Q1*K*width/3 and right_count > Q2*K*width/3
            assert left_count*right_count > Q1*Q2*K*K*width**2/9

    # Exact endpoint cancellation in the sharp disk prefix at both phases.
    check_atom(phase)


gamma = F(1,16)
assert F(7,30)+F(1,6) == F(2,5)
assert F(2,3)*F(2,5)-F(1,6) == F(1,10)
assert F(19,15)+F(2,5)*gamma+F(1,24) == F(4,3)
assert F(7,6)+gamma < F(19,15)+F(2,5)*gamma
for phase in (73,181):
    active_leaf(phase)
    print(f"phase {phase}: four macroscopic rejected leaves with active quotient and old-band deletions")
print("PASS: original sharp atoms, marked Brun signs and surviving integer packets")
~~~

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: four macroscopic rejected leaves with active quotient and old-band deletions
phase 181: four macroscopic rejected leaves with active quotient and old-band deletions
PASS: original sharp atoms, marked Brun signs and surviving integer packets
~~~
