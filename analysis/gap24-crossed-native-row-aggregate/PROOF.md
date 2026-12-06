# Fixed crossed bands and signed aggregation across native rows

Use phase \(73\) or \(181\bmod216\) separately, \(m=3\bmod5\), the determinant-six chart and positive projected geometric edge of the original critical \(F_3\) gap-24 problem. Write \(A=Q^2+u^2\), \(a=A+36/A-12\), \(E=1080\), \(H=X^{2/3}\), \(K=X^{1/3}\), \(L=1+\log X\), \(Z_*=X/2\), and \(J\) centered at \(Z_*\) of length \(\Delta=X^{7/8}\). Use both literal times in \((Z,Z+H]\), all true phase and anchor lifts, the original marked Brun weights, and independent-start centering. Distinct split anchors \(q,q'\asymp X^b\) in \([X^b,2X^b)\) satisfy \(\beta/2<b<\beta<1/87\). Keep all earlier pivot exclusions, nonneutral tests, and the literal quotient masks. The critical corridor is \([1000,1120]X^{-1/6}\) in \(|h|/(qQ)\). The exact rejected terminal leaves are those at \(\lambda=X^{-1/16}\) from the inherited dyadic mask, separately at all four time pairs. [Sharp endpoints #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581) · [Quotient projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Optional narrow bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345)

The input exact one-pair calculation is the [crossed-holes proof](https://github.com/Samsen879/a303656/pull/3219), SHA-256 110e7e8e7bcb7b2de75832238e59e93b2a1bac44bac1afc949499415447e8b5b. Here the two deleted bands are fixed globally for their anchors and the whole runs are used. There is no per-row phase-arc selection.

## Signed aggregation with the exact gcd restriction

Let \(Q_i=d n_i\), \(Q'_j=d n'_j\) with a fixed \(d\). Take cross-pairs \(\mathcal E=\{(i,j):(n_i,n'_j)=1\}\), so the inherited actual gcd is \(d\) there. Assume the two no-hit runs have \(s_{ij}=a'_j-a_i\asymp X>0\), \(T_i=Z_*-a_i,\ T'_j=Z_*-a'_j\asymp X\), and the two actual quotient modes are unique, nonneutral, outside the old narrow cuts, and satisfy the separated slice geometry of the one-pair proof. Each old cut contains \(O(q)\) or \(O(q')\) literal indices. Assume its midpoint physical derivatives match \(\mu_X/H\) to \(o(1/W)\), where \(W=\sqrt{HX}\), \(\mu_X\) stays in a compact positive interval away from the integers, and the mismatch times \(W\) tends to zero by a fixed power. All bounds below are uniform over these rows.

For each row let \(B_i\) be its actual marked deleted-band amplitude, including \(w_i/(2\pi i h)\), evaluated at the smooth midpoint. The original main term after exact sharp centering is
\[
 C_{ij}
 =D_X\,\frac{(B_i\sqrt{T_i})\overline{(B'_j\sqrt{T'_j})}}{\sqrt{s_{ij}}}
     +o\!\left(\frac{w_i w'_j W}{K^2\Delta}\right),
 \qquad
 D_X=\frac{|e(-\mu_X)-1|^2 e(-1/8)}{\Delta}\sqrt{2H/\mu_X} .
 \tag{1}
\]
Here \(C_{ij}\) is the signed covariance of **all** its actual rejected leaves, after the original quotient and optional-band deletions. The term follows from the common quadratic curvature
\[
 \Gamma_{ij}=-\frac{\mu_X s_{ij}}{2H T_i T'_j}.
\]
The error in (1) is uniform under the enlarged midpoint mismatch hypothesis. In the local stationary expansion take radius \(WX^\epsilon\), with \(\epsilon>0\) small compared with the fixed mismatch power and \(1/24\). The linear error then tends to zero after multiplication by the local length, the cubic error uses \(W^3/(HX^2)\asymp X^{-1/6}\), and the outer first-derivative tails are smaller by \(X^{-\epsilon}\). The nonstationary slice estimates and integer-prefix and mean errors of the one-pair proof are unchanged. In particular the moving-leaf mask is frozen when taking the independent-start means, and the two true time signs give \(|e(-\mu_X)-1|^2\).

Take a real number \(t_0\) strictly between the two intercept runs, put \(L_i=B_i\sqrt{T_i}\), \(R_j=B'_j\sqrt{T'_j}\), and let \(\mu_{\rm ar}\) be the arithmetic Möbius function. The leading sum in (1) has the exact signed factorization
\[
 \sum_{(i,j)\in\mathcal E}\frac{L_i\overline{R_j}}{\sqrt{a'_j-a_i}}
 =
 \frac1{\sqrt\pi}\sum_{g\ge1}\mu_{\rm ar}(g)
 \int_0^\infty v^{-1/2}
    \left(\sum_{g\mid n_i}L_i e^{-v(t_0-a_i)}\right)
    \overline{\left(\sum_{g\mid n'_j}R_j e^{-v(a'_j-t_0)}\right)}\,dv .
 \tag{2}
\]
This is finite in \(g\), by the exact gcd indicator, and uses the elementary Laplace integral for \(s^{-1/2}\). The exponential factors here are real exponentials. The full covariance sum is \(D_X\) times (2), with error \(o(W/(K^2\Delta)\sum_{\mathcal E}w_iw'_j)\). Formula (2) is an actual signed row aggregation with shared divider \(g\); it does not replace the quotient masks on pairs of a different gcd.

## A resonant pair of complete pivot runs

There is a native family where (2) has no row cancellation. Use the fixed integer vectors
\[
 \begin{split}
 R_0&=10001\cdot2501,\\
 (p_0,t_1)&=(9999\cdot2501,\ 200\cdot2501),\\
 (p'_0,t_2)&=(2499\cdot10001,\ 100\cdot10001).
 \end{split}
\]
They satisfy \(p_0^2+t_1^2=(p'_0)^2+t_2^2=R_0^2\). Multiply all five integers by a common positive integer \(k\), writing \(p,t,p',t',R\). Define real pivot centers \(\bar Q=t\sqrt X/(2R)\), \(\bar Q'=t'\sqrt X/(2R)\). These are near \(\sqrt X/100,\sqrt X/50\), respectively. Use \(u=Q-3,\ u'=Q'-3\).

Choose \(q'/q\) in a small fixed neighborhood of \(41/37\). Take a fixed positive integer \(T\), set \(M=Eqq'T\), and choose \(d\equiv1\bmod M\) near \(X^{1/6}/(1114q)\). This is possible since \(M=o(X^{1/6-b})\). Take
\[
 k=\left\lfloor\frac{ETq'}{1114R_0}\right\rfloor,\quad
 n_i=n_0+Mi,\quad n'_j=n'_0+Mj,\qquad 0\le i,j<N=\lfloor X^\kappa\rfloor ,
 \qquad 0<\kappa<1/6-b .
\]
Fit \(dn_0,dn'_0\) to their respective real centers with error \(O(dM)\), subject to the native top digits and anchor residues. The latter can be chosen to give the true shift \(j_0=370\) for phase 73 or \(j_0=100\) for phase 181, just as in the one-pair proof. Each progression is coprime to \(M\): at primes of \(T\) not already imposed choose a nonzero residue, and at \(q,q'\) choose the true root on the labelled side while imposing a nonzero residue at the other anchor. All choices remain fixed across the run. The legal base digits and private roots of a row are thus identical as bottom-shift labels throughout that run. The phase and mod-5 tests are the original ones from the determinant-six origin \((2,2)\).

All pivots stay in their native sectors and the two runs are separated by \(\asymp\sqrt X\). At the positive projected edge the bottom shift at the midpoint is
\[
 j_*(Q)=\sqrt{(Z_*-a(Q))/A(Q)}-2(Q+u)/A(Q).
\]
Its left and right limits are \(p_0/t_1=49.995\) and \(p'_0/t_2=24.99\). The targets stay within \(1/4\) of 50 and 25 over both physical times on \(J\); neither integer is a legal base mark. On the left \(2j_*\) is bounded away from integers as well, so the earlier real-projection lemma applies.

For every pair in \(\mathcal E\) the quotient deletes the unique nonneutral indices \(n_i,n'_j\) in the corridor. Their normalized constants are \(1114+o(1)\), \(1114q/q'+o(1)\), with the latter near \(1005.3\). They stay away from the narrow cuts near 1080 and are match-separated from one another. Their opposite-band matches lie strictly inside the full corridor with fixed margins. Neither a quotient-active pair nor its quotient label is silently replaced by a nonneutral completion.

A positive proportion of the cross-pairs are in \(\mathcal E\). At primes \(r\le N\) not dividing \(M\) at most \((N/r+1)^2\) pairs are divisible on both sides. Since \(2,3,5\mid M\), summing the square term costs less than \(N^2/6\) and the other terms cost \(O(N\log(2N))\). For \(r>N\), each \(n_i\) has \(O(\log X)\) prime divisors and each such prime hits at most one partner in the progression. This adds \(O(N\log X)=o(N^2)\). Thus the exact gcd condition retains at least \((5/6-o(1))N^2\) pairs, with a common active quotient on both sides.

## Fixed bands and integer phase advance

Fix the lower normalized band endpoints
\[
 \xi_1=\frac{Ep}{Md},\qquad \xi_2=\frac{Ep'}{Md}.
\]
The first integer label on the left is
\[
 h_i=\left\lceil qQ_i\xi_1\right\rceil
      =\left\lceil Eq p n_0/M\right\rceil + Eq p\, i,
\]
and similarly \(h'_j=h'_0+Eq' p' j\). In particular the initial residue modulo \(Eq\) or \(Eq'\) is unchanged throughout a run. At the base row choose a prefix of \(O(q)\) or \(O(q')\) indices from this first harmonic by the earlier exact mark orthogonality and real-projection lemma. Fix the upper normalized cut at \((h_0+c-1/2)/(qQ_0)\) if the chosen left prefix has length \(c\), and similarly on the right. Each row then has exactly its translate of that same literal integer interval. Indeed the corresponding real upper label is \(h_i+c-1/2+O(q|Q_i/Q_0-1|)=h_i+c-1/2+o(1)\), because \(\kappa<1/6-b\). The bands are legal single #3155 intervals, with widths \(O(X^{-1/2})\), and the neutral subtractions are identical translates on the lattice.

The two model temporal derivatives match at
\[
 \mu_X/H=\frac{R}{2Md\sqrt X},\qquad \mu_X\longrightarrow \frac12 .
\]
For example \(Z_*-2\bar Q^2=X p^2/(2R^2)\), so the leading derivative at the model left pivot with the cut \(\xi_1\) equals this expression. Replacing the model by a row and taking any harmonic in the narrow deleted band has relative error \(O(NdM/\sqrt X+X^{-1/2})\). After multiplication by \(W\) the derivative mismatch is \(O(X^{\kappa+b-1/6})\). This has a fixed power saving, justifying (1) uniformly. Its normalized difference remains much smaller than \(\lambda\) in all four time choices, so the deleted-band products are entirely in the exact rejected leaves. The quotient constants, the original critical corners and the other slice boundaries satisfy the same separation tests as the one-pair input.

For marks on a row, the only changing common phase at the first label is \(-f_i\), where \(f_i=h_i j_*(Q_i)/(Eq)\). All relative mark characters are unchanged when shifting \(h_i\) by \(Eq p\). Uniformly over the run,
\[
 f_i=\frac{p}{Md}\,g_0(Q_i)+o(1),\qquad
 g_0(Q)=\frac{\sqrt{Z_*-2Q^2}}{\sqrt2}.
\]
Indeed \(Qj_*(Q)=g_0(Q)+O(1)\) and \(p/(Md)=O(X^{-1/6})\). At \(\bar Q\) the identity \(p\,g_0'(\bar Q)=-t\) is exact. Taylor expansion about \(\bar Q\) therefore gives
\[
 f_i-f_0=-t i+O\bigl(p d M N^2/\sqrt X\bigr)+o(1)
          =-t i+o(1).
 \tag{3}
\]
The right phase advance is \(-t'j+o(1)\). Both advances are integers. The variations of \(j_*(Q)\) across the run, and of \(1/h\) within the shifted cut, also tend uniformly to zero at their natural relative scales. Since the base-row mark sum has size \(\gg w_0/K\), we obtain
\[
 B_i=\frac{w_i}{w_0}B_0+o(w_i/K),\qquad
 B'_j=\frac{w'_j}{w'_0}B'_0+o(w'_j/K).
 \tag{4}
\]
In particular this requires no selection of row phases after the two bands have been set.

## Signed consequence and scope

Choose the base cut lengths by the real projection lemma so that \(|\Re(e(-1/8)B_0\overline{B'_0})|\gg w_0w'_0/K^2\). Then (1) and (4) give the same real sign on every pair of \(\mathcal E\), for sufficiently large \(X\), with real magnitude \(\gg w_iw'_j W/(K^2\Delta)\). Taking the conjugate harmonic direction doubles the real part. Thus the exact sum across the retained pairs has real magnitude
\[
 \gg \frac{W}{K^2\Delta}\sum_{(i,j)\in\mathcal E}w_iw'_j .
\]
This is a native coherent aggregate of full rejected leaves, using one band for each anchor, not separate choices for its individual pairs. Equivalently the arithmetic signs in (2) do not force cancellation even after retaining the actual gcd.

Group \(a'_j-a_i\) into intervals of length \(H\). The partner spacing at a fixed first row is \(\asymp \sqrt X\,Md\gg H\), so each cell has \(O(N)\) pairs. With the original weight bounds \(c/L\le w_i,w'_j\ll(1+\log L)/L\), the signed total divided by the cell RMS is \(\gg \sqrt N/(1+\log L)^2\). To see this, bound the summed squared cell magnitudes by the largest absolute cell sum times the sum of all absolute cell sums and compare those bounds with the lower real total. Thus disjoint offsets alone do not supply square-root cancellation in these literal crossed-cut families.

The formula and adverse both concern exactly the \(d\)-gcd subfamily. The excluded cross-pairs have different actual quotient periods. Their aggregate, and the sum over all native rows, are outside these conclusions.

## Exact offline replay

~~~python
from collections import defaultdict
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
COUNT = 9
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


def cases(phase):
    c,cp = FIXED_LENGTHS[phase]
    left,value,e1 = choose_run(phase,Q1,Q2,P0,T1,c)
    right,valuep,e2 = choose_run(phase,Q2,Q1,P0p,T2,cp)
    prodv = cmul(cis(F(-1,8)),cmul(value,(valuep[0],-valuep[1])))
    v1,v2 = sum(map(abs,value)),sum(map(abs,valuep))
    error = e1*(v2+e2)+v1*e2+ERR*v1*v2
    assert prodv[0]+error < (-1 if phase == 73 else -50)

    good,cells,divs,direct = 0,set(),set(),0
    for i,l in enumerate(left):
        for j,r in enumerate(right):
            g = gcd(l[0],r[0])
            divs |= divisors(g)
            if g != 1:
                continue
            check_pair(l,r)
            cells.add(floor((r[3]-l[3])/H))
            direct += (i+1)*(2*j+1)
            good += 1
    completed = sum(
        mobius(g)*sum(i+1 for i,l in enumerate(left) if l[0] % g == 0)
        *sum(2*j+1 for j,r in enumerate(right) if r[0] % g == 0)
        for g in divs
    )
    assert direct == completed
    assert good == 77 and len(cells) >= COUNT


for phase in (73,181):
    cases(phase)
    print(f"phase {phase}: two fixed bands, 77 exact-gcd cross-pairs and coherent marked signs")
print("PASS: integer phase advances, all four sharp time masks and the signed divisor factorization")
~~~

The replay verifies the integer phase advances with rational enclosures for the real bottom coordinate. It checks the real sign of the two base amplitude products with certified geometric sums and propagates it through the entire two runs. The quotient and leaf tests use the actual pair gcd and all four time ratios. The stationary integral and Laplace factorization are established analytically above.

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: two fixed bands, 77 exact-gcd cross-pairs and coherent marked signs
phase 181: two fixed bands, 77 exact-gcd cross-pairs and coherent marked signs
PASS: integer phase advances, all four sharp time masks and the signed divisor factorization
~~~
