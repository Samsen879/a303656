# No-hit full-leaf cancellation by signed boundary telescoping

Use the critical nonneutral gap-24 \(F_3\) setup with phase \(73\) or \(181\bmod216\) separately, \(m=3\bmod5\), determinant \(Qw-uz=6\), primitive positive top \((Q,u)\equiv(659,656)\bmod1080\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and \(a_0=A+36/A-12\). Let \(H=CX^{2/3}\), \(K=X^{1/3}\), \(E=1080\), \(L=1+\log X\), and take \(J\) centered at \(Z_*=X/2\) with length \(\Delta=X^{7/8}\). Use the two actual times in \((Z,Z+H]\) on the same signed geometric edge as the no-hit decomposition and conjugate the partner. Use distinct split anchors \(q,q'\in[X^b,2X^b)\) with \(\beta/2<b<\beta<1/87\), coprime to the pivots. Keep their actual CRT marks and full optional Brun weights \(w,w'\), the inherited pivot exclusions, and the exact masks \(q\nmid h,\ q'\nmid h',\ Q/d\nmid h,\ Q'/d\nmid h'\). This result treats the subfamily in which \(Q/d,Q'/d\) exceed the respective full critical frequency maxima, so the literal quotient tests retain every mode before the other deletions. [Quotient masks #3150](https://github.com/Samsen879/a303656/commit/55b1e9a1e56841a721e6e982fd326a1be29ae2c6) · [Optional bands #3155](https://github.com/Samsen879/a303656/commit/fd6392849e4a26083553d5c20b7aa9f998251345) · [Sharp prefixes #3162](https://github.com/Samsen879/a303656/commit/e56875afd10256632917a6b94893004bc860b581)

Assume \(|a'_0-a_0|\asymp X\) and the no-hit condition of the [boundary decomposition](https://github.com/Samsen879/a303656/pull/3207). On each row, throughout \(J+[0,H]\) the real projected disk edge stays a fixed positive fraction of one bottom shift away from every legal base digit. Thus for every marked lift \(\theta=(\zeta-M_i(Z))/(qQ)\) the exact sharp prefix satisfies \(\|q\theta\|\gg1\) and \(\|\theta\|\gg1/q\). The same bounds hold for the real unrounded edge. The effects of the exact floors will be bounded after, rather than before, signed telescoping.

Use the exact [rejected terminal leaves](https://github.com/Samsen879/a303656/pull/3185) at \(\lambda=X^{-1/16}\), on normalized coordinates \(x=|h|/(qK),y=|h'|/(q'K)\). All four time versions have terminal side \(\ell\in[\lambda,2\lambda)\), since their ratio motion is \(O(\Delta/X)\), and shifts between their midpoint ratios are \(O(H/X)\). Use a fixed bounding square whose interior contains the full critical product corridor. Let \(U_1,U_2\) be the actual critical bands after literal optional narrow-band deletions, before excluding neutral indices, expressed in \(x,y\). Let \(P\ge1\) bound the number of intervals per side. Denote the midpoint matching ratio for both lower times by \(r_0\). The cut-corner hypothesis is
\[
  |a-r_0 b_*|\ge c_*\ell
  \quad\text{for every endpoint }a\text{ of }U_1
                    \text{ and }b_*\text{ of }U_2 ,
 \tag{1}
\]
with fixed \(c_*>0\). It is enough to check endpoint pairs in the fixed \(O(\ell)\) neighborhood of the matching line.

**Result.** The literal band-boundary covariance \(\mathcal B\) of the preceding decomposition satisfies
\[
 |\mathcal B|\ll \frac{w w'}{K^2}
 \left[(\ell^{-1}+P^2)
  \left(\frac{H}{\Delta\ell}+X^{-1/6}+(H/\Delta)^2\right)
           +\frac{P^2}{K\ell}\right].
 \tag{2}
\]
For bounded \(P\), this is \(O(X^{2b-1/24}|S|)=o(|S|)\), where \(S\) is a coherent matched term of size \(\asymp w w'\sqrt{HX}/(q q'K^2\Delta)\) as in the antecedent. More generally the saving holds when \(P\ll X^{5/96-b-\rho}\) for fixed \(\rho>0\) and (1) holds. Thus on this family the exact full rejected leaves are \(o(|S|)\) and their complementary frequencies contribute \(-S+o(|S|)\). This is the no-hit branch. The positive common-atom main term uses a different hypothesis. [Two branches in the antecedent](https://github.com/Samsen879/a303656/pull/3207), SHA-256 e3291f4289860043107a7b9faf2c9656b4aa26619bddb659bc38f77f328c4533.

## A canonical boundary value for each actual vertex

Fix a row, signed time, and genuine marked lift, and keep the exact \(\theta\). For one half-open interval \([a,b_*)\) use first the full harmonic progression \(g=1\), then subtract the neutral progression \(g=q\). Let \(k_g(v)\) be the least index in the progression not below \(qKv\), and put
\[
 D_g(v;Z)=
 \frac{w\,e(k_g(v)\theta)}
 {qQ(e(k_g(v)/(qQ))-1)(1-e(g\theta))}.
\]
The leading geometric boundary value for that interval is \(D_g(a;Z)-D_g(b_*;Z)\). In the previous boundary decomposition the upper coefficient is evaluated at the last included index rather than at the first excluded one. Replacing it by the displayed common vertex convention costs \(O(w/K^2)\) per subinterval. Indeed for \(g=1\) the amplitude difference is \(O(w/(q^2K^2))\) and \(|1-e(g\theta)|\gg1/q\). For \(g=q\) the difference is \(O(w/(qK^2))\) and \(|1-e(g\theta)|\gg1\). These estimates also price the two-step Abel remainder in the full leaf sum. Empty intervals have zero canonical difference. Open and closed clipping ends are converted to the first and last literal lattice labels. Equivalently shift each relevant real band end by an arbitrarily small one-sided amount to give the same selected integers in a half-open representation. The fixed dyadic tile edges and the exact mask do not change. The strict guard (1) is unaffected.

Let \(D(v;Z)\) sum \(D_1-D_q\) over all actual lifts, with the correct fixed geometric sign. For each fixed \(i,i'\) the product on a rectangle is the product of these differences, even when the second start \(Z'\) is independent of \(Z\). There are \(O(P^2/\ell)\) clipped rectangles. Replacing the original boundary convention by the canonical one in their products costs \(O(P^2w w'/(K^3\ell))\) after either averaging or centering.

Refine the dyadic grid by the actual clipping ends. After summing rectangles the coefficient of \(D(v_x;Z)\overline{D'(v_y;Z')}\) is exactly the mixed incidence
\[
 \mathbf1_{\rm NE}-\mathbf1_{\rm NW}-\mathbf1_{\rm SE}+\mathbf1_{\rm SW}
\]
for the four cells adjoining the vertex in the clipped union. Thus internal boundaries cancel at their actual discrete harmonic values. This is valid for both neutral subtractions and for independent starts.

The rejected leaf union lies in an \(O(\ell)\)-strip of its reference line. Its central strip contains all quadrants at a vertex with \(|v_x-r_{ii',*}v_y|<C_0\ell/2\): any fine square touching such a vertex fails the acceptance test, as do all its ancestors. A surviving vertex in this inner strip therefore has both coordinates at genuine clipping ends, since the rectangle product is constant across a non-cut coordinate. Now (1), and the \(O(H/X)\) difference of the reference lines, give \(|v_x-r_{ii',*}v_y|\gg\ell\) at every surviving vertex. Rounding to \(k_g(v)/(qK)\) changes this by \(O(1/K)\), which is negligible.

There are \(O(\ell^{-1}+P+P^2)\) possible nonzero vertices. The original dyadic vertices lie in the strip, each new vertical or horizontal clipping line crosses only \(O(1)\) perpendicular grid lines in that strip, and there are at most \(O(P^2)\) crossings of two clipping lines. This counts vertices after the telescoping, not boundary contributions separately over tiles.

## Real-start estimates at the surviving vertices

Replace the exact floor by the real edge only in the surviving vertex expressions. Since \(h\asymp qK\) and \(|M_i-f_i|\le1\), the exponential difference is \(O(X^{-1/6})\). The relative denominator change in \(1-e(g\theta)\) is \(O(X^{-1/2})\) for both progressions; thus the boundary product changes by \(O((w w'/K^2)X^{-1/6})\) per vertex uniformly in both starts, including at equality atoms.

At a surviving vertex the smooth same-start phase difference satisfies \(|\Phi'|\gg\ell/H\) on all of \(J\). The ratio motion is \(O(\Delta/X)=o(\ell)\); the two physical time quantities are the literal \(Z+iH-a_0\) and \(Z+i'H-a'_0\). Also \(\Phi''=O(1/(HX))\). The smooth product amplitude and its \(Z\)-derivative are \(O(w w'/K^2)\) and \(O(w w'/(K^2X))\), respectively, by the no-hit denominator bounds. Integration by parts on the actual \(J\) gives a normalized bound \(O((w w'/K^2)H/(\Delta\ell))\). The term involving \(\Phi''/(\Phi')^2\) is within this bound because \(\Delta/(X\ell)=o(1)\). For the product of independent means, each one-variable phase derivative has magnitude \(\asymp1/H\), giving the factor \((H/\Delta)^2\). The canonical vertex identity above holds before either averaging operation, so neither the means nor the physical time difference requires adding back canceled vertices. Summing all time signs and the four errors proves (2).

To compare with the selected term, \(W=\sqrt{HX}\asymp X^{5/6}\) and \(|S|\asymp w w'W/(qq'K^2\Delta)\). The main ratio in (2) is \(O(qq'(\ell^{-1}+P^2)H/(W\ell))\). With \(\ell\asymp X^{-1/16}\) the bounded-\(P\) part is \(O(X^{2b-1/24})\), and the growing-\(P\) part is \(O(P^2X^{2b-5/48})\). The rounding, mean and convention errors are smaller in the displayed range. The strict inherited \(b\) bound suffices.

## A native guarded family and the limit of the guard

Take \(u=Q-3,\ u'=Q'-3\), \(Q\sim\sqrt X/100\) and \(Q'\sim\sqrt X/50\), with the original phase digits, anchor coprimality and \(Q,Q'\equiv659\bmod1080\). The positive projected targets in determinant bottom shifts lie within \(1/4\) of 50 and 25 for all starts, including the upper time. Neither shift is a base phase root for either phase. This uses the phase polynomial \(181+76j+185j^2\bmod216\). A determinant-six origin is \((2,2)\), and the true hit lifts exist by the original split roots. Choose, for example, \(Q'=2Q-659\), so \(d\le659\) and the quotient condition is inactive on the whole critical corridor. One may take \(Q\) in a residue class fixing the top and making both pivots coprime to the anchors, with spacing \(\asymp X^{1/6}\) as in the preceding coherence construction. This gives \(X^\kappa\) separated macroscopic-offset pairs for any fixed \(0<\kappa<1/3\), within the same norm bands.

The same estimate applies to cross-pairs of the earlier two pivot runs on the quotient-inactive subfamily. With \(N=\lfloor X^\kappa\rfloor\), \(0<\kappa<1/6-b\), and progression step coprime to every pivot, an active quotient period would require \(d\gg X^{1/6-b}\). For each outer pivot, every divisor that large hits at most one partner in the other run. The divisor bound gives \(O_\epsilon(NX^\epsilon)\) exceptional pairs out of \(\asymp N^2\). The guarded band choices below apply uniformly to the other pairs. If the coherent modes are selected in the fixed phase arcs as before, the pairwise cancellation also sums to \(o(|\sum S|)\) over this retained subfamily, because \(\sum |S|\ll|\sum S|\) there. This does not price the full leaves on the quotient-active exceptional pairs.

For the following explicit family take \(C=1\). Use the actual critical band \([1000,1120]X^{-1/6}\), with a true old narrow band centered at \(1030X^{-1/6}\) at the first anchor and \(1090X^{-1/6}\) at the second, of width \(X^{1/16}/(q\sqrt X)\) and \(X^{1/16}/(q'\sqrt X)\). These are admissible #3155 widths and remove literal nonneutral indices. In the scale \(\xi X^{1/6}\), the endpoint guard compares the left cut values with the right values multiplied asymptotically by \(\sqrt{(1/2-2/100^2)/(1/2-2/50^2)}\), strictly between 1 and \(1001/1000\). Equal original endpoints therefore acquire a nonzero fixed gap, while the distinct cuts are already separated. A matched mode near \(\mu=1/2\) in the preceding stationary-phase construction lies in both bands, avoids both old narrow deletions, and has the required size \(S\). These statements hold on both phases.

The replay also places two literal narrow-band endpoints at a common interior rejected point to exhibit a surviving mixed-incidence corner near the derivative line. That countercheck concerns the guard and shows why plain interior telescoping does not prove (2) for arbitrary intersecting cuts. It does not give a main term for the unguarded covariance.

## Offline replay

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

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


def tile_sign(a,b,width,ratio2,margin):
    if ge_linear(a,b+width,margin,ratio2):
        return 1
    if le_linear(a+width,b,-margin,ratio2):
        return -1
    return 0


def multiple_count(lo,hi,m):
    return hi//m-(lo-1)//m if lo <= hi else 0


DELTA = V**84
CENTER = F(X,2)
LAMBDA = F(1,V**6)
ELL = F(32)
while ELL/2 >= LAMBDA:
    ELL /= 2
ASSERT_GUARD = F(1,10**4)
COVER = 64


def native_pivots():
    a = crt(crt(659,1080,1,Q1),1080*Q1,1,Q2)
    stride = 1080*Q1*Q2
    Q = a+stride*((V**48//100-a)//stride)
    Qp = 2*Q-659
    assert Qp-Q > V**46
    assert gcd(Q,Qp) <= 659 and gcd(Q*Qp,Q1*Q2) == 1
    return Q,Qp


def native_data(Q,q,phase):
    u = Q-3
    assert gcd(Q,u) == 1 and (Q % E,u % E) == (659,656)
    A = Q*Q+u*u
    a0 = A+F(36,A)-12
    assert F(X,10**6) < A < F(X,1000)
    assert optional_weight(Q,u,q) > 0

    def norm(j):
        z,w = 2+j*Q,2+j*u
        return (Q-w)**2+(u+z)**2

    j_near = 50 if q == Q1 else 25
    early,late = CENTER-F(DELTA,2),CENTER+F(DELTA,2)
    assert norm(j_near-F(1,4)) < early
    assert norm(j_near+F(1,4)) > late+H
    assert norm(j_near) % 216 != phase

    bases = [j for j in range(E) if (norm(j) % 216,norm(j) % 5) == (phase,3)]
    roots = [r for r in range(q) if norm(r)*(norm(r)+24) % q == 0]
    assert len(bases) == 4 and 2 <= len(roots) <= 4
    for j0 in bases:
        for r in roots:
            j = crt(j0,E,r,q)
            z,w = 2+j*Q,2+j*u
            assert Q*w-u*z == 6 and (Q+w)**2+(u-z)**2 == norm(j)+24
            assert (norm(j) % 216,norm(j) % 5,norm(j)*(norm(j)+24) % q) == (phase,3,0)
            z0,t = z % E,(z-z % E)//E
            item = Q,u,A,a0,norm(j),z0,t
            for Y in (early,early+H,late,late+H):
                # Exact prefix distance, reduced modulo the base period Q.
                M = threshold(item,Y)
                residue = (t-M) % Q
                assert min(residue,Q-residue)*2*E > Q
            n0 = threshold(item,CENTER)
            tick = a0+F(A,Q*Q)*(E*n0+z0+F(6*u,A))**2
            assert early < tick-H < tick < late
            assert threshold(item,tick) == n0
            assert threshold(item,tick-1) == n0-1
    return A,a0


def normalized_bands(Q,q,center):
    lo,hi = F(1000*Q,V**48),F(1120*Q,V**48)
    mid,half = F(center*Q,V**48),F(Q,2*q*K*V**42)
    assert lo < mid-half < mid+half < hi
    first,last = ceil((mid-half)*q*K),ceil((mid+half)*q*K)-1
    assert multiple_count(first,last,1)-multiple_count(first,last,q) > V**4
    return ((lo,mid-half),(mid+half,hi))


def in_bands(x,bands):
    return any(a <= x < b for a,b in bands)


def rejected_cell(x,y,ratio):
    a,b = ELL*floor(x/ELL),ELL*floor(y/ELL)
    return not tile_sign(a,b,ELL,ratio,COVER*ELL)


def coefficient(x,y,ratio,bands_left,bands_right,h_step):
    result = 0
    for s in (-1,1):
        for t in (-1,1):
            u,v = x+s*h_step,y+t*h_step
            if in_bands(u,bands_left) and in_bands(v,bands_right) and rejected_cell(u,v,ratio):
                result += s*t
    return result


def check_ledger(x,y,ratio):
    # Canonical endpoint labels across the four literal rejected tiles.
    for g in (1,Q1):
        for gp in (1,Q2):
            ledger = Counter()
            for a in (x-ELL,x):
                for b in (y-ELL,y):
                    assert rejected_cell(a+ELL/2,b+ELL/2,ratio)
                    for u,sign in ((a,1),(a+ELL,-1)):
                        for v,signp in ((b,1),(b+ELL,-1)):
                            key = (g*ceil(Q1*K*u/g),gp*ceil(Q2*K*v/gp))
                            ledger[key] += sign*signp
            at_x = g*ceil(Q1*K*x/g)
            at_y = gp*ceil(Q2*K*y/gp)
            assert (at_x,at_y) in ledger and ledger[at_x,at_y] == 0


def matched_candidates(Q,A,a0,q,bands):
    base = isqrt(floor(F(q*q)*A*(CENTER-a0)/H**2))
    values = []
    for r in range(1,q):
        h = E*(base+(r-base) % q)
        x = F(h,q*K)
        assert h % q and in_bands(x,bands)
        values.append(x)
    return min(values),max(values)


def cases(phase):
    Q,Qp = native_pivots()
    A,a0 = native_data(Q,Q1,phase)
    Ap,a0p = native_data(Qp,Q2,phase)
    assert F(X,1900) < a0p-a0 < F(X,1500)
    d = gcd(Q,Qp)
    assert Q//d > F(1120*Q1*Q,V**16) and Qp//d > F(1120*Q2*Qp,V**16)
    ux,uy = normalized_bands(Q,Q1,1030),normalized_bands(Qp,Q2,1090)
    lam = LAMBDA
    xm,xM = matched_candidates(Q,A,a0,Q1,ux)
    ym,yM = matched_candidates(Qp,Ap,a0p,Q2,uy)
    adverse = None
    for i in (0,1):
        for ip in (0,1):
            tau,taup = a0-i*H,a0p-ip*H
            r = F(A*(CENTER-tau),Ap*(CENTER-taup))
            assert F(12,25)**2 < r < F(13,25)**2
            assert ge_linear(xm,yM,-lam/10,r) and le_linear(xM,ym,lam/10,r)
            for u in sorted(v for pair in ux for v in pair):
                for v in sorted(z for pair in uy for z in pair):
                    assert ge_linear(u,v,ASSERT_GUARD,r) or le_linear(u,v,-ASSERT_GUARD,r)

            y0 = ELL*floor(F(1060*Qp,V**48)/ELL)
            x0 = ELL*isqrt(floor(r*(y0/ELL)**2))
            assert ge_linear(x0,y0,-ELL,r) and le_linear(x0,y0,0,r)
            assert coefficient(x0,y0,r,ux,uy,ELL/4) == 0
            check_ledger(x0,y0,r)

            # Find a genuine exterior stair-step vertex without scanning the strip.
            found = None
            for n in range(8):
                y = y0+n*ELL
                k = isqrt(floor(r*(y/ELL)**2))
                for j in range(COVER-3,COVER+5):
                    x = (k+j)*ELL
                    val = coefficient(x,y,r,ux,uy,ELL/4)
                    if val:
                        assert ge_linear(x,y,(COVER-4)*ELL,r)
                        found = x,y,val
                        break
                if found is not None:
                    break
            assert found is not None

            # A pair of genuine optional cut ends can give a central corner.
            # Approximate the matching line by a rational, with exact floor.
            if adverse is None:
                v = y0+ELL/3
                u = F(isqrt(floor(r*v*v*V**36)),V**18)
                wx,wy = F(Q,Q1*K*V**42),F(Qp,Q2*K*V**42)
                assert floor((u+wx)*Q1*K)-ceil(u*Q1*K) > V**4
                assert floor((v+wy)*Q2*K)-ceil(v*Q2*K) > V**4
                adverse = u,v,wx,wy
            u,v,wx,wy = adverse
            assert ge_linear(u,v,-F(1,V**13),r) and le_linear(u,v,F(1,V**13),r)
            adverse_x = ((ux[0][0],u),(u+wx,ux[-1][-1]))
            adverse_y = ((uy[0][0],v),(v+wy,uy[-1][-1]))
            assert coefficient(u,v,r,adverse_x,adverse_y,min(wx,wy)/10) == 1


assert F(1,6)-F(2,16) == F(1,24)
assert F(1,24) > F(2,87)
assert F(1,6)-F(1,16)-F(1,24) == F(1,16)
for phase in (73,181):
    cases(phase)
    print(f"phase {phase}: true no-hit prefixes, four canceled interior ledgers and genuine exterior corners")
print("PASS: guarded native leaves and an active near-match cut-crossing control")
~~~

The replay uses arbitrary-size integers and rational comparisons. It checks exact local incidences of the original fine rejected grid, avoiding enumeration of the full strip. The uniform analytic estimate and the global vertex count are in the proof.

Run from the proof directory.

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: true no-hit prefixes, four canceled interior ledgers and genuine exterior corners
phase 181: true no-hit prefixes, four canceled interior ledgers and genuine exterior corners
PASS: guarded native leaves and an active near-match cut-crossing control
~~~
