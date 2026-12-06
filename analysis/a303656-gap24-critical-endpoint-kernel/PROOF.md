# The critical Gap-24 endpoint kernel and a horizontal-completion obstruction

Work in either native phase \(73,181\bmod216\), in the original primitive chart
\((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), \(Qw-uz=6\).
Keep the true norm residues \(0,1,3\bmod5\), a true split anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), and its actual Brun weight \(w_q(A)\). Put \(E=1080\), \(H=CX^{2/3}\), \(L=1+\log X\), \(W=1+\log L\), \(G=\log\log X\). At every real start the physical hit is \(Z<m\le Z+H\) together with the original bulk cut \(a_0+H\le Z\), \(a_0=A+36/A-12\). In this high-top chart the bulk cut is automatic on the specified range for large \(X\).

**Result.** For every real \(J=[Z,Z+H]\subset[X/3,X]\), the exact start-average kernel can be replaced by two linear tents on every native anchor progression. For weights \(w_q(A)^k\), \(k=1,2\), this costs \(O(H^2 W^k/(qX L^k))=o(H/(qL^k))\) per anchor. The tents keep their actual moving centers and widths. There is still a critical band \(|h|\asymp qX/H\) where the combined endpoint coefficient mass is bounded below uniformly, even with both original signed determinant branches included. On a dense set of genuine nonshared pivots, the sum of horizontal Fourier maxima in that band is at least \(cX^{3/4}/(L\sqrt W)\) for the original first weights. This exceeds the first-mass critical scale \(H/(qL)\). It is an obstruction to taking horizontal maxima and then absolute frequency and pivot sums. The signed horizontal term at its actual phase remains the missing estimate.

## 1. The completion cost that separates the two scales

In the shorter-gap proof, a single true anchor and an actual norm interval are completed at a pivot \(Q\) with modulus \(qQ\). At a nonshared pivot the joint anchor branch costs \(\sqrt{qQ}\) up to the divisor and logarithmic factors. At \(q\mid Q\) there are \(O(q)\) companion branches, paid in the sum over those fewer pivots. Even with one affine piece, the resulting separate-pivot upper budget is \(X^{3/4}\sqrt q\) up to logarithms. The first main mass at critical length is only of order \(H/(qL)\). With \(K\) affine pieces the completed budget is \(X^{3/4}\sqrt q K\) up to logs and the positive strip zero term is \(X/(qK^2L)\). The choice \(K\asymp X^{1/12}q^{-1/2}\) pays both at the earlier \(X^{5/6}\) scale per anchor. This audit isolates the horizontal completed sum rather than attempting a finer choice of \(K\). [Verified shorter-gap calculation](../a303656-gap24-shorter-good-start-gaps/PROOF.md) · [Original joint anchor branch](../a303656-gap24-native-f3-variance/PROOF.md)

## 2. Exact both-endpoint reduction at an \(H\)-long start interval

The determinant gives \(w=(6+uz)/Q\) and hence
\[
 m(z)=a_0+\frac{A}{Q^2}(z-z_c)^2,\qquad z_c=-6u/A.
\]
Fix \(J=[Z,Z+H]\). The overlap of the two actual half-open supports gives
\[
 \Phi_Z(m)=\frac{|J\cap[m-H,m)|}{H}
          =T\!\left(\frac{m-Z-H}{H}\right),\qquad T(y)=(1-|y|)_+ .
 \tag{1}
\]
In particular the start average vanishes at the two norm ends \(m=Z,\ Z+2H\); the sharp window remains lower-open and upper-closed before integration. This formula combines the physical start cuts and the full original \(H\)-window, without moving any atom.

Fix a genuine phase, residue and anchor branch. Write \(z=z_E+E y\) for its phase digit and let \(P=qQ\), so the true admissible \(y\)'s have one class \(\nu_{Q,u}\bmod P\) in that branch. For \(q\mid Q\), one may equivalently fix the actual companion digit in \((z,w)+t(Q,u)\); the full \(z\) step is still \(EP\). For \(q\nmid Q\), \(\nu_{Q,u}\) is the original CRT inverse phase from the determinant class modulo \(Q\) and the anchor root modulo \(q\). In the normalized coordinate \(x=y/P\), periodize the real function:
\[
 K_{Q,u}(x)=\sum_{j\in\mathbb Z}\Phi_Z\bigl(m(z_E+EP(x+j))\bigr).
 \tag{2}
\]
Its value at \(\nu_{Q,u}/P\) is exactly the branch's start-average count before the true \(w_q(A)^k\) factor. Each row coefficient is constant along its branch. The continuous kernel has an absolutely convergent Fourier expansion: it is piecewise smooth and continuous, with derivative of bounded variation. Thus (2) uses the exact original counts, including any branch whose bottom is at an endpoint.

Let \(Y_*=Z+H\) and
\[
 z_\pm=z_c\pm Q\sqrt{(Y_*-a_0)/A},\qquad
 \ell=\frac{H Q}{2\sqrt{A(Y_*-a_0)}},\qquad d=\frac{\ell}{EP}.
\]
Replace the two pieces of (1) by
\[
 T\!\left(\frac{z-z_+}{\ell}\right)+T\!\left(\frac{z-z_-}{\ell}\right).
 \tag{3}
\]
Near either center, the exact quadratic remainder divided by \(H\) is \(O(H/X)\) on the union of the exact and linear tent supports. Since \(T\) is \(1\)-Lipschitz, the pointwise error in the bottom variable is \(O(H/X)\), with both exact and approximate supports contained in a literal norm interval of length \(O(H)\) near \(Z\). Each branch is counted on its original arithmetic progression. The positive one-anchor short count on this enlarged interval is \(O(H/q)\), so using the true weight envelope gives the stated error \(O(H^2W^k/(qXL^k))\) in the full anchor average. This is a bound on actual hit counts after the tent replacement. For the zero Fourier term the same error follows by integrating in \(x\): the support length is \(O(H/(qX))\) per top and there are \(O(X)\) tops. Thus the vertical curvature inside the short window costs a power saving, without linearizing the moving center as a function of \(u\). [Original fixed-resultant positive short count](../a303656-gap24-one-prime-survivor-log/PROOF.md)

Put \(x_\pm=(z_\pm-z_E)/(EP)\) and \(e(t)=e^{2\pi it}\). The nonzero Fourier coefficient of the periodization of (3) is exactly
\[
       d\,\left(\frac{\sin(\pi h d)}{\pi h d}\right)^2
                \bigl(e(-hx_+)+e(-hx_-)\bigr).
 \tag{4}
\]
The formula includes the two signed determinant branches. Their actual separation and phase offsets remain in (4). Thus the remaining signed first-mass discrepancy at \(H\)-long start-average length is, up to the proved saving, the sum of the *original* \(w_q(A)^k\) times (4) times \(e(h\nu_{Q,u}/P)\) over nonzero \(h\) and actual tops and branches. The same formula with \(\widehat K_{Q,u}(h)\) from (2) is exact before linearization.

## 3. A native lower bound on the endpoint band and the horizontal-max budget

Write \(\delta_0=H/(qX)\). Both \(d\) and the support width of each exact branch in (2) are \(\asymp\delta_0\), with fixed chart constants independent of the start or top. This follows from \(dm/dx\asymp qX\) on either physical branch. Since each unperiodized tent has height one and has height at least \(1/2\) on an interval of length \(\gg\delta_0\), its periodization, or the sum of both periodized branches, has
\[
 \|K\|_1\ll\delta_0,\qquad
 \|K\|_2^2\gg\delta_0,\qquad
 \operatorname{Var}(K)\ll1.
\]
All statements hold as well for (3). Positivity keeps the lower bound if the two bumps overlap on the circle. Hence \(|\widehat K(h)|\ll\delta_0\) for every \(h\), and \(|\widehat K(h)|\ll 1/|h|\) for \(h\ne0\). By Parseval, the sum of squares for \(|h|<c_1/\delta_0\) is \(O(c_1\delta_0+\delta_0^2)\), and that for \(|h|>c_2/\delta_0\) is \(O(\delta_0/c_2)\). Choose fixed sufficiently small \(c_1>0\) and large \(c_2\). On the common band
\(\mathcal H=\{h:c_1/\delta_0\le |h|\le c_2/\delta_0\}\)
the squared sum is \(\gg\delta_0\); dividing by the upper bound on a coefficient gives
\[
                  \sum_{h\in\mathcal H}|\widehat K(h)|\gg1.
 \tag{5}
\]
This band lies within \(|h|<qQ\) for all sufficiently large \(X\). Thus combining two physical endpoints, doing the exact short start average, and even retaining both physical branches does not give a power saving in absolute nonzero coefficient mass. The same bounded-variation argument applies to the sharp periodized window indicator for the nonzero coefficients, with a separate exact atom correction if it is reconstructed pointwise.

For a quantitative native horizontal obstruction, fix \(\sqrt X/100\le Q\le\sqrt X/80\) with \(Q\equiv659\bmod E\), \(q\nmid Q\), and take \(Q/4<u\le Q/2,\ u\equiv656\bmod E,\ (u,Q)=1\). These are true tops inside the original chart. There are \(\gg Q/W\) such \(u\) by the exact Möbius count \(\phi(Q)/(4E)+O(\tau(Q))\) and the standard lower bound for \(\phi(Q)/Q\). On each determinant line one can choose an integer origin \(z\equiv w\equiv2\bmod E\), because \(2(Q-u)\equiv6\bmod E\) and \((Q,u)=1\). A fixed shift gives each desired phase and residue modulo \(E\). For instance for residue \(3\bmod5\) use \(270\) for phase 73 and \(100\) for phase 181. Retain one actual nonshared \(q\)-root branch, excluding its pole and \(A\equiv\pm6\bmod q\). These exclusions cost \(O(Q/q+1)\), so the remaining native set \(\mathcal U_Q\) still has \(\gg Q/W\) elements. No repetition of a branch at a split-root collision is used.

For this actual subset define the horizontal transform with its true inverse phases by
\[
 C_Q(h,k)=\sum_{u\in\mathcal U_Q}
    w_q(A)\widehat K_{Q,u}(h)e_{qQ}(h\nu_{Q,u}+ku),
       \qquad k\bmod qQ .
\]
Then orthogonality over the horizontal phase gives
\[
 \sup_k |C_Q(h,k)|\ \ge
     \left(\sum_{u\in\mathcal U_Q}w_q(A)^2|\widehat K_{Q,u}(h)|^2\right)^{1/2}.
\]
Sum in \(h\in\mathcal H\), then use the triangle inequality in the \(\ell^2\) space of \(u\), (5), and the actual \(w_q(A)\gg1/L\). The result for each pivot is \(\gg\sqrt{|\mathcal U_Q|}/L\). There are \(\asymp\sqrt X\) such pivots for each \(q\), so
\[
 \sum_Q\sum_{h\in\mathcal H}\sup_k |C_Q(h,k)|
         \gg \frac{X^{3/4}}{L\sqrt W} .
 \tag{6}
\]
The same proof works for (3); one can also replace the first Brun weight by its square and use \(L^2\) in the denominator. This is a lower bound on a specific absolute horizontal-completion budget, with the exact top, anchor and phase domain. Relative to \(H/(qL)\) the factor is at least a constant times \(qX^{1/12}/\sqrt W\). It is not a lower bound on the true remainder: the latter samples \(k=0\) in this notation and sums signed terms across both pivots and frequencies. The maximization in (6) cannot be substituted for this physical phase. The same argument applies with either native phase separately.

There are genuine anchored hits on the relevant physical tent scale at every such real start. One explicit family is \(Q=2u+427,\ w=(tu+6)/427,\ z=2w+t\), \(t=427j-2\), with \(j=270\) or \(100\) for the two phases. Keep \(u\equiv656\bmod1080\), \(tu\equiv-6\bmod427\), and a nonzero split root at the actual anchor \(q\). Except for the fixed bad primes of this ray the root gives one progression of step \(O(q)\); its norm derivative is \(\asymp\sqrt X\) in the actual range. Both phases therefore give genuine \(m\) in \((Z+3H/4,Z+H]\) for every real \(Z\) in the stated domain when \(X\) is large. The original top band holds by \(A/m=(1+(t/427)^2)^{-1}+o(1)\). These hits have true positive weights and lie inside the original sharp window and the large portion of its averaged tent. [Pinned genuine fixed source rays](../a303656-gap24-legendre-ray-coupling/PROOF.md)

## 4. What would bring the gap to \(H\)

Let \(\mathcal R_{r,q}^{(k)}(Z)\) denote the nonzero part of the **signed** sum specified after (4), with the genuine root branches and phase and residue gates, evaluated at the actual horizontal phase. A sufficient new input on each real \(H\)-long start interval is
\[
 \sum_q \mathcal R_{r,q}^{(1)}(Z)=o(H/L^2),\qquad
 \sum_q \mathcal R_{r,q}^{(2)}(Z)=O(H/L^3),
 \quad r=0,1,3 .
\]
The first estimates recover the actual \(2,2,1\) mean ratios on that interval; the second controls the squared-weight anchor mass used by the positive Cauchy–Schwarz and edge pruning. The existing short anchored upper counts and same-row bounds needed for that pruning already work at the literal separation edges. The proved tent replacement is smaller than both required scales. The obstruction (6) shows that controlling only horizontal maxima and their absolute frequency sums cannot supply this new input. It does not exclude saving at the actual horizontal phase or across pivots.

Such a signed endpoint estimate would give good-start gaps of length \(H\) by the verified positive-comparison pipeline. It would still concern existence of favorable starts inside real intervals and would not make every critical window favorable. The distinct Boolean lower bound on good starts would continue to use its separate multiplicity estimate. [Verified good-start pipeline and distinct Boolean projection](../a303656-gap24-shorter-good-start-gaps/PROOF.md)

## Replay and pins

Run `python3 -I -B verify.py` for exact native anchor fixtures in phases 73 and 181. The controls check true CRT lifts and Brun weights, the included and excluded sharp atoms, the original \(H\)-long averaged tent, both signed quadratic branches of its linearization, and the arithmetic band scales. The quantitative whole-band and horizontal-max lower bounds follow from the analytic Parseval arguments above.

- [Shorter-gap completion ledger](../a303656-gap24-shorter-good-start-gaps/PROOF.md) · c3850227bfdeea0b3c687f6eb173b91de9ae0035303b87cff719efa15e7db0bc
- [Native critical anchor completion](../a303656-gap24-native-f3-variance/PROOF.md) · bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
- [Original positive anchor count](../a303656-gap24-one-prime-survivor-log/PROOF.md)
- [Fixed source rays](../a303656-gap24-legendre-ray-coupling/PROOF.md) · 96741f85fe700a0f586405440f28cf4357d7c10358b73034d046175a3d454dea
