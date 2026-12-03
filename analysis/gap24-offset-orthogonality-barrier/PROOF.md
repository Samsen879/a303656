# A native aggregate barrier to mask-stable offset-cell orthogonality

Fix the critical gap-24 \(F_3\) chart, separately in phase \(\alpha=73\) or \(181\bmod216\), with \(m=3\bmod5\), determinant \(Qw-uz=6\), \(0<u<Q\), primitive top \((Q,u)\equiv(659,656)\bmod1080\), and \(A=Q^2+u^2\in[X/10^6,X/1000]\). Put \(a_0=A+36/A-12\), \(H=CX^{2/3}\), \(K=X^{1/3}\), \(E=1080\), \(L=1+\log X\), \(Z_*=X/2\). Use the closed upper disk minus closed lower disk for the physical interval \((Z,Z+H]\), and retain both time endpoints on one fixed signed geometric edge. The two split anchors \(q,q'\in[X^b,2X^b)\) are distinct, with \(\beta/2<b<\beta<1/87\). Keep the original positive marked Brun weight \(w_q(A)\), with its full optional polynomial and both inherited bounds \(c/L\le w_q(A)\ll(1+\log L)/L\). Keep the true hits \(q\mid m(m+24)\), the prior pivot exclusions, \(d=(Q,Q')\le X^{1/6+\delta}\) for fixed \(0<\delta<1/6-2b\), and the masks \(q\nmid h,\ q'\nmid h',\ Q/d\nmid h,\ Q'/d\nmid h'\). The optional old narrow deletions are allowed on their literal integer indices. [Marked Brun bounds #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) · [Pivot masks #3145](https://github.com/Samsen879/a303656/commit/879ae7b229c4e38abbaaadb4b91383475042ea5d) · [Quotient projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Narrow bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345) · [Sharp prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

Use the exact rejected terminal leaves of the [separated dyadic construction](/workspace/scratch/dc076fb1d8af/a303656-gap24-separated-derivative-tiles/PROOF.md), with \(\lambda=X^{-1/16}\). Take \(J\) centered at \(Z_*\) of length \(\Delta=X^{7/8}\), an admissible real-start interval. For two row labels use the exact central offset \(s_0=a'_0-a_0\); the four time offsets are \(s_0+(i-i')H\). Group \(s_0\) in half-open intervals of length \(H\). Grouping the individual time choices shifts these indices by their actual integers. The covariance uses the same-start average minus the product of the two means, i.e. the average at two independent starts.

**Barrier.** For any fixed \(0<\kappa<1/6-b\), there are two true row subfamilies of size \(\asymp N=\lfloor X^\kappa\rfloor\) with one actual nonneutral critical frequency per row and all its base and private marks. Use the original signed coefficient on the chosen geometric edge at both physical times, and its conjugate on the other side. Their exact centered covariance contributions \(C_m\), grouped in the central offset cells, occupy \(\asymp N\) cells around an offset of order \(X\). Every retained pair lies in the exact rejected leaves for all four time choices. They satisfy
\[
 \frac{\left|\sum_m C_m\right|}
      {(\sum_m |C_m|^2)^{1/2}}
 \gg \frac{X^{\kappa/2}}{(1+\log L)^2}.
 \tag{1}
\]
Thus a bound by \(X^\epsilon(\sum_m|C_m|^2)^{1/2}\) based just on disjoint offsets and phase separation, uniform under such native subpacket restrictions, is false for \(\epsilon<\kappa/2\). The construction selects actual frequencies and row subsets and uses a single complex direction to bound the total magnitude. It makes no row-dependent changes to the coefficients. The complete rejected-leaf sum can still cancel against omitted native frequencies. [Earlier offset-slice bound](/workspace/scratch/dc076fb1d8af/a303656-gap24-moving-strip-offset-slices/PROOF.md), SHA-256 9cfe6509be74733e57b61efa3734558e707a6bc14f3816a2e79437a802bb7d1c.

## Macroscopic clusters and exact pair holes

Choose \(M=1080qq'2^j\asymp X^{1/6}\), possible since \(2b<1/6\). Use \(Q\equiv659\bmod1080,\ Q\equiv1\bmod qq'\) in one fixed residue modulo \(M\), and \(u=Q-3\). These tops have the prescribed digits and \((Q,u)=1\). Make two runs of \(N\) consecutive progression values of \(Q\), centered near \(c_1\sqrt X\) and \(c_2\sqrt X\), where \(c_1<c_2\) are fixed positive constants in the norm range. The first run uses anchor \(q\), the second \(q'\). The norm variations within either run are \(O(HN)=o(X)\). The cross offsets are positive and \(\asymp X\), the two pivots are separated by \(\asymp\sqrt X\), and both are coprime to \(M\). For each first row the partner offsets are spaced by \(\asymp H\). Therefore a cell has \(O(N)\) pairs and the entire block meets \(O(N)\) cells.

The exact large-gcd cut removes only \(O(N X^\epsilon)\) pairs for any \(\epsilon>0\). At fixed \(Q\), each divisor of \(Q\) larger than \(X^{1/6+\delta}\) hits at most one right progression value, since it is coprime to \(M\) and greater than \(N\). The divisor bound gives the claim. For the literal projection of an actual selected \(h\), the condition \(Q/d\mid h\) implies \(Q/\gcd(Q,h)\mid Q'\). The latter divisor is \(\gg X^{1/6-b}\) since \(|h|\ll qK\), and coprime to \(M\), so it hits at most one partner. The same holds from the right for \(h'\). Thus the actual quotient deletions cost \(O(N)\) further pairs even when the designated frequencies are selected separately in the rows. The pairs retained below never use a deleted mode.

## Full mark sum and sharp signed time endpoints

Fix one row and write its bottom as \((z_{\rm o}+Q j,w_{\rm o}+u j)\), starting at a determinant-six origin \((z_{\rm o},w_{\rm o})\equiv(2,2)\bmod216\). Such an origin exists because \((Q,u)=1\) and \(2(Q-u)\equiv6\bmod216\). The phase polynomial is \(181+76j+185j^2\bmod216\). For \(73\) its four roots are \(46,54,154,162\); for \(181\) they are \(0,100,108,208\). These lists are checked by one full period. The residue at 5 imposes precisely one \(j\bmod5\): in \(Am=(Qz+uw)^2+(A-6)^2\) it forces \(Qz+uw=0\bmod5\) and \(A=2\bmod5\). Thus there are four base marks modulo \(E\).

Let \(\mathcal R_q\) be the true bottom-shift roots \(j\bmod q\) of \(q\mid m(m+24)\). There are \(R_q=4-2\mathbf1_{q\mid A}-\mathbf1_{A=6\ (q)}-\mathbf1_{A=-6\ (q)}\) such roots, by the same identity and the split root of \(-1\). At \(A=0\bmod q\) the bottom norm varies as a nonconstant linear function of the shift, giving two roots. In particular \(2\le R_q\le4\). Choose frequencies \(h=E h^\flat\), with \(r=h^\flat\bmod q\ne0\). The full principal mark sum then factors into four equal base contributions times
\[
 S_q(r)=\sum_{j\in\mathcal R_q} e(rj/q),\qquad e(v)=\exp(2\pi i v).
\]
Indeed each marked \(j\bmod E q\) fixes \(z\) modulo \(E qQ\); the exponent of the lift is \(h(z_{\rm o}+Qj+6u/A)/(E qQ)\), and the \(j\)-factor is independent of the base digit when \(E\mid h\). Parseval gives \(\sum_{r\ne0}|S_q(r)|^2=qR_q-R_q^2\), so one legal \(r\) has \(|S_q(r)|\ge1\) for sufficiently large \(q\).

Choose a fixed \(\mu>0\) with \(\mu\notin\mathbb Z\), and set \(h\) near \(2E q\mu\sqrt{A(Z_*-a_0)}/H\) in the residue just chosen. Define
\[
 \psi_j(Z)=\frac{h_j}{E q_j\sqrt{A_j}}\sqrt{Z-a_{0,j}} .
\]
With \(O(X^{1/12})\) choices of \(h^\flat\) spaced by \(q\) we can stay outside all old optional removed bands, which together have \(O(X^{1/12})\) literal indices per pivot and anchor. Increase the constant in the candidate count to allow that bound. Consequently \(\psi_j'(Z_*)=\mu/H+O(X^{-11/12})\). Every chosen \(h_j\) is nonneutral. The limiting normalized frequency \((h/(qQ))X^{1/6}\) for \(u=Q-3\) is \(2E\mu\sqrt{2(1/2-A/X)}/C\). Choose the two limiting \(A/X\) constants close enough and \(\mu\notin\mathbb Z\) so both are strictly inside a prescribed fixed positive-width critical corridor. All adjustments above have vanishing relative size. The replay gives one explicit such corridor.

For a fixed geometric edge sign \(\sigma=\pm1\), define
\[
 c_j=\frac{4w_{q_j}(A_j)}{2\pi i h_j}
             e\!\left(\frac{h_j(z_{{\rm o},j}+6u_j/A_j)}{E q_jQ_j}\right)
             S_{q_j}(h_j^\flat\bmod q_j) .
\]
Carry its common literal geometric sign separately. The sharp coefficient at time \(Z+iH\) equals \(c_j e(-\sigma\psi_j(Z+iH))\) plus a uniform \(O(|c_j|X^{-1/6})\). This follows directly from the exact geometric prefix \(M\) with its appropriate inclusion rule, using \(|M-f|\le1\) and the pole expansion of \(1/(e(h/(qQ))-1)\). The \(O(1)\) true lifts and \(|S_q(r)|\ge1\) make the bound relative to \(|c_j|\). In particular the estimate is valid at equality atoms, with (2) of the offset-slice proof as the exact coefficient.

Let \(F_j\) be the true difference of the two time coefficients on this edge. Write \(D_\mu=e(-\sigma\mu)-1\ne0\). Uniformly on \(J\),
\[
 F_j(Z)=D_\mu c_j e(-\sigma\psi_j(Z))+O(|c_j|X^{-1/8}).
 \tag{2}
\]
Indeed \(\psi_j(Z+H)-\psi_j(Z)=\mu+O(\Delta/X+H/X+X^{-1/4})\). This uses the physical signed difference and the exact weight. Also
\[
 a_*\ll |c_j|\ll (1+\log L)a_*,
 \qquad a_*=(X^b K L)^{-1}.
 \tag{3}
\]

For every time pair \(i,i'\), the derivative-match difference \(|x-r_*y|\) at the pair's midpoint is \(O(X^{-1/4}+H/X)\) by the first-derivative match in the lower physical time. The ratio motion is \(O(\Delta |s|/X^2)=O(X^{-1/8})\). Thus \(\eta=\lambda=X^{-1/16}\) for sufficiently large \(X\). Every dyadic square containing the actual normalized frequencies has minimum \(|x-r_*y|\ll X^{-1/4}\) and fails the acceptance test at all admissible sides. The pair really lies in a rejected terminal leaf for each time combination before applying its literal quotient masks.

## Stationary-phase average at macroscopic offsets

Use \(W=\sqrt{HX}\asymp X^{5/6}\), and for each left-right pair let \(\Phi=-\sigma(\psi_j-\psi'_k)\). Then \(\Phi'(Z_*)=O(X^{-11/12})\), \(|\Phi''(Z_*)|\asymp W^{-2}\), and the sign of \(\Phi''\) is fixed across the two clusters since
\[
 \psi_j''=-\frac{\psi_j'}{2(Z-a_{0,j})}
\]
and the right \(a'_0\) exceeds the left by a fixed positive multiple of \(X\). The same size and sign hold uniformly on \(J\), and \(\Phi'''=O((HX^2)^{-1})\). Thus over these true sharp starts
\[
 \frac{1}{\Delta}\int_J e(\Phi(Z))\,dZ
 =\frac{e(\Phi(Z_*)+\operatorname{sgn}(\Phi'')/8)}
        {\Delta\sqrt{|\Phi''(Z_*)|}}
       +o(W/\Delta)
 \tag{4}
\]
uniformly for the selected rows. For a direct error proof, split at distance \(W R\) from \(Z_*\) with \(R=X^{1/200}\). Monotone first derivative on each outer segment gives \(O(W/R)\) unnormalized. On the inner segment the phase error after retaining the constant and quadratic is \(O(X^{-1/12}R+X^{-1/6}R^3)\); integrated it is \(o(W)\). The omitted tails of the elementary Fresnel integral are \(O(W/R)\), giving (4). The two endpoints of \(J\) are kept in this calculation. The quadratic phase oscillates on the scale of \(J\); it is its stationary contribution that aligns across cells.

The individual smooth means are \(O(H/\Delta)\) relative to amplitude by the nonzero monotone first derivative, so the true means from (2) are \(O(X^{-1/8}|c_j|)\). Their actual independent-start product is \(o((W/\Delta)|c_jc'_k|)\). The two pointwise errors in (2) are also smaller than this scale since \(W/\Delta\asymp X^{-1/24}\). Therefore the **exact centered** covariance has main term from (4) times \(D_\mu c_j\overline{D_\mu c'_k}\), with error \(o((W/\Delta)|c_jc'_k|)\).

## Coherent aggregation across cells

In each cluster independently, split the arguments of \(D_\mu c_j e(-\sigma\psi_j(Z_*))\) into 16 arcs and keep an arc having at least \(N/16\) rows. All main covariance terms of the corresponding cross family lie in one fixed argument arc of half-width \(\pi/8\) after the common Fresnel rotation. The exact holes remove \(o(N^2)\) pairs, and the error in (4) and centering is uniform. Consequently every remaining pair has projection at least \(c(W/\Delta)a_*^2\) onto the same complex direction. This is an actual signed subpacket with its inherited coefficients. A common rotation merely describes that direction.

The aggregate size is at least \(cN^2(W/\Delta)a_*^2\). Each cell has \(O(N)\) pairs, so its absolute covariance is at most \(CN(W/\Delta)a_*^2(1+\log L)^2\). There are \(O(N)\) cells and at least \(cN\) with retained pairs. These bounds give (1). The native subpacket defeats a mask-stable square-root orthogonality estimate even at macroscopic offsets, while its own total is far below the target critical covariance scale. A method using the other frequencies of each full leaf is outside this obstruction.

## Exact offline replay

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, factorial, floor, gcd, isqrt, prod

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


PI = F(3141592653589793,10**15)
ERR = F(1,10**9)
ROOT_SCALE = 10**18
TRIG_SCALE = 10**14
SIGMA = 1


def atan_box(q):
    s = sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(20))
    return s,s+F(1,41*q**41)


a,b = atan_box(5)
c,d = atan_box(239)
assert PI < 16*a-4*d < 16*b-4*c < PI+F(1,10**15)
assert F(4**39,factorial(39)) < F(1,10**20)


def cis(arg):
    # Exact rational approximation with coordinate error < ERR.
    arg -= floor(arg+F(1,2))
    arg = F(floor(TRIG_SCALE*arg),TRIG_SCALE)
    x = 2*PI*arg
    xx = x*x
    cs,sn = F(1),x
    tc,ts = cs,sn
    for j in range(1,20):
        tc *= -xx/F((2*j-1)*(2*j))
        ts *= -xx/F(2*j*(2*j+1))
        cs += tc
        sn += ts
    return F(floor(cs*TRIG_SCALE),TRIG_SCALE),F(floor(sn*TRIG_SCALE),TRIG_SCALE)


def cmul(a,b):
    x,y = a
    z,w = b
    return x*z-y*w,x*w+y*z


AXES = [cis(F(-j,16)) for j in range(16)]
ROOTS = {q:[cis(F(r,q)) for r in range(q)] for q in (Q1,Q2)}


def sqrt_lower(v):
    return F(isqrt(floor(v*ROOT_SCALE**2)),ROOT_SCALE)


def full_mark_data(phase,Q,q):
    u = Q-3
    k = (6-2*(Q-u))//216
    z_aux = -k*pow(u,-1,Q) % Q
    w_aux = (k+u*z_aux)//Q
    z,w = 2+216*z_aux,2+216*w_aux
    A = Q*Q+u*u
    assert Q*w-u*z == 6 and gcd(Q,u) == 1
    assert (Q % E,u % E) == (659,656)
    assert F(X,10**6) <= A <= F(X,1000)

    def norm(j,mod):
        return ((Q-w-u*j)**2+(u+z+Q*j)**2) % mod

    base = [j for j in range(E) if norm(j,E) % 216 == phase and norm(j,E) % 5 == 3]
    roots = [j for j in range(q) if norm(j,q)*(norm(j,q)+24) % q == 0]
    assert len(base) == 4
    assert len(roots) == 4-2*(A % q == 0)-((A-6) % q == 0)-((A+6) % q == 0)
    assert 2 <= len(roots) <= 4
    assert optional_weight(Q,u,q) > 0
    for r in range(1,q):
        entries = [ROOTS[q][r*j % q] for j in roots]
        real,imag = map(sum,zip(*entries))
        if real*real+imag*imag > (1+20*ERR)**2:
            return u,z,w,A,base,roots,r,(real,imag)
    raise AssertionError("nonneutral full-mark amplitude too small")


def single(phase,Q,q,band):
    u,z,w,A,base,roots,r,sq = full_mark_data(phase,Q,q)
    a0 = A+F(36,A)-12
    center = F(X,2)
    scale2 = F(q*q)*A*(center-a0)/H**2
    f = isqrt(floor(scale2))
    f += (r-f) % q
    original = F(E*f,q*Q)
    if band is None:
        band = original
    half = F(1,2*q*V**42)
    removed = band-half <= original <= band+half
    if removed:
        last = floor((band+half)*q*Q)
        f += q*((last-E*f)//(E*q)+1)
    h = E*f
    assert h % q and not band-half <= F(h,q*Q) <= band+half
    assert F(1000,V**16) < F(h,q*Q) < F(1120,V**16)
    slope2 = F((H*h)**2,4*E*E*q*q)/(A*(center-a0))
    eps = F(1,V**22)
    assert (F(1,2)-eps)**2 < slope2 < (F(1,2)+eps)**2

    for j0 in base:
        for jr in roots:
            j = crt(j0,E,jr,q)
            addr = z+Q*j
            bottom = w+u*j
            m = (Q-bottom)**2+(u+addr)**2
            assert (m % 216,m % 5,m*(m+24) % q) == (phase,3,0)
            digit = addr % E
            lift = (addr-digit)//E
            principal = F(h,q*Q)*(lift+F(digit,E))
            separated = F(f*z,q*Q)+F(r*jr,q)
            assert (principal-separated).denominator == 1

    psi = sqrt_lower(F(f*f,q*q)*(center-a0)/A)
    carrier = F(h,E*q*Q)*(z+F(6*u,A))-SIGMA*psi
    value = cmul(cis(carrier),sq)
    for j,axis in enumerate(AXES):
        x,y = cmul(value,axis)
        if x > 3*abs(y)+100*ERR:
            return (Q,A,a0,h,slope2,j),band,removed
    raise AssertionError("no certified phase arc")


def cluster(phase,pivot,stride,q):
    by_arc = [[] for _ in range(16)]
    band = None
    removed = 0
    for j in range(64):
        row,band,was_removed = single(phase,pivot+stride*j,q,band)
        by_arc[row[-1]].append(row)
        removed += was_removed
    result = max(by_arc,key=len)
    assert len(result) >= 4 and removed >= 1
    return result


def macroscopic_cells(phase):
    stride = 1080*Q1*Q2
    residue = crt(crt(659,1080,1,Q1),1080*Q1,1,Q2)
    while stride < 128*V**16:
        stride *= 2

    def pivot_near(target):
        return residue+stride*((target-residue)//stride)

    left = cluster(phase,pivot_near(V**48//100),stride,Q1)
    right = cluster(phase,pivot_near(V**48//50),stride,Q2)
    center,length = F(X,2),V**84
    early,late = center-F(length,2),center+F(length,2)
    lam = F(1,V**6)
    cells = Counter()
    deleted = 0
    for Q,A,a0,h,slope2,_ in left:
        for Qp,Ap,a0p,hp,slope2p,_ in right:
            assert gcd(Q*Qp,Q1*Q2) == 1 and Qp-Q > V**46
            d = gcd(Q,Qp)
            if d > V**17 or h % (Q//d) == 0 or hp % (Qp//d) == 0:
                deleted += 1
                continue
            s0 = a0p-a0
            assert F(5*X,10000) < s0 < F(7*X,10000)
            # A nonzero signed quadratic curvature after the matched slopes.
            assert slope2p/(center-a0p)**2 > slope2/(center-a0)**2
            x,y = F(h,Q1*K),F(hp,Q2*K)
            for i in (0,1):
                for ip in (0,1):
                    t,tp = a0-i*H,a0p-ip*H
                    def r2(Z):
                        return F(A*(Z-t),Ap*(Z-tp))
                    mid = r2(center)
                    e1,e2 = r2(early),r2(late)
                    assert min(mid,e1,e2) > F(1,16)
                    assert max(2*abs(e1-mid),2*abs(e2-mid),length*abs(tp-t)/X**2) < lam
                    assert ge_linear(x,y,-lam/10,mid) and le_linear(x,y,lam/10,mid)
                    assert floor((tp-t)/H) == floor(s0/H)+i-ip
            cells[floor(s0/H)] += 1
    assert len(cells) >= 4
    assert sum(cells.values())+deleted == len(left)*len(right)
    assert max(cells.values()) <= len(left)
    check_atom(phase)


assert F(5,6)-F(7,8) == -F(1,24)
assert F(1,8) < F(1,6)-F(1,176)
for phase in (73,181):
    macroscopic_cells(phase)
    print(f"phase {phase}: coherent native mark arcs in multiple exact macroscopic offset cells")
print("PASS: both signed time atoms, legal labels and four rejected-leaf checks per pair")
~~~

Each complex coordinate in the replay is enclosed by the stated rational error. Machin's formula gives the indicated bound on \(\pi\); reduction to \([-1/2,1/2]\) and the Taylor remainder at \(|x|<4\) give the trigonometric error bound, including the two decimal truncations. Square-root floors, locations of leaves, band and quotient deletions, and all offset indices use integers or rationals only. The stationary-phase integral and its centering error are proved analytically above.

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: coherent native mark arcs in multiple exact macroscopic offset cells
phase 181: coherent native mark arcs in multiple exact macroscopic offset cells
PASS: both signed time atoms, legal labels and four rejected-leaf checks per pair
~~~
