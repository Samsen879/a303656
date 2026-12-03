# Same-start square means for native private split characters

Use either original phase \(73,181\bmod216\) separately, \(m=3\bmod5\), and the primitive high-top chart \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), \(Qw-uz=6\). The marked leg \(v\) is the actual \(v_0=(Q-w,u+z)\) or \(v_{24}=(Q+w,u-z)\) on which its own split anchor divides the squared norm. Take distinct private anchors \(q,p\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), each missing both norms of the other address. Use the actual nonzero marked leg modulo its own prime and keep either split orientation separately in each branch. The old individual pivot masks may be imposed. The original hit coefficient is \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\), with all optional factors. Put \(L=1+\log X\), \(H=CX^{2/3}\), \(J=[U,V]\subset[X/3,X]\), and \(\Delta=V-U\ge(\log\log X)X^{17/20}\). A label is active on
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad
 a_{0,i}=A_i+36/A_i-12 .
\]
This keeps the included lower and excluded upper start atoms. The pinned native quantities satisfy \(\mu=\mathbb E_JF_3\asymp H/L^2\), \(0<w_i\ll(1+\log L)/L\). [Native first mass](../a303656-gap24-native-f3-variance/PROOF.md)

**Results.** Fix an arbitrary family of characters \(\chi_q\) at the first anchors, for example all Legendre characters. For each second prime \(p\) and fixed \(0<\rho<1\), all but \(O(p^\rho)\) choices of nonprincipal \(\psi_p\) simultaneously pay the sum over the first anchors of the same-start character terms, with their independent products subtracted if desired. For a choice of such a character at each second prime, the resulting error is
\[
 O\bigl(\mu^2 X^{-b\rho}L(1+\log L)^2\bigr).
 \tag{1}
\]
The good choices are common to the actual first anchors and branches for the fixed real \(J\). Summing the two phase budgets before applying Markov also gives a choice common to both original phases. This is a second moment at the real native starts, against the actual weights. A prescribed Legendre character at the second prime can lie in the exceptional set. An explicit four-row native control below has a same-start covariance of its natural overlap order for the fixed Legendre pair, while its independent product is strictly smaller on those same starts.

## 1. The private-anchor side split and time second moment

Fix the two primes, norm branches, and own isotropic orientations. Let \(\omega_q^2=-1\bmod q\), \(\omega_p^2=-1\bmod p\); write the own vectors modulo their respective primes as \(v_i=x_i(1,\varepsilon_q\omega_q)\), \(v_j=x_j(1,\varepsilon_p\omega_p)\), with \(x_i,x_j\ne0\). Their opposite-prime coordinates are
\[
 y_p(i)=v_{i,1}+\varepsilon_p\omega_p v_{i,2}\bmod p,\qquad
 y_q(j)=v_{j,1}+\varepsilon_q\omega_q v_{j,2}\bmod q .
\]
Privacy makes the vectors nonisotropic there, so both of these coordinates are nonzero. For the actual pair,
\[
 d_q=\det(v_i,v_j)\equiv-\varepsilon_q\omega_q x_i y_q(j)\pmod q,\qquad
 d_p=\det(v_i,v_j)\equiv\varepsilon_p\omega_p y_p(i)x_j\pmod p.
\]
Consequently its character product is a unit constant times the product of the two row factors
\[
 S_q^\psi(Z)=\sum_i w_i\chi_q(x_i)\psi(y_p(i)){\bf1}_{I_i}(Z),\qquad
 S_p^\psi(Z)=\sum_j w_j\chi_q(y_q(j))\psi(x_j){\bf1}_{I_j}(Z).
 \tag{2}
\]
The masks in these arrays belong to the individual sides after fixing \(q,p\), including privacy, branch, orientation and the coprime-pivot restrictions if imposed. The unit constant is \(\chi_q(-\varepsilon_q\omega_q)\psi(\varepsilon_p\omega_p)\). Exact factorization with the indicated signs is checked in the replay. [Split-character factorization](https://github.com/Samsen879/a303656/pull/3288)

Put \(W=1+\log L\). For every physical real \(Z\) in the stated start range,
\[
 \begin{aligned}
 \frac1{p-2}\sum_{\psi\ne1}|S_q^\psi(Z)|^2
      &\ll \frac{H^2W^2}{q^2 p L},\\
 \frac1{p-2}\sum_{\psi\ne1}|S_p^\psi(Z)|^2
      &\ll \frac{H^2W^2}{p^3 L}.
 \end{aligned}
 \tag{3}
\]
In fact \(\chi_q(x_i),\chi_q(y_q(j))\) in this conclusion can be arbitrary fixed factors of modulus at most one on the native rows, provided they are independent of the character \(\psi\) being summed.

For the source, group the **actual** signed row weights at \(Z\) by \(t=y_p(i)\). Orthogonality over all \(p-1\) characters gives exactly the sum of squared magnitudes of these grouped coefficients. Dropping the principal summand and dividing by \(p-2\) costs at most a fixed factor. It remains to bound each group after Cauchy–Schwarz over distinct represented vectors. For fixed \(t\), the actual source marked vectors satisfy the chosen isotropic line modulo \(q\) and the fixed linear coordinate modulo \(p\), hence occupy at most \((q-1)p\) classes modulo \(qp\). In each class their true annulus \(Z+\delta<|v|^2\le Z+H+\delta\) contains
\[
 O\bigl(H/(qp)^2+\sqrt X/(qp)+1\bigr)=O(H/(qp)^2)
\]
distinct vectors, by enclosing the residue lattice in squares of side \(qp\); \(2b<1/6\) absorbs the radial boundary terms. Thus at most \(O(H/(qp))\) distinct vectors occur in each source group. For the partner grouped by \(t=x_j\), its own scalar fixes both coordinates of its selected vector modulo \(p\), so there are \(O(H/p^2)\) distinct vectors in that group. These are upper counts at the literal real cuts, and no residue-density approximation of the weight is involved.

For any such vector, the sum of magnitudes of native weights of its mates is at most \(O((W/L)r_2(\text{mate norm}))\), since the two legs recover the original address. The anchored squared mate count summed over all distinct vectors is \(O(HL/q)\) on the source and \(O(HL/p)\) on the partner, by the original divided-form estimate with weights \(f,f^2\), \(f=r_2/4\), at the actual real width \(H\). Combining the lattice counts with this Cauchy bound yields respectively \((H/(qp))(W/L)^2(HL/q)\) and \((H/p^2)(W/L)^2(HL/p)\). These are (3). The squared sum is over the actual row data; character orthogonality was used to count exact collisions after the physical cut, with no replacement of residue weights by a uniform law. [Anchored mate-square moment](../a303656-gap24-anchor-conditioned-directions/PROOF.md#2-the-mate-multiplicity-and-the-divided-anchor)

One can average both character indices. On the source fix the scalar \(x_i\) as well as \(y_p(i)\). The scalar fixes both coordinates modulo \(q\), so there are at most \(p\) residue classes modulo \(qp\), giving \(O(H/(q^2p))\) distinct vectors per group. On the partner the symmetric count is \(O(H/(p^2q))\). Double character orthogonality gives
\[
 \mathbb E_{\chi,\psi}\mathbb E_J |S_q^\psi|^2
      \ll H^2W^2/(q^3 p L),\qquad
 \mathbb E_{\chi,\psi}\mathbb E_J |S_p^\psi|^2
      \ll H^2W^2/(p^3 q L).
 \tag{4}
\]
Here both averages can be restricted to the nonprincipal characters. The use of \(J\) in (4) and below means averaging over its literal real starts, with both physical atoms intact.

## 2. Same-start covariance and one character common to the first anchors

Let \(\|S\|_J=(\mathbb E_J|S|^2)^{1/2}\). This controls both the raw same-start product and its bilinear centered form:
\[
 \big|\mathbb E_J(S_q S_p)-(\mathbb E_J S_q)(\mathbb E_J S_p)\big|
 \le\|S_q-\mathbb E_J S_q\|_J\|S_p-\mathbb E_J S_p\|_J
 \le\|S_q\|_J\|S_p\|_J .
\]
The actual product integral of the two indicators is \(|I_i\cap I_j|/\Delta\), and the independent product uses \(|I_i||I_j|/\Delta^2\). Thus the same bound applies to the weighted sharp covariance with the unit phase constant in (2).

Integrate (3) in the real start, then apply Cauchy–Schwarz over the characters. For each ordered anchor pair and allocated branches and orientations,
\[
 \mathbb E_{\psi\ne1}\big[\|S_q^\psi\|_J\|S_p^\psi\|_J\big]
 \ll \frac{H^2W^2}{q p^2 L}.
 \tag{5}
\]
For a fixed second prime \(p\), let \(D_p(\psi)\) sum these norm products over all actual first anchors \(q\ne p\) and the finitely many branches and orientations. The \(\chi_q\) are fixed throughout this sum. Using \(\sum_q 1/q\ll L^{-1}\),
\[
 \mathbb E_{\psi\ne1} D_p(\psi)\ll H^2W^2/(p^2L^2).
\]
Markov's inequality leaves at most \(O(p^\rho)\) choices above \(C H^2 W^2/(p^{1+\rho}L^2)\), for \(0<\rho<1\) and a uniform constant \(C\). Every other choice can be used at prime \(p\) against *all* first anchors at once. Since \(\sum_p p^{-1-\rho}\ll X^{-b\rho}/L\), the sum of the good bounds is (1). The lower uniformity needed here concerns the number of possible choices at each p. The exceptional set is for the specified real interval \(J\), not for every start individually.

With both index families averaged, (4) gives the stronger per-pair bound \(O(H^2W^2/(q^2 p^2 L))\) for the average absolute covariance or sharp overlap. Summing the native dyads yields \(O(\mu^2 X^{-2b}L W^2)\). The gains arise before any cancellation between the different characters' signed sums, because (5) and its two-index analogue bound their absolute sizes.

The result applies with additional masks on individual labels when the pair factorization survives. Removing a coupled pair sector may instead be paid by a positive upper bound for that sector in the relevant same-start or independent product. The argument does not assert a fixed Legendre/Legendre saving or a pointwise saving for a chosen good character.

## 3. A fixed mixed test at both real starts

There is also a deterministic same-start sector without character selection. Take an arbitrary fixed multiplicative character at \(q\) and a fixed additive-Fourier test \(\phi_p\) at \(p\), centered among nonzero phases and extended by zero at zero. Write \(\mathcal A=\sup_p\sum_h|\widehat\phi_p(h)|\) for its normalized additive norm. At \(q\), the private split gives a rank-one kernel for each own isotropic line, of norm at most \((q-1)^{3/2}\). At \(p\) additive orthogonality gives norm at most \(p\mathcal A\). Their CRT tensor acts on the actual two residue arrays modulo \(qp\). The pinned native collision bound on these arrays is \(O(HW/(qp\sqrt{qL}))\) and \(O(HW/(qp\sqrt{pL}))\), respectively. This uses (3)'s lattice argument with the full two-coordinate residue fixed, followed by the anchored mate square upper bound. Thus this fixed mixed test has two-start absolute bound \(O(H^2W^2\mathcal A/(q p^{3/2}L))\) for a label pair. Summing the dyad gives \(O(\mu^2 X^{-b/2} L W^2\mathcal A)\), uniform in the two real starts. Integrating on the diagonal or on \(J\times J\) preserves the same-point or independent physical cut exactly. The same-start covariance obeys that bound. For example a centered residue half-arc has \(\mathcal A=O(\log X)\) by the geometric progression formula. This corollary covers fixed tests of mixed type; the square means above are needed when both tests are multiplicative. [Additive operator and real collision bound](../a303656-gap24-bilinear-private-phases/PROOF.md#2-exact-signed-operator-and-summation)

## 4. An exact native Legendre control in the remaining geometry

The replay constructs four actual rows in each native phase, two at each of the distinct anchors \(41,29\), with the same fixed quadratic characters at both primes. Their own orientations and branch choices stay fixed. The two cohorts use separated pivot and top-norm geometry, large primitive displacements, a small Gaussian conductor, and both private gates. A separate overlapping native probe exercises character collision energy with two distinct private inputs active at the same start.

For the four-row control, order the two marked norms at anchor 41 as \(m_+,m_-\), near \(X/2\) and \(X/2+3H\). At anchor 29 use marked norms \(n_+,n_-\) with gaps \(H/5<n_\pm-m_\pm<H/3\) in their respective cohorts. The factor at each anchor has sign \(+\) in the first cohort and \(-\) in the second, for the same two Legendre tests. Their two crossed cohorts have disjoint start supports. All four windows lie inside the real \(J\). After removing the constant branch phase, write the actual weights as \(a_+,a_-,b_+,b_->0\). The same-start integral multiplied by \(\Delta\) is
\[
   a_+ b_+(H-(n_+-m_+))
       +a_- b_-(H-(n_--m_-)),
\]
while the independent product multiplied by \(\Delta\) is
\[
                 (H^2/\Delta)(a_+-a_-)(b_+-b_-).
\]
The replay verifies a centered value of magnitude at least \(H(a_+b_++a_-b_-)/(2\Delta)\), with the actual Brun weights and original half-open cuts. This is an exact compact native control for scale separation between independent and synchronized products. It is only a selected four-row contribution; it does not give a lower bound for that fixed character test over the full pool.

The character-family second moments hold pointwise before selecting good characters, and the good-character conclusions use the real-start average. The fixed mixed test has a separate two-start pointwise bound. A prescribed Legendre/Legendre covariance and the full unsigned \((215/112)\mu^2\) threshold are still open. [Previous independent-start estimate](https://github.com/Samsen879/a303656/pull/3288)

## Offline replay

The replay checks all four actual private rows in both phases, their fixed character factors, sharp endpoint atoms, and the exact same-start and independent-start terms. It computes a native character square mean in two ways, using exact time overlaps and exact residue-collision orthogonality on the ordered real start chambers. It uses standard-library integer and rational arithmetic.

Local source pins.

- Native split characters. 192153145c67fef2abac5f79c32a65c00b41a08f087af5791d3bf4b30fd49ba5
- Bilinear private phases. 8aa973f46ab004f82e6254155926dd1ccbb38ec9168a8cdd599bfe2ea4cc1971
- Anchored mate moment. 483b5f57367f9cecf24f6ad5abd1a6be661a7af3b3d52b2f31555357d64a123b

~~~python
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 41, 29
# beta = 1/(96*SCALE) and b = 1/(176*SCALE) put both anchors in [X^b, 2 X^b).
assert Q1**11 < 2**11*V**6 < (2*Q2)**11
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



LO,HI=F(X-V**(84*SCALE),2),F(X+V**(84*SCALE),2)
P0,P1=(2,427),(5,619)


def sq(v):
    return sum(x*x for x in v)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def dot(v,w):
    return v[0]*w[0]+v[1]*w[1]


def legs(row):
    Q,u,z,w=row
    return (Q-w,u+z),(Q+w,u-z)


def row_at(c,d,t,u):
    Q=c*u+d
    z,rz=divmod(t*Q+6*c,d)
    w,rw=divmod(t*u+6,d)
    assert (rz,rw)==(0,0)
    return Q,u,z,w


def field_row(c,d,t,u,q):
    Q=(c*u+d)%q
    inv=pow(d,-1,q)
    return Q,u,(t*Q+6*c)*inv%q,(t*u+6)*inv%q


def gate(row,q,branch):
    return sq(legs(row)[branch//24])%q==0


def private(row,q):
    return all(sq(v)%q for v in legs(row))


def prod_norm(row):
    Q,u,z,w=row
    return (Q*Q+u*u)*(z*z+w*w)


def native_at(P,j,root_conditions,target):
    c,d=P
    t=d*j+2-2*c
    base,step=656,1080
    base=crt(base,step,-6*pow(t,-1,d)%d,d)
    step*=d
    for q,cond in root_conditions:
        root=next(u for u in range(q) if cond(field_row(c,d,t,u,q)))
        base=crt(base,step,root,q)
        step*=q
    def norm(u):
        return sq(legs(row_at(c,d,t,u))[0])
    lo,hi=0,1
    while norm(base+hi*step)<=target:
        hi*=2
    assert norm(base)<=target
    while hi-lo>1:
        mid=(lo+hi)//2
        if norm(base+mid*step)<=target:
            lo=mid
        else:
            hi=mid
    return row_at(c,d,t,base+lo*step)


def check(row,q,offset,phase):
    Q,u,z,w=row
    ell=Q*z+u*w
    a,B=(Q,u),(-w,z)
    A=sq(a)
    m=sq(legs(row)[0])
    assert Q*w-u*z==6 and gcd(Q,u)==1 and 0<u<Q
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,3)
    assert F(X,10**6)<A<F(X,1000)
    assert sq(legs(row)[1])==m+24 and (m+offset)%q==0
    assert any(x%q for x in legs(row)[offset//24])
    assert LO<m-H<m<HI and A+F(36,A)-12+H<LO
    assert 0<F(ell,A)<600
    def norm_at(j):
        return (Q-w-j*u)**2+(u+z+j*Q)**2
    assert norm_at(-1500)>HI+H and norm_at(1500)>HI+H
    assert [j for j in range(-1499,1500) if LO<=norm_at(j)<=HI+H]==[0]
    def act(Y):
        return disk_count(row,0,Y+H)-disk_count(row,0,Y)
    assert [act(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)]==[0,1,1,0]
    return A,ell,m,optional_weight(Q,u,q)



def omega(p):
    return next(z for z in range(p) if (z*z+1)%p==0)


def chi(x,p):
    a=pow(x%p,(p-1)//2,p)
    return 0 if not a else (1 if a==1 else -1)


def split_line(row,p,branch,e):
    x,y=legs(row)[branch//24]
    return x%p!=0 and (y-e*omega(p)*x)%p==0


def split_coordinate(vector,p,sign):
    x,y=vector
    return (x+sign*omega(p)*y)%p


def is_active(m,z):
    return LO<=z<=HI and z<m<=z+H


def hit_interval(m):
    return max(LO,m-H),min(HI,m)


def overlap(m,n):
    a,b=hit_interval(m)
    c,d=hit_interval(n)
    return max(0,min(b,d)-max(a,c))


def atom_check(r,m):
    assert is_active(m,m-H) and not is_active(m,m)
    assert disk_count(r,0,m)-disk_count(r,0,m-H)==1
    assert disk_count(r,0,m+H)-disk_count(r,0,m)==0


def primitive_length2(v):
    content=gcd(*v)
    assert content
    return sq(v)//(content*content)


def residue_logs(p):
    for g in range(2,p):
        values=[pow(g,j,p) for j in range(p-1)]
        if len(set(values))==p-1:
            return {v:j for j,v in enumerate(values)}
    raise AssertionError("no generator")


def square_mean_replay(rows,p):
    # rows contain (norm, real fixed coefficient, nonzero character input).
    logs=residue_logs(p)
    modulus=p-1
    symbolic=defaultdict(F)
    for m,a,t in rows:
        for n,b,s in rows:
            symbolic[(logs[t]-logs[s])%modulus]+=a*b*overlap(m,n)
    # Independent integration in the actual real-start chambers.
    events=sorted({LO,HI}.union({z for m,_,_ in rows for z in (m-H,m)}))
    diagonal=F(0)
    legendre=F(0)
    principal=F(0)
    for x,y in zip(events,events[1:]):
        mid=F(x+y,2)
        cells=defaultdict(F)
        for m,a,t in rows:
            if is_active(m,mid):
                cells[t]+=a
        diagonal+=(y-x)*sum(a*a for a in cells.values())
        legendre+=(y-x)*sum(a*chi(t,p) for t,a in cells.items())**2
        principal+=(y-x)*sum(cells.values())**2
    assert symbolic[0]==diagonal
    assert sum(a*(-1 if k%2 else 1) for k,a in symbolic.items())==legendre
    assert sum(symbolic.values())==principal
    assert (modulus*diagonal-principal)/(modulus-1)>=0


def family(phase,j,k,positive_params):
    q,p=Q1,Q2
    constant=chi(-omega(q),q)*chi(omega(p),p)
    first=[]
    second=[]
    for sign,P,offset in ((1,positive_params,0),(-1,(2,427),3*H)):
        i=native_at(P,j,[
            (q,lambda r: r[0] and split_line(r,q,0,1) and chi(legs(r)[0][0],q)==sign),
            (p,lambda r: r[0] and private(r,p)
             and chi(split_coordinate(legs(r)[0],p,1),p)==1),
        ],X//2+offset)
        a,l,m,w=check(i,q,0,phase)
        v=legs(i)[0]
        atom_check(i,m)
        r=native_at(P1,k,[
            (p,lambda r: r[0] and split_line(r,p,24,1) and chi(legs(r)[1][0],p)==1),
            (q,lambda r: r[0] and private(r,q)
             and chi(split_coordinate(legs(r)[1],q,1),q)==sign),
        ],m+H//4)
        aa,ll,mm,ww=check(r,p,24,phase)
        vv=legs(r)[1]
        atom_check(r,mm)
        assert H//5<mm-m<H//3
        assert abs(aa-a)>X//10**8 and (i[0]-r[0])**2>X//10**9
        assert gcd(l*l+36,ll-l)**100<X and (abs(ll-l)//gcd(l*l+36,ll-l))**2>X
        for a0,a1 in ((i[:2],r[:2]),((-i[3],i[2]),(-r[3],r[2]))):
            assert primitive_length2(tuple(y-x for x,y in zip(a0,a1)))**8>X
        for a0 in legs(i):
            for a1 in legs(r):
                assert 10*abs(det(a0,a1))>abs(dot(a0,a1))
        first.append((i,v,m,w,sign))
        second.append((r,vv,mm,ww,sign))

    same=F(0)
    independent=F(0)
    for i,v,m,w,s in first:
        for r,vv,mm,ww,ss in second:
            d=det(v,vv)
            assert chi(d,q)*chi(d,p)==constant*s*ss
            a,b=hit_interval(m)
            c,e=hit_interval(mm)
            same+=w*ww*chi(d,q)*chi(d,p)*overlap(m,mm)
            independent+=w*ww*chi(d,q)*chi(d,p)*(b-a)*(e-c)/(HI-LO)
    assert overlap(first[0][2],second[1][2])==overlap(first[1][2],second[0][2])==0
    mass=sum(a[3]*b[3] for a,b in zip(first,second))
    assert constant*same>F(2*H,3)*mass
    assert abs(independent)<F(H,8)*mass
    assert constant*(same-independent)>F(H,2)*mass

    # Add a native overlapping probe with a different private input to the
    # replay of the source's character second moment. The four-row example
    # above uses only the two original cohorts.
    a0,v0,m0,w0,s0=first[0]
    old=split_coordinate(v0,p,1)
    probe=native_at(positive_params,j,[
        (q,lambda r: r[0] and split_line(r,q,0,1) and chi(legs(r)[0][0],q)==1),
        (p,lambda r: r[0] and private(r,p) and split_coordinate(legs(r)[0],p,1)!=old),
    ],m0+H//10)
    _,_,mp,wp=check(probe,q,0,phase)
    assert overlap(m0,mp)>0
    rows=[(m,w*chi(v[0],q),split_coordinate(v,p,1)) for r,v,m,w,_ in first]
    vp=legs(probe)[0]
    rows.append((mp,wp*chi(vp[0],q),split_coordinate(vp,p,1)))
    square_mean_replay(rows,p)
    square_mean_replay([(m,w*chi(split_coordinate(v,q,1),q),v[0]%p)
                        for r,v,m,w,_ in second],p)


for phase,j,k,P in ((73,270,370,(2,1507)),(181,100,540,(3,1931))):
    family(phase,j,k,P)
    print(f"phase {phase}: two signed native cohorts, same-start covariance, "
          "real atoms and character second moment passed")
assert F(2,87)<F(1,6)
print("PASS: exact private split factors and residue collision energy on the real start")
~~~

Extract and run the block from any directory with the absolute proof path.
~~~sh
awk '/^~~~python$/{in_code=1;next} /^~~~$/{if(in_code)exit} in_code' /absolute/path/PROOF.md | python3 -I -B -
~~~

Expected output.
~~~text
phase 73: two signed native cohorts, same-start covariance, real atoms and character second moment passed
phase 181: two signed native cohorts, same-start covariance, real atoms and character second moment passed
PASS: exact private split factors and residue collision energy on the real start
~~~
