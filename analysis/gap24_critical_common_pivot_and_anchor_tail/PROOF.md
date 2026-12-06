# Common conductor tails for the critical native \(F_3\) covariance

Use the original \(F_3\) sector and the critical pivot reduction of the preceding native variance proof, local SHA-256 `bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a`. Its underlying cuts are [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5) and its critical positive counts are [#3113](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3). Keep \(g=1\), primitive positive \(0<t<s\), \(X/10^6\le A=s^2+t^2\le X/1000\), \((s,t)\equiv(11,8)\bmod216\), \((s,t)\equiv(4,1)\bmod5\), phase \(\alpha=73\) or \(181\bmod216\) separately, and \(m=3\bmod5\). Put \(Q=s\). The width is the original \(H=CX^{2/3}\), \(G=\log\log X\), \(L=1+\log X\), and the actual real start interval \(J\subset[X/3,X]\) has length \(\Delta\ge GX^{17/20}\). Keep each true hit anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), distinct as a label. Its weight is the actual \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\) on \(q\mid m(m+24)\). The optional extraction is retained.

Let \(F_{Q,q}(Z)\) be the native \(F_3\) contribution of this pivot and anchor in \((Z,Z+H]\), keeping \(a_0\le Z-H\). Let \(\Lambda_{Q,q}\) be its actual continuous disk term with the same weight, and \(R_{Q,q}=F_{Q,q}-\Lambda_{Q,q}\). The sharp atoms are as before. Use covariance normalized by \(\Delta\).

**Result.** For each fixed \(\delta>0\) the sum of absolute residual covariances on \(\gcd(Q,Q')\ge X^{1/6+\delta}\) is \(o(H^2/L^4)\). The sum of absolute covariances where either anchor divides either pivot is also \(o(H^2/L^4)\). In particular, after the earlier equal-anchor and near-pivot removals, the outstanding covariance has distinct anchors that are coprime to both pivots and common pivot modulus below \(X^{1/6+\delta}\). This is a critical-window estimate. The small common modulus still requires a true pair estimate.

## Restrict the complete sum to shared pivot digits

For an integer \(d\ge1\), let \(F_d,\Lambda_d\) denote the masses of all anchors with \(d\mid Q\). First, for every single pivot in the native sector,
\[
 \sum_{u:\,\text{native top at }Q} W_g(Q^2+u^2)\ll\sqrt X .
 \tag{1}
\]
Indeed use the majorant restricted to exceptional split primes up to \(\sqrt L\), as in #3106. In its squarefree expansion, for each prime the polynomial \(A(A-6)(A+6)\), \(A=Q^2+u^2\), vanishes on at most six \(u\)-classes. For squarefree modulus \(a\) the count is \(O(6^{\omega(a)}(\sqrt X/a+1))\). The positive expansion coefficients are \(O^{\omega(a)}/a\); the main product converges and the summed error is \(X^{o(1)}\). The prime-product support up to \(\sqrt L\) is itself \(X^{o(1)}\). This is uniform in \(Q\), including when \(d\) has many small prime divisors.

For a fixed \(q\), use the preceding rational-branch anchor completion at any \(q\nmid Q\). At a pivot it costs \(O_\epsilon(X^\epsilon\sqrt{qQ})\) per affine piece, including the optional weight. At \(q\mid Q\) retain the full companion digit and use \(O_\epsilon(q X^\epsilon\sqrt{qQ})\). The zero mass uses the true phase, the single residue-\(3\) mark at \(5\), and the genuine \(q\)-root count. With \(K_q=\lceil X^{1/12}q^{-1/2}\rceil\), the completed error per pivot is \(O_\epsilon(X^{1/3+\epsilon})\) at an unshared anchor and \(O_\epsilon(qX^{1/3+\epsilon})\) at a shared anchor. The zero strip error per pivot is \(O(X^{1/3}/L)\): its width is \(O(\sqrt X/K_q^2)\), the denominator of the continuous count includes \(qQ\), and the sum of the exact weights at this pivot is at most \(O(\sqrt X/L)\) by (1). The same strips are used for both half-open norm endpoints.

There are \(O(\sqrt X/d)\) pivots with \(d\mid Q\). Of these there are \(O(\sqrt X/(dq))\) with \(q\mid Q\) if \(q\nmid d\), and at most \(O(\sqrt X/d)\) if \(q\mid d\). Thus for each anchor and every real norm interval \(I\subset[X/4,2X]\), the exact weighted discrepancy with \(d\mid Q\) is
\[
 O_\epsilon\!\left(\frac{X^{5/6+\epsilon}}{d}
                         (1+q\mathbf1_{q\mid d})\right).
 \tag{2}
\]
When \(d\) exceeds the pivot range the masses are zero. For \(d\) in range there are \(O_b(1)\) anchors dividing \(d\). Summing (2) costs \(O_\epsilon(X^{5/6+b+\epsilon}/d)\). No replacement of \(w_q\) has been made in the discrepancy or continuous term.

The native continuous derivative summed over \(d\mid Q\) is \(O(1/(d q L))\) per anchor, by the actual factor \(1/(q\sqrt A\sqrt{y-a_0})\) and (1). Hence \(\Lambda_d\ll H/(d L^2)\) uniformly. Integrate the discrepancy over the actual start interval by Fubini in the sharp window: \(\int_J(F_d-\Lambda_d)\) equals the integral over \(0\le t\le H\) of the summed discrepancies on the true shifted intervals of \(J\). The endpoints of these norm cuts follow from \(Z<m\le Z+H\), with the bulk automatic in this sector. It follows that
\[
 \mathbb E_J F_d\ll H/(d L^2)
       +HX^{5/6+b+\epsilon}/(d\Delta)\ll H/(d L^2)
 \tag{3}
\]
for sufficiently small fixed \(\epsilon\).

For a pointwise upper bound on \(F_d\), an address at \(m\asymp X\) can have only \(O_b(1)\) true hit anchors, since they divide \(m(m+24)\). Thus \(F_d(Z)\) is at most \(C_b/L\) times the \(W_g\)-weighted count in the actual critical window with pivot restriction and true phase and residue \(3\bmod5\), dropping the anchor gate in this positive bound alone. With no anchor in the modulus, the same affine completion uses \(K=\lceil X^{1/12}\rceil\) and (1). Its zero strip and nonzero errors together are \(O_\epsilon(X^{5/6+\epsilon}/d)\), and the main count is \(O(H/d)\). Hence
\[
 \sup_{Z\in J}(F_d(Z)+\Lambda_d(Z))\ll_\epsilon X^{5/6+\epsilon}/(d L).
 \tag{4}
\]

## Covariance sectors at \(H\)

For each label put \(G_{Q,q}=F_{Q,q}+\Lambda_{Q,q}\ge0\). For any collection of ordered pairs of labels, their absolute covariance is at most the sum of \(\mathbb E_J G_{Q,q}G_{Q',q'}\) and the products of means. This bound retains the actual coefficient and density throughout. If \(\gcd(Q,Q')\ge D\), overcount the nonnegative bound by the sum over all common divisors \(d\ge D\). For each \(d\), (3) and (4) bound both products by \(O_\epsilon(HX^{5/6+\epsilon}/(d^2L^3))\). Thus the whole bound is
\[
 O_\epsilon\!\left(\frac{HX^{5/6+\epsilon}}{DL^3}\right),
 \tag{5}
\]
a power saving for \(D=X^{1/6+\delta}\) with \(\epsilon<\delta\). This works on the separated-pivot, different-anchor restriction as well.

The cross-sharing condition \(q\mid Q'\) is paid by \(G_q=\sum_QG_{Q,q}\) and \(G_{d=q}=\sum_{q'}\sum_{Q':q\mid Q'}G_{Q',q'}\). The fixed-rank unweighted short survivor count from [#3080](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4) and the native weight envelope give \(\sup G_q\ll HG/(qL)\). By (3), \(\mathbb E_JG_{d=q}\ll H/(qL^2)\). Summing their products gives \(O(H^2G/(X^bL^4))\). Swap the labels to include \(q'\mid Q\).

For own sharing \(q\mid Q\), sum the continuous masses over \(q\) first. This is \(O(H/(X^bL^2))\), since the pivot density contributes \(1/q\) in addition to the marked norm density. By (2) with \(d=q\), the sum of discrepancy errors is \(O_\epsilon(X^{5/6+b+\epsilon})\), so the mean of the own-sharing mass is
\[
 O\left(\frac{H}{X^bL^2}\right)+O_\epsilon\left(\frac{H X^{5/6+b+\epsilon}}{\Delta}\right).
\]
The first is a power saving; the second is also a power saving relative to \(H/L^2\) since \(5/6+b<17/20\). Multiply by the total pointwise envelope \(O(HG/L^2)\). This pays either occurrence of own sharing. Notice that no estimate with margin \(5/6+2b<17/20\) was required. On the remaining different-anchor pairs, the common part of \(qQ\) and \(q'Q'\) is exactly \(\gcd(Q,Q')\), with neither anchor as a shared digit. The fixed phase/residue conductor does not change this assertion about growing factors.

In particular the critical pivot reduction now takes the form
\[
 V_3(H)=\operatorname{Var}_J\Lambda+
 \sum_{\substack{q\ne q',\ |Q-Q'|>X^{1/6-\eta}\\
                 qq'\ \mathrm{coprime\ to}\ QQ',\ \gcd(Q,Q')<X^{1/6+\delta}}}
    \operatorname{Cov}_J(R_{Q,q},R_{Q',q'})
 +o(H^2/L^4)
\]
for fixed \(0<\eta<1/6\) and \(\delta>0\).

## A native common-digit resonance on the remaining modulus range

The residue comparison below is about the local completed inverse phases. For a split prime \(p\nmid1080qq'\) dividing both pivots, write \(e_0=1080\) in the target sector, and \(z_0\) for the fixed bottom digit modulo \(e_0\). The \(p\)-part of the inverse phase of \((z-z_0)/e_0\) is, after taking out its fixed phase, \(e_p(\gamma\bar u)\) with \(\gamma=-6/e_0\bmod p\) and \(e_p(x)=\exp(2\pi i x/p)\). This is an actual completed frequency: use \(h=qQ/p\), and on the other side use \(h'=-q'Q'/p\), with the original full anchor conductors. On a shared digit \(u=u'\bmod p\) the two inverse phases cancel pointwise. The independent product of the two normalized complete inverse averages would instead be \(1/(p-1)^2\). In fact each nonzero inverse coefficient gives complete sum \(-1\) over nonzero \(u\bmod p\), whereas the matched opposite coefficients give \(p-1\) on the diagonal. With the same nonzero sign on both sides the matched trace returns \(-1\) for odd \(p\). Thus common-digit splitting does not yield independent square-root cancellation uniformly in the two frequencies.

The shared digit and resonance can be realized on surviving native addresses, in either phase. Fix \(p=13\), take the affine family \((Q,u)=(11+216k,8+216k)\) with origin \((2,2)\), \(k\equiv3\bmod5\), and use the actual shifts \(370\) and \(100\) in phases \(73\) and \(181\) respectively. They have \(m=3\bmod5\). Force \(p\mid Q\) on each side, so the common digit is \(u\equiv-3\bmod p\). Choose distinct eligible anchors \(q,q'\). For a fixed shift the quadratic norm in \(s+t\) has discriminant \(-(3j^2-1)^2\), so for all sufficiently large split anchors it has two distinct roots. On each side choose a true hit with \(Q\not\equiv0\) at its own anchor. At the other anchor impose any residue of \(k\) with \(Q\not\equiv0\). The CRT stride is \(5pqq'\), so the true norm mesh near \(X/2\) is \(O(X^{1/2+2b})=o(H)\). Place the two rows near \(X/2\) and \(X/2+H/2\). For each phase this yields distinct native tops in the stated large sector, \(|Q-Q'|\asymp X^{1/6}\), and true middle-band overlap with \(p\mid\gcd(Q,Q')\le |Q-Q'|\ll X^{1/6}\). The real \(J\) can have any allowed length up to \(X/10\) centered between the norms. Both addresses are then in the actual bulk and their sharp supports have length \(H\). All anchor-sharing conditions that were removed above fail on this pair. Choosing \(Q'\not\equiv0\bmod p\) by changing only its \(p\)-congruence gives a native control without a shared \(p\)-digit.

This is a local correlation control at realizable common digits, not a lower bound on the summed residual covariance. Summing the endpoint frequencies with their actual physical differences could still cancel it. Estimate (5) and the anchor removals leave the quantifier of a signed average over all the remaining small common moduli and separated pivots in the original critical window. No bound on that sum adequate for the native \(V_3<(1-\delta)\mu^2\) follows from the local trace alone.

## Offline controls

The embedded replay uses true phase \(73\) and \(181\), native residue \(3\), distinct anchors \(29,37\), shared \(13\), and a nonshared-\(13\) control. It checks all four anchor-pivot nondivisibilities, real midpoint separation, both physical atoms, the original optional Brun signs, and the precise local trace identity. It also checks the sparse-divisor bookkeeping and the exponents.

~~~python
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

V = 337
X, H, DELTA = V**96, V**64, V**84
P, Q_ANCHOR, Q_OTHER = 13, 29, 37
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, t = top(k)
    return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12


def labelled_weight(k, j, q):
    a = sum(v*v for v in top(k))
    roots = {p: sum(norm(k, u)*(norm(k, u)+24) % p == 0 for u in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1, 2*p-1) for p in PRIMES}
    t = {p: y[p]*F(roots[p], p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap, 0, -1):
                    e[r] += t[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k, u in upper.items() if k != i)
        for i, value in correction.items()
    )
    assert brun < 0 and norm(k, j)*(norm(k, j)+24) % q == 0
    return -y[q]*brun*(1-F(roots[q], q))


def crt(a, s, b, p):
    return a+s*((b-a)*pow(s, -1, p) % p)


def choose(j, q, other, target, shared):
    k, stride = 3, 5
    at_p = next(r for r in range(P) if top(r)[0] % P == (0 if shared else 1))
    at_q = next(r for r in range(q) if norm(r, j) % q == 0 and top(r)[0] % q)
    for residue, modulus in ((at_p, P), (at_q, q), (0, other)):
        k, stride = crt(k, stride, residue, modulus), stride*modulus
    lo, hi = 0, 1
    assert norm(k, j) <= target
    while norm(k+hi*stride, j) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if norm(k+mid*stride, j) <= target:
            lo = mid
        else:
            hi = mid
    return k+lo*stride


def address(phase, j, k, q):
    s, t = top(k)
    z, w = 2+j*s, 2+j*t
    a, m = s*s+t*t, norm(k, j)
    assert gcd(s, t) == 1 and 0 < t < s and s*w-t*z == 6
    assert F(X, 10**6) <= a <= F(X, 1000)
    assert (s % 216, t % 216, s % 5, t % 5) == (11, 8, 4, 1)
    assert (m % 216, m % 5, m % q) == (phase, 3, 0)
    assert ((s-w)**2+(t+z)**2, (s+w)**2+(t-z)**2) == (m, m+24)

    a0 = a+F(36, a)-12
    disp = F((s*z+t*w)**2, a)
    assert disp == m-a0
    def disk(y):
        return int(disp <= y-a0)
    assert disk(m)-disk(m-H) == 1
    assert disk(m+H)-disk(m) == 0
    return s, t, z, m, a0, labelled_weight(k, j, q)


def local_exponent(row):
    s, t, z, *_ = row
    assert s % P == 0
    e = 1080
    z0 = z % e
    inverse_part = (z-z0)//e+z0*pow(e, -1, P)
    gamma = -6*pow(e, -1, P)
    assert inverse_part % P == gamma*pow(t, -1, P) % P
    return inverse_part % P


def check_phase(phase):
    j = {73: 370, 181: 100}[phase]
    k = choose(j, Q_ANCHOR, Q_OTHER, X//2, True)
    left = address(phase, j, k, Q_ANCHOR)
    target = left[3]+H//2
    right = address(phase, j, choose(j, Q_OTHER, Q_ANCHOR, target, True), Q_OTHER)
    unshared = address(phase, j, choose(j, Q_OTHER, Q_ANCHOR, target, False), Q_OTHER)
    u = F(left[3])-F(DELTA, 2)+F(1, 13)
    v = u+DELTA
    assert F(X, 3) < u < v < X
    for side in (right, unshared):
        for s, _, _, m, a0, weight in (left, side):
            assert a0+H < u < m-H < m < v and weight > 0
            assert gcd(s, Q_ANCHOR*Q_OTHER) == 1
        gap = side[3]-left[3]
        assert F(49, 100)*H < gap <= F(1, 2)*H
        separation = side[0]-left[0]
        assert F(H*H, 10**12) < separation**2*X < H*H
        covariance = left[5]*side[5]*(F(H-gap, v-u)-F(H*H, (v-u)**2))
        assert covariance > 0
    assert gcd(left[0], right[0]) % P == 0
    assert gcd(left[0], unshared[0]) % P != 0
    assert left[1] % P == right[1] % P == -3 % P
    assert local_exponent(left) == local_exponent(right) != 0
    print(f'phase {phase}: distinct-anchor overlap and shared digit, with nonshared control')


gamma = -6*pow(1080, -1, P)
independent = Counter(gamma*pow(u, -1, P) % P for u in range(1, P))
opposite = Counter((gamma*pow(u, -1, P)-gamma*pow(u, -1, P)) % P for u in range(1, P))
same = Counter((2*gamma*pow(u, -1, P)) % P for u in range(1, P))
assert independent == same == {u: 1 for u in range(1, P)} and opposite == {0: P-1}
for d in (7, 29, 7*29):
    assert lcm(d, Q_ANCHOR) == d*Q_ANCHOR//gcd(d, Q_ANCHOR)
assert F(5, 6)+F(1, 87) < F(17, 20)
check_phase(73)
check_phase(181)
print('PASS: critical overlap, resonant common digit, sparse divisor bookkeeping')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: distinct-anchor overlap and shared digit, with nonshared control
phase 181: distinct-anchor overlap and shared digit, with nonshared control
PASS: critical overlap, resonant common digit, sparse divisor bookkeeping
~~~
