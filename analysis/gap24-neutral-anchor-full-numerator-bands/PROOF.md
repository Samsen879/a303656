# Exact neutral-anchor packets at gap 24

Use the original \(F_3\) high-top sector at gap 24. Set \(H=CX^{2/3}\), \(K=X^{1/3}\), \(L=1+\log X\), and \(E=1080\). The primitive top is \((Q,u)\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), \((Q,u)\equiv(659,656)\pmod {1080}\), and \(a_0=A+36/A-12\). Keep separately \(m\equiv73\) or \(181\pmod {216}\), \(m=3\pmod5\), and the true labelled gate \(q\mid m(m+24)\) with the original marked Brun coefficient \(w_q(A)\). The label set consists of split primes \(q\in[X^b,2X^b)\) with \(\beta/2<b<\beta<1/87\). Pairs have distinct anchors, \((qq',QQ')=1\), and satisfy all inherited pivot-pair masks. In particular \(d=(Q,Q')\le D_0=X^{1/6+\delta}\), \(\delta<1/6-2b\), and the exact complementary modes keep \(Q/d\nmid h\) and \(Q'/d\nmid h'\). All real starts are in \([X/3,X]\), with the literal \((Z,Z+H]\) cut. [Pivot masks #3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d) · [Projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Exact integer endpoints #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

**Result.** Fix either sign of each harmonic and any of the four pairs of time endpoints \(i,i'\in\{0,1\}\), with either disk edge on each side. Take the entire critical corridor \(|h|/(qQ),|h'|/(q'Q')\asymp X^{-1/6}\) as a product of two fixed positive-width bands. For each of the three disjoint types (neutral, nonneutral), (nonneutral, neutral), and (neutral, neutral), restrict rows by
\[
 |s|\le H T,qquad s=a'_0-i'H-a_0+iH,qquad T\ge1.
\]
A dyadic or interval restriction in \(s\) is also allowed. The original signed centered contribution of each type is
\[
 \ll_\epsilon T X^{19/15+\epsilon}/L^4 .
 \tag{1}
\]
It is \(o(H^2/L^4)\) when \(T\le X^{1/15-\rho}\) for any fixed \(\rho>0\), uniformly on the inherited \(J\) and with no restriction on \(\bigl||h|/q-|h'|/q'\bigr|\). The same bound holds for the signed product kernel on two independently chosen real starts. The old removable narrow bands can be retained or deleted. This proves a neutral-anchor sector on the full numerator bands, leaving larger \(|s|\) outside its claim.

## Exact neutral projection and frequency counts

For a genuine base mark \(z_0\bmod E\), use \(z=z_0+Et\), inverse digit \(\zeta_0\bmod Q\) with \(E\zeta_0+z_0\equiv-6\bar u\pmod Q\), and a true CRT lift \(\zeta_q\bmod qQ\). The latter enumerates the genuine root branches of \(q\mid m(m+24)\). At real endpoint \(Y=Z+iH\) with disk edge sign \(\sigma\), put
\[
 f=\frac{-6u/A+\sigma Q\sqrt{Y-a_0}/\sqrt A-z_0}{E}.
\]
Write \(M=\lfloor f\rfloor\) or \(\lceil f\rceil-1\) as appropriate for that prefix. The exact endpoint coefficient, with its literal disk sign carried separately, is
\[
 w_q(A)\,\frac{e(h(\zeta_q-M)/(qQ))}{qQ(e(h/(qQ))-1)} .
 \tag{2}
\]
There is no smoothing of \(M\). In particular an integral atom uses the correct included or excluded prefix.

For \(h=qk\ne0\), (2) is exactly
\[
 \frac{w_q(A)}q\,\frac{e(k(\zeta_0-M)/Q)}{Q(e(k/Q)-1)} .
 \tag{3}
\]
Every private lift has the same complex phase and denominator after the factor \(1/q\). Its multiplicity is the actual number of lifts, \(R_q(A)=4-2\mathbf1_{q\mid A}-\mathbf1_{A=6\ (q)}-\mathbf1_{A=-6\ (q)}\) on this top. The reduced integer \(k\) repeats across distinct anchor labels. To combine both neutral sides at fixed rows and \(k,k'\), sum the labelled coefficients, removing the same-label products if both sides contain that label. No multiplication of independent private phase distributions is involved.

For a closed positive integer interval \(I=[a,b_*]\cap\mathbb Z\) let \(N_g=\lfloor b_*/g\rfloor-\lfloor(a-1)/g\rfloor\); open ends are converted to the correct first and last integer. Write \(n=Q/d\). The exact neutral count after projection is \(N_q-N_{qn}\) and the nonneutral count is \(N_1-N_q-N_n+N_{qn}\). This uses \((q,n)=1\). Equivalently in (3) the deleted progression is precisely \(n\mid k\); changing the anchor does not change which integer \(k\) is deleted at fixed partner pivot. Negative harmonics use the corresponding interval of absolute indices. The mixed type uses the difference of the full and neutral interval sums on its nonneutral side.

## Summing anchors after exact endpoint completion

Write \(W_*\ll(1+\log L)/L\) for the inherited bound on the absolute value of the actual marked Brun coefficient. [Marked Brun estimate #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) This is used after summing signed frequencies in each fixed marked interval. With \(\|\cdot\|\) denoting distance to an integer, set
\[
 B=\min\{1,(K\| (\zeta_0-M)/Q\|)^{-1}\},\qquad B_* = B+\log(2X)/K ,
\]
where a zero distance gives \(B=1\). In a full interval of \(O(qK)\) critical indices the modulus of the amplitude in (2), without its exponential, has supremum and total variation \(O(W_* /(qK))\). For neutral indices the same bound holds as a function of \(k\) over \(O(K)\) terms. Abel summation of the two exact geometric sums gives, for full or neutral,
\[
 |S_{q,\mathrm{full}}|\ll W_*\min\{1,Q/(K|t_q-M|)\},\qquad
 |S_{q,0}|\ll W_* B/q ,
 \tag{4}
\]
where \(t_q\equiv\zeta_q\pmod{qQ}\) minimizes distance to \(M\). The estimates are per genuine lift. Sum \(S_{q,\mathrm{full}}-S_{q,0}\) on a nonneutral side. A tie can be assigned deterministically.

There is a useful bound **after summing labels in the first envelope**. At this fixed base mark choose \(t_0\equiv\zeta_0\pmod Q\) nearest \(M\). Every \(t_q\) is \(t_0+jQ\), with \(|j|\ll X^b\). For any such fixed \(t\), the determinant makes a unique bottom with \(z=z_0+Et\); it gives an actual integer \(m\ge a_0\gg X\), and \(m\ll X^{1+2b}\) for these candidates. Only \(O_b(1)\) anchors have \(q\mid m(m+24)\), since each \(q\ge X^b\). For a fixed \(q,t\) there is one corresponding CRT lift. The contribution of \(j=0\) is at most \(O_b(W_* B)\); all nonzero \(j\) give \(O_b(W_*\log(2X)/K)\). Thus the label-and-lift sums of absolute signed-interval values obey
\[
 \sum_{q,\mathrm{lift}}|S_{q,0}|\ll W_*B/L,qquad
 \sum_{q,\mathrm{lift}}|S_{q,1}|\ll_b W_* B_* .
 \tag{5}
\]
Here type (1) is the full interval minus its neutral part, and the first bound uses \(\sum_{q\in[X^b,2X^b\)}1/q\ll 1/L). The first estimate retains the repeated neutral labels exactly through (3); the second uses actual norm divisibility to price the labels at distant endpoint addresses. Either pair-specific coprimality or the distinct-label test can be imposed before taking these upper bounds.

## Two independent geometric sums and the row cost

The argument works with real starts \(Z,Z'\) chosen independently. For each assigned row, freeze the corresponding exact endpoint \(M\). The restricted frequency set for that row is an interval or the difference just used in (5), with a separate progression mask treated below. Thus there is no shared frequency difference or stationary phase cutoff in this calculation.

First sum \(B_*\) on one side over all its true base marks and rows. If the base distance is at most \(RQ/K\), choose its nearest base representative \(t\). Since \(|M-f|\le1\), it satisfies \(|t-f|\ll RQ/K+1\). The exact identity in the determinant chart is \(m=a_0+(Qz+uw)^2/A\); hence \(|m-Y|\ll RX/K\) for \(1\le R\le K\). The address injects into the signed representations \((Q-w,u+z)\), \((Q+w,u-z)\) of \(m,m+24\). The norm interval has \(O(RH)\) integer entries, each with \(O_\epsilon(X^\epsilon)\) such pairs by the two-square divisor bound. The resulting dyadic estimate is
\[
 \sum_{\rm rows,base\ marks} B_*\ll_\epsilon H X^\epsilon .
 \tag{6}
\]
All norms here are \(O(X)\). The added \(\log(2X)/K\) term costs \(O(X\log(2X)/K)\), within (6).

For a fixed outer row, restrict partner tops by \(|s|\le HT\), which confines \(A'\) to \(O(T)\) cells of length \(H\) because \(a_0(A')\) has derivative bounded away from zero in the native range. If either angular coordinate is \(\ge X^{1/2-1/15}\), take the larger as the partner coordinate. Fix \(Q',z'_0\) and an \(A'\)-cell. The true \(u'\) varies across an interval of length \(O(X^{7/30})\) by the lower bound on \(u'\). The center \(M'/Q'\) for the inverse digit varies by \(O(K^{-1})\). Indeed \(\sqrt{(Z'+i'H-a_0(A'))/A'}\) has derivative \(O(1/X)\) in \(A'\), the \(u'\)-center term of \(f'/Q'\) is \(O(X^{-1})\), and replacing \(f'\) by the exact prefix incurs \(O(1/Q')\) in this center comparison only. The actual phases still use the exact \(M'\).

The proximity \(\|(\zeta'_0-M')/Q'\|\le R/K\) therefore restricts the second inverse coordinate to \(O(R)\) intervals of width \(O(X^{1/6})\). On these intervals use
\[
 u'(\zeta'_0+z'_0/E)\equiv-6/E\pmod {Q'}
\]
with a translation, preserving interval length. Both \(E\) and 6 are units modulo \(Q'\) on these tops. The rectangular inverse bound for a unit product modulo \(n\) with sides \(U,V<n\), \(U^2\le nV,V^2\le nU\) is \(O_\epsilon(n^\epsilon(1+(UV)^{2/3}n^{-1/3}))\). To recall its proof, translate the two intervals and use pigeonholing on the two linear coefficients with grid sizes \(\lceil(nU/V^2)^{1/3}\rceil,\lceil(nV/U^2)^{1/3}\rceil\). Multiplication by the resulting index difference makes the translated bilinear expression range over \(O(1+(UV)^{2/3}n^{-1/3})\) possible integer levels in one congruence class. Each level factors as an integer product of height \(n^{O(1)}\), giving \(n^{O(\epsilon)}\) possible divisors. A zero factor fixes one original unit coordinate, giving at most two points in total for that level. This proof includes composite pivots. For \(U\asymp X^{7/30}, V\asymp X^{1/6}, n\asymp X^{1/2}\) the contribution is \(O_\epsilon(X^{1/10+\epsilon})\) per box. The dyadic factor \(1/R\) in \(B'\) cancels the box count \(O(R)\). Summing \(O(\sqrt X)\) pivots gives a partner bound \(O_\epsilon(TX^{3/5+\epsilon})\).

When both angular coordinates are \(<X^{1/2-1/15}\), count the partner with \(B'\le1\). For each \(u'\), the \(Q'\)-interval has \(O(1+HT/\sqrt X)\) integers. This gives the same \(O(TX^{3/5})\) count. In both parts the extra term \(\log(2X)/K\) of \(B'_*\) costs \(O_\epsilon(HTX^\epsilon/K)\), since a fixed top norm has \(O_\epsilon(X^\epsilon)\) representations. Combining (5) and (6), and paying the partner bound after the angular split, gives \(O_\epsilon(T X^{19/15+\epsilon}/L^4)\) for the exact unmasked prefix product. Logarithmic losses are absorbed in \(\epsilon\). The numerical equality is \(2/3+3/5=19/15\). Swapping outer and partner changes neither the labels nor the signs attached to their original coefficients.

## Progressions, deleted bands, and centering

For type \(t=0,1\) at fixed marked lift, the absolute amplitude of the terms deleted by \(Q/d\mid h\) is
\[
 \ll W_* q^{t-1}(K^{-1}+d/\sqrt X).
\]
For the neutral type this uses the progression \(n\mid k\) in (3). For the full type group by \(h\bmod q\); each of at most \(q\) groups removes at most \(1+O(K/n)\) indices since \(q\) is a unit mod \(n\). Subtracting its neutral subset leaves the same bound. An optional #3155 deletion removes \(O(X^{1/12})\) literal indices per pivot and anchor and adds at most \(O(W_*q^{t-1}X^{-1/4})\). Put \(\eta_d=K^{-1}+d/\sqrt X+X^{-1/4}\), which is \(O(X^{-1/6})\) in the inherited \(d\) range. These correction estimates use the exact integer coefficients of the deleted modes. [Narrow-band deletion #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345)

In a product with one correction, apply (5) and (6) on the other side, the \(O_\epsilon(HTX^\epsilon)\) raw partner count, and the uniform bound on \(\eta_d\). Over anchors the additional power is at most \(X^b\). This costs \(O_\epsilon(TX^{7/6+b+\epsilon}/L^4)\). With two corrections, \(d\mid Q,Q'\) and \(|A-A'|\ll HT\) give \(O(X^{3/2}/d+XHT/d^2)\) row pairs before any primality filter. To see this, fix \(u,u'\), then count \(O(\sqrt X/d)\) multiples \(Q\) and \(O(1+HT/(d\sqrt X))\) possible \(Q'\). The same count is an upper bound at exact gcd \(d\). Squaring \(\eta_d\), the \(X^{-1/2}\) part costs \(O(TX^{7/6})\), and its \(d^2/X\) part costs
\[
 O(X^{1/2}D_0^2+HTD_0)\ll TX^{7/6}.
\]
The two corrections together retain at least one neutral factor \(1/q\) or \(1/q'\), so the aggregate remains \(O_\epsilon(TX^{7/6+b+\epsilon}/L^4)\). Since \(7/6+b<19/15\), the exact masks fit (1). No rounded endpoint amplitude is used.

The mask \(|s|\le HT\) and all pivot and frequency deletions are independent of the two real start variables. The centered product is the difference between the same-start average and the two-independent-start average of the same exact product. Apply the uniform bound above to each. This proves (1) and also handles the signed combinations of the four time endpoints and both disk edges.

## A native adverse farther out

At \(|s|\asymp H X^{1/8}\) even a doubly neutral individual pair can be coherent. Use the rotated primitive tops of #3162 with \(a=4321, b_0=1080, c=653, x=2y-c\), multiplying \(x+iy\) by \(a+ib_0\) on the first side and by \(a-ib_0\) on the second. The progression \(y\equiv656\pmod {1080}, y\equiv1\pmod c, y\equiv0\pmod {a^2+b_0^2}\) gives the required top residues and primitivity. Put \(A\sim X/10000\) and \(A'-A\asymp H X^{1/8}\). The pivots differ by \(\asymp\sqrt X\). A further choice of \(y'\) among \(X^{1/100}\) successive progression values gives \(d<X^{1/100}\). For any divisor \(g\mid Q\) with \(g\ge X^{1/100}\), the linear \(Q'\)-progression contains only \(O(1+X^{1/100}/g)\) such values, with a fixed slope factor absorbed. There are \(X^{o(1)}\) divisors and the resulting norm adjustment \(O(X^{1/2+1/100})\) is negligible.

Choose distinct split anchors in the required dyad, coprime to the pivots. There are actual lifts of both base phases, and the genuine anchor roots follow from \(Am=(Qz+uw)^2+(A-6)^2\). For \(q\nmid A\) use the split-prime square root of \(-1\), and for \(q\mid A\) the nonzero projection square \(-36\bmod q\) makes \(m\) a nonconstant linear function of the bottom shift modulo \(q\). CRT preserves the base phase and the residue at 5. The inherited positive-hit bound makes \(w_q(A)\) nonzero.

Take \(Z_*=X/2\) and \(h=qk\) with \(k\asymp K\). For the double-neutral type choose \(h'=q'k'\), with \(k'\) close to
\[
 k\sqrt{A'(Z_*-a'_0)/(A(Z_*-a_0))}.
\]
For the mixed type choose a nonneutral \(h'\) with the same target for \(h'/q'\); the opposite mixed order follows by swapping. Choose to within \(O(X^{1/12})\) in reduced slope if the old bands are deleted. There are enough candidate integer indices for the neutral choice as well, since each old band deletes only \(O(X^{1/12})\) literal indices in total, and the actual projection moduli \(Q/d,Q'/d\) exceed \(K\) by a power here. The frequency difference is \(\asymp X^{1/8}\). The displayed orientation fits a fixed corridor, as in the replay. For a prescribed tighter corridor use a larger \(a\equiv4321\pmod{1080c}\) coprime to \(c\), keeping \(b_0,c\) fixed and adjusting the constant in \(k\asymp K\). The relative pivot separation then has a smaller positive fixed coefficient, and both normalized frequencies can lie strictly inside the prescribed interval. With opposite curved signs the matched principal phase on the real interval of length \(\Delta=X^{7/8}\) about \(Z_*\) has variation
\[
 O\left(\frac{\Delta}{X}+\frac{\Delta X^{1/12}}{X}
          +\frac{\Delta^2 |s|}{H X^2}\right)=o(1).
\]
The first term allows the same indices at all four time-endpoint pairs. For the last use the exact affine defect after squaring the two phase derivatives, whose slope at the match is \(O(|s|/X)\) in the normalized ratio. The prefix phase \(M\) differs from the principal phase by at most \(O(X^{-1/6})\) in its exponent even at an integer atom. Thus a normalized single-pair integral has modulus \(1-o(1)\) in this larger neutral sector. The example obstructs a termwise saving, while the signed sum of that sector remains unestimated.

## Offline replay

The embedded standard-library replay verifies exact original Brun signs and true phase/anchor marks. It checks integer frequency counts, distinct neutral label multiplicity, the nonneutral lift dependence, exact atom conventions, and matched mixed and double-neutral endpoints beyond (1).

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


def adverse(phase):
    n = 4321**2+1080**2
    base,step = 656,1080
    for r,mod in ((1,653),(0,n),(1,Q1),(1,Q2)):
        base,step = crt(base,step,r,mod),step*mod

    def a(y):
        return n*((2*y-653)**2+y*y)

    y1 = last_below(base,step,a,X//10000)
    p1 = gaussian_top(y1,1)[0]
    offset = H*V**12
    y2 = last_below(base,step,a,a(y1)+offset//2)
    for j in range(50):
        right_top = gaussian_top(y2+j*step,-1)
        d = gcd(p1,right_top[0])
        if d < V**8:
            break
    else:
        raise AssertionError("large common divisor in fixture")
    left = private_addresses(phase,gaussian_top(y1,1),Q1)[0]
    right = private_addresses(phase,right_top,Q2)[0]
    p2,a1,a2 = right[0],left[2],right[2]
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**46
    assert F(49,100)*offset < a2-a1 < F(51,100)*offset

    center,length = F(X,2),V**84
    for t,tp in ((0,0),(0,1),(1,0)):
        h = next(Q1*k+t for k in range(K,K+4) if (Q1*k+t) % (p1//d))
        exact = F(h,Q1)**2 * F(a2*(center-right[3]),a1*(center-left[3]))
        k0 = isqrt(floor(exact))
        hp = next(Q2*k+tp for k in range(k0,k0+4) if (Q2*k+tp) % (p2//d))
        assert (h % Q1,hp % Q2) == (t,tp)
        assert F(V**12,10**6) < F(hp,Q2)-F(h,Q1) < 10**6*V**12
        assert all(F(50,V**16) < f < F(200,V**16)
                   for f in (F(h,Q1*p1),F(hp,Q2*p2)))
        ratio2 = F(hp*Q1,h*Q2)**2
        # The affine squared-derivative defect is maximized at an endpoint.
        for Z in (center-F(length,2),center+F(length,2)):
            assert F(X,3) < Z < X
            for i in (0,1):
                for ip in (0,1):
                    defect = a2*(Z+ip*H-right[3])-ratio2*a1*(Z+i*H-left[3])
                    assert abs(defect)*length < F(H*X*X,10**6)


assert F(7,30)+F(1,6) == F(2,5)
assert F(2,3)*F(2,5)-F(1,6) == F(1,10)
assert F(2,3)+F(1,2)+F(1,10) == F(19,15) == F(4,3)-F(1,15)
assert F(7,6)+F(1,87) < F(19,15)
for phase in (73,181):
    check_atom(phase)
    common_pivot_control(phase)
    adverse(phase)
    print(f"phase {phase}: exact atoms, active gcd deletion and all three neutral types")
print("PASS: neutral label multiplicities and farther-out curved endpoint controls")
~~~

Run the replay from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: exact atoms, active gcd deletion and all three neutral types
phase 181: exact atoms, active gcd deletion and all three neutral types
PASS: neutral label multiplicities and farther-out curved endpoint controls
~~~
