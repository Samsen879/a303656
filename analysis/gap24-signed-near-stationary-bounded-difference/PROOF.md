# A signed near-stationary sector at the critical gap-24 window

Use the native \(F_3\) covariance setup of [#3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d), its exact complement from [#3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6), the optional narrow-band exclusions in [#3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345), and the literal endpoint geometry of [#3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581), proof SHA-256 `07a0283dbf9fce6c11c0efd577401a4e12821f9c06acf7a406092e137b5461e1`. The inherited range is \(\beta/2<b<\beta<1/87\). The anchors \(q,q'\asymp X^b\) are distinct split primes, coprime to both pivots. Keep each original phase separately \(73,181\bmod216\), \(m=3\bmod5\), the actual Brun coefficient \(w_q(A)\) on its true gate, the bulk \(a_0\le Z-H\), and the sharp half-open window \(Z<m\le Z+H\). Here \(H=CX^{2/3}\), \(J\subset[X/3,X]\) has real length \(\Delta\ge GX^{17/20}\), \(G=\log\log X\), \(L=1+\log X\). The tops have \(g=1\), pivot \(Q=s>u=t>0\), and \(A=Q^2+u^2\in[X/10^6,X/1000]\) with the original congruences. All other top and anchor exclusions of #3145 remain in force.

**Result.** Fix any one of the four time endpoint choices \(Y=Z+iH\), \(Y'=Z+i'H\) and either geometric edge on each side. In the critical corridor \(|h|/(qQ),|h'|/(q'Q')\asymp X^{-1/6}\), take opposite signed curved phases, non-anchor-neutral \(q\nmid h,q'\nmid h'\), and
\[
 |\tau'-\tau|\asymp H,\qquad
 \left|\frac{|h|}{q}-\frac{|h'|}{q'}\right|\le C_0,\qquad
 \tau=a_0-iH,\quad \tau'=a_0'-i'H ,
 \tag{1}
\]
with fixed comparison constants. Keep the literal gcd-projection deletion \(Q/d\nmid h,Q'/d\nmid h'\), \(d=(Q,Q')\le X^{1/6+\delta}\), \(\delta<1/6-2b\). The contribution of this separately measured sector to normalized centered covariance is bounded, for every \(\epsilon>0\), by
\[
 O_\epsilon(X^{19/15+2b+\epsilon}/L^4).
 \tag{2}
\]
This is \(o(H^2/L^4)\) for sufficiently small \(\epsilon\). It sums the signed terms even on real-start near-resonant pairs where a single phase integral does not save. No widening of the prior narrow bands is used.

## Exact grouping of the shared integer frequency

For a true phase digit \(z_0\bmod E\), \(E=1080\), write the bottom coordinate as \(z=z_0+Et\). Let \(\zeta\bmod qQ\) be the actual marked inverse residue of \(t\). Its pivot part satisfies
\[
 E\zeta+z_0=-6\bar u\bmod Q.
 \tag{3}
\]
Its anchor digit is the actual one coming from the root gate at \(q\). All weights and the bounded number of distinct phase and anchor marks are kept until taking the indicated bounds. For an edge at \(Y\) put
\[
 f=\frac{-6u/A+\sigma Q\sqrt{Y-a_0}/\sqrt A-z_0}{E}
\]
with the actual edge sign \(\sigma=\pm1\). Its continuous Fourier term is a fixed signed multiple of \(w_q(A)e(h(\zeta-f)/(qQ))/h\). The exact integer endpoint differs from it by \(O(w_q(A)/(qQ))\), uniformly in this corridor, by the finite geometric formula of #3162. The error incorporates the included upper and excluded lower atoms separately.

Put \(K=X^{1/3}\). Write the two absolute indices as \(qk+r\), \(q'(k+\ell)+r'\) with \(1\le r<q\), \(1\le r'<q'\). Condition (1) implies that \(\ell\) ranges over a fixed bounded set. For fixed rows, marks, anchors, \(r,r',\ell\), the remaining \(k\)'s lie in an interval at \(k\asymp K\) before the exact deletions. Let \(\varepsilon,\varepsilon'\) be the frequency signs, so opposite curved phases means \(\varepsilon\sigma=-\varepsilon'\sigma'\). In the exponent of the product the shared integer \(k\) has coefficient
\[
 \theta=\varepsilon(\zeta-f)/Q+\varepsilon'(\zeta'-f')/Q'.
 \tag{4}
\]
All the terms involving \(r,r',\ell\) are outside this \(k\)-sum. In particular the true private anchor digits stay in those terms. This is an exact residue grouping, not an assignment of averaged anchor weights.

The continuous factor \(1/(|h h'|)\) on the interval has supremum and total variation \(O(1/(qq'K^2))\). Abel summation gives the signed bound \(O(\min(K,\|\theta\|^{-1})/(qq'K^2))\), where \(\|\cdot\|\) denotes distance to an integer. The true effective offset in (1) implies \(|A-A'|\ll H\). On the bulk sector, the opposite-edge condition and the formula for \(f\) give
\[
 \left|\varepsilon f/Q+\varepsilon'f'/Q'\right|\ll H/X .
\]
Indeed the two square roots divided by \(\sqrt A,\sqrt{A'}\) differ by \(O((H+|A-A'|)/X)\), and the fixed digits and centers contribute \(O(X^{-1/2})\). Consequently the bound for (4) is at most a fixed constant times
\[
 \frac{\min(K,\|\theta_0\|^{-1})}{qq'K^2},\qquad
 \theta_0=\varepsilon\zeta/Q+\varepsilon'\zeta'/Q'.
 \tag{5}
\]
These bounds hold at every real \(Z\in J\). They use cancellation in the integer frequency, even when the two real-start derivatives cannot be separated.

## A composite-modulus inverse box bound

We use the following elementary bound with no prime-modulus hypothesis. If \(U,V\) are integers and \(1\le W\le n\), the number of solutions
\[
 (U+x)(V+y)\equiv \gamma\bmod n,\qquad 0\le x,y\le W,\qquad
 (\gamma,n)=1
\]
is \(O_\epsilon(n^\epsilon(1+W^{4/3}/n^{1/3}))\) when \(W<n\), with the same bound up to fixed constants for translated half-open intervals. Choose \(1\le t\le T\) by two-dimensional pigeonholing so that \(b=tV\bmod n\), \(c=tU\bmod n\) have signed representatives \(O(n/\sqrt T)\). Then
\[
 txy+b x+c y\equiv t(\gamma-UV)\bmod n.
\]
The expression has diameter \(O(TW^2+nW/\sqrt T)\), and \(T\asymp(n/W)^{2/3}\) makes the number of possible integer values \(O(1+W^{4/3}/n^{1/3})\). For a fixed value \(v_0\),
\[
 (t x+c)(t y+b)=t v_0+bc.
\]
If the right side is nonzero, the divisor bound gives \(n^{o(1)}\) choices. For zero right side, one coordinate is fixed. Its original shifted coordinate is a unit, since \(\gamma\) is a unit, so the other coordinate has at most one value in its interval modulo \(n\). This proves the claim and accounts for the exceptional zero-product line.

## Summing the signed sector

First consider pairs where at least one angular coordinate is \(\ge X^{1/2-1/30}\), and use that side as the second side. Fix \(Q,Q',u\), both anchor labels and the digit \(z_0'\). By \(|A'-A|\ll H\), the actual \(u'\)-interval has length \(O(X^{1/6+1/30})\); it is on the positive branch. Use boxes of width \(W\asymp X^{1/6+1/30}\). A dyadic bound \(\|\theta_0\|\le D_0/K\) restricts \(\zeta'\bmod Q'\) to an interval on the circle of width \(O(D_0 X^{1/6})\). Split into \(O(D_0)\) boxes of width at most \(W\). After the translation (3), each box is precisely a unit inverse condition modulo the actual composite \(Q'\). The box lemma gives \(O_\epsilon(X^{1/18+(4/3)(1/30)+\epsilon})\) possible \(u'\) per box. The phase digits can be kept in this count, or dropped for this upper estimate after (5). Each allowed pivot residue has only a bounded number of true anchor marks.

Paying the dyadic Dirichlet factor \(K/D_0\) in (5) and absorbing the logarithms, the sum of its numerator over \(u'\) at fixed outer row is at most \(K X^{1/18+(4/3)(1/30)+o(1)}\). The \(O(qq')\) private residue choices cancel \(qq'\) in the denominator of (5). Summing the two pivots and the outer angular coordinate costs \(O(X^{3/2})\). The original weights have pointwise bound \(O((1+\log L)/L)\) each, and the dyad has \(O(X^b/L)\) labelled anchors. The signed bound is therefore
\[
 \frac{X^{3/2+1/18+ (4/3)(1/30)+2b+o(1)}}{K L^4}
 =\frac{X^{19/15+2b+o(1)}}{L^4}.
\]
This part uses the signed frequency grouping on all the angularly regular pairs, with no restriction to nearby pivots.

For both angular coordinates \(<X^{1/2-1/30}\), count the pairs directly. At fixed \(Q,u,u'\), the allowed \(Q'\) lie in \(O(H/\sqrt X)\) integers since \(Q'\asymp\sqrt X\). Thus there are \(O(HX^{1-2/30})\) row pairs, rather than \(O(XH)\). For each pair the sum of the two frequency amplitudes in absolute value is \(O(1/K)\) after counting the \(O(qq'K)\) indices in (1). This yields the same bound (2) on this angular corner.

## Exact masks, integer endpoints and centering

There is no change of cutoff in the result. For fixed private residues and \(\ell\), the \(Q/d\mid h\) deletion removes \(O(1+K d/Q)\) values of \(k\), since \(q\) is a unit modulo \(Q/d\). Likewise on the other side. Each deletion is charged in absolute value by its original \(O(1/(qq'K^2))\) amplitude. There are at most \(O(XH)\) actual row pairs in \(|A-A'|\ll H\), by fixing one row and \(u'\) and counting \(Q'\). Hence this charge is \(O(X^{1+\delta+2b+o(1)}/L^4)\), harmless since \(\delta<1/6-2b\). If the already removable #3155 narrow bands were cut out, their actual additional frequency count per anchor and pivot is \(O(X^{1/12})\), so their charge here is at most \(O(X^{1+1/12+2b+o(1)}/L^4)\). This handles the previous exclusions on the literal indices.

The rounding error of a single Fourier coefficient is \(O(w_q(A)/(q\sqrt X))\). Pairing it with a critical endpoint amplitude or another rounding term on the same \(O(XH)\) row pairs and \(O(qq'K)\) frequency pairs gives \(O(X^{7/6+2b+o(1)}/L^4)\). Thus the proof handles the actual integer prefixes in this restricted sector without using a global rounding bound on arbitrary spectral masks. For covariance, the product of means of the two smooth endpoints is bounded by \(O((H/\Delta)^2)\) times the absolute amplitude, by the single-phase monotone derivative. Its total cost is \(O((H/\Delta)^2 X^{4/3+2b+o(1)}/L^4)\), which is smaller than (2). The rounding allowance also pays its contributions to the means. All constants allow the actual real start endpoints and the two literal time cuts.

The proved sector has both non-anchor-neutral labels and truly near-stationary curved phases. It leaves the rest of the critical covariance, in particular separations outside the \(H\) scale or different phase-sign/frequency regimes, to be estimated before drawing any variance or Boolean consequence.

## Offline checks

The embedded replay checks the exact private-residue decomposition on native rows in each phase, the literal atom and complement conditions, and a composite-modulus inverse box with the complete-square multiplicity test. A finite residue-sum control checks the signed shared-integer sum away from coincidence and the coincident case. These controls support the arithmetic identities; the critical signed bound is the analytic estimate above.

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import floor, gcd, isqrt, prod

V = 337
X, H, K = V**96, V**64, V**32
E, PRIME_SHARED, Q1, Q2 = 1080, 13, 29, 37
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % t for t in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, u = top(k)
    return s*s+u*u+(2+j*s)**2+(2+j*u)**2-12


def select(j, q, other, target):
    base, stride = 3, 5
    local = ((next(k for k in range(PRIME_SHARED) if top(k)[0] % PRIME_SHARED == 0),
              PRIME_SHARED),
             (next(k for k in range(q) if norm(k,j) % q == 0 and top(k)[0] % q), q),
             (0, other))
    for r, modulus in local:
        base += stride*((r-base)*pow(stride,-1,modulus) % modulus)
        stride *= modulus
    lo, hi = 0, 1
    while norm(base+hi*stride,j) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if norm(base+mid*stride,j) <= target:
            lo = mid
        else:
            hi = mid
    return base+lo*stride


def actual_weight(k, q):
    a = sum(v*v for v in top(k))
    roots = {p: sum(norm(k,j)*(norm(k,j)+24) % p == 0 for j in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    t = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i,primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += t[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    signed = prod(upper.values())-sum(
        value*prod(v for k0,v in upper.items() if k0 != i)
        for i,value in correction.items()
    )
    assert signed < 0
    return -y[q]*signed*(1-F(roots[q],q))


def address(phase, j, k, q):
    pivot,u = top(k)
    z,w = 2+j*pivot,2+j*u
    a,m = pivot*pivot+u*u,norm(k,j)
    assert pivot*w-u*z == 6 and gcd(pivot,u) == 1
    assert (m % 216,m % 5,m % q) == (phase,3,0)
    assert m == (pivot-w)**2+(u+z)**2 and m+24 == (pivot+w)**2+(u-z)**2
    assert actual_weight(k,q) > 0
    assert F(X,10**6) <= a <= F(X,1000)
    z0,zeta = z % E,(z-z % E)//E
    assert zeta % pivot == (-6*pow(u,-1,pivot)-z0)*pow(E,-1,pivot) % pivot
    assert (E*(zeta % q)+z0) % q == z % q
    a0 = a+F(36,a)-12
    disp = F((pivot*z+u*w)**2,a)
    assert disp == m-a0 and a0+H < m-H
    def disk(y):
        return int(disp <= y-a0)
    assert disk(m)-disk(m-H) == 1 and disk(m+H)-disk(m) == 0
    return pivot,u,a,m,z0,zeta


def prefix_threshold(row, Y):
    pivot,u,a,_,z0,_ = row
    radius = isqrt(pivot*pivot*(a*(Y+12-a)-36))
    return ((radius-6*u)//a-z0)//E


def normalized_phase(h, q, row, threshold):
    pivot,_,_,_,_,zeta = row
    return F(h*(zeta-threshold),q*pivot)


def native_fixture(phase):
    j = {73:370,181:100}[phase]
    k1 = select(j,Q1,Q2,X//2)
    left = address(phase,j,k1,Q1)
    k2 = select(j,Q2,Q1,left[3]+H//2)
    right = address(phase,j,k2,Q2)
    p1,p2 = left[0],right[0]
    d = gcd(p1,p2)
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**14
    assert F(49,100)*H < right[3]-left[3] <= H//2
    assert F(H,10**6) < right[2]-left[2] < H
    i1 = prefix_threshold(left,right[3])
    i2 = prefix_threshold(right,right[3])
    assert i2 == right[-1]  # the literal upper disk includes this atom

    r,rp = 1,2
    for k in range(K//4,K//4+4):
        h,hp = Q1*k+r,Q2*k+rp
        if h % (p1//d) and hp % (p2//d):
            g = F(left[-1]-i1,p1)-F(right[-1]-i2,p2)
            private = normalized_phase(r,Q1,left,i1)-normalized_phase(rp,Q2,right,i2)
            direct = normalized_phase(h,Q1,left,i1)-normalized_phase(hp,Q2,right,i2)
            assert direct == k*g+private
            assert h % Q1 and hp % Q2
            assert F(30,V**16) < F(h,Q1*p1) < F(300,V**16)
            print(f'phase {phase}: native signed grouping, private digits, complement and both atoms')
            return
    raise AssertionError('no complementary index')


def inverse_box_control():
    n, U, W = 13*17*19, 1400, 35
    unit = -6*pow(E,-1,n) % n
    pairs = [(x,(unit*pow(U+x,-1,n)) % n)
             for x in range(W+1) if gcd(U+x,n) == 1]
    candidates = sorted(y for _,y in pairs)
    V0 = next(y for y,y1 in zip(candidates,candidates[1:]) if y1-y <= W)
    box = [(x,y-V0) for x,y in pairs if V0 <= y <= V0+W]
    assert len(box) >= 2
    grid = 1
    while (grid+1)**3*W <= n:
        grid += 1
    seen = {}
    for i in range(grid*grid+1):
        key = (grid*(i*U % n)//n,grid*(i*V0 % n)//n)
        if key in seen:
            t = i-seen[key]
            break
        seen[key] = i
    def signed_residue(a):
        return (a+n//2) % n-n//2
    b,c = signed_residue(t*V0),signed_residue(t*U)
    assert abs(b)*grid <= n and abs(c)*grid <= n
    for x,y in box:
        value = t*x*y+b*x+c*y
        assert (value-t*(unit-U*V0)) % n == 0
        assert (t*x+c)*(t*y+b) == t*value+b*c


def signed_frequency_control():
    # Exact histograms of characters, no approximate complex arithmetic.
    modulus = 13
    balanced = Counter((3*k) % modulus for k in range(modulus))
    coincident = Counter(0*k for k in range(modulus))
    assert balanced == {h:1 for h in range(modulus)}
    assert coincident == {0:modulus}


inverse_box_control()
signed_frequency_control()
native_fixture(73)
native_fixture(181)
assert F(19,15)+F(2,87) < F(4,3)
print('PASS: shared-integer grouping, composite inverse boxes and native atoms')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: native signed grouping, private digits, complement and both atoms
phase 181: native signed grouping, private digits, complement and both atoms
PASS: shared-integer grouping, composite inverse boxes and native atoms
~~~
