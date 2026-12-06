# Growing frequency differences in the critical signed gap-24 sum

Use the native \(F_3\) setup and bounded-difference sector of [#3166, exact head 82e3ff5492efec9d267f3dbbf3ee6c2ce4069a6a](https://github.com/Samsen879/a303656/commit/82e3ff5492efec9d267f3dbbf3ee6c2ce4069a6a), proof SHA-256 `4af9a4612bd44797474b4403108df352bcbbd0f77fd3b3c17dbb57dd805ee335`. Keep \(\beta/2<b<\beta<1/87\), distinct split anchors \(q,q'\asymp X^b\) coprime to both pivots, each phase \(73,181\bmod216\), residue \(m=3\bmod5\), the actual marked optional Brun coefficients, and the true bulk and half-open window \(Z<m\le Z+H\). Here \(H=CX^{2/3}\), \(G=\log\log X\), \(L=1+\log X\), and \(J\subset[X/3,X]\) has real length \(\Delta\ge GX^{17/20}\). The inherited top sector has \(g=1\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), with the original congruences. The literal projection is \(Q/d\nmid h,\ Q'/d\nmid h'\), \(d=(Q,Q')\le X^{1/6+\delta}\), \(\delta<1/6-2b\), after [#3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d) and [#3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6).

**Theorem.** Put \(K=X^{1/3}\). Fix the two literal time offsets \(i,i'\in\{0,1\}\) and geometric edge signs, with opposite signed curved phases. In the critical corridor \(|h|/(qQ),|h'|/(q'Q')\asymp X^{-1/6}\), restrict to actual non-anchor-neutral frequencies \(q\nmid h,\ q'\nmid h'\). For fixed thresholds \(T,D\ge1\) at a given \(X\), consider the sector
\[
 |s|\le H T,\qquad
 \left|\frac{|h|}q-\frac{|h'|}{q'}\right|\le D,\qquad
 s=a'_0-i'H-a_0+iH .
\]
A lower cutoff or dyadic restriction on either displayed difference is allowed. For any \(\rho>0\) take \(TD\le X^{1/12-2b-\rho}\). The signed normalized covariance sum on this sector is
\[
 O_\epsilon\!\left(TD\,X^{5/4+2b+\epsilon}/L^4\right)
       =o(H^2/L^4)
 \tag{1}
\]
for sufficiently small fixed \(\epsilon\). In particular, at offsets of order \(H\) the frequency difference may grow up to \(X^{1/12-2b-\rho}\), and both thresholds may grow as \(X^\gamma\) for any fixed \(\gamma<1/24-b\). The bound includes the integer-endpoint terms and the centered means. It is a signed full-sum result on this sector, with the other critical pairs kept outside its claim.

## Rectangular inverse boxes

The improvement needed for the growing range is a rectangular form of the inverse-box estimate. For a unit \(\gamma_0\bmod n\) and a real box with side lengths at most \(U,V\), the number of integer solutions to \((U_0+x)(V_0+y)=\gamma_0\bmod n\) is
\[
 O_\epsilon\!\left(n^\epsilon\{1+(UV)^{2/3}n^{-1/3}\}\right)
 \tag{2}
\]
provided \(1\le U,V<n\), \(U^2\le nV\), \(V^2\le nU\). Translate the integer ranges so that \(0\le x\le U\), \(0\le y\le V\). Subdivide the first modular coordinate \(tV_0\bmod n\) into \(N_1=\lceil(nU/V^2)^{1/3}\rceil\) intervals and the second \(tU_0\bmod n\) into \(N_2=\lceil(nV/U^2)^{1/3}\rceil\). Two of the first \(1+N_1N_2\) points land in the same box. Their index difference gives \(1\le t\le N_1N_2\) and representatives \(B_0,C_0\) of \(tV_0,tU_0\) with \(|B_0|\ll n/N_1\), \(|C_0|\ll n/N_2\). The translated congruence is
\[
 txy+B_0x+C_0y\equiv t(\gamma_0-U_0V_0)\pmod n .
\]
Its left side has diameter \(O(n^{2/3}(UV)^{2/3})\), so it takes \(O(1+(UV)^{2/3}n^{-1/3})\) possible integer values. Fixing a value \(v\) gives \((tx+C_0)(ty+B_0)=tv+B_0C_0\). The nonzero cases cost \(n^{o(1)}\) by the divisor bound. For a zero factor one of the original shifted coordinates is fixed and a unit modulo \(n\); then the other has at most one value in its interval. This proves (2) for the true composite pivot moduli, including possible zero-product lines.

## Grouping and localization in \(A'\)

For the literal digit \(z_0\bmod E\), \(E=1080\), write \(z=z_0+Et\). The allowed marked inverse residue is \(\zeta\bmod qQ\), with
\[
 E\zeta+z_0\equiv-6\bar u\pmod Q.
\]
The private digit modulo \(q\) is the true root of the anchor gate. At real endpoint \(Y\), the edge in \(t\)-coordinates is
\[
 f=\frac{-6u/A+\sigma Q\sqrt{Y-a_0}/\sqrt A-z_0}{E},
 \qquad \sigma=\pm1 .
\]
Write \(|h|=qk+r,\ |h'|=q'(k+\ell)+r'\), with \(1\le r<q,\ 1\le r'<q'\). There are \(O(D)\) offsets \(\ell\). For fixed rows, marks, anchors, residue indices and \(\ell\), the original corridor constrains \(k\asymp K\) to an interval. With frequency signs \(\varepsilon,\varepsilon'\), the exact coefficient of the common integer \(k\) is
\[
 \theta=\varepsilon(\zeta-f)/Q+\varepsilon'(\zeta'-f')/Q'.
 \tag{3}
\]
All \(r,r',\ell\) factors keep their actual private digits. The continuous endpoint amplitudes have product bounded by \(O(1/(qq'K^2))\), with the same bound for variation in \(k\). Abel summation of (3) gives a signed numerator \(O(\min(K,\|\theta\|^{-1}))\).

For the larger effective offset, fix the first row and divide the partner values \(A'\) into intervals of length \(H\). The condition \(|s|\le HT\) allows \(O(T)\) such cells. Fix one cell, the second pivot, and the phase digit \(z_0'\). In that cell \(f'/Q'\) changes from its center value by \(O(H/X)=O(K^{-1})\) uniformly for every real \(Z\). To see this, use the exact function \(\sigma'\sqrt{(Z+i'H-a_0(A'))/A'}/E-z_0'/(EQ')\) at the cell center, plus the \(O(X^{-1})\) center term. Its derivative in \(A'\) is \(O(1/X)\). Thus inverse proximity in (3) may be tested against one fixed center per cell with a tolerance enlargement \(O(K^{-1})\). The actual phase in the signed sum is left intact.

Take the larger angular coordinate as the second one. If \(u'\ge X^{1/2-1/24}\), the genuine \(u'\)-interval in one \(A'\)-cell has width \(O(X^{5/24})\). The condition \(\|\theta\|\le R/K\) (dyadic \(R\ge1\)) restricts \(\zeta'\bmod Q'\) to a circular interval of length \(O(RX^{1/6})\). Split it into \(O(R)\) intervals of width \(O(X^{1/6})\). Multiplying by the fixed unit \(E\) could scatter a short interval. Instead use the inverse congruence for the coordinate \(\zeta'\) itself, namely \(u'( \zeta'+z_0'/E)\equiv-6/E\bmod Q'\). The other coordinate is therefore only translated, preserving the short interval. Its right side is a unit on the native pivots. Equation (2) with widths \(X^{5/24},X^{1/6}\) gives \(O_\epsilon(X^{1/12+\epsilon})\) solutions per box. Multiplying by \(K/R\) and summing the distance shells gives \(O(KX^{1/12+o(1)})\) for the summed signed numerator in one \(A'\)-cell.

There are \(O(X^{3/2})\) choices of the two pivots and first angular coordinate. The \(O(qq')\) private residue choices cancel the \(qq'\) in the amplitude, the shift offsets cost \(O(D)\), and the cells cost \(O(T)\). The pointwise weight bound \(O((1+\log L)/L)\) is used only after the signed \(k\)-sum, and the labelled dyad contains \(O(X^b/L)\) anchors. Thus the regular angular part costs
\[
 O\!\left(TD\,X^{3/2+1/12+2b+o(1)}/(K L^4)\right),
\]
which is (1). When both angular coordinates are \(<X^{1/2-1/24}\), fix \(Q,u,u'\). Then \(Q'\asymp\sqrt X\) has an interval of length \(O(HT/\sqrt X)\). This gives \(O(HT X^{1-2/24})\) row pairs. The absolute sum of frequency amplitudes per pair is \(O(D/K)\). This proves the same estimate on this angular corner.

## Integer atoms, masks and means

The exact geometric endpoint term differs from its continuous version by \(O(w_q(A)/(q\sqrt X))\) per frequency. Use the actual \((Z,Z+H]\) disk signs at both atoms. The number of row pairs is \(O(XHT)\), by fixing \(Q,u,u'\) and counting \(Q'\). Their number of frequency pairs is \(O(qq' KD)\). A rounding factor paired with an original critical amplitude, or another rounding factor, has total \(O(TD X^{7/6+2b+o(1)}/L^4)\).

For every fixed \(r,r',\ell\), the exact \(Q/d\mid h\) mask removes \(O(1+K d/Q)\) values of \(k\), since \(q\) is a unit modulo \(Q/d\). The same holds on the other side. The cost of these deletions is \(O(TD X^{1+\delta+2b+o(1)}/L^4)\). Previously removable narrow bands, if deleted, have at most \(O(X^{1/12})\) literal indices per anchor and pivot, hence cost \(O(TD X^{1+1/12+2b+o(1)}/L^4)\) here. These comparisons justify using (3) on an uninterrupted interval and then carrying all the exact inherited deletions.

Each individual continuous phase has derivative comparable to \(1/H\) on the real start interval, so its normalized mean is \(O(H/\Delta)\). The product of means, summed here in absolute value, costs \(O(TD(H/\Delta)^2 X^{4/3+2b+o(1)}/L^4)\). All these errors are within (1), since \(\delta<1/6-2b\) and \(\Delta\ge GX^{17/20}\). This proves the centered result. The phases can genuinely be slow in start throughout the covered range because the derivative of an opposite pair is \(O((T+D)/X)\), using the effective offset and the two exact high-top coefficients. The cancellation above is in the signed integer-frequency sum.

## Surviving slow native pairs farther out

A larger growing-difference regime still admits native pairwise coherence. This control concerns single principal phase pairs, rather than the aggregate signed sum. Use the two rotated large primitive tops from [#3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581). Write \(a=4321\), \(b_0=1080\), \(c=653\), \(x=2y-c\), and multiply the Gaussian direction \(x+iy\) by \(a+ib_0\) on the left and \(a-ib_0\) on the right. Use the progression \(y=656\bmod1080,\ y=1\bmod c,\ y=0\bmod(a^2+b_0^2)\). This keeps the original top congruences and primitivity. Place the left norm \(A\sim X/10000\) and the right one at \(A'-A\asymp H X^{1/8}\) with the same construction. The pivots are separated by \(\asymp\sqrt X\). One may require \(d<X^{1/100}\): vary \(y'\) over \(X^{1/100}\) consecutive progression steps, which changes the target norm by \(O(X^{1/2+1/100})\). Since \(Q'\) is linear on the progression with fixed slope, the count where some divisor \(g\mid Q,\ g\ge X^{1/100}\) divides \(Q'\) is \(O(X^{o(1)}(X^{1/100}/X^{1/100}+1))\), by counting one congruence per divisor with constant slope factor. It is \(o(X^{1/100})\).

Choose distinct split anchors in the dyad not dividing either pivot. Each top has a determinant-six origin \((2,2)\bmod216\), the prescribed phase, one residue-\(3\) mark at \(5\) and a true private anchor gate by CRT. In fact, writing the bottom coordinates as \((z,w)\), the projection \(v=Qz+uw\) satisfies \(Am=v^2+(A-6)^2\). When \(q\nmid A\), the bottom shift spans all \(v\bmod q\) and the displayed quadratic has a root because \(q\) is split. When \(q\mid A\), the base projection has \(v^2=-36\bmod q\), so varying the bottom by an integer multiple of the top makes \(m\) a nonconstant linear function modulo \(q\). Both use the actual shifted bottom progression after fixing the marks at \(216\) and \(5\). Its marked Brun coefficient is nonzero by the original positive-hit bound of [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd). At \(Z_*=X/2\) choose \(|h|/q\asymp K\) and choose the other absolute index near
\[
 h'_*=\frac{|h|q'}q
       \sqrt{\frac{A'(Z_*+i'H-a'_0)}{A(Z_*+iH-a_0)}} .
\]
The narrow-band deletions of [#3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345), the projection and the neutral residues can all be avoided with \(O(X^{1/12})\) rounding radius for \(h'\), and by a choice of \(h\) in an interval of length comparable to \(qK\). Indeed the previous bands remove \(O(X^{1/12})\) indices, while \(Q'/d\) and \(q'\) tend to infinity. Both normalized frequencies are in a fixed critical corridor. Since \(A\ll Z_*\), the required reduced frequency difference is \(\asymp K(A'-A)/X\asymp X^{1/8}\), larger than the rounding allowance divided by \(q'\). Choose opposite signed phases. On a real interval of length \(\Delta=X^{7/8}\) around \(Z_*\), the total variation of the paired phase is bounded by a constant times
\[
 \frac{\Delta X^{1/12}}{q'X}
 +\frac{\Delta^2 |s|}{H X^2}=o(1).
\]
For the second term use the exact derivative ratio from #3162 with the matched value at \(Z_*\). Thus the normalized integral has modulus \(1-o(1)\), even for distinct private anchors and after the exact earlier masks. This control does not imply that the signed sum of these surviving pairs is large. It identifies a genuinely growing regime beyond (1) where a termwise real-start bound still does not pay the sum.

## Offline check

The embedded replay checks the asymmetric box algebra, native growing private-index grouping on both phases with actual atoms, and a matched farther-out pair with genuine private marks at each anchor. The full signed saving (1) is the analytic estimate above.

~~~python
from collections import defaultdict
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
    assert (s % 1080,t % 1080,m % 216,m % 5,m % q) == (659,656,phase,3,0)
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


def growing_group(phase):
    left = affine_row(phase,Q1,Q2,X//2)
    right = affine_row(phase,Q2,Q1,left[4]+H//2)
    p1,p2 = left[0],right[0]
    d = gcd(p1,p2)
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**14
    assert F(H,10**6) < right[2]-left[2] < H
    a,b = threshold(left,right[4]),threshold(right,right[4])
    assert b == right[-1]
    shift, r, rp = V**4,1,2
    for k in range(K//4,K//4+4):
        h,hp = Q1*k+r,Q2*(k+shift)+rp
        if h % (p1//d) and hp % (p2//d):
            x,y = left[-1]-a,right[-1]-b
            grouped = k*(F(x,p1)-F(y,p2))+F(r*x,Q1*p1)-F((Q2*shift+rp)*y,Q2*p2)
            assert grouped == F(h*x,Q1*p1)-F(hp*y,Q2*p2)
            assert F(V**4)-1 < F(hp,Q2)-F(h,Q1) < F(V**4)+1
            return
    raise AssertionError('no complementary growing-difference index')


def gaussian_top(y, sign):
    x = 2*y-653
    return 4321*x-sign*1080*y, 4321*y+sign*1080*x


def private_address(phase, top, q):
    s,t = top
    k = (6-2*(s-t))//216
    c = -k*pow(t,-1,s) % s
    b = (k+t*c)//s
    c0,b0 = 2+216*c,2+216*b
    a = s*s+t*t
    def norm(j):
        return a+(c0+j*s)**2+(b0+j*t)**2-12
    j0 = {73:46,181:100}[phase]
    j0 = next(j for j in range(j0,j0+540,108) if norm(j) % 5 == 3)
    j = next(j for j in range(j0,j0+540*q,540) if norm(j) % q == 0)
    return address(phase,top,(c0+j*s,b0+j*t),q)


def adverse(phase):
    n = 4321**2+1080**2
    base,step = 656,1080
    for r,mod in ((1,653),(0,n),(1,Q1),(1,Q2)):
        base,step = crt(base,step,r,mod),step*mod
    def a(y):
        return n*((2*y-653)**2+y*y)
    y1 = last_below(base,step,a,X//10000)
    left = private_address(phase,gaussian_top(y1,1),Q1)
    s_scale = H*V**12
    y2 = last_below(base,step,a,left[2]+s_scale//2)
    for t in range(50):
        right_top = gaussian_top(y2+t*step,-1)
        d = gcd(left[0],right_top[0])
        if d < V**8:
            break
    else:
        raise AssertionError('large common divisor in finite fixture')
    right = private_address(phase,right_top,Q2)
    p1,p2,a1,a2 = left[0],right[0],left[2],right[2]
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**46
    assert F(49,100)*s_scale < a2-a1 < F(51,100)*s_scale

    center, length = F(X,2),V**84
    h = next(Q1*k+1 for k in range(K,K+3) if (Q1*k+1) % (p1//d))
    ideal2 = F(h*Q2,Q1)**2 * F(a2*(center-right[3]),a1*(center-left[3]))
    base = isqrt(floor(ideal2))
    hp = next(m for m in range(base,base+5) if m % Q2 and m % (p2//d))
    assert F(V**12,10**6) < F(hp,Q2)-F(h,Q1) < 10**6*V**12
    assert all(F(50,V**16) < f < F(200,V**16)
               for f in (F(h,Q1*p1),F(hp,Q2*p2)))
    ratio2 = F(hp*Q1,h*Q2)**2
    for Z in (center-F(length,2),center+F(length,2)):
        assert F(X,3) < Z < X
        for i in (0,1):
            for ip in (0,1):
                defect = a2*(Z+ip*H-right[3])-ratio2*a1*(Z+i*H-left[3])
                assert abs(defect)*length < F(H*X*X,10**6)
    print(f'phase {phase}: farther-out private marks and all four slow endpoint controls')


def ceil_cube(ratio):
    x = 1
    while x**3 < ratio:
        x += 1
    return x


def rectangular_control():
    n,U,V0,W1,W2 = 13*17*19,1400,0,53,13
    unit = -6*pow(E,-1,n) % n
    pairs = [(x,unit*pow(U+x,-1,n) % n) for x in range(W1+1) if gcd(U+x,n)==1]
    ordered = sorted(y for _,y in pairs)
    V0 = next(y for y,y1 in zip(ordered,ordered[1:]) if y1-y <= W2)
    points = [(x,y-V0) for x,y in pairs if V0 <= y <= V0+W2]
    n1,n2 = ceil_cube(F(n*W1,W2**2)),ceil_cube(F(n*W2,W1**2))
    seen = {}
    for k in range(n1*n2+1):
        key = n1*(k*V0 % n)//n,n2*(k*U % n)//n
        if key in seen:
            t = k-seen[key]
            break
        seen[key] = k
    def signed(r):
        return (r+n//2) % n-n//2
    b,c = signed(t*V0),signed(t*U)
    assert len(points) >= 2 and abs(b)*n1 <= n and abs(c)*n2 <= n
    for x,y in points:
        f = t*x*y+b*x+c*y
        assert (f-t*(unit-U*V0)) % n == 0
        assert (t*x+c)*(t*y+b) == t*f+b*c


rectangular_control()
for phase in (73,181):
    growing_group(phase)
    adverse(phase)
assert F(5,4)+F(2,87)+F(1,24) < F(4,3)
assert F(5,4)+F(2,87)+F(2,40) < F(4,3)
print('PASS: asymmetric inverse boxes, growing differences and native slow controls')
~~~

Run the block from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~


Expected output

~~~text
phase 73: farther-out private marks and all four slow endpoint controls
phase 181: farther-out private marks and all four slow endpoint controls
PASS: asymmetric inverse boxes, growing differences and native slow controls
~~~
