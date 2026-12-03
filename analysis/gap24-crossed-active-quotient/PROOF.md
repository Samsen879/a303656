# A signed full-leaf main term from crossed narrow deletions

Keep the original critical gap-24 \(F_3\) chart in phase \(73\) or \(181\bmod216\) separately, \(m=3\bmod5\), \(Qw-uz=6\), primitive positive tops \((Q,u)\equiv(659,656)\bmod1080\), and \(A=Q^2+u^2\in[X/10^6,X/1000]\), \(a_0=A+36/A-12\). Use \(E=1080,\ H=X^{2/3},\ K=X^{1/3},\ L=1+\log X\), \(Z_*=X/2\), and \(J\) centered at \(Z_*\) with \(\Delta=X^{7/8}\). Use the positive projected geometric edge, the two physical times in \((Z,Z+H]\), opposite frequency signs in the product, and exact independent-start centering. Use the original marked optional Brun weights \(w=w_q(A),w'=w_{q'}(A')\) and genuine private lifts \(q\mid m(m+24)\), \(q'\mid m'(m'+24)\). The distinct split anchors are in \([X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), and coprime to both pivots. Throughout use the literal portions of the critical corridor \([1000,1120]X^{-1/6}\) in \(|h|/(qQ)\) and its partner, the inherited pivot-pair masks, and \(d=(Q,Q')\le X^{1/6+\delta}\), \(0<\delta<1/6-2b\). [Brun weights #3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) · [Quotient projection #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Old narrow bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345) · [Sharp prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

The leaves are exactly the rejected terminal leaves of the previous dyadic mask at \(\lambda=X^{-1/16}\), at each time pair separately. The no-hit denominators and the exact boundary method are those of [the band-separated result](https://github.com/Samsen879/a303656/pull/3213), SHA-256 b696181ac8d4e61b2984911618cf30ab578660af6ce4c3cee4db7f3dec718cfe. The positive common-atom result has a different hypothesis.

**Result.** There are growing native no-hit row pairs at macroscopic offsets with exactly one active quotient deletion on each side and one legal old narrow band per anchor, crossing the moving matching strip, whose **full literal rejected-leaf covariance** is
\[
 \mathcal C_{\rm full}
  =\frac{|e(-\mu)-1|^2 e(\operatorname{sgn}\Gamma/8)}
          {\Delta\sqrt{|\Gamma|}}\, B_1\overline{B_2}
     +o\bigl(w w' W/(K^2\Delta)\bigr),
 \qquad W=\sqrt{HX},\quad \mu=1/2 .
 \tag{1}
\]
Here \(\Gamma\) is the matched curved second derivative specified below, of size \(\asymp W^{-2}\), and \(B_1,B_2\) are explicit marked exponential sums over the **deleted** narrow bands, of sizes \(\asymp w/K,w'/K\), respectively. The bands can be chosen to make the real part of the main term of this order in absolute value. In particular this is a signed adverse to a uniform \(o(|S|)\) bound for the band-boundary contribution in the crossing case. A surviving coherent matched harmonic of the earlier kind has \(|S|\asymp w w'W/(q q' K^2\Delta)\). Formula (1) is larger by order \(q q'\). Adding the conjugate harmonic orientation doubles this real part. The calculation concerns the chosen geometric edge and specified row pairs and legal cuts. A sum over all rows is open.

## Native rows and the active quotient holes

Choose \(q'/q\) in a sufficiently small fixed neighborhood of \(41/37\), possible for large \(X\) by split prime counts in fixed relative intervals of the dyad. Place
\[
 d\equiv1\bmod1080qq',\quad d\sim X^{1/6}/(1114q),\qquad
 Q=dn,\quad Q'=dn',\quad n'=2n-659.
\]
Impose \(n\equiv659\bmod1080,\ n\equiv1\bmod659\), so \((n,n')=1\). Take \(Q\sim\sqrt X/100\), \(Q'\sim\sqrt X/50\), \(u=Q-3,\ u'=Q'-3\). All additional anchor conditions below are congruences in \(n\bmod qq'\). Their CRT modulus is \(O(qq')\). The mesh in \(d\) is also \(O(qq')=o(X^{1/6-b})\). This makes the stated norm limits compatible. The pivots are separated by \(\asymp\sqrt X\) and their exact gcd is \(d\). The two quotient modes are precisely \(h=n,\ h'=n'\) in the original critical corridor: their respective normalized constants are \(1114+o(1)\) and \(1114q/q'+o(1)\), the latter near \(1005.3\). No second positive multiple is within the corridor. They are nonneutral, distinct from the narrow cuts below, and are genuinely removed.

Use the determinant-six origin \((z_{\rm o},w_{\rm o})=(2,2)\), so a bottom shift \(j\) gives \((2+jQ,2+ju)\). At \(Z_*\) the positive edge shift is
\[
 j_*=\sqrt{(Z_*-a_0)/A}-2(Q+u)/A
\]
and tends to \(\sqrt{2499}\) on the left and \(\sqrt{624}\) on the right. The physical trajectory over \(J+[0,H]\) lies within \(1/4\) of 50 or 25, respectively. Neither integer has either legal phase, hence the true base digits stay a fixed distance from the edge in bottom-shift units. Also \(2j_*\) on the left stays a fixed positive distance from every integer.

Choose the genuine shift \(j_0=370\) for phase 73 and \(j_0=100\) for phase 181, both with \(m=3\bmod5\). Require \(q\mid m(j_0)\) on the left and \(q'\mid m'(j_0)\) on the right. At fixed \(j_0\) the complex first norm representative is \((1-j_0)Q+3j_0-2+i((1+j_0)Q-1)\). Its norm factors modulo each split anchor into two affine factors, at least one of which is nonconstant. Neither \(Q=0\) nor \(Q'=0\) is imposed by these roots except at finitely many fixed exceptional primes. Indeed \(d\equiv1\) at each anchor and the forbidden arguments \(Q=0,659/2\), or \(Q'=0,-659\) on the other side, give nonzero rational norms. The two congruences in \(n\) may therefore be imposed with both pivots coprime to both anchors. In particular each row has the fixed true marked shift \(j_0\).

## Choosing two literal narrow intervals with a signed coefficient

Use positive harmonics on the left and the conjugate on the right. For one row let \(\mathcal M\subset\mathbb Z/(Eq)\) be all actual marked bottom shifts, with the base digits and all private roots. The smooth prefix phase at the midpoint for each lift is exactly
\[
 \theta_j=(j-j_*)/(Eq),\qquad
 C_h=\sum_{j\in\mathcal M}e(h\theta_j),\qquad e(t)=\exp(2\pi i t).
 \tag{2}
\]
Indeed the lifted \(z\) is \(2+jQ\), and the real projected edge differs from the base inverse prefix by this shift. The sharp floor will be restored by uniform error bounds, not used to select fictitious marks.

Start a run of consecutive integers near
\[
 h_*=\frac{2E q\mu\sqrt{A(Z_*-a_0)}}{H},
\]
whose limiting normalized critical constant is near 1080 on either side. Over \(E q\) consecutive harmonics the sum of \(C_h e(-h\theta_{j_0})\) equals \(E q\) by exact orthogonality of the distinct indices \(j\bmod Eq\). Removing the neutral multiples of \(q\) changes it by \(O(1)\), with \(E\) fixed. Since \(\theta_{j_0}=O(1/q)\), Abel summation on that run gives a consecutive prefix \(\mathcal H'\) on the right such that
\[
 \left|\sum_{h\in\mathcal H',\,q'\nmid h} C'_h \right|\gg q'.
\]
It has length \(O(q')\). Restoring the slowly varying factor \(1/h\) changes the weighted sum by \(O(w'/K^2)\), since all these \(h=h_*+O(q')\). Define \(B_2=\sum_{h\in\mathcal H',q'\nmid h}w'C'_h/(2\pi i h)\).

There is also a real projection choice for the left interval. Fix a unit \(\eta\) of any argument. The sequence \(D_h=\Re(\eta C_h)\), tested against \(e(-h\theta_{j_0})\) over \(L_0 E q\) consecutive harmonics, for fixed integer \(L_0\), has main term \(L_0 E q\,\eta/2\). Each conjugate-character term has frequency \((2j_*-j-j_0)/(Eq)\), with distance from the nearest integer \(\gg1/q\) because \(2j_*\) is uniformly away from the integers. Its total geometric sum is \(O(q)\) independent of the fixed period count. Choose a sufficiently large fixed period count to dominate all these errors. The neutral subtraction is bounded independently of \(q\). Abel summation then gives a prefix \(\mathcal H\) of length \(O(q)\) whose signed real projection has absolute size \(\gg q\). Again weight by \(1/h\), which varies only by relative \(O(1/K)\) across the run. Define \(B_1=\sum_{h\in\mathcal H,q\nmid h}w C_h/(2\pi i h)\). Apply the real projection choice in the direction selected by \(e(\operatorname{sgn}\Gamma/8)\overline{B_2}\) (including the common \(1/i\) factor on the left). This gives \(|\Re(e(\operatorname{sgn}\Gamma/8)B_1\overline{B_2})|\gg w w'/K^2\).

The prefixes \(\mathcal H,\mathcal H'\) are the two **deleted bands**, realized as half-open intervals in the original normalized frequencies. They have \(O(q)\), \(O(q')\) literal indices, correspond to widths \(O(1/\sqrt X)\), and meet the earlier #3155 width and one-component bounds, since \(3b/2<1/12\). They are disjoint from the two quotient indices and well within the fixed critical bands. Their real signs have been selected using genuine mark sums, without changing any coefficients. Once chosen, the two cuts are fixed for their anchors and used at all four physical time choices.

## Full literal expansion and the nonstationary terms

For a fixed time pair and a rejected leaf write the retained interval sum as \(F-U-P\). Here \(F\) is its exact nonneutral full critical interval before optional and quotient deletion; \(U\) is the exact nonneutral sum on the intersection with the narrow band; \(P\) is the actual quotient index contribution, when present. The two removed subsets are disjoint. Expand the product of these three-term expressions with the right conjugate, time signs and centering. Thus \(U\overline{U'}\) enters with positive sign; both actual quotient deletions remain in the expansion.

The \(F\overline{F'}\) term is the guarded, band-separated no-hit case of the antecedent as an auxiliary **uncut** product. The original corridor corners are separated from the reference line by fixed positive constants. Hence this term is \(o(w w'W/(K^2\Delta))\), since the previous bound is \(O((w w'/K^2)(H/(\Delta\ell^2)+X^{-1/6}/\ell+(H/\Delta)^2/\ell+1/(K\ell)))\), where \(\ell\asymp X^{-1/16}\).

In a term with exactly one skinny factor \(U\) or \(P\), fix one of its actual harmonics. The opposing rejected fine squares in that fixed column form one contiguous interval of rows, since rejection is exactly the condition that the closure have \(\min|x-r_* y|<C_0\ell\). The intersection's two ends are away from match by \(\gg\ell\). In fact the normalized counterpart of each of the four skinny sets is a fixed positive distance inside the opposite critical band, by the constants \(1114,\ 1114 q/q'\), and the matched value near 1080. Thus no original band endpoint truncates that small column interval. This argument applies also to a fixed right harmonic. Sum the complete \(F\) slice using the canonical interval boundary for the full progression and the neutral subtraction. Its boundary amplitude is \(O(w'/K)\) and the variation after smooth replacement is \(O(w'/KX)\), with \(O(w'X^{-1/6}/K+w'/K^2)\) exact-prefix and Abel errors. The signed skinny amplitude sums absolutely to \(O(w/K)\) across its \(O(q)\) literal labels and genuine lifts. Each pair with an opposing boundary has derivative bounded below by \(c\ell/H\) throughout \(J\), for the two actual times. Integration by parts (and the two independent one-variable means for centering) gives the bound
\[
 O\!\left(\frac{w w'}{K^2}
  \left[\frac{H}{\Delta\ell}+X^{-1/6}+K^{-1}+(H/\Delta)^2\right]\right).
\]
It is \(o(w w'W/(K^2\Delta))\). There is no cost for the total number of rejected leaves in this slice calculation. A skinny-by-skinny pair involving at least one quotient index is completely outside the rejected strip, by the same separated constants. This proves the other terms are negligible or zero with their actual masks.

## Stationary calculation for the complete double deletion

For each genuine marked \(h\) in either narrow band put
\[
 \psi_h(Z)=\frac{h}{Eq\sqrt A}\sqrt{Z-a_0}.
\]
The slope at \(Z_*\) agrees with \(\mu/H\) to \(O(1/X)\), because the band contains \(O(q)\) consecutive indices about \(h_*\). Both actual times differ in the comparison by \(O(1/X)\) as well. Consequently every pair in \(\mathcal H\times\mathcal H'\) lies in the rejected leaves for **all** four time choices. The formal row pair is macroscopic but exactly in the moving derivative-match region. This permits combining the two actual time signs on each side, with no partial leaf omitted.

On \(J\), the exact sharp signed time coefficient for each \(h\) equals
\[
 \frac{w}{2\pi i h} C_h\, (e(-\mu)-1)\,
          e\big(-(\psi_h(Z)-\psi_h(Z_*))\big)
 +O\!\left(\frac{w}{qK} X^{-1/8}\right).
\]
This uses the exact geometric-prefix formula with \(|M_i-f_i|\le1\) on both physical cuts. The integer prefix and denominator errors are \(O(X^{-1/6})\) relative to a single lift, the time-difference amplitude error is \(O(\Delta/X+H/X+1/K)\), and the number of lifts is bounded. Thus the summed endpoint error is \(O((w/K)X^{-1/8})\) without requiring a lower bound on each \(C_h\). The two independent means, by a single nonstationary phase on each side and the same error, contribute \(o(w w'W/(K^2\Delta))\).

The common matched second derivative of \(-\psi_h+\widetilde\psi_{h'}\), where the tilde denotes the partner phase, is
\[
 \Gamma=\frac{\mu}{2H}
      \left(\frac{1}{Z_*-a_0}-\frac{1}{Z_*-a'_0}\right).
\]
It is negative and \(|\Gamma|\asymp W^{-2}\). Each actual phase uses its own curvature \(\Gamma(1+O(1/K))\). At the center the phase is zero after the subtraction in the temporal exponent, and its derivative is \(O(1/X)\). Integrate within \(W X^{1/200}\) of the midpoint by a quadratic expansion; the cubic bound is \(O(X^{-1/6+3/200})\) there, and the derivative mismatch contributes \(O(X^{-1/6+1/200})\). Monotone-first-derivative tails contribute \(O(WX^{-1/200})\) before dividing by \(\Delta\). Thus the uniform normalized integral for every such pair is \(e(\operatorname{sgn}\Gamma/8)/(\Delta\sqrt{|\Gamma|})+o(W/\Delta)\). The absolute sums of the amplitude coefficients of the two complete narrow intervals are \(O(w/K)\) and \(O(w'/K)\). Summing these pair integrals proves (1), with the complex sums \(B_1,B_2\) evaluated jointly over their actual marks. The coefficient is a full signed remainder from the crossing, rather than a retained single mode. Subtracting an earlier matched harmonic \(S\) chosen just outside the two bands changes only a smaller term by the \(q q'\) comparison.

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


def choose_pair(phase):
    j_true = {73:370,181:100}[phase]
    stride = E*Q1*Q2
    target = V**16//(1114*Q1)
    d = target-(target-1) % stride
    base,period = 659,E
    for mod,right_side in ((659,None),(Q1,False),(Q2,True)):
        if right_side is None:
            root = 1
        else:
            root = next(k for k in range(1,mod)
                        if (2*k-659) % mod and norm(2*k-659 if right_side else k,j_true) % mod == 0)
        base,period = crt(base,period,root,mod),period*mod
    n = base+period*((V**48//(100*d)-base)//period)
    np = 2*n-659
    Q,Qp = d*n,d*np
    assert gcd(Q,Qp) == d and Qp-Q > V**46
    assert gcd(Q*Qp,Q1*Q2) == 1 and d < V**16
    assert norm(Q,j_true) % Q1 == norm(Qp,j_true) % Q2 == 0
    return (Q,Qp,d,n,np,j_true)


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


def cases(phase):
    Q,Qp,d,n,np,j_true = choose_pair(phase)
    A,a0,marks,jstar,first = row_data(phase,Q,Q1,j_true)
    Ap,a0p,marksp,jstarp,firstp = row_data(phase,Qp,Q2,j_true)
    assert F(19,1000) < abs(2*jstar-round(2*jstar)) < F(21,1000)
    assert F(X,1900) < a0p-a0 < F(X,1500)

    # Exact original critical frequency intervals, then optional bands.
    lo,hi = ceil(F(1000*Q1*Q,V**16)),floor(F(1120*Q1*Q,V**16))
    lop,hip = ceil(F(1000*Q2*Qp,V**16)),floor(F(1120*Q2*Qp,V**16))
    assert lo <= n <= hi < 2*n and lop <= np <= hip < 2*np
    assert n % Q1 and np % Q2 and Q//d == n and Qp//d == np
    c,cp = FIXTURE_LENGTHS[phase]
    assert lo < first < first+c < hi and lop < firstp < firstp+cp < hip
    assert not first <= n < first+c and not firstp <= np < firstp+cp
    assert c > Q1 and cp > Q2
    assert max(F(c*V**48,Q),F(cp*V**48,Qp)) < V**7
    C,E1 = normalized_band_value(Q1,marks,jstar,first,c)
    Cp,E2 = normalized_band_value(Q2,marksp,jstarp,firstp,cp)
    phase_factor = cis(F(-1,8))
    product = cmul(phase_factor,cmul(C,(Cp[0],-Cp[1])))
    v1,v2 = sum(map(abs,C)),sum(map(abs,Cp))
    error = E1*(v2+E2)+v1*E2+ERR*v1*v2
    if phase == 73:
        assert product[0]-error > 1
    else:
        assert product[0]+error < -40

    xlo,xhi = F(1000*Q,V**48),F(1120*Q,V**48)
    ylo,yhi = F(1000*Qp,V**48),F(1120*Qp,V**48)
    Xh = (F(first,Q1*K),F(first+c-1,Q1*K))
    Yh = (F(firstp,Q2*K),F(firstp+cp-1,Q2*K))
    Xp,Yp = F(n,Q1*K),F(np,Q2*K)
    early,late = CENTER-F(DELTA,2),CENTER+F(DELTA,2)
    for i in (0,1):
        for ip in (0,1):
            tau,taup = a0-i*H,a0p-ip*H
            def r2(z):
                return F(A*(z-tau),Ap*(z-taup))
            r,r0,r1 = r2(CENTER),r2(early),r2(late)
            assert min(r,r0,r1) > F(1,16)
            assert max(2*abs(r0-r),2*abs(r1-r),F(DELTA)*abs(taup-tau)/X**2) < LAMBDA
            for x in Xh+(Xp,):
                assert ge_linear(x,ylo,F(1,1000),r) and le_linear(x,yhi,-F(1,1000),r)
            for y in Yh+(Yp,):
                assert le_linear(xlo,y,-F(1,1000),r) and ge_linear(xhi,y,F(1,1000),r)
            for x in Xh:
                for y in Yh:
                    assert match_pair(x,y,r,LAMBDA/10)
            for x,y in [(Xp,Yp)]+[(Xp,v) for v in Yh]+[(u,Yp) for u in Xh]:
                assert not match_pair(x,y,r,F(1,1000))
            for x in (xlo,xhi):
                for y in (ylo,yhi):
                    assert not match_pair(x,y,r,F(1,10000))


assert F(1,6)-F(2,16) == F(1,24)
assert F(3,2*176) < F(1,12)
assert F(7,96)+F(1,352)+F(1,1000) < F(1,12)
for phase in (73,181):
    cases(phase)
    sign = "positive" if phase == 73 else "negative"
    print(f"phase {phase}: both active quotient modes and a {sign} real crossed-band coefficient")
print("PASS: whole narrow bands, all original marks and all four rejected time masks")
~~~

The replay uses exact integer and rational comparisons. Complex exponential values are enclosed by the stated Taylor error and exact geometric denominators. The fixed interval lengths are fixture data whose certified signs are checked independently. The analytic stationary integrals, tail errors and independent-start centering are proved above.

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: both active quotient modes and a positive real crossed-band coefficient
phase 181: both active quotient modes and a negative real crossed-band coefficient
PASS: whole narrow bands, all original marks and all four rejected time masks
~~~
