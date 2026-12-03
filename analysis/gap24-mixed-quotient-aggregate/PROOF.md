# Mixed quotient periods in the fixed-band native aggregate

Use the two resonant native runs, one fixed old narrow band per anchor, and all exact time and tile masks of the [row-aggregation proof](https://github.com/Samsen879/a303656/pull/3225), SHA-256 366d54a432c472221b2069461416b6029defbb2024c24d5438ee6f0ba74c2a70. This proof treats the complementary rows with \((n_i,n'_j)>1\) as well as the exact-unit class. It uses the original exact signed prefixes and all genuine phase and anchor marks, separately in phase \(73\) or \(181\bmod216\), with residue \(3\bmod5\) and the original marked optional Brun coefficients. The chosen geometric edge uses the two literal time signs of \((Z,Z+H]\); the other row is conjugated. [Quotient masks #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Sharp prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

Retain \(q,q'\asymp X^b\) with \(\beta/2<b<\beta<1/87\), \(H=X^{2/3}\), \(K=X^{1/3}\), \(L=1+\log X\), \(Z_*=X/2\), \(J\) centered there of length \(\Delta=X^{7/8}\), \(W=\sqrt{HX}\), and \(\nu=\Delta/X=X^{-1/8}\). The native construction has \(Q_i=d n_i,\ Q'_j=d n'_j\), \(u_i=Q_i-3,\ u'_j=Q'_j-3\), \(d\asymp X^{1/6}/q\), both runs of length \(N=\lfloor X^\kappa\rfloor\) and step \(M=1080Tqq'\) in \(n,n'\), with \(T\) a fixed integer. They have the same fixed Pythagorean centers as before, \(Q_i\sim t_1\sqrt X/(2R_0),Q'_j\sim t_2\sqrt X/(2R_0)\), \(t_1=200\cdot2501,t_2=100\cdot10001\). Both runs are coprime to \(M\) and \(n_i,n'_j\equiv659\bmod1080\). Put \(e_{ij}=(n_i,n'_j)\); the actual common pivot divisor is \(d e_{ij}\). Keep the inherited exact cap \(d e_{ij}\le X^{1/6+\delta}\), \(0<\delta<1/6-2b\), and all other pivot exclusions. Set \(\lambda=X^{-1/16}\) and use the actual rejected terminal leaves at all four physical times. Their common side \(\ell\) is comparable to \(\lambda\). In this proof take the smaller growth range
\[
 \frac5{48}-b<\kappa<\frac18-2b .
 \tag{1}
\]
It is nonempty under the stated \(b\) range and also satisfies the prior resonance condition \(\kappa<1/6-b\).

## Result

For each admissible pair, write \(C_{ij}\) for its full literal signed and centered rejected-leaf covariance on the chosen geometric edge. Let \(B_i,B'_j\) be the original marked crossed-band amplitudes and \(T_i=Z_*-a_i,\ T'_j=Z_*-a'_j,\ s_{ij}=a'_j-a_i>0\). Here \(B_i,B'_j\) are computed from the fixed old narrow bands, before taking the union with the quotient deletions. Denote the matched physical slope in units \(H^{-1}\) by \(\mu_X\), as in the antecedent. Write \(e(t)=\exp(2\pi i t)\) and put
\[
 D_X=\frac{|e(-\mu_X)-1|^2 e(-1/8)}{\Delta}\sqrt{2H/\mu_X}.
\]
Then over **any subset** of the admissible pairs,
\[
 \sum C_{ij}
 =D_X\sum\frac{(B_i\sqrt{T_i})\,\overline{(B'_j\sqrt{T'_j})}}{\sqrt{s_{ij}}}
   +o\!\left(\frac{N^2W}{L^2K^2\Delta}\right).
 \tag{2}
\]
In particular the complementary aggregate over \(e_{ij}>1\) has the same nonzero signed leading direction as the fixed-band coherent aggregate. It contains positive proportions of at least two distinct genuine quotient periods. No claim of a uniform pairwise relative error at large gcd is made. The error in (2) is absolute at the full run scale.

## Exact projection expansion and the arithmetic range

On a fixed time pair and leaf use the exact three-term decomposition \(F-U-P\). Here \(F\) is the nonneutral interval before either extra deletion, \(U\) is its nonneutral part in the fixed old band, and \(P\) is the actual quotient-deleted part **outside** that old band. Thus there is no duplicate charge when a true projected frequency lies in an old band. On the left the quotient period in the harmonic index is \(Q_i/(d e_{ij})=n_i/e_{ij}\), so \(P\) consists of \(h=(n_i/e_{ij})k\) with \(q\nmid k\), the literal critical interval and the actual hole. The right is analogous. Each projected set has \(O(e_{ij})\) modes.

Write \(e=e_{ij}\) in pair estimates. The auxiliary product \((F-U)(\overline{F'}-\overline{U'})\) is precisely the earlier crossed-band computation before the quotient correction. Its full-band term and one-band terms are separated, and its double-band term has the uniform stationary main term in (2). This step requires no gcd assumption, since neither auxiliary factor has a quotient mask. The auxiliary error has a fixed power saving on the one-pair scale with the stated growth range: the midpoint mismatch times \(W\), the cubic tail estimate at a sufficiently small power cutoff, and the separated boundary bounds all have fixed power margins. Thus summing that error absorbs the inherited weight logarithms. All that remains is the signed sum of terms containing \(P\) or \(P'\), using their actual pair-dependent periods.

Every \(e\) is coprime to \(M\), and
\[
 e\mid t_1 n'_j-t_2 n_i,\qquad 0<|t_1 n'_j-t_2 n_i|\ll MN .
 \tag{3}
\]
The upper bound follows by rounding the two pivot centers in their progressions and multiplying by the fixed center coefficients, whose limiting ratio is exact. The integer is nonzero because it is congruent to \(659(t_1-t_2)\ne0\bmod1080\). Thus \(e\ll MN\), even before the inherited large-gcd exclusion. Pair counting gives
\[
 \sum_{e\le N} e\ll N^2\log(2N),\qquad
 \sum_{e\le N} e^2\ll N^3,\qquad
 \#\{(i,j):e>N\}\ll_\epsilon N X^\epsilon .
 \tag{4}
\]
For the first two estimates the number at each exact \(e\) is at most \((N/e+1)^2\), since \(e\) is coprime to \(M\). For the third, at fixed first row every divisor of \(n_i\) larger than \(N\) hits at most one partner in the progression. The divisor bound gives the stated estimate. These arguments also bound any admissible subset.

## Low quotient periods and the two physical times

For each pair and each time choice set \(D=|x-r_*y|\) in the usual reduced coordinates. At \(D\le C_1\nu\) the two derivative slopes at the midpoint are within \(O(\nu/H)\). Since \(s_{ij}\asymp X\), their signed second-derivative difference has fixed sign and magnitude \(\asymp W^{-2}\) on \(J\), so the normalized integral is \(O(W/\Delta)\). For \(D>C_1\nu\) the first derivative is \(\gg D/H\) on \(J\), giving \(O(H/(\Delta D))\) by integration by parts, also for a multiplier with bounded relative variation \(O(\Delta/X)\). In the latter estimate the contribution of the second derivative is controlled by \(\Delta/(XD)\). These geometric bounds include all four actual time choices since their ratio variation is \(O(\nu)\). In passing from a smooth expression to the exact prefix a single frequency has relative error \(O(X^{-1/6})\) on its one-lift scale. This equals \((W/\Delta)\nu\) in the present powers. The independent-start product of means is smaller, using the nonzero single-side slope and the same sharp-prefix error.

For a fixed projected harmonic the opposing \(F\) leaf slices join to one interval, possibly clipped by the original critical band. Use its full and neutral-subtracted canonical boundary expressions. The smooth boundary amplitudes are \(O(w'_j/K)\) and have relative variation \(O(\Delta/X)\) by the no-hit condition; their floor and Abel corrections are smaller. Allow an opposing boundary to be stationary and use the preceding uniform \(O(W/\Delta)\), without the nonstationarity guard. Each projected label has amplitude \(O(w_i/(qK))\). An opposing old band \(U'\) can instead be summed absolutely over its \(O(q')\) labels at that same uniform integral bound. Thus for \(e\le N\) all single-projection terms cost per pair
\[
 \ll \frac{w_iw'_jW}{K^2\Delta}\,e\,(1/q+1/q') .
 \tag{5}
\]

For \(P\overline{P'}\), the number with \(D\le u\) is \(O(e+e^2u)\) by fixing one projected index, the other moving in spacing \(\asymp1/e\). For \(D\le C_1\nu\) use \(W/\Delta\); on dyadic \(u\ge C_1\nu\) use \(H/(\Delta u)\). The latter sum fits the same bound because \(H/W=X^{-1/6}\ll\nu\) with a power margin. The prefix and centering errors summed absolutely over \(O(e^2)\) pairs cost at most their \(e^2\nu\) allowance. It follows that
\[
 |P\overline{P'}\text{ contribution}|
 \ll \frac{w_iw'_jW}{qq'K^2\Delta}(e+e^2\nu).
 \tag{6}
\]
All these estimates are for actual filtered labels or upper bounds upon enlarging their counts. They never assign a new period to a native row. Using \(w_i,w'_j\ll(1+\log L)/L\), (4) shows that (5) and (6) for \(e\le N\) sum to \(o(N^2W/(L^2K^2\Delta))\).

## High quotient periods: exact prefix cycling and rational spacings

First consider a factor \(P\) alone on a literal fine tile, including the exclusion of the old band. At a true lift \(\zeta\bmod qQ_i\) the projected phase is \(k\theta_e\) with
\[
 \theta_e(Z)=\frac{\zeta-M_i(Z)}{q d e},\qquad
 M_i(Z)=\lfloor f_i(Z)\rfloor\ \text{or}\ \lceil f_i(Z)\rceil-1 .
\]
This holds exactly for the genuine projected label \(h=(n_i/e)k\). The projected progression bound by Abel summation is \(O(w_i/(qK))\) times \(\min(C(e+1),\|\theta_e\|^{-1})\), plus the corresponding term for the subtraction of \(k=0\bmod q\) with \(q\theta_e\). The narrow interval cut leaves at most two intervals in \(k\). The amplitude has the same variation bound along each progression.

The literal integer \(M_i\) visits \(\asymp\Delta/\sqrt X\) consecutive ticks as \(Z\) ranges over \(J\), each for at most \(O(\sqrt X)\) real length. This follows from the real prefix derivative \(\asymp X^{-1/2}\) on the native bulk. The period \(qde\) is \(O(X^{1/6}MN)=O(X^{1/6+2b+\kappa})=o(\Delta/\sqrt X)\). Over each complete exact integer period the average of the displayed minimum is \(O(\log X)\), by summing reciprocals of distances to an integer; the zero residue costs only \(O((e+1)/(qde))\). The terminal incomplete period costs at most one additional complete period since the envelope is nonnegative. The neutral subtraction has the shorter exact period \(de\), with the same estimate. This proves, uniformly on each actual tile and each time,
\[
 \frac1\Delta\int_J |P(Z)|\,dZ\ll
                    \frac{w_i}{qK}\log X .
 \tag{7}
\]
No common continuous distribution of two projected marks is assumed.

Every ordinary \(F\) tile factor has supremum \(O(w_i/K)\) by the no-hit property, and every \(U\) tile has that bound by its actual length. This and (7), also for the independent-start mean, give single high-projection contributions of size
\[
 \ll \frac{w_iw'_j}{K^2\ell}(1/q+1/q')\log X
\]
after summing \(O(1/\ell)\) leaves. By the high-pair count in (4), their relative aggregate cost is \(O_\epsilon(X^{5/48-b-\kappa+\epsilon})\), up to logarithms. This is a saving by (1).

For two high projections use the rational reference slope inherited from the resonant centers. Write the actual projected indices \(h=(n_i/e)k,\ h'=(n'_j/e)k'\). For \(u\ge\nu\), the condition \(D\le u\) implies
\[
 |k-\alpha k'|\ll e u,\qquad
 \alpha=\frac{q p_0}{q' p'_0}.
 \tag{8}
\]
Indeed the temporal derivative ratio after substituting the projected indices has this model value at the two real pivot centers. The actual row drift changes that slope by \(O(NX^{b-1/3})=o(\nu)\), and the time offsets have smaller effect. The reduced denominator \(B\asymp q'\) for \(\alpha\) is essential. Here \(e>N\gg B\). If \(eu\le1\), in each block of \(B\) consecutive \(k'\) the reduced residues of \(\alpha k'\) are a permutation; at most \(O(1+B eu)\) hit the short residue interval. With \(O(e/B+1)\) blocks the count is \(O(e/B+e^2u)\). If \(eu>1\), the same bound follows by counting possible \(k\) directly. This is a deterministic count on the true integer labels, not an assumption about random private phases.

Repeat the stationary and dyadic estimates of (6) with \(e/B\) in place of \(e\). The floor and independent-start errors still fit the \(e^2\nu\) term by the raw \(O(e^2)\) count. This gives the high-period bound
\[
 \ll \frac{w_iw'_jW}{q q'K^2\Delta}\,(e/B+e^2\nu).
\]
By (3) and (4), its relative aggregate cost is \(O_\epsilon(X^\epsilon/B+X^{2b+\kappa-1/8+\epsilon})\), up to logarithms. Both terms tend to zero by (1). This pays the entire quotient correction in aggregate and proves (2).

## Mixed-period signed aggregation and scope

For every fixed prime \(p\ge7\) with \(p\nmid1080T\), both runs have \(\asymp N/p\) entries divisible by \(p\). Dividing those subsequences by \(p\) gives step \(M\) again, with entries coprime to \(M\). A positive proportion of those pairs have gcd 1 after division: primes at most the subsequence length cost at most the square sum \(\sum_{r\ge7}1/r^2<1/6\) plus \(o(1)\), and larger primes cost \(O(\log X)\) partners per fixed row. Thus there are \(\gg N^2/p^2\) pairs with exact \(e=p\). They are admissible for large \(X\). They use the distinct true quotient periods \(n_i/p,n'_j/p\) and include active projected indices, for example \(k=p,k'=p\) with the fixed separated critical constants. Taking two such primes exhibits two positive-proportion classes before adding the other mixed periods.

For an exact gcd \(e\), apply the Laplace/Möbius identity **only to the stationary main term** in (2). Its factor for that class is
\[
 \frac1{\sqrt\pi}\sum_{g\ge1}\mu_{\rm ar}(g)
 \int_0^\infty v^{-1/2}
 \left(\sum_{eg\mid n_i} B_i\sqrt{T_i}\,e^{-v(t_0-a_i)}\right)
 \overline{\left(\sum_{eg\mid n'_j} B'_j\sqrt{T'_j}\,e^{-v(a'_j-t_0)}\right)}\,dv ,
\]
where \(t_0\) lies strictly between the two intercept runs and \(\mu_{\rm ar}\) is arithmetic Möbius. The divisor mask is exact; the exponentials here are real. Sum over \(2\le e\le X^{1/6+\delta}/d\) for the admissible mixed pairs. The actual corrections with quotient frequency \(n_i/e\) were charged in (5)–(8); they have not been made into separable weights for this identity.

By the integer phase advances of the fixed-band construction, the leading terms of the mixed pairs have the same real sign, and their signed sum is \(\gg N^2W/(L^2K^2\Delta)\) in magnitude. Equation (2) shows that this sign and scale persist for the actual mixed aggregate. This is an aggregate computation on the original resonant runs for (1). It does not estimate mixed-period sums for arbitrary row or cut families.

## Offline exact replay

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


R0 = 10001*2501
P0,T1 = 9999*2501,200*2501
P0p,T2 = 2499*10001,100*10001
T = ceil(F(1114*R0,E*Q2))
STEP = E*Q1*Q2*T
FACTOR = E*T*Q2//(1114*R0)
R = R0*FACTOR
COUNT = 24
FIXED_LENGTHS = {73:(325,302),181:(320,273)}
D_TARGET = V**16//(1114*Q1)
D = D_TARGET-(D_TARGET-1) % STEP
MU = F(H*R,2*STEP*D*V**48)
assert P0**2+T1**2 == P0p**2+T2**2 == R0**2
assert FACTOR >= 1 and D % STEP == 1 and abs(MU-F(1,2)) < F(1,1000)


def choose_run(phase,q,other,p0,t0,count):
    j_true = {73:370,181:100}[phase]
    root = next(r for r in range(1,q) if norm(r,j_true) % q == 0)
    seed = crt(crt(659,E,root,q),E*q,1,other)
    while gcd(seed,STEP) != 1:
        seed += E*Q1*Q2
    real_center = F(t0*V**48,2*R0)
    n0 = seed+STEP*floor((real_center/D-seed)/STEP)
    xi_lo = F(E*FACTOR*p0,STEP*D)
    first0 = ceil(q*D*n0*xi_lo)
    xi_hi = F(2*(first0+count)-1,2*q*D*n0)
    assert F(1000,V**16) < xi_lo < xi_hi < F(1120,V**16)
    assert (xi_hi-xi_lo)*q*V**48 < V**7
    assert F(7,96)+F(1,352)+F(1,1000) < F(1,12)

    rows = []
    base_phase = None
    base_marks = None
    for i in range(COUNT):
        n = n0+STEP*i
        Q = D*n
        assert gcd(n,STEP) == 1 and gcd(Q,Q1*Q2) == 1
        assert (Q % E,(Q-3) % E) == (659,656)
        A,a0,marks,jstar,_ = row_data(phase,Q,q,j_true)
        lo,hi = ceil(q*Q*xi_lo),ceil(q*Q*xi_hi)-1
        assert lo == first0+E*q*FACTOR*p0*i
        assert hi-lo+1 == count
        assert not lo <= n <= hi
        assert ceil(F(1000*q*Q,V**16)) <= n <= floor(F(1120*q*Q,V**16)) < 2*n
        assert n % q

        j_near = 50 if q == Q1 else 25
        assert norm(Q,j_near-F(1,4)) < CENTER-F(DELTA,2)
        assert norm(Q,j_near+F(1,4)) > CENTER+F(DELTA,2)+H
        assert norm(Q,j_near) % 216 != phase
        f = F(lo,E*q)*jstar
        if i == 0:
            base_phase,base_marks,base_j = f,marks,jstar
            value,err = normalized_band_value(q,marks,jstar,lo,count)
        else:
            assert marks == base_marks
            assert abs(f-base_phase+FACTOR*t0*i) < F(1,10**14)
            assert abs(jstar-base_j) < F(1,10**14)
            # These exact bounds keep the normalized coefficient within 1e-8
            # of the base one, including its 1/h weights.
            e_band = F(7*len(marks)*count,q)*(
                abs(f-base_phase+FACTOR*t0*i)+F(count,E*q)*abs(jstar-base_j)
            ) + F(2*count*count*len(marks),q*min(lo,first0))
            assert e_band < F(1,10**8)

        for h in (lo,hi):
            derivative2 = F((H*h)**2,4*E*E*q*q)/(A*(CENTER-a0))
            eps = F(1,V**20)
            assert (MU-eps)**2 < derivative2 < (MU+eps)**2
        rows.append((n,Q,A,a0,lo,hi))

    return rows,value,err+F(1,10**8)


def divisors(g):
    assert 1 <= g < 10**7
    out = set()
    for j in range(1,isqrt(g)+1):
        if g % j == 0:
            out.add(j)
            out.add(g//j)
    return out


def mobius(n):
    sign = 1
    for p in range(2,isqrt(n)+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign = -sign
    return -sign if n > 1 else sign


def check_pair(left,right):
    n,Q,A,a0,lo,hi = left
    np,Qp,Ap,a0p,lop,hip = right
    assert gcd(n,np) == 1 and gcd(Q,Qp) == D
    assert Qp-Q > V**46 and F(X,1900) < a0p-a0 < F(X,1500)
    xl,xu = F(1000*Q,V**48),F(1120*Q,V**48)
    yl,yu = F(1000*Qp,V**48),F(1120*Qp,V**48)
    Xh = (F(lo,Q1*K),F(hi,Q1*K))
    Yh = (F(lop,Q2*K),F(hip,Q2*K))
    Xp,Yp = F(n,Q1*K),F(np,Q2*K)
    early,late = CENTER-F(DELTA,2),CENTER+F(DELTA,2)
    for i in (0,1):
        for ip in (0,1):
            tau,taup=a0-i*H,a0p-ip*H
            def r2(z):
                return F(A*(z-tau),Ap*(z-taup))
            r,r0,r1 = r2(CENTER),r2(early),r2(late)
            assert min(r,r0,r1) > F(1,16)
            assert max(2*abs(r0-r),2*abs(r1-r),F(DELTA)*abs(taup-tau)/X**2) < LAMBDA
            for x in Xh+(Xp,):
                assert ge_linear(x,yl,F(1,1000),r) and le_linear(x,yu,-F(1,1000),r)
            for y in Yh+(Yp,):
                assert le_linear(xl,y,-F(1,1000),r) and ge_linear(xu,y,F(1,1000),r)
            for x in Xh:
                for y in Yh:
                    assert match_pair(x,y,r,LAMBDA/10)
            for x,y in [(Xp,Yp)]+[(Xp,v) for v in Yh]+[(u,Yp) for u in Xh]:
                assert not match_pair(x,y,r,F(1,1000))
            for x in (xl,xu):
                for y in (yl,yu):
                    assert not match_pair(x,y,r,F(1,10000))


def projection(row,q,e):
    n,Q,A,a0,lo,hi = row
    assert n % e == 0
    p = n//e
    hmin,hmax = ceil(F(1000*q*Q,V**16)),floor(F(1120*q*Q,V**16))
    k0,k1 = ceil(F(hmin,p)),floor(F(hmax,p))
    full = [(k,k*p) for k in range(k0,k1+1) if (k*p) % q]
    P = [(k,h) for k,h in full if not lo <= h <= hi]
    both = [(k,h) for k,h in full if lo <= h <= hi]
    assert gcd(p,q) == 1
    assert len(P)+len(both) == k1-k0+1-(k1//q-(k0-1)//q)
    assert any(k == e and h == n for k,h in P)
    return P


def mark_tick_test(row,q,e,phase):
    n,Q,A,a0,lo,hi = row
    u = Q-3
    j = {73:370,181:100}[phase]
    z,w = 2+j*Q,2+j*u
    m = (Q-w)**2+(u+z)**2
    assert (m % 216,m % 5,m*(m+24) % q) == (phase,3,0)
    assert Q*w-u*z == 6 and (Q+w)**2+(u-z)**2 == m+24
    z0,t = z % E,(z-z % E)//E
    item = Q,u,A,a0,m,z0,t
    d = D
    R = q*d*e
    early,late = CENTER-F(DELTA,2),CENTER+F(DELTA,2)
    for i in (0,1):
        start,stop = threshold(item,early+i*H),threshold(item,late+i*H)
        visits = stop-start+1
        assert visits//R > V**3
        # Exact equal occupancy of complete periods, then at most one extra per residue.
        for modulus in (R,R//q):
            for residue in (0,1,modulus-1,t % modulus):
                qty = (stop-residue)//modulus-(start-1-residue)//modulus
                assert visits//modulus <= qty <= visits//modulus+1
        tick = threshold(item,CENTER+i*H)
        Y = a0+F(A,Q*Q)*(E*tick+z0+F(6*u,A))**2
        assert early < Y-i*H < late
        assert threshold(item,Y) == tick and threshold(item,Y-1) == tick-1
        h = n
        theta = F(t-tick,R)
        assert F((t-tick)*h,q*Q) == e*theta
        assert (F((t-tick-R)*h,q*Q)-e*theta).denominator == 1


def rational_spacing(left,right,e):
    # Check the integer reference at both actual time choices on a high-period pair.
    n,Q,A,a0,lo,hi = left
    np,Qp,Ap,a0p,lop,hip = right
    alpha = F(Q1*P0,Q2*P0p)
    a,B = alpha.numerator,alpha.denominator
    assert gcd(a,B) == 1
    P,Pp = projection(left,Q1,e),projection(right,Q2,e)
    nu = F(1,V**12)
    for i in (0,1):
        for ip in (0,1):
            tau,taup = a0-i*H,a0p-ip*H
            r = F(A*(CENTER-tau),Ap*(CENTER-taup))
            beta2 = r*F(np*Q1,n*Q2)**2
            assert (alpha-nu/100)**2 < beta2 < (alpha+nu/100)**2
            for u in (nu,F(1,20*e),F(1,e)):
                native = [(k,kp) for k,h in P for kp,hp in Pp
                          if match_pair(F(h,Q1*K),F(hp,Q2*K),r,u)]
                for k,kp in native:
                    assert abs(k-alpha*kp) <= 2*e*u
                    # These are the actual rational residue labels.
                    res = (a*kp) % B
                    assert (res*pow(a,-1,B)-kp) % B == 0
                assert len(native) <= len(Pp)*(floor(4*e*u)+1)


def exact_class_factorization(left,right,e,divs):
    direct = sum((i+1)*(-1)**j*(2*j+1) for i,l in enumerate(left)
                 for j,r in enumerate(right) if gcd(l[0],r[0]) == e)
    product = sum(
        mobius(g)*sum(i+1 for i,l in enumerate(left) if l[0] % (e*g) == 0)
        *sum((-1)**j*(2*j+1) for j,r in enumerate(right) if r[0] % (e*g) == 0)
        for g in divs
    )
    assert direct == product


def cases(phase):
    c,cp = FIXED_LENGTHS[phase]
    left,value,e1 = choose_run(phase,Q1,Q2,P0,T1,c)
    right,valuep,e2 = choose_run(phase,Q2,Q1,P0p,T2,cp)
    signed = cmul(cis(F(-1,8)),cmul(value,(valuep[0],-valuep[1])))
    v1,v2 = sum(map(abs,value)),sum(map(abs,valuep))
    error = e1*(v2+e2)+v1*e2+ERR*v1*v2
    assert signed[0]+error < (-1 if phase == 73 else -50)

    hist = Counter()
    exact_pairs = {}
    gcds = set()
    max_period = (0,None,None)
    for l in left:
        for r in right:
            e = gcd(l[0],r[0])
            hist[e] += 1
            gcds.add(e)
            assert D*e <= V**17
            assert (T1*r[0]-T2*l[0]) % e == 0
            assert 0 < abs(T1*r[0]-T2*l[0]) < (T1+T2)*STEP*COUNT
            if e in (7,11):
                pl,pr = projection(l,Q1,e),projection(r,Q2,e)
                assert pl and pr and gcd(l[1],r[1]) == D*e
                exact_pairs[e] = l,r
            if e > max_period[0]:
                max_period = e,l,r

    assert hist[7] >= 4 and hist[11] >= 4
    e,l,r = max_period
    assert e > COUNT and sum(hist[g] for g in hist if g > COUNT) >= 4
    mark_tick_test(l,Q1,e,phase)
    mark_tick_test(r,Q2,e,phase)
    rational_spacing(l,r,e)
    for g in (7,11,e):
        divs = set().union(*(divisors(k//g) for k in gcds if k % g == 0))
        exact_class_factorization(left,right,g,divs)
    assert sum(hist.values()) == COUNT*COUNT


b = F(1,176)
kappa = F(11,96)-3*b/2
assert F(5,48)-b < kappa < F(1,8)-2*b
assert F(1,6)+2*b+kappa < F(3,8)
for phase in (73,181):
    cases(phase)
    print(f"phase {phase}: mixed exact-gcd classes, genuine projected labels and high-period prefix cycles")
print("PASS: both sharp time cuts, native rational spacings and signed class factorization")
~~~

The replay uses 24 rows on each side, clusters the literal gcds, and includes more than one native pair in each of the two mixed classes \(e=7,11\) and in the tail \(e>N\). It checks exact integer quotient labels, both physical prefix shifts and the rational-spacing implication on a high-period pair. The signed mark coefficients are enclosed by the rational geometric-sum controls of the fixed-band input. The uniform bounds for growing \(N\) and for the centered integrals are proved analytically above.

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: mixed exact-gcd classes, genuine projected labels and high-period prefix cycles
phase 181: mixed exact-gcd classes, genuine projected labels and high-period prefix cycles
PASS: both sharp time cuts, native rational spacings and signed class factorization
~~~
