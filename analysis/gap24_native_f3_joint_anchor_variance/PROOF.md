# Native \(F_3\) variance and a joint anchor completion

Use the actual \(F_3\) base pool of the preceding residue-zero count (local proof SHA-256 `fa64607657200243a9c4629a994d85fed53aee8ca4faeb6f7813f91ae4569af5`). Thus \(g=1\), the primitive positive top has \(0<t<s\), \(X/10^6\le A=s^2+t^2\le X/1000\), \((s,t)\equiv(11,8)\bmod216\) and \((s,t)\equiv(4,1)\bmod5\). The phase is either \(73\) or \(181\bmod216\), separately. The norm satisfies \(m\equiv3\bmod5\) and a true split anchor \(q\in[X^b,2X^b)\) divides \(m(m+24)\), with \(\beta/2<b<\beta<1/87\). Keep every anchor label. Its positive hit magnitude is the original weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\), with every optional Brun variable retained. It obeys \(c/L\le w_q(A)\ll W_g(A)/L\), \(L=1+\log X\), by [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd). The signed physical interpretation and the role of the \(F_3\) variance are those of [#3113](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3) and [#3127](https://github.com/Samsen879/a303656/commit/0853111e07d2e4fdd9a0bd9ed8c0edd6e4ef760e).

**Results.** Uniformly in the actual real norm endpoints in \([X/4,2X]\), the error in the native weighted mass of a single anchor is \(O_\epsilon(X^{5/6+\epsilon})\). The new step is a single complete sum for the actual anchor root branch, which costs \(\sqrt q\) in place of \(q\) after pivot averaging. At real width \(X^{5/6+b+\eta}\le W\le X/100\), for fixed \(\eta>0\), the variance of the sharp \(F_3\) profile divided by its squared mean is at most \(9/112+o(1)\). At the critical \(H=CX^{2/3}\) the result separates the same density drift and removes nearby pivots and equal anchors from the error covariance. A bound for the remaining separated-pivot, different-anchor covariance is still needed at \(H\).

## A prime anchor on the same complete inverse sum

Use the original largest pivot \(Q=s\), other top coordinate \(u=t\), and bottom coordinates \(z=c'\), \(w=b'\), with \(Qw-uz=6\). The norms are
\[
 m=(Q-w)^2+(u+z)^2,\qquad
 m+24=(Q+w)^2+(u-z)^2 .
\]
First take \(q\nmid Q\), and choose \(\omega^2=-1\bmod q\). Factoring those two norms over the split field and using the determinant shows that the true anchor gate is the union of four branches
\[
 z=\eta\omega Q-\frac{6}{u-\epsilon\omega Q}\pmod q,
 \qquad \eta,\epsilon\in\{1,-1\},\quad u\ne\epsilon\omega Q.
 \tag{1}
\]
At a pole the corresponding branch is absent, since \(6\ne0\bmod q\). The roots for a fixed pole are distinct. The branches for opposite poles can coincide only at \(A=Q^2+u^2=\pm6\bmod q\). Subtract the repeated roots on those at most four \(u\)-residues; the phase and norm gate count each bottom address once.

Keep the phase and \(m=3\bmod5\) in a fixed marked modulus \(m_0=1080\). As in [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5), a fixed branch specifies \(u\bmod m_0\), a pivot bottom digit \(z_0\bmod e_0\), and a companion digit modulo \(d_0\), where \(d_0\) has the full prime powers of \(m_0\) supported on \(Q\) and \(e_0=m_0/d_0\). In \(z=z_0+e_0 z'\) the inverse class has modulus \(M_0=d_0Q\) and form \(\gamma\bar u+\eta_0\), with \(\gcd(\gamma,M_0)\) bounded by a fixed constant. Combine it with (1) modulo \(q\) in one class of \(z'\) modulo \(qM_0\), keeping the extra \(d_0\)-digits.

Here is the completion estimate for one real affine bottom interval in the \(u\)-interval. Apply the sawtooth approximation of #3106 at length \(qM_0\), with the Fejér majorant for either endpoint atom. For a nonconstant frequency \(h\), completion of a real affine twist and the fixed residue indicator yields a complete sum of the inverse phase times \(e(ku/(qM_0))\). CRT makes this a product. At \(M_0\) it is the usual inverse Kloosterman sum, bounded by \(X^\epsilon\sqrt{M_0(h,M_0)}\). At \(q\), translating by the branch pole gives a prime Kloosterman sum with inverse coefficient a unit times \(h\). For \(q\nmid h\) its bound is \(2\sqrt q\). For \(q\mid h\) use \(q\), giving a uniform bound \(2\sqrt{q(h,q)}\). Each collision correction instead has \(u\) fixed modulo \(q\), and contributes a \(q\)-factor of magnitude one. Completion of the interval with arbitrary real linear twist has logarithmic Fourier cost. The Fejér and sawtooth coefficient sums are absorbed by
\(\sum_{1\le h\le qM_0}\sqrt{(h,qM_0)}/h\ll \tau(qM_0)(1+\log(qM_0))\).
The result is \(O_\epsilon(X^\epsilon\sqrt{qQ})\) per fixed branch and affine piece, for either endpoint convention. The continuous main part at each actual top has exactly the number of genuine \(q\)-roots after the corrections in (1). One does not charge one independent interval completion to each \(u\bmod q\).

The weight \(w_q(Q^2+u^2)\) has polylogarithmic normalized Fourier norm, by the complete optional extraction in #3106 and the fixed local root factor \(1-R_q/q\). Expand it as in that proof and use the real-twist bound just established. This preserves the \(O_\epsilon(X^\epsilon\sqrt{qQ})\) estimate, including when the weight changes with the residue at \(q\).

If \(q\mid Q\), use the shared-digit completion of #3106 with the full modulus \(1080q\). It has \(O(q)\) phase and survivor branches per pivot, modulus \(O(qQ)\), and retains the companion digit modulo \(q\). Summing over \(q\mid Q\ll\sqrt X\) gives \(O_\epsilon(X^{3/4+\epsilon}\sqrt q)\) per affine piece, since the \(q\) branch factor is paid by the sparseness of these pivots. The same error bound follows by summing the joint completion over \(q\nmid Q\). This is a single-anchor estimate, valid for every eligible \(q\).

## The weighted interval and longer-window variance

Write \(\lambda_q(y)\) for the native smooth density of the \(r=3\) first mass in the preceding proof. Explicitly it is
\[
 \lambda_q(y)=\sum_{\rho}
 \frac{c_\alpha(\rho)R_q(A)w_q(A)}{1080q\sqrt A\sqrt{y-a_0}},
 \qquad a_0=A+36/A-12,
\]
over the original tops. Here \(c_\alpha(\rho)\) counts actual phase marks modulo \(216\); the norm residue \(3\bmod5\) has one root on each such top. The bounds \(\lambda_q\asymp1/(qL)\) and \(|\lambda_q'|\ll\lambda_q/X\) hold. Let \(M_q((Y_0,Y_1])\) be the positive native norm mass in the literal half-open interval with its exact labelled gate. On the stated tops the two bottom disk endpoints are smooth in \(u/Q\) with second derivatives \(O(\sqrt X)\) throughout \(Y_i\in[X/4,2X]\). Matching affine secants on \(K\) pieces therefore introduces strips of width \(O(\sqrt X/K^2)\). The zero-strip weight is \(O(X/(qK^2L))\) by the positive \(W_g\) top count. Apply the joint completion to the cuts and the strips. With \(K=\lceil X^{1/12}q^{-1/2}\rceil\) the resulting estimate is
\[
 M_q((Y_0,Y_1])=\int_{Y_0}^{Y_1}\lambda_q(y)\,dy
  +O_\epsilon\!\left(\frac{X}{qK^2L}
                   +X^{3/4+\epsilon}K\sqrt q\right)
 =\int_{Y_0}^{Y_1}\lambda_q(y)\,dy+O_\epsilon(X^{5/6+\epsilon}).
 \tag{2}
\]
The true affine cut is real and the closed-disk difference has the original atom convention. All constants are independent of \(Y_0,Y_1,q\) in the stated ranges.

Write \(\lambda=\sum_q\lambda_q\) and \(\Lambda_W(Z)=\int_Z^{Z+W}\lambda(y)\,dy\). Let \(F_W(Z)\) denote the actual sharp native \(F_3\) count at width \(W\) with the original bulk \(a_0\le Z-H\). This bulk condition is automatic on the stated sector and start range. The sharp atoms are included at \(Z=m-W\) and excluded at \(Z=m\). For \(W\le X/100\), (2) gives
\[
 F_W(Z)=\Lambda_W(Z)+O_\epsilon(X^{5/6+b+\epsilon})
\]
uniformly in real \(Z\in J\subset[X/3,X]\). For \(W\ge X^{5/6+b+\eta}\), fixed \(\eta>0\), the error is \(o(W/L^2)\) by using smaller \(\epsilon\). The mean square and variance can therefore be compared exactly with those of \(\Lambda_W\), with error \(o(W^2/L^4)\).

The smooth density retains its actual drift over any real \(J\). Since \(0\le a_0\le X/1000\), for the \(y\)-range of these windows its maximum to minimum ratio is bounded by
\[
 \sqrt{\frac{1+1/100}{1/3-1/1000}}<7/4
\]
term by term in the positive sum. This bounds the range ratio of \(\Lambda_W\) as well. A positive profile with range ratio \(R\) has variance divided by squared mean at most \((R-1)^2/(4R)\), by optimizing \((M-\overline F)(\overline F-m)/\overline F^2\) on the range \([m,M]\). Thus \(V_3(W)/(\mathbb E_J F_W)^2\le9/112+o(1)\). The conclusion gives \(V_3(W)<(1-\delta)(\mathbb E_J F_W)^2\) at this longer scale, for instance with \(\delta=9/10\) for large \(X\). The available width here exceeds the original \(H=CX^{2/3}\) by a factor of order \(X^{1/6+b+\eta}\).

## Separation of the arithmetic variance at the critical width

Now use \(W=H\), \(\Delta=|J|\ge GX^{17/20}\), and write \(\Lambda=\Lambda_H\), \(F=F_H\). Index \(F=\sum_{Q,q}F_{Q,q}\) by actual pivot and anchor. Let \(\Lambda_{Q,q}\) denote its part of the continuous density window above and \(R_{Q,q}=F_{Q,q}-\Lambda_{Q,q}\), \(R=\sum R_{Q,q}\). Denote normalized covariance on \(J\) by \(\operatorname{Cov}_J\). For every real \(J'\subset J\),
\[
 \left|\int_{J'}R(Z)\,dZ\right|\ll_\epsilon H X^{5/6+b+\epsilon}.
\]
This is Fubini in the true shifted window, applying (2) to the shifted norm intervals of \(J'\) and then summing the anchors. It includes endpoints through the sharp rule \(Z<m\le Z+H\). With \(\epsilon\) small enough that \(5/6+b+\epsilon<17/20\), this controls the mean error by \(o(H/L^2)\). The covariance with \(\Lambda\) is \(o(H^2/L^4)\) by integration by parts using the prefix bound and the bounded variation \(O(H/L^2)\) of \(\Lambda\). Its own variance has the same drift bound \(9/112\) relative to squared mean.

At a fixed pivot \(Q\), there are \(O(\sqrt X)\) native rows and \(O(1)\) shifts per row at any critical start, since \(A\asymp X\) and \(Z-a_0\asymp X\). Each physical norm in the window has only \(O_b(1)\) hit anchors, since \(m(m+24)=O(X^2)\). The magnitude of the exact weight on each is \(O((1+\log L)/L)\). The total over an interval of \(T+1\) pivots, where \(T\ge1\), therefore has pointwise bound \(O((T+1)\sqrt X(1+\log L)/L)\), also for the continuous mass using its derivative formula. The average total mass is \(O(H/L^2)\) by the prefix estimate. Bounding \(|R_{Q,q}|\) by the actual positive mass plus its continuous mass yields
\[
 \sum_{\substack{|Q-Q'|\le T\\ q,q'}}
    |\operatorname{Cov}_J(R_{Q,q},R_{Q',q'})|
 \ll \frac{H(T+1)\sqrt X(1+\log L)}{L^3}.
\]
The two products in the covariance are paid by the same pointwise band bound and the averaged total mass. Take \(T=X^{1/6-\delta}\) for any fixed \(0<\delta<1/6\). This is a power saving relative to \(H^2/L^4\). The grouped same-anchor covariances are also negligible: [#3113](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3) gives \(\mathbb E_J F_q^2\ll H^2/(q^2L^2)\) by the native local weighted count and the fixed-rank short survivor count, and the continuous term satisfies the same bound. Summing gives \(O(H^2/(X^bL^3))\). Removing equal anchors first and then nearby pivots makes no assumption about signs of their individual covariances.

Consequently the critical variance satisfies the genuine pivot reduction
\[
 V_3(H)=\operatorname{Var}_J\Lambda+
 \sum_{\substack{q\ne q'\\ |Q-Q'|> X^{1/6-\delta}}}
         \operatorname{Cov}_J(R_{Q,q},R_{Q',q'})
 +o(H^2/L^4).
 \tag{3}
\]
This isolates the missing arithmetic two-point sum on separated native pivots and distinct anchors. Its residuals are errors from the two true affine-completed marked endpoints in (2), so the frequency form involves products of their inverse classes modulo \(qM_0\) and \(q'M'_0\), rather than another positive count or a same-anchor term. A sufficient input for \(V_3(H)<(1-\delta')(\mathbb E_JF)^2\) is an upper bound for the sum in (3) by \((1-\delta'-9/112-\kappa)(\mathbb E_JF)^2\) for fixed positive \(\delta',\kappa\). The one-point completion and the existing general \(O(H^2/L^4)\) bound do not supply it. In particular the longer-window estimate does not settle the original residue-zero ratio.

## Offline control

The embedded replay verifies the four rational branches and their collision corrections over actual split primes, and tests the prime-frequency degeneracy that requires the \(\gcd(h,q)\) factor. It checks the joint CRT inverse formula and the extra anchor digit at a shared pivot on native \(m\equiv3\bmod5\) addresses in both phases, with both physical atoms. It also checks the scaling inequalities.

~~~python
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod


def split_root(q):
    return next(v for v in range(q) if (v*v+1) % q == 0)


def rational_branches(q, pivot, u):
    omega = split_root(q)
    return Counter((eta*omega*pivot-6*pow((u-epsilon*omega*pivot) % q, -1, q)) % q
                   for eta in (-1, 1) for epsilon in (-1, 1)
                   if (u-epsilon*omega*pivot) % q)


def direct_gate(q, pivot, u):
    permitted = set()
    for z in range(q):
        w = (6+u*z)*pow(pivot, -1, q) % q
        m1 = (pivot-w)**2+(u+z)**2
        m2 = (pivot+w)**2+(u-z)**2
        assert (m2-m1-24) % q == 0
        if m1*m2 % q == 0:
            permitted.add(z)
    return permitted


def check_field(q):
    collisions = poles = 0
    for pivot in range(1, q):
        for u in range(q):
            labelled = rational_branches(q, pivot, u)
            assert set(labelled) == direct_gate(q, pivot, u)
            if any(n > 1 for n in labelled.values()):
                collisions += 1
                assert (pivot*pivot+u*u) % q in (6 % q, -6 % q)
            if (pivot*pivot+u*u) % q == 0:
                assert len(labelled) == sum(labelled.values()) == 2
                poles += 1
    assert collisions and poles
    h = q
    # At this frequency and zero linear coefficient the prime sum is q-1.
    histogram = Counter(h*pow(x, -1, q) % q for x in range(1, q))
    assert histogram == {0: q-1} and (q-1)**2 > 4*q
    return collisions, poles


def actual_address(phase, q, shared):
    start_shift = {73: 370, 181: 100}[phase]
    k = next(k for k in range(3, 3+5*q, 5)
             if ((11+216*k) % q == 0) == shared)
    s, t = 11+216*k, 8+216*k
    assert gcd(s, t) == 1 and 2*(s-t) == 6 and (s*s+t*t) % 5 == 2
    a = s*s+t*t
    def norm(j):
        return a+(2+j*s)**2+(2+j*t)**2-12
    j = next(j for j in range(start_shift, start_shift+540*q, 540)
             if norm(j)*(norm(j)+24) % q == 0)
    z, w, m = 2+j*s, 2+j*t, norm(j)
    assert s*w-t*z == 6
    assert (m % 216, m % 5) == (phase, 3)
    assert ((s-w)**2+(t+z)**2, (s+w)**2+(t-z)**2) == (m, m+24)

    mod = 1080*q if shared else 1080
    prime_powers = [(2, 8), (3, 27), (5, 5)]
    if shared:
        prime_powers.append((q, q))
    d = prod(power for p, power in prime_powers if s % p == 0)
    e, conductor = mod//d, d*s
    z0 = z % e
    actual = (z-z0)//e
    inverse = pow(e, -1, conductor)*((s*(w % d)-6)*pow(t, -1, conductor)-z0)
    assert (actual-inverse) % conductor == 0
    if shared:
        bad = []
        for lift in range(1, q):
            wrong_z = z0+e*(actual+s*lift)
            wrong_w = (6+t*wrong_z)//s
            assert s*wrong_w-t*wrong_z == 6 and (wrong_w-w) % q != 0
            wrong_norm = (s-wrong_w)**2+(t+wrong_z)**2
            bad.append(wrong_norm*(wrong_norm+24) % q != 0)
        assert any(bad)
    else:
        assert z % q in rational_branches(q, s, t)
        residue_q = (z % q-z0)*pow(e, -1, q) % q
        combined = inverse+conductor*((residue_q-inverse)*pow(conductor, -1, q) % q)
        assert (actual-combined) % (q*conductor) == 0

    height = F(31, 3)
    a0 = a+F(36, a)-12
    disp = F((s*z+t*w)**2, a)
    assert disp == m-a0
    def disk(endpoint):
        return int(disp <= endpoint-a0)
    assert disk(m)-disk(m-height) == 1 and disk(m+height)-disk(m) == 0


for q in (13, 29, 37):
    collisions, poles = check_field(q)
    print(f'q={q}: rational union exact; {collisions} collision cases and {poles} poles verified')
for phase in (73, 181):
    actual_address(phase, 29, False)
    actual_address(phase, 29, True)
    print(f'phase {phase}: unshared CRT, shared digit, residue 3 and both atoms passed')
assert F(5, 6)+F(1, 87) < F(17, 20)
assert F(101, 100)/(F(1, 3)-F(1, 1000)) < F(49, 16)
assert (F(7, 4)-1)**2/(4*F(7, 4)) == F(9, 112) < F(1, 10)
print('PASS: native anchor completion and variance-scale controls')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
q=13: rational union exact; 24 collision cases and 24 poles verified
q=29: rational union exact; 52 collision cases and 56 poles verified
q=37: rational union exact; 72 collision cases and 72 poles verified
phase 73: unshared CRT, shared digit, residue 3 and both atoms passed
phase 181: unshared CRT, shared digit, residue 3 and both atoms passed
PASS: native anchor completion and variance-scale controls
~~~
