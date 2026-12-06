# Physical top-norm bands in the critical gap-24 covariance

Fix either original phase \(\alpha=73,181\bmod216\) separately. Take \(m=3\bmod5\), the true high-top primitive chart \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and \(Qw-uz=6\). Set \(a_0=A+36/A-12\), \(H=CX^{2/3}\), \(L=1+\log X\), \(G=\log\log X\), and \(J=[U,V]\subset[X/3,X]\) of length \(\Delta\ge GX^{17/20}\). The actual norm and its companion are
\[
 m=(Q-w)^2+(u+z)^2,\qquad m+24=(Q+w)^2+(u-z)^2.
\]
Keep each split anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), on its actual hit \(q\mid m(m+24)\). Each label carries its complete original signed Brun evaluation \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\). The complete evaluated coefficient is positive and is \(O((1+\log L)/L)\). The two actual time atoms give the exact indicator \({\bf1}_{[m-H,m)}(Z){\bf1}_{[a_0+H,\infty)}(Z)\). The latter cut is automatic in this chart for large \(X\).

Write \(F_i,\Lambda_i,R_i=F_i-\Lambda_i\) for the sharp mass, continuous main mass and residual of label \(i=((Q,u),q)\). The covariances below are normalized by the physical \(\Delta\); independent-start centering means subtracting \(\mathbb E_J R_i\,\mathbb E_J R_j\). Write \(F_3=\sum_i F_i\), \(\Lambda=\sum_i\Lambda_i\), \(\mu=\mathbb E_J F_3\), \(V_3=\operatorname{Var}_J(F_3)\).

**Results.** For every real top-norm offset center and every fixed \(0<\rho<1/9\), pairs in a band of width \(H X^{1/9-\rho}\) have absolute residual covariance sum \(o(\mu^2)\). This estimate covers the full physical residuals of those rows, including distinct pivots separated by order \(\sqrt X\). On short start intervals of length at most \(X^{7/8}\), all rows with two possible determinant hits have total covariance cost \(o(\mu^2)\), including their pairing with every other row. The remaining covariance at the strict \(103/112\) threshold reduces to one explicit positive weighted overlap test with one physical candidate per row. The estimate for that remaining overlap is open here. The zero-centered band includes a new row class. The previously tested alternating and coherent runs had \(u=Q-3\) on both sides and distinct fixed pivot centers on the \(\sqrt X\) scale, giving macroscopic top-norm separation.

## Pinned inputs

The [native first-mass and covariance reductions](../a303656-gap24-native-f3-variance/PROOF.md) give \(\mu\asymp H/L^2\) and \(\mathbb E_J(F_3+\Lambda)\ll\mu\). Their first-mass error on any interval of norm values is \(O_\epsilon(X^{5/6+\epsilon})\) per anchor. After integration over starts this gives \(\operatorname{Cov}_J(\Lambda,\sum_i R_i)=o(\mu^2)\), since \(5/6+b<17/20\), and gives \(\operatorname{Var}_J(\Lambda)\le(9/112+o(1))\mu^2\). It also gives negligible equal-anchor and nearby-pivot sectors in the sharp second product and in the absolute sum of residual covariances. More precisely, for equal anchors the sharp bound is \(O(H^2/(X^b L^3))\); for \(|Q-Q'|\le X^{1/6-\delta_{\rm p}}\) it is \(O(HX^{2/3-\delta_{\rm p}}(1+\log L)/L^3)\), where \(0<\delta_{\rm p}<1/6\) is fixed. These bounds apply to the counts indexed by primitive tops as well, by applying the positive envelopes before grouping by pivot. Each \(\Lambda_i\) is nonnegative, is \(O(w_qH/(qX))\), and has derivative \(\ll\Lambda_i/X\) on \(J\). The fixed-rank survivor estimate gives \(O(H/q)\) unweighted hits at each real start for one anchor, so \(\sup_Z F_3(Z)\ll H(1+\log L)/L^2\) by \(\sum_q 1/q\ll1/L\). [Original optional coefficient](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd) · [Short survivor estimate](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4) · [Second-moment inputs](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3)

## 1. A physical partner bound for every start

A rectangular inverse-box bound used below is as follows. For \(xy=c\bmod n\) with \(c\) a unit and real intervals of side lengths \(D_1,D_2\) between \(1\) and \(n-1\), the count is
\[
 O_\epsilon\left(n^\epsilon(1+(D_1D_2)^{2/3}n^{-1/3})\right)
 \quad\text{if }D_1^2\le nD_2,\ D_2^2\le nD_1 .
 \tag{1}
\]
Indeed translate both intervals, so the equation becomes \(xy+Bx+Cy=D\bmod n\). Partition the residue square of \((kB,kC)\) into \(M_1\) by \(M_2\) cells for \(M_1=\lceil(nD_1/D_2^2)^{1/3}\rceil,\ M_2=\lceil(nD_2/D_1^2)^{1/3}\rceil\). Among \(M_1M_2+1\) consecutive \(k\) two lie in the same cell. Their positive difference \(t\le M_1M_2\) gives signed lifts \(B_0,C_0\) with magnitudes at most \(n/M_1,n/M_2\). The integer \(txy+B_0x+C_0y\) then varies in one residue class over length \(O(n^{2/3}(D_1D_2)^{2/3})\). At each level \(\ell\), factor \((tx+C_0)(ty+B_0)=t\ell+B_0C_0\). The nonzero right sides have \(O_\epsilon(n^\epsilon)\) divisors. If the product is zero, one coordinate is fixed, and its untranslated coordinate is a unit, fixing the other coordinate modulo \(n\). This proves (1) including composite \(n\). Constants in side lengths and cuts only alter the bound by fixed factors. [Earlier inverse box in a spectral slice](../a303656-gap24-moving-strip-offset-slices/PROOF.md)

Fix **any** real start \(Z\in[X/3,X]\) and any real interval of top norms of length \(HT\), \(T\ge1\). Divide it into \(O(T)\) cells of width \(H\). Use the time edges \(Y=Z,Z+H\). The more efficient coordinate in this band is the companion bottom \(w\). The two edges are
\[
 w^\pm(Y,A;Q,u)=6Q/A\ \pm u\sqrt{(Y-a_0)/A}.
 \tag{2a}
\]
Fix \(u\). Over one \(A\)-cell it allows \(O(X^{1/6})\) consecutive \(Q\). Over that cell and between the two real time cuts the total motion of each edge in (2a) is \(O(uX^{-1/3}+X^{-1/2})\), by the square-root derivative and \(6Q/A=O(X^{-1/2})\). Use closed covers to majorize the count. The determinant says \(Qw=6\bmod u\); the native residue \(u\equiv656\bmod1080\) means \(u\) is even and \(3\nmid u\). Thus \(w\) is even, and
\[
                Q(w/2)=3\bmod (u/2)
 \tag{2b}
\]
is a unit inverse. At fixed \(Q,u\) the physical \(w\)'s change by steps of \(u\), so at most one address can occupy each of the two covers for large \(X\).

For \(u\le X^{1/3}\) count the \(O(X^{1/6})\) possible \(Q\) trivially, giving \(O(X^{1/2})\) in the cell. For larger \(u\), apply (1) with sides \(O(X^{1/6})\), \(O(uX^{-1/3})\) and modulus \(u/2\). The side inequalities hold up to fixed constants, so the count per \(u\) is \(O_\epsilon(X^\epsilon(1+u^{1/3}X^{-1/9}))\). Sum \(u\ll\sqrt X\). The total number of possible bottoms is \(O_\epsilon(TX^{5/9+\epsilon})\). Using the \(w\)-inverse with fixed \(u\) is essential here: a split at small \(u\) with the \(z\)-inverse at fixed \(Q\) only yields \(X^{3/5+\epsilon}\) per \(A\)-cell. The modulus \(u/2\) in the native test is composite since \(u/2\equiv328\bmod540\).

Every such bottom supports at most \(O_b(1)\) original labels, since their distinct anchors divide \(m(m+24)=O(X^2)\). The sharp partner mass in the band is therefore \(O_\epsilon(TX^{5/9+\epsilon}(1+\log L)/L)\). The continuous partner mass is \(O_\epsilon(TH^2 X^{-1+\epsilon}(1+\log L)/L^2)\). For this use \(O_\epsilon(HTX^\epsilon)\) tops, by the elementary sum-of-two-squares divisor bound on each integer \(A\), and sum its native density over the anchors. Take \(G_i=F_i+\Lambda_i\). For each fixed first label and the chosen offset band, \(\sum_j G_j(Z)\) satisfies the sum of these two pointwise bounds, uniformly in the first label and all \(Z\). Apply it both to \(E(G_iG_j)\) and to \(E G_i\,E G_j\), and use \(\sum_i E G_i\ll\mu\). In particular for any real \(s\) and **any subset of the physical label pairs** with \(|A'-A-s|\le HT\),
\[
 \sum_{(i,j)}|\operatorname{Cov}_J(R_i,R_j)|
 \ll_\epsilon \mu^2 T X^{-1/9+\epsilon} L(1+\log L).
 \tag{3}
\]
The same bound pays the sharp second product in this band. For \(T\le X^{1/9-\rho}\) take \(\epsilon<\rho\). This is a direct power saving on a whole class at the critical covariance scale, uniform over \(J\) in the pinned range. The bound is for subsets of labelled physical row pairs after both endpoint contributions have been combined.

## 2. Remove the rows with two possible determinant bottoms

Assume for now \(\Delta\le X^{7/8}\), put \(\nu=\Delta/X\) and \(Z_*=(U+V)/2\). Up to integer translation a row uses \(x=z/Q+6u/(AQ)\bmod1\), and its possible norms are \(m(j)=a_0+A(x+j)^2\) for integral \(j\). Over \(J+[0,H]\) the variation of each real signed square-root projection is \(O(\nu)\), hence there is at most one candidate for each sign. Drop the phase and prime gates only for the upper bound on the number of rows with a candidate on both signs. Such a pair of candidates implies
\[
 \|2x\|\ll\nu,\qquad
 \left\|\,2\sqrt{(Z_*-a_0)/A}\,\right\|\ll\nu .
 \tag{4}
\]
Indeed \(x+j_+\) and \(x+j_-\) lie within \(O(\nu)\) of opposite signed values. Their sum and difference give the two constraints. In the second constraint the positive function of \(A\) is bounded above and below by absolute constants on the chart and has derivative of negative sign and magnitude \(\asymp 1/X\). So it restricts \(A\) to \(O(1)\) intervals of width \(O(\Delta)\). In the coordinate (2a) the same projection is \(x=w/u-6Q/(Au)\bmod1\). The first constraint of (4) restricts \(w\) to \(O(1)\) intervals near \(0\) or \(u/2\bmod u\) of width \(O(1+u\nu)\), since \(Q/A=O(X^{-1/2})\).

For \(u\ge\sqrt{X\nu}\), each fixed \(u\) in an \(A\)-interval gives a box for (2b) of sides \(O(\sqrt X\nu)\) and \(O(u\nu)\) with modulus \(u/2\). Its side inequalities hold up to fixed constants and the bound per \(u\) is \(O_\epsilon(X^\epsilon(1+X^{1/3}u^{1/3}\nu^{4/3}))\). Summing \(u\ll\sqrt X\) gives \(O_\epsilon(X^{1+\epsilon}\nu^{4/3})\), since the term \(O_\epsilon(X^{1/2+\epsilon})\) is smaller here. For \(u<\sqrt{X\nu}\), simply bound the number of \(Q\) by \(O(1+\sqrt X\nu)\), for a total \(O(X\nu^{3/2})\) in the stated range. The row count is thus \(O_\epsilon(\Delta\nu^{1/3}X^\epsilon)\).

For all these rows together, sharp mass integrated over the original \(J\), then divided by \(\Delta\), is \(O_\epsilon(H\nu^{1/3}X^\epsilon(1+\log L)/L)\). Each of at most two bottoms supports \(O_b(1)\) labels, for time of length at most \(H\). The total continuous mass is \(O_\epsilon(H\nu^{1/3}X^\epsilon(1+\log L)/L^2)\) by the native density bound at one top. Pairing both with the pointwise \(F_3+\Lambda\) bound shows that **all** sharp second products or absolute residual covariances touching these rows cost
\[
 O_\epsilon\!\left(\mu^2\nu^{1/3}X^\epsilon L(1+\log L)^2\right)
     =o(\mu^2)\qquad(\epsilon<1/24).
 \tag{5}
\]
This argument includes pairs of different rows and independent-start centering. Rows with no candidate contribute zero sharp mass. Their residuals equal minus the continuous profiles; by the derivative bound, their centered sum is \(O(\nu\mu)\) in absolute value. The same estimate with \(\sum_i|\Lambda_i(Z)-\mathbb E\Lambda_i|\) proves negligible covariance even against arbitrary physical row subsets on the other side.

## 3. The remaining comparison

On these short \(J\), form the one-candidate row list with true phase, norm and anchor tests. For a row with a bottom \(m_i\), let \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). Define \(\mathcal P_{\rm far}\) by summing
\[
            w_iw_j\,\frac{|I_i\cap I_j|}{\Delta}
 \tag{6}
\]
over **ordered** pairs of surviving labels with \(q_i\ne q_j\), \(|Q_i-Q_j|>X^{1/6-\delta_{\rm p}}\), and \(|A_i-A_j|>HT\). For example, take \(T=X^{1/18}\). This uses both physical cuts and all original anchor multiplicities. The count includes all quotient periods and their joint marks. By the pinned equal-anchor and nearby-pivot estimates and (3), (5),
\[
 V_3=\mathcal P_{\rm far}-\mu^2+o(\mu^2),\qquad
 \mathcal C_{\rm far}=\mathcal P_{\rm far}-\mu^2-\operatorname{Var}_J\Lambda+o(\mu^2)
 \tag{7}
\]
where \(\mathcal C_{\rm far}\) is the full centered residual covariance over that same pair set. The second identity follows by expanding \(\operatorname{Var}(F_3)\) and using the pinned smooth-residual cross bound, then removing the proved row classes. The first uses the independent-start mean of the **whole** original \(F_3\), as the centering term.

On short \(J\) the derivative estimate also gives \(\operatorname{Var}_J\Lambda=O(\nu^2\mu^2)\). Thus a strict residual bound at \((103/112)\mu^2\) is equivalent, allowing a fixed positive margin and the displayed \(o(\mu^2)\), to \(\mathcal P_{\rm far}<(215/112)\mu^2\) with a fixed margin. The weaker \(\mathcal P_{\rm far}<(2-\delta)\mu^2\) with fixed \(\delta>0\) already gives \(V_3<(1-\delta/2)\mu^2\) here. The actual averaged sign test is \(S_h-4S_m=4(\mu^2-V_3)+V_0+V_1+o(\mu^2)\). [Threshold and signed residue-zero comparison](../a303656-gap24-alternating-native-runs/PROOF.md#what-remains-at-the-critical-boolean-stage) · [Exact overlap reduction](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md)

For a longer \(J\), partition it into equal real subintervals \(J_j\) of length between \(X^{7/8}/2\) and \(X^{7/8}\), with exact weights \(p_j=|J_j|/\Delta\). Let \(\mu_j=\mathbb E_{J_j}F_3\). First-mass control on every subinterval gives \(\mu_j=\mathbb E_{J_j}\Lambda+o(\mu)\) uniformly. The law of total variance and the derivative bound on these subintervals imply
\[
 V_3(J)=\operatorname{Var}_J\Lambda+\sum_j p_j\bigl(\mathcal P_{\rm far}(J_j)-\mu_j^2\bigr)+o(\mu^2).
\]
Uniform errors remain \(o(\mu^2)\) after averaging with the \(p_j\). Hence for the older \(103/112\) residual target on long \(J\), the required comparison is on the weighted difference in this display against the full \(\mu^2\). A direct cover of the whole \(O(X)\) offset interval by bands of width \(HT\) would charge \(O_\epsilon(\mu^2 X^{2/9+\epsilon}L(1+\log L))\) from (3), since the factor \(T\) cancels the inverse band width. This fails to pay the threshold. A new estimate on (6) or the weighted difference is needed. The measured quantity here is a start-averaged covariance of the actual native \(F_3\) pool. A pointwise Boolean lower bound is a separate question.

## Exact offline controls

Run the embedded Python block using a standard-library Python 3. The close-norm fixture has two true labelled hits with macroscopic pivot separation, positive centered overlap and \(A'-A<H/100\). Each row has only one marked candidate on the tested start interval. A second native partner beyond the overlap edge has strictly negative centered sharp covariance, with positive hit weight. Endpoint controls remove a hit at its excluded atom and keep it at its included atom. A second fixture exhibits two signed determinant projections on one row with actual marked hits in the same real start window. Both fixtures are run independently in both phases with the complete optional polynomial. The proof supplies the growing-family estimates. The replay checks the finite native arithmetic.

~~~python
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
X, H = V**96, V**64
Q1, Q2 = 29, 37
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

def disk_count(row, j, y):
    Q, u, z0, w0 = row
    z, w = z0+j*Q, w0+j*u
    a = Q*Q+u*u
    a0 = a+F(36,a)-12
    return int(F((Q*z+u*w)**2,a) <= y-a0)


def ray(row_id, u):
    return (1+540*row_id)*u+3,u,2+1080*row_id,2


def norm(row, j):
    Q,u,z0,w0 = row
    return (Q-w0-j*u)**2+(u+z0+j*Q)**2


def hit(row, j, q):
    m = norm(row,j)
    return m*(m+24) % q == 0


def make_row(ray_id, j, q, other, target, keep_other=None):
    candidate = next(t for t in range(q) if ray(ray_id,t)[0] % q
                     and hit(ray(ray_id,t),j,q))
    base = crt(656,1080,candidate,q)
    if keep_other is None:
        digit = next(t for t in range(other) if ray(ray_id,t)[0] % other
                     and not hit(ray(ray_id,t),j,other))
    else:
        digit = next(t for t in range(other) if ray(ray_id,t)[0] % other
                     and hit(ray(ray_id,t),keep_other,other))
    modulus = 1080*q*other
    base = crt(base,1080*q,digit,other)
    if abs(j) and norm(ray(ray_id,base+modulus),j) > norm(ray(ray_id,base),j):
        u = last_below(base,modulus,lambda v: norm(ray(ray_id,v),j),target)
    else:
        raise AssertionError("unexpected ray")
    return ray(ray_id,u)


def check_address(row, j, phase, q):
    Q,u,z0,w0 = row
    z,w = z0+j*Q,w0+j*u
    a = Q*Q+u*u
    m = norm(row,j)
    a0 = a+F(36,a)-12
    assert 0 < u < Q and gcd(u,Q) == 1 and (Q % 1080,u % 1080) == (659,656)
    assert F(X,10**6) <= a <= F(X,1000)
    assert Q*w-u*z == 6 and (Q+w)**2+(u-z)**2 == m+24
    assert u % 2 == w % 2 == 0 and gcd(3,u//2) == 1
    assert (Q*(w//2)-3) % (u//2) == 0
    assert not any((Q*(w//2+k)-3) % (u//2) == 0 for k in (-2,-1,1,2))
    assert (m % 216,m % 5) == (phase,3) and hit(row,j,q)
    assert m == a0+F((Q*z+u*w)**2,a)
    assert disk_count(row,j,m)-disk_count(row,j,m-H) == 1
    assert disk_count(row,j,m+H)-disk_count(row,j,m) == 0
    assert disk_count(row,j,m-1)-disk_count(row,j,m-H-1) == 0
    wq = optional_weight(Q,u,q)
    assert wq > 0
    return a,m,Q*z+u*w,wq


def physical_list(row, j_bound, q, phase, lo, hi):
    Q,u,z0,w0 = row
    assert -(Q*Q+u*u) < Q*z0+u*w0 < Q*Q+u*u
    # Monotonicity on the two outside rays certifies exhaustive enumeration.
    assert norm(row,-j_bound) > hi and norm(row,j_bound) > hi
    return [j for j in range(-j_bound+1,j_bound)
            if lo <= norm(row,j) <= hi
            and (norm(row,j) % 216,norm(row,j) % 5) == (phase,3)
            and hit(row,j,q)]


def centered_overlap(m1,m2,w1,w2,lo,hi):
    left1,right1 = max(lo,m1-H),min(hi,m1)
    left2,right2 = max(lo,m2-H),min(hi,m2)
    d = hi-lo
    n1,n2 = max(0,right1-left1),max(0,right2-left2)
    intersection = max(0,min(right1,right2)-max(left1,left2))
    return w1*w2*(F(intersection,d)-F(n1*n2,d*d))


def distinct_close(phase):
    j = {73:370,181:100}[phase]
    q,qp = {73:(37,29),181:(29,37)}[phase]
    row = make_row(0,j,q,qp,X//2)
    a,m,p,w = check_address(row,j,phase,q)
    other = make_row(1,j,qp,q,m+H//3)
    aa,nn,pp,ww = check_address(other,j,phase,qp)
    lo,hi = F(m)-F(V**84,2),F(m)+F(V**84,2)
    assert X//3 < lo < hi < X and lo < m-H < nn-H < m < nn < hi
    assert H//4 < nn-m < H//2 and 0 < aa-a < H//100
    assert (other[0]-row[0])**2 > X//10**8
    assert p>0 and pp>0 and not hit(row,j,qp) and not hit(other,j,q)
    assert physical_list(row,j+2,q,phase,lo,hi+H) == [j]
    assert physical_list(other,j+2,qp,phase,lo,hi+H) == [j]
    value = centered_overlap(m,nn,w,ww,lo,hi)
    assert value == w*ww*(F(H-(nn-m),hi-lo)-F(H*H,(hi-lo)**2)) > 0
    # Move the second native row beyond overlap, keeping its true anchor.
    far_row = make_row(1,j,qp,q,m+H+H//4)
    far_a,far,pfar,wfar = check_address(far_row,j,phase,qp)
    assert H < far-m < 2*H and 0 < far_a-a < H//100
    assert physical_list(far_row,j+2,qp,phase,lo,hi+H) == [j]
    assert pfar > 0 and centered_overlap(m,far,w,wfar,lo,hi) == -w*wfar*F(H*H,(hi-lo)**2) < 0
    # Literal activity at all four physical boundaries.
    for r,n in ((row,m),(other,nn)):
        assert disk_count(r,j,n)-disk_count(r,j,n-H) == 1
        assert disk_count(r,j,n+H)-disk_count(r,j,n) == 0


def two_directions(phase):
    j = {73:270,181:540}[phase]
    q,qp = 29,37
    row = make_row(0,j,q,qp,X//2,keep_other=-j)
    a,m,p,w = check_address(row,j,phase,q)
    aa,nn,pp,ww = check_address(row,-j,phase,qp)
    lo,hi = F(m)-F(V**84,2),F(m)+F(V**84,2)
    assert X//3 < lo < hi < X and lo < nn-H < m-H < nn < m < hi
    assert a == aa and p>0>pp and 0 < m-nn == 8*j*(row[0]+row[1]) < H//100
    assert set(physical_list(row,j+2,q,phase,lo,hi+H)
               +physical_list(row,j+2,qp,phase,lo,hi+H)) == {-j,j}
    assert centered_overlap(m,nn,w,ww,lo,hi) > 0


for phase in (73,181):
    distinct_close(phase)
    two_directions(phase)
    print(f"phase {phase}: distinct-pivot close-norm pairs, full Brun weights, "
          "two determinant directions, sharp atoms and exact centering passed")

assert F(5,6)+F(1,87) < F(17,20)
assert F(7,8)-1 == -F(1,8)
assert F(1,3)+F(1,6) == F(1,2)
assert F(1,2)*F(4,3)-F(1,9) == F(5,9)
assert F(2,3)-F(5,9) == F(1,9)
assert F(1,8)/3 == F(1,24)
assert 1+F(103,112)==F(215,112)<2
print("PASS: physical covariance scale and strict overlap threshold")
~~~

To extract and run the block from a clean directory, pass the absolute path to this file.
~~~sh
awk '/^~~~python$/{in_code=1;next} /^~~~$/{if(in_code)exit} in_code' /absolute/path/PROOF.md | python3 -B -
~~~

Expected output.
~~~text
phase 73: distinct-pivot close-norm pairs, full Brun weights, two determinant directions, sharp atoms and exact centering passed
phase 181: distinct-pivot close-norm pairs, full Brun weights, two determinant directions, sharp atoms and exact centering passed
PASS: physical covariance scale and strict overlap threshold
~~~
