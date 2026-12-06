# Alternating native runs and the remaining critical variance

Use the original critical gap-24 \(F_3\) determinant-six chart and its no-hit positive geometric edge, separately in phase \(73\) or \(181\bmod216\) and residue \(3\bmod5\). Keep both actual times of the half-open window \((Z,Z+H]\), all true phase and anchor lifts, the original marked Brun coefficient \(w_q(A)\), and independent-start centering. Put \(H=X^{2/3}\), \(K=X^{1/3}\), \(E=1080\), \(L=1+\log X\), \(Z_*=X/2\), \(J\) of length \(\Delta=X^{7/8}\) centered there, and \(W=\sqrt{HX}\). Use the inherited rejected terminal leaves at \(\lambda=X^{-1/16}\), all pivot masks and the exact quotient and private-anchor frequency deletions. The two fixed old narrow bands below are chosen once for their anchors and then used on the entire runs. [Exact quotient projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Sharp prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

Set \(q,q'\asymp X^b\), \(\beta/2<b<\beta<1/87\), and \(N=\lfloor X^\kappa\rfloor\) with
\[
 \frac5{48}-b<\kappa<\frac18-2b.
\]
**Result.** There are two native alternating runs with fixed crossed bands, and with an admissible positive proportion of mixed quotient-period pairs, for which
\[
 \sum_{e}\left|\sum_{\substack{(i,j)\ {\rm admissible}\\(n_i,n'_j)=e}}
             C_{ij}\right|
 \ll \frac{N^2 W}{L^2 K^2\Delta\log L}.
 \tag{1}
\]
Here \(C_{ij}\) is the full literal signed centered rejected-leaf covariance of that pair on the chosen edge, \(Q_i=d n_i,Q'_j=d n'_j\). The sum is over the exact allowed gcd classes, including \(e>1\). The same families have a nonzero one-pair stationary main coefficient in magnitude, at the scale \(w_iw'_j W/(K^2\Delta)\); (1) is an aggregate signed saving, even before summing the signs of different gcd classes. It is the opposite outcome to the integer-carrier runs. [Mixed-period antecedent](https://github.com/Samsen879/a303656/pull/3232), SHA-256 eb69e7b93c53910fa98e67a7adf352c37ebe3f79a249e4817083746f78a7bd41.

## Two half-integer carrier advances

Take the integer vectors
\[
 R_0=5101\cdot1301,\qquad
 (p_0,t_1)=(5100\cdot1301,\ 101\cdot1301),\qquad
 (p'_0,t_2)=(1300\cdot5101,\ 51\cdot5101).
\]
Both have squared length \(R_0^2\). The two \(p\)-coordinates are even and both \(t\)-coordinates are odd. For an odd positive \(k\), scale all five integers by \(k/2\) and write the results \(p,t,p',t',R\). The two harmonic advances will use the integers \(p,p'\), while the carrier slopes use the half-integers \(t,t'\).

Use the fixed-band construction with \(M=ETqq'\) for a fixed positive integer \(T\), \(d\equiv1\bmod M\), \(d\sim X^{1/6}/(1114q)\). Choose the anchor ratio \(q'/q\) sufficiently close to \(41/37\) and choose \(k\) within bounded distance of \(2ETq'/(1114R_0)\), subject to odd parity. Take \(n_i=n_0+Mi,\ n'_j=n'_0+Mj\), \(0\le i,j<N\), with the original top residues \(n_i,n'_j\equiv659\bmod1080\), coprime to \(M\), and fit the first pivots to the real centers \(t_1\sqrt X/(2R_0)\), \(t_2\sqrt X/(2R_0)\) within \(O(Md)\). Use \(u_i=Q_i-3\) and its partner. The true anchor condition can be imposed at shift \(370\) for phase 73 or \(100\) for phase 181, as in the fixed-band proof. All actual base and private shift labels remain constant along each run modulo \(Eq\) or \(Eq'\). The resulting positive projected bottom targets tend to \(5100/101\) on the left and \(1300/51\) on the right. These are near \(50.495\) and \(25.490\), uniformly away from all integers, and twice the left target stays away from every integer. Thus both true no-hit conditions and the real-projection coefficient choice hold.

Fix the two lower normalized band ends \(Ep/(Md)\) and \(Ep'/(Md)\). The first harmonic on row \(i\) is \(h_i=h_0+Eq p\,i\), so the literal residue modulo \(Eq\) stays fixed. Select a prefix of \(O(q)\) harmonics at the base row by the original signed geometric-sum test on true marks, and likewise on the right. Use the normalized upper cut whose first-row real label is \(h_0+c-1/2\) for prefix length \(c\). Along the run its real label differs from \(h_i+c-1/2\) by \(O(qNMd/\sqrt X)=o(1)\). The old cut therefore deletes the exact translate of one fixed integer band in every row. Its width is \(O(1/\sqrt X)\), allowed by the inherited one-interval \(\#3155\) constraints. With \(\mu_X=HR/(2Md\sqrt X)\to1/2\), the actual signed slopes match \(\mu_X/H\) with error \(O(NX^{b-1})\) at the midpoint. This is \(o(1/W)\) and retains the two literal time choices.

For a row carrier write \(f_i=h_i j_*(Q_i)/(Eq)\) with the real positive projected shift \(j_*\) at \(Z_*\). The fixed bands and original marks give
\[
 B_i=\frac{w_i}{w_0}B_0\, e(-(f_i-f_0))+O((w_i/K)X^{-\eta})
\]
for some fixed \(\eta>0\), since the mark characters of the first harmonic agree modulo \(Eq\) and \(j_*(Q_i)\) varies by \(O(NMd/\sqrt X)\). The same holds on the right. The no-hit test used to select the base prefixes ensures \(|B_0|\asymp w_0/K\), and similarly on the right; their real stationary reference can be chosen nonzero. To calculate the carrier use \(Qj_*(Q)=g_0(Q)+O(1)\), \(g_0(Q)=\sqrt{Z_*-2Q^2}/\sqrt2\). At \(\bar Q=t\sqrt X/(2R)\), \(p g_0'(\bar Q)=-t\) exactly. Taylor expansion along the run gives
\[
 f_i-f_0=-ti+O(pMd\,N^2/\sqrt X+X^{-1/6})=-ti+O(X^{-\eta}).
\]
Here \(\eta>0\) follows from \(\kappa+b<1/6\). With \(e(v)=\exp(2\pi i v)\), the carrier factor is therefore \((-1)^i\) up to a power error, and the right factor is \((-1)^j\). Neither comes from changing the sign of any original coefficient.

The mixed-period proof transfers with these circle vectors. The reference slope has rational ratio \(q p_0/(q'p'_0)\) with reduced denominator \(\asymp q'\). The exact gcd \(e=(n_i,n'_j)\) divides \(t_1 n'_j-t_2 n_i\), which is nonzero modulo 1080 and \(O(MN)\) in size. All fixed band constants, the separated quotient and band centers, the two true edge times, and the phase no-hit margins used in its estimates are retained. Hence its bounds for all quotient corrections hold after summing absolute errors across the pairs. This also holds for the stationary and auxiliary errors with a fixed power margin. In particular the conclusion applies before taking any signed sum across exact gcd classes. The positive proportions of pairs with exact gcd \(7\) and \(11\) after \(d\) are available when these primes do not divide \(T\). They follow by the same coprime subsequence count and use the actual quotient periods \(n_i/7,n'_j/7\) and \(n_i/11,n'_j/11\).

## The original marked weights preserve cancellation

Write \(y(p)=(p+1)/(2p-1)\) and \(t_p(A)=y(p)R_p(A)/p\) for split primes in the original Brun bins. Away from \(p\mid F(A)=A(A-6)(A+6)\) the root count is \(R_p(A)=4\). The marked weight is \(-y(q)(1-R_q(A)/q)P_q\), with \(P_q\) the coefficient of the single marked variable in the original multiaffine Brun polynomial. Its sign and the inequalities \(|P_q|\asymp\prod_{\pi\ne q}(1-t_\pi)\), \(|P_{\{q,p\}}|\ll\prod_{\pi\notin\{q,p\}}(1-t_\pi)\) are the one- and two-mark estimates for the actual bin polynomial. Their proofs use only the bounds \(0\le t_\pi\le4y(\pi)/\pi\), the alternating bin estimates and the correction term, hence they hold throughout the real interpolation used below. [One- and two-mark bounds #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd)

Let \(Y=c\log X\) for fixed sufficiently small \(c>0\), and let \(R_Y\) be the product of split primes at most \(Y\). It is odd and \(R_Y\le N^{1/8}\) for large \(X\), by the elementary Chebyshev bound \(\sum_{p\le Y}\log p\ll Y\). Define an auxiliary \(\widetilde w_i\) by setting \(R_p=4\) in the optional variables above \(Y\), with the actual \(q\)-mark prefactor kept. The latter is constant along each run. The derivative identity \(\partial_{t_p}P_q=P_{\{q,p\}}\) is exact. Interpolating each exceptional large coordinate upwards to its default decreases the product envelope in that derivative bound, apart from a bounded factor for the omitted variables. The lower one-mark bound therefore gives
\[
 |\widetilde w_i-w_i|
 \ll w_i\sum_{\substack{p>Y\\p\mid F(A_i)}}\frac1p
 \ll \frac{w_i}{\log L}.
 \tag{2}
\]
Here \(F(A_i)\ne0\) has size \(O(X^3)\), so the last sum is \(O(\log X/(Y\log Y))\). The entire optional polynomial, including its bin corrections, is used for both the exact weight and the approximation error.

The auxiliary weights are periodic in the row index with odd period \(R_Y\) and
\[
 \sum_{i<N} w_i\ll N/L
\]
on each run. Indeed, divide their product envelope by the default split-prime product, which is comparable to \(1/L\) by the split-prime Mertens estimate. At each \(p\le Y\) the resulting factor is at most \(1+O(1/p)\mathbf1_{p\mid F(A_i)}\). For \(p\nmid dM\), the polynomial \(F(A(Q))\) has degree six and nonzero leading coefficient \(8\bmod p\), and \(Q_i\) ranges over the residues mod \(p\). For \(p\mid d\), \(A_i=9\bmod p\), and the only possible split exceptional prime of \(F(9)=405\) is 5. The other small primes dividing \(M=1080Tqq'\) divide the fixed part \(1080T\). Consequently the complete-period mean of the upper product is bounded by a fixed constant times \(\prod_p(1+O(p^{-2}))\), using CRT for the nonfixed primes. An incomplete period costs at most another complete positive period. Use \(N\gg R_Y\) and (2) to conclude. In particular (2) can be summed at cost \(O(N/(L\log L))\) without a loss from the exceptional-weight supremum.

## Signed cancellation in exact gcd classes

Replace the slowly varying stationary kernel \(\sqrt{(Z_*-a_i)(Z_*-a'_j)/(a'_j-a_i)}\) by its value at the two real pivot centers; its relative change has a fixed power saving. The signed main weights then have the alternating signs \((-1)^{i+j}\) times \(w_iw'_j\), up to another power error. Replacing these weights by the periodic auxiliary weights costs \(O(N^2/(L^2\log L))\) before the stationary scale, by (2) and the two mean bounds.

For a divisor \(r\) put
\[
 S_1(r)=\sum_{r\mid n_i}(-1)^i\widetilde w_i,\qquad
 S_2(r)=\sum_{r\mid n'_j}(-1)^j\widetilde w'_j .
\]
If either is nonempty then \((r,M)=1\), hence \(r\) is odd. On the actual index progression modulo \(r\), advancing by \(rR_Y\) leaves the weight unchanged and reverses the sign. The full alternating period cancels, leaving
\[
 |S_1(r)|+|S_2(r)|\ll R_Y(1+\log L)/L .
\]
This does not replace gcd-conditioned weights by independent averages.

To sum over **exact** gcd classes \(e\), use the Möbius identity with divisor \(r=eg\), truncated at \(r\le D=\lfloor N^{1/2}\rfloor\). For pairs with actual gcd at most \(D\) this is exact. The total error over all classes \(e\), in absolute value before summing signs, is bounded by the contribution of actual gcd \(>D\) times \(O(\tau(e_{\rm actual})^2)\) per pair. There are \(O_\epsilon(N^2/D+NX^\epsilon)\) such pairs by the true progression count and the large-divisor estimate. With the weight supremum \(O((1+\log L)/L)\) this costs a power saving. The sum of absolute truncated class sums is bounded by
\[
 \sum_{r\le D}\tau(r)|S_1(r)S_2(r)|
 \ll_\epsilon D^{1+\epsilon}R_Y^2(1+\log L)^2/L^2.
\]
This too is a power saving against \(N^2/L^2\). The same proof applies when only the inherited admissible exact gcd classes are retained. The mixed-period projection proof bounds the sum of **absolute errors** of all quotient corrections, with a power margin in the stated growth range, so it remains valid after the extra absolute sum over classes. Together these prove (1) on the literal full leaves.

## What remains at the critical Boolean stage

Let \(F_3\) be the full original positive labelled residue-\(3\bmod5\) count on the high-top pool, \(\Lambda_3\) its native continuous profile, and \(\mu=\mathbb E_J F_3\asymp H/L^2\). After the inherited equal-anchor and nearby-pivot bounds and after subtracting the signed contribution of the alternating subfamily and its conjugate orientation, write \(\mathcal C_{\rm rem}\) for the full surviving ordered residual covariance. Thus it uses \(F_{Q,q}-\Lambda_{Q,q}\) at the two literal starts, includes the independent product of means, and includes every original complementary mode and pair of rows outside the subfamily and the already bounded pieces. In physical coordinates the sharp-sharp part of that residual uses \(|I_i\cap I_j|/\Delta-|I_i||I_j|/\Delta^2\) on the original labelled addresses, with \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\), together with the corresponding sharp-continuous and continuous-continuous terms. This specifies the complementary covariance without assuming an independent distribution of any marks. Earlier native variance derivation SHA-256 bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a; original groundwork [#3113](https://github.com/Samsen879/a303656/pull/3113).

At the scale \(H^2/L^4\), the ratio of (1) to that scale is \(O(X^{2\kappa-49/24}L^2/\log L)\). The inherited bounds give
\[
 V_3=\operatorname{Var}_J\Lambda_3+\mathcal C_{\rm rem}+o(H^2/L^4),
 \qquad \operatorname{Var}_J\Lambda_3\le(9/112+o(1))\mu^2.
\]
The residue-zero signed regrouping is, with its literal overlap and both atoms,
\[
 S_h-4S_m
 =4\{\mu^2-\operatorname{Var}_J\Lambda_3-\mathcal C_{\rm rem}\}
       +V_0+V_1+O(H^2/(L^4\log\log X))+o(H^2/L^4).
\]
This names the unresolved complement for that cancellation stage. For example \(\mathcal C_{\rm rem}\le(103/112-\delta)\mu^2\) for a fixed \(\delta>0\) suffices for a strictly signed averaged correction. The exact inequality can be relaxed by \((V_0+V_1)/4\). This is an averaged variance criterion; a pointwise Boolean lower bound still needs the other signed cells and control at the actual individual windows. Earlier ratio derivation SHA-256 fa64607657200243a9c4629a994d85fed53aee8ca4faeb6f7813f91ae4569af5; original regrouping [#3127](https://github.com/Samsen879/a303656/pull/3127).

## Exact offline replay

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, factorial, floor, gcd, isqrt, prod

V = 337
X, H, K = V**96, V**64, V**32
Q1, Q2, E = 37, 41, 1080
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


def threshold(row, endpoint):
    s,t,a,_,_,z0,_ = row
    radius = isqrt(floor(s*s*(a*(endpoint+12-a)-36)))
    return ((radius-6*t)//a-z0)//E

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


CENTER = F(X,2)
DELTA = V**84
LAMBDA = F(1,V**6)
FIXTURE_LENGTHS = {73:(200,169),181:(444,491)}


def norm(Q,j):
    u = Q-3
    return (Q-(2+j*u))**2+(u+2+j*Q)**2


def row_data(phase,Q,q,j_true):
    u = Q-3
    A = Q*Q+u*u
    a0 = A+F(36,A)-12
    assert gcd(Q,u) == 1 and (Q % E,u % E) == (659,656)
    assert X//10**6 < A < X//1000
    assert optional_weight(Q,u,q) > 0
    j_near = 50 if q == Q1 else 25
    assert norm(Q,j_near-F(1,4)) < CENTER-F(DELTA,2)
    assert norm(Q,j_near+F(1,4)) > CENTER+F(DELTA,2)+H
    assert norm(Q,j_near) % 216 != phase

    base = [j for j in range(E) if (norm(Q,j)%216,norm(Q,j)%5) == (phase,3)]
    roots = [j for j in range(q) if norm(Q,j)*(norm(Q,j)+24) % q == 0]
    marks = [crt(j,E,r,q) for j in base for r in roots]
    assert len(base) == 4 and 2 <= len(roots) <= 4
    assert len(marks) == len(set(marks)) and j_true in marks
    for j in marks:
        z,w = 2+j*Q,2+j*u
        assert Q*w-u*z == 6 and (Q+w)**2+(u-z)**2 == norm(Q,j)+24
        assert (norm(Q,j)%216,norm(Q,j)%5,norm(Q,j)*(norm(Q,j)+24)%q) == (phase,3,0)
        z0,t = z % E,(z-z % E)//E
        row = Q,u,A,a0,norm(Q,j),z0,t
        exact_n = threshold(row,CENTER)
        tick = a0+F(A,Q*Q)*(E*exact_n+z0+F(6*u,A))**2
        assert CENTER-F(DELTA,2) < tick-H < tick < CENTER+F(DELTA,2)
        assert threshold(row,tick) == exact_n and threshold(row,tick-1) == exact_n-1

    jstar = F(isqrt(floor(X*X*(CENTER-a0)/A)),X)-F(2*(Q+u),A)
    first = isqrt(floor(F((E*q)**2)*A*(CENTER-a0)/H**2))
    return A,a0,marks,jstar,first


def geom(first,stop,step,theta):
    h = step*ceil(F(first,step))
    if h >= stop:
        return (F(0),F(0)),F(0)
    final = step*ceil(F(stop,step))
    x,y = cis(h*theta)
    xp,yp = cis(final*theta)
    dr,di = cis(step*theta)
    num = x-xp,y-yp
    den = 1-dr,-di
    inf = max(abs(den[0]),abs(den[1]))
    assert inf > 2*ERR
    sq = den[0]**2+den[1]**2
    quotient = cmul(num,(den[0]/sq,-den[1]/sq))
    error = 2*ERR/(inf-ERR)+(2+2*ERR)*ERR/(inf*(inf-ERR))
    return quotient,error


def normalized_band_value(q,marks,jstar,first,count):
    re,im,err = F(0),F(0),F(0)
    for j in marks:
        theta = F(j-jstar,E*q)
        value,e0 = geom(first,first+count,1,theta)
        neutral,e1 = geom(first,first+count,q,theta)
        re += value[0]-neutral[0]
        im += value[1]-neutral[1]
        err += e0+e1
    # Compare against first/h weighting while retaining the same marks.
    err += F(len(marks)*count*count,first)
    return (re/q,im/q),err/q


def match_pair(a,b,r,gap):
    return ge_linear(a,b,-gap,r) and le_linear(a,b,gap,r)


R0 = 5101*1301
P0,T1 = 5100*1301,101*1301
P0p,T2 = 1300*5101,51*5101
T = ceil(F(1114*R0,2*E*Q2))
STEP = E*Q1*Q2*T
SCALE = floor(F(2*E*T*Q2,1114*R0))
SCALE -= 1-SCALE%2
R = F(R0*SCALE,2)
D_TARGET = V**16//(1114*Q1)
D = D_TARGET-(D_TARGET-1) % STEP
MU = H*R/(2*STEP*D*V**48)
COUNT = 24
FIXTURE_LENGTHS = {73:(209,287),181:(331,229)}
SMALL = 13
PERIOD = 5*13

assert P0**2+T1**2 == P0p**2+T2**2 == R0**2
assert SCALE == 1 and D % STEP == 1 and abs(MU-F(1,2)) < F(1,1000)


def marked_poly(values,marked):
    upper, correction = {}, {}
    for i,primes in BINS.items():
        count = sum(p in marked for p in primes)
        cap = 13+2*i-count
        symmetric = [F(1)]+[F(0)]*cap
        for p in primes:
            if p not in marked:
                for r in range(cap,0,-1):
                    symmetric[r] += values[p]*symmetric[r-1]
        upper[i] = sum((-1)**(r+count)*symmetric[r] for r in range(cap))
        correction[i] = symmetric[cap]
    return prod(upper.values())-sum(
        term*prod(v for k,v in upper.items() if i != k)
        for i,term in correction.items()
    )


def weight_data(Q,q,cutoff=None):
    u = Q-3
    A = Q*Q+u*u
    roots = {p:4-2*(A%p==0)-((A-6)%p==0)-((A+6)%p==0) for p in PRIMES}
    ys = {p:F(p+1,2*p-1) for p in PRIMES}
    vals = {p:ys[p]*F(roots[p] if cutoff is None or p<=cutoff else 4,p) for p in PRIMES}
    q_gain = ys[q]*(1-F(roots[q],q))
    return -q_gain*marked_poly(vals,{q}),vals,roots,ys


def native_data(Q,q,phase):
    u = Q-3
    A = Q*Q+u*u
    a0 = A+F(36,A)-12
    assert gcd(Q,u) == 1 and (Q % E,u % E) == (659,656)
    assert X//10**6 < A < X//1000
    j_half = F(101,2) if q == Q1 else F(51,2)
    early,late = CENTER-F(DELTA,2),CENTER+F(DELTA,2)
    assert norm(Q,j_half-F(1,8)) < early
    assert norm(Q,j_half+F(1,8)) > late+H
    bases = [j for j in range(E) if (norm(Q,j)%216,norm(Q,j)%5) == (phase,3)]
    roots = [r for r in range(q) if norm(Q,r)*(norm(Q,r)+24) % q == 0]
    assert len(bases) == 4 and 2 <= len(roots) <= 4
    marks = [crt(j,E,r,q) for j in bases for r in roots]
    true = {73:370,181:100}[phase]
    assert true in marks
    for j in marks:
        z,w = 2+j*Q,2+j*u
        m = norm(Q,j)
        assert Q*w-u*z == 6 and (Q+w)**2+(u-z)**2 == m+24
        assert (m % 216,m % 5,m*(m+24) % q) == (phase,3,0)
    z,w = 2+true*Q,2+true*u
    z0,t = z%E,(z-z%E)//E
    item = Q,u,A,a0,norm(Q,true),z0,t
    for i in (0,1):
        n0 = threshold(item,CENTER+i*H)
        atom = a0+F(A,Q*Q)*(E*n0+z0+F(6*u,A))**2
        assert early < atom-i*H < late
        assert threshold(item,atom) == n0 and threshold(item,atom-1) == n0-1
    jstar = F(isqrt(floor(F(X*X)*(CENTER-a0)/A)),X)-F(2*(Q+u),A)
    return A,a0,marks,jstar


def run_data(phase,q,other,p0,t0,count):
    true = {73:370,181:100}[phase]
    root = next(r for r in range(1,q) if norm(r,true)%q == 0)
    seed = crt(crt(659,E,root,q),E*q,1,other)
    while gcd(seed,STEP) != 1:
        seed += E*Q1*Q2
    center = F(t0*V**48,2*R0)
    n0 = seed+STEP*floor((center/D-seed)/STEP)
    p = SCALE*p0//2
    t = F(SCALE*t0,2)
    xi_lo = F(E*p,STEP*D)
    h0 = ceil(q*D*n0*xi_lo)
    xi_hi = F(2*(h0+count)-1,2*q*D*n0)
    assert F(1000,V**16) < xi_lo < xi_hi < F(1120,V**16)
    assert (xi_hi-xi_lo)*q*V**48 < V**7
    assert F(7,96)+F(1,352)+F(1,1000) < F(1,12)

    rows = []
    identity_seen = False
    for i in range(COUNT):
        n = n0+STEP*i
        Q = D*n
        assert gcd(n,STEP) == 1 and gcd(Q,Q1*Q2) == 1
        A,a0,marks,jstar = native_data(Q,q,phase)
        lo,hi = ceil(q*Q*xi_lo),ceil(q*Q*xi_hi)-1
        assert lo == h0+E*q*p*i and hi-lo+1 == count
        assert not lo <= n <= hi
        assert n % q and ceil(F(1000*q*Q,V**16)) <= n <= floor(F(1120*q*Q,V**16)) < 2*n
        f = F(lo,E*q)*jstar
        if i == 0:
            f0,j0,marks0 = f,jstar,marks
            value,err = normalized_band_value(q,marks,jstar,lo,count)
        else:
            assert marks == marks0
            assert abs(f-f0+t*i) < F(1,10**14)
            assert abs(jstar-j0) < F(1,10**14)
            local = F(7*len(marks)*count,q)*(abs(f-f0+t*i)+F(count,E*q)*abs(jstar-j0))
            local += F(2*len(marks)*count*count,q*min(lo,h0))
            assert local < F(1,10**8)
        w,vals,roots,ys = weight_data(Q,q)
        assert w > 0
        if not identity_seen:
            changed = [p for p in PRIMES if p>SMALL and p!=q and roots[p]!=4]
            if changed:
                p_change = changed[0]
                v = vals.copy()
                v[p_change] = F(4,p_change)*ys[p_change]
                assert (marked_poly(v,{q})-marked_poly(vals,{q})
                        == (v[p_change]-vals[p_change])*marked_poly(vals,{q,p_change}))
                identity_seen = True
        rows.append((n,Q,A,a0,lo,hi,w))
    assert identity_seen
    for r in (7,11):
        assert gcd(r,STEP) == 1
        i = -n0*pow(STEP,-1,r) % r
        j = i+r*PERIOD
        ni,nj = n0+i*STEP,n0+j*STEP
        assert ni % r == nj % r == 0 and (i-j) % 2 == 1
        wt = weight_data(D*ni,q,SMALL)[0]
        wt2 = weight_data(D*nj,q,SMALL)[0]
        assert wt == wt2 and (-1)**i*wt+(-1)**j*wt2 == 0
    return rows,value,err+F(1,10**8)


def proj_test(row,q,g):
    n,Q,A,a0,lo,hi,w = row
    assert n % g == 0
    step = n//g
    lower,upper = ceil(F(1000*q*Q,V**16)),floor(F(1120*q*Q,V**16))
    assert lower <= step*g <= upper and step*g % q
    assert not lo <= step*g <= hi


def check_masks(l,r):
    n,Q,A,a0,lo,hi,w = l
    np,Qp,Ap,a0p,lop,hip,wp = r
    assert gcd(Q,Qp) == D*gcd(n,np)
    x1,x2 = F(lo,Q1*K),F(hi,Q1*K)
    y1,y2 = F(lop,Q2*K),F(hip,Q2*K)
    for i in (0,1):
        for ip in (0,1):
            tau,taup = a0-i*H,a0p-ip*H
            scale = F(A*(CENTER-tau),Ap*(CENTER-taup))
            assert ge_linear(x1,y2,-LAMBDA/10,scale)
            assert le_linear(x2,y1,LAMBDA/10,scale)


def cases(phase):
    c,cp = FIXTURE_LENGTHS[phase]
    left,value,e1 = run_data(phase,Q1,Q2,P0,T1,c)
    right,valuep,e2 = run_data(phase,Q2,Q1,P0p,T2,cp)
    product = cmul(cis(F(-1,8)),cmul(value,(valuep[0],-valuep[1])))
    v1,v2 = sum(map(abs,value)),sum(map(abs,valuep))
    error = e1*(v2+e2)+v1*e2+ERR*v1*v2
    assert product[0]+error < (-1 if phase == 73 else -50)
    counts = {}
    for l in left:
        for r in right:
            g = gcd(l[0],r[0])
            assert gcd(l[1],r[1]) == D*g and D*g <= V**17
            assert (T1*r[0]-T2*l[0]) % g == 0
            assert (T1*r[0]-T2*l[0]) % E
            if g in (7,11):
                counts[g] = counts.get(g,0)+1
                proj_test(l,Q1,g)
                proj_test(r,Q2,g)
                check_masks(l,r)
    assert counts[7] >= 9 and counts[11] >= 5


for phase in (73,181):
    cases(phase)
    print(f"phase {phase}: half-integer carriers, odd-step weight cancellation and genuine mixed masks")
print("PASS: fixed cuts, exact optional polynomial derivative and both prefix atoms")
~~~

The replay verifies the literal frequency intervals, arithmetic carrier error, small-prime period with its parity reversal, exact mixed projected indices, and a finite derivative identity of the complete optional polynomial. The stationary-integral and growing-run estimates are analytic.

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: half-integer carriers, odd-step weight cancellation and genuine mixed masks
phase 181: half-integer carriers, odd-step weight cancellation and genuine mixed masks
PASS: fixed cuts, exact optional polynomial derivative and both prefix atoms
~~~
