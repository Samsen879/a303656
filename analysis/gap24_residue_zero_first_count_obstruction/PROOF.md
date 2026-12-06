# What the first counts determine in the gap-24 residue-zero cell

Use the actual \(5\)-label regrouping of [#3127, exact head 0853111e07d2e4fdd9a0bd9ed8c0edd6e4ef760e](https://github.com/Samsen879/a303656/commit/0853111e07d2e4fdd9a0bd9ed8c0edd6e4ef760e). Its local proof SHA-256 is `d46b6232c5f6fa405be52ee40d755785ac5551ee4ab4ffb47a6bb94fded3f2b7`. Keep each original phase \(73,181\bmod216\), the full signed endpoint kernel, real \(J=[U,V]\subset[X/3,X]\) of length \(\Delta\ge GX^{17/20}\), \(G=\log\log X\), \(H=CX^{2/3}\), \(B=H/G\), \(L=1+\log X\), and the original split anchor dyad \([X^b,2X^b)\), \(\beta/2<b<\beta<1/87\). In this note the base labels are the individual anchors \(q,q'\) on their true hit branches, with the two allowed \(5\)-extensions from #3127 when regrouping. This is the positive base pool for the residue-zero comparison. Other labels in the original family are outside the ratio asserted here.

**Result.** The actual first masses in norm residues \(0,1,3\bmod5\) in this natural high-top sector have ratios \(2:2:1\), with a uniform relative \(O(1/G)\) error. This determines the constant Fourier component of the actual three start profiles. The ratio \(S_h:S_m\) also depends on their nonzero-mode energy. In fact the present first-count estimates, even with the same smooth main density for every anchor as on native rows and the short positive upper counts, permit two labelled comparison models with \(S_h/S_m=8+o(1)\) and \(S_h/S_m=24/11+o(1)\). These lie on opposite sides of the coprime cancellation threshold \(4\). The comparison models satisfy the counting estimates and the physical overlap rule. Their addresses are model atoms on the required congruences, rather than claims about native determinant multiplicities.

## The actual weighted first profile

Use the native sector of #3127 with \(g=1\), primitive positive top \(0<t<s\), \(X/10^6\le A=s^2+t^2\le X/1000\), \((s,t)\equiv(11,8)\bmod216\), and \((s,t)\equiv(4,1)\bmod5\). Let \(c_\alpha(\rho)\) count actual phase marks modulo \(216\) on that determinant row. There are \(\gg X\) such tops, and \(c_\alpha(\rho)\ge1\) in each phase. The top sector is in the bulk throughout \(J\). On a true \(q\)-hit put
\[
 w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)>0.
\]
On every top in the sector \(c/L\le w_q(A)\ll W_g(A)/L\), by the actual low-occupancy sign and product bounds of [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd). This is the complete optional coefficient. It has polylogarithmic normalized Fourier norm at fixed pivot, by the actual marked polynomial argument in [#3106](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5), including the local factor \(1-R_q/q\).

For \(y\in[X/4,2X]\) define the common continuous density
\[
 \lambda_q(y)=
 \sum_\rho
  \frac{c_\alpha(\rho)R_q(A)w_q(A)}
       {216\cdot5q\sqrt A\,\sqrt{y-a_0}}.
 \tag{1}
\]
The sum is over native tops in the sector, counted once. This formula is the derivative of the two closed bottom disk lengths divided by the true marked period and pivot. The factor at \(5\) has not yet counted its roots. The numbers of roots for norm residues \(0,1,3\) are \(n_0=n_1=2,n_3=1\), as in #3127, and multiply (1) by CRT with the phase and \(q\). Uniformly
\[
 \lambda_q(y)\asymp 1/(qL),\qquad
 |\lambda_q'(y)|\ll \lambda_q(y)/X.
\]
For the first statement use the \(\gg X\) native tops, actual phase and split root counts, the coefficient lower bound, and \(\sum_{\rho}W_g(A)\ll X\) for the upper bound. The derivative statement follows term by term from \(y-a_0\asymp X\) with positive summands.

Let \(M_{r,q}(I)\) be the positive mass with exact physical norm in a real interval \(I\subset[X/4,2X]\), true \(q\)-hit and norm residue \(r\). Then the actual graded-affine cuts give
\[
 M_{r,q}(I)=n_r\int_I\lambda_q(y)\,dy
  + O_\epsilon\left(\frac{X}{qK^2L}+X^{3/4+\epsilon}Kq\right),
 \qquad K=\lceil X^{3/40}\rceil .
 \tag{2}
\]
To verify the use of the weight, on the boundary strips bound \(w_q\) by \(W_g/L\) and use the weighted top count, with strip width \(O(\sqrt X/K^2)\). At the affine completion stage keep the exact weight and all shared digits. The Fourier norm and shared-pivot sum from #3106 give the second error with fixed factor \(5\) absorbed. The zero term is precisely the differentiated disk mass (1), without taking absolute values in the optional extraction. The half-open norm intervals are actual differences of closed disks. Both errors are \(O(X^{17/20}/(qL))\) uniformly in the anchor range, since \(3/4+3/40+2/87+1/1024<17/20\).

The positive sharp start profile \(F_r(Z)\) sums these labelled weights over \(Z<m\le Z+H\), keeping the original bulk. Let \(\mu_r=\Delta^{-1}\int_J F_r(Z)\,dZ\), and \(\lambda=\sum_q\lambda_q\). For any norm not in the two end strips, the integrated sharp weight equals \(H\mathbf1_{U<m\le V}\). The strip error is \(O(H^2(1+\log L)/(\Delta L^2))\) by the true fixed-rank short gate count and the pointwise \(W_g\) envelope. Thus (2) gives
\[
 \mu_r=n_r\,\mu+O(H/(L^2G)),\qquad
 \mu=\frac{H}{\Delta}\int_U^V\lambda(y)\,dy\asymp H/L^2 .
 \tag{3}
\]
This is norm-resolved and anchor-resolved first information. It does not assume a uniform law within individual physical windows of width \(H\).

## The two-point quantity that is missing

On the true difference-zero residue cell \(m_j-m_i=0\bmod5\), write \(S_r\) for the actual ordered distinct-row, different-anchor overlap mass with both norms of residue \(r\) and separation strictly between \(B\) and \(H-B\). Let \(S_h=S_0+S_1\), \(S_m=S_3\). The exact support for each address is \(J\cap[m-H,m)\cap[a_0+H,\infty)\); in this sector the last cut is automatic from the original \(a_0\), since all \(Z\in J\) are in the bulk. The uncut two-point sum for residue \(r\) is \(\Delta^{-1}\int_J F_r^2\). Removing the same rows, equal anchors and both separation edges by the absolute bounds of [#3113](https://github.com/Samsen879/a303656/commit/3228d51382f0d1e7d4722868ac775edf40dff9b3) and [#3118](https://github.com/Samsen879/a303656/commit/7ba24a8ca6d9dc396f19eade6aebb03e71fb0967) costs \(O(H^2/(L^4G))\). Write \(V_r=\Delta^{-1}\int_J|F_r-\mu_r|^2\). Then
\[
 \begin{aligned}
 S_h &= 8\mu^2+V_0+V_1+O(H^2/(L^4G)),\\
 S_m &= \mu^2+V_3+O(H^2/(L^4G)),\\
 S_h-4S_m &= 4\mu^2+V_0+V_1-4V_3+O(H^2/(L^4G)).
 \end{aligned}
 \tag{4}
\]
The \(4:1\) ratio of masses in (3) would correspond to \(8:1\) in a uniform profile of this cell, since equal-residue pairs square the two hit components separately. For the actual coprime label grouping the correction is \(-4(S_h-4S_m)/7\).

The missing input is control of fluctuation energy at the physical window scale. For example \(V_r=o(H^2/L^4)\) for the three residues would give \(S_h/S_m=8+o(1)\). The weaker \(V_3\le(1-\delta)\mu^2\) for any fixed \(\delta>0\) would already give a strictly signed coprime correction, without any upper saving on \(V_0,V_1\). The inherited total \(O(H^2/L^4)\) gives only \(V_r=O(H^2/L^4)\), with no requisite leading comparison.

## Label-resolved models with the same first main terms

The following construction is a counterexample to inference from those counting estimates. Use the exact densities in (1), the same real \(X,H,B,J\), and both phases separately. For each split anchor \(q\) and each \(r=0,1,3\), put model atoms at the true congruences
\[
 m\equiv\alpha\bmod216,\qquad m\equiv r\bmod5,\qquad m\equiv0\bmod q
 \quad (m\in[X/4,2X]).
\]
They have spacing \(d_q=1080q\). Each atom retains its anchor label and has real norm \(m\). The prescribed half-open support is the physical support \(J\cap[m-H,m)\) with a bulk threshold below \(X/500\). It keeps both physical atoms. For this comparison use weights \(n_r d_q\lambda_q(m)f_r(m)\), bounded by \(O(1/L)\) per label, and the negative base sign of an anchor hit if signs are assigned. Both allowed \(5\)-label coefficients may be attached by the exact #3127 ratio for \(A=2\bmod5\). Equal anchors are still excluded in the pair comparison. These model atoms have the correct phase and true anchor hit congruences. They do not assert native determinant realizability or an actual Brun coefficient for the modulated mass.

In the flat model all \(f_r=1\). In the pulsed model keep \(f_0=f_1=1\) and set \(f_3=4\) on the first \(4H\) of each period of length \(16H\), and zero on its other \(12H\). This changes the positive mass within cells while keeping the same mean profile for each residue and anchor. For any real norm interval \(I\) of length \(E\), a mesh interval has lattice count error at most a constant. Summing on the \(O(1+E/H)\) constant pulse pieces and using the variation bound on \(\lambda_q\), the difference between the atom sum and \(n_r\int_I \lambda_q f_r\) is \(O((1+E/H)/L)\). The mean-zero pulse deviation has a primitive bounded by \(O(H)\). Integration by parts with (1) bounds the difference from \(n_r\int_I\lambda_q\) by \(O(H/(qL))\). Thus both comparison models match the actual first main terms in (2), with errors comfortably within its budget on intervals \(E\ge GX^{17/20}\). They have the same labelled short upper bounds used for the pair edge estimates. In particular one CRT progression contributes \(O((Y/q+1)/L)\) in any physical interval of length \(Y\ge B\). Adding a true split survivor condition gives at most a fixed-rank number of progressions with modulus \(1080\,\operatorname{lcm}(q,r')\) up to fixed factors at \(5\). Summing over \(q\) uses \(\sum_q1/q\ll1/L\) and \(\#\{q\}=O(X^b)\), so the resulting short upper charge is \(O(Y/(r'L))\) for the anchored labelled mass, with harmless fixed constants. These bounds do not encode the order of the pulses.

The exact sharp window in the start variable averages the pulse by
\[
 g_r(Z)=\frac1H\int_Z^{Z+H} f_r(y)\,dy.
\]
This is a box convolution. On a period \(16H\) its Fourier multiplier at integer frequency \(k\ne0\) is \((e^{2\pi i k/16}-1)/(2\pi i k/16)\), with zero-mode multiplier one. Thus nonzero modes survive the physical averaging although they are invisible in the coarse first counts. The model sharp mass at every actual \(Z\in J\) is
\[
 n_r H\lambda(Z)g_r(Z)
 +O\bigl(H^2/(XL^2)+X^b/L\bigr),
\]
by the slow density and an interval count at each anchor, even when it cuts a pulse or hits a lattice atom.

The periodic squared mean of the flat profile is one. The pulsed profile has a plateau of height \(4\) of length \(3H\), and linear ramps of length \(H\) at each end. Its squared mean is \((16\cdot3+2\cdot16/3)/16=11/3\). These are used only to integrate the periodic factor on the original real \(J\). The error from replacing it by that mean in the \(\lambda^2\)-weighted integral is \(O((H/\Delta+H/X)/L^4)\) by a bounded periodic primitive and the derivative bound. Equal anchor pairs have the upper cost \(O(H^2/(X^bL^3))\) by the per-label window upper bound. The two overlap edges again cost \(O(HB/L^4)\), since the pulse height is bounded and the short interval lattice bounds hold. Assigning one formal row per norm removes the same-row terms at the lower edge. Consequently, with \(\mathcal C_J=H^2\Delta^{-1}\int_J\lambda(Z)^2\,dZ\asymp H^2/L^4\), the true middle-band model overlap masses satisfy
\[
 (S_h,S_m)=(8\mathcal C_J,\mathcal C_J)+o(\mathcal C_J)
 \quad\hbox{and}\quad
 (S_h,S_m)=(8\mathcal C_J,(11/3)\mathcal C_J)+o(\mathcal C_J),
\]
respectively. The \(o(\mathcal C_J)\) bounds are uniform over the allowed real \(J\) and both phases. These examples prove that identical labelled first main terms and the available short upper bounds cannot determine even the sign of \(S_h-4S_m\). An actual two-point saving, or a sharper variance relation as in (4), is still needed in the native residue-zero cell. The argument makes no assertion about the net signs of the other separation cells or of the whole middle band.

## Replay

The embedded exact arithmetic checks the box energy and a rational CRT-grid control with two distinct anchor labels. The grid control preserves the actual half-open supports, residue labels and middle separation, on a scaled finite sample. It compares flat and pulsed pair masses by direct overlap, with the same exact per-label mass in every full period. The native first ratio and the asymptotic comparison models are proved above.

~~~python
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import gcd, lcm

ANCHORS = (29, 37)
H = lcm(*(1080*q for q in ANCHORS))
PERIOD = 16*H
SCALE = 224
B_TICK = SCALE*H//32


def crt(a, s, b, p):
    return a+s*((b-a)*pow(s, -1, p) % p)


def progression(phase, residue, q, lo, hi):
    base = crt(crt(phase, 216, residue, 5), 1080, 0, q)
    period = 1080*q
    first = ((lo//SCALE-base)//period+1)*period+base
    for m in range(first, hi//SCALE+1, period):
        assert lo < SCALE*m <= hi
        assert (m % 216, m % 5, m % q) == (phase, residue, 0)
        yield SCALE*m


def weight(m, u, residue, pulsed):
    if residue != 3:
        return 2
    if not pulsed:
        return 1
    return 4*int((m-u) % (SCALE*PERIOD) < SCALE*4*H)


def cross_sum(xs, ys, u, v, residue, pulsed):
    total = 0
    h = SCALE*H
    for m in xs:
        wm = weight(m, u, residue, pulsed)
        if not wm:
            continue
        k0 = bisect_right(ys, m-h+B_TICK)
        k1 = bisect_left(ys, m+h-B_TICK)
        for j in range(k0, k1):
            n = ys[j]
            if abs(m-n) <= B_TICK:
                continue
            assert abs(m-n) < h-B_TICK
            wn = weight(n, u, residue, pulsed)
            overlap = max(0, min(v, m, n)-max(u, m-h, n-h))
            total += wm*wn*overlap
    # Both orders, with distinct anchor labels.
    return F(2*total, v-u)


def verify_box_energy():
    # Units here are H. The box profile has two unit ramps and a
    # length-three plateau of height four on its period of length sixteen.
    segments = ((F(1), F(0), F(4)), (F(3), F(4), F(4)),
                (F(1), F(4), F(0)), (F(11), F(0), F(0)))
    mean = sum(length*(a+b)/2 for length, a, b in segments)/16
    mean_square = sum(length*(a*a+a*b+b*b)/3 for length, a, b in segments)/16
    assert mean == 1 and mean_square == F(11, 3)


def fixture(phase):
    X = 10**12
    u = SCALE*(X//2)+SCALE//7
    v = u+4*SCALE*PERIOD
    assert SCALE*X//3 < u < v < SCALE*X
    assert SCALE*X//100+SCALE*H < u
    by_model = [[], []]
    for r in (0, 1, 3):
        lists = [list(progression(phase, r, q, u, v+SCALE*H)) for q in ANCHORS]
        for q in ANCHORS:
            for k in range(4):
                a, b = (u+SCALE*PERIOD*j for j in (k, k+1))
                period_atoms = list(progression(phase, r, q, a, b))
                assert sum(weight(m, u, r, False) for m in period_atoms) == sum(
                    weight(m, u, r, True) for m in period_atoms)
        for m in lists[0][:2]:
            start_upper, start_lower = m-SCALE*H, m
            assert start_upper < m <= start_upper+SCALE*H
            assert not start_lower < m <= start_lower+SCALE*H
        for pulsed in (False, True):
            result = cross_sum(*lists, u, v, r, pulsed)
            by_model[pulsed].append(result)
    assert gcd(*ANCHORS) == gcd(ANCHORS[0], 5*ANCHORS[1]) == 1
    flat, pulse = [(a+b)/c for a, b, c in by_model]
    assert F(79, 10) < flat < F(81, 10)
    assert F(2) < pulse < F(5, 2)
    assert flat > 4 > pulse
    print(f'phase {phase}: same labelled first counts, flat ratio > 4, pulsed ratio < 4')


verify_box_energy()
fixture(73)
fixture(181)
print('PASS: box energy 11/3 and true half-open middle-band overlap controls')
~~~

Run the block with:

~~~sh
awk '/^~~~python$/{run=1;next} /^~~~$/{if(run) exit} run' PROOF.md | python3 -I -B -
~~~

Expected output

~~~text
phase 73: same labelled first counts, flat ratio > 4, pulsed ratio < 4
phase 181: same labelled first counts, flat ratio > 4, pulsed ratio < 4
PASS: box energy 11/3 and true half-open middle-band overlap controls
~~~
