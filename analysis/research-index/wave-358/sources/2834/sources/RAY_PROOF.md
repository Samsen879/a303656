# Transfer of the joint phase method to 8 modulo 60

The physical class throughout is \(J=8\bmod60\). The even-even versus even-odd label contrast gives a strict support improvement over its own coarse Cauchy floor, and a separate lower bound for the third-moment surplus. The method includes an exact optimizer along a fixed centered contrast, with a joint signed tail and rational breakpoints.

## Why this class

The choice follows from three congruences before evaluating the matrix. First, \(J\equiv0\bmod4\). For even \(c\), \(s=3^c+5^d\equiv2\bmod4\), so a represented residual must be \(2\bmod4\) and hence \(2\bmod8\). The two parities of \(d\) put these shifts four apart modulo \(8\). Thus the even-even and even-odd label subcounts have disjoint positive sets within \(J\). In class \(10\bmod60\) the same zero block was on odd \(c\).

Second, \(J\equiv2\bmod3\), and the eventual shift is \(5^d\bmod3\). Odd \(d\) is now the inert-prime common-zero phase for a suitable label pair. Third, \(J\equiv3\bmod5\), so the eventual shifts with \(c\equiv1\bmod4\) match the split-prime zero norm. In particular the first masses of tags \(8,32\), which have the same parity of both exponents, have ratio \(9/4\). This ratio comes from the nine and four norm vectors over \(\mathbb F_5\) at zero and nonzero norm. Both phases have the same mod-\(4\) and mod-\(3\) weights. These facts motivate two scores on the even-\(c\) groups: their even-\(d\) indicator, and the even-\(d\) indicator minus the odd-\(d\) indicator. We center each by its exact first-moment mean.

## Original labels and physical windows

For any real \(X\) take \(I=(L,U]\cap\mathbb Z\) with \((L,U)=(0,\lfloor X\rfloor)\) or \((\lfloor X\rfloor,\lfloor2X\rfloor)\). Put \(W=U-L\) and \(N=\#\{(c,d):c,d\ge0,\ 3^c+5^d\le U\}\). Given \(k\), let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\). Thus \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Let \(B_x(n)=N^{-1}\sum r(n-3^c-5^d)\) over the indicated original exponent phase \((c\bmod4,d\bmod2)\). Use the phase's eventual shift mod \(120\) as its tag \(x\). The tags, in order, are
\[
 8,\ 14,\ 28,\ 32,\ 34,\ 52,\ 86,\ 106.
\]
This assignment applies at finite \(X\) even in the transient exponents. The two original labels of shift \(28\), \((1,2),(3,0)\), have tags \(28,52\), respectively. All averages \(\mathbb E_J\) divide by \(W\), including moments and support restricted to \(J\). The eight subcounts sum to the normalized original count \(A\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

In the canonical wedge, a fixed residue class of its coordinates modulo \(60\) contributes its fraction of area \(\pi k/8\) for norms through \(k\), with \(O(\sqrt{k+1})\) error. The eventual mod-\(120\) phase law is uniform. Indeed the full exponent rectangle differs from the eligible label set in \(O(\log U)\) addresses, while \(N\asymp(\log U)^2\). Write \(\mu=\pi/8\). Counting norm vectors gives the limiting total first moment \(m=7\mu/480\) and proportions \(\pi_x=m_x/m\) for the eight labels
\[
 (3/35,\ 4/105,\ 12/35,\ 4/105,\ 16/105,\ 16/105,\ 4/105,\ 16/105).
\]
The phase masses and first moments here already include the factor from the physical residue class.

## Joint phase pair series and the signed tail

The pinned individual theorem for unequal shifts applies with availability
\[
 D_I(q)=(U-q+1)_+-(L-q+1)_+,\qquad q=\max(s_\lambda,s_\nu).
\]
The zero atom at \(q\) remains part of the exact finite count. For \(s_\lambda\ne s_\nu\) the theorem gives a coefficient times \(D_I(q)\), with error \(O_\epsilon(U^{15/16+\epsilon})\). The coefficient is the pinned predecessor's dyadic and odd-prime formula, with the same shifted physical residue. Its positive expansion uses moduli \(r=2^b3^i5^kq'\) with \((q',30)=1\), \(b=0\) or \(b\ge4\), and \(i,k=0\) or at least \(2\). The coefficient of the divisor condition \(r\mid s_\lambda-s_\nu\) is the scalar \(a_r\) times the nonnegative kernel \(K_{r,J}(x,y)\). Here \(a_r=1/(16r)\) for \(b=0\) and \(3/(8r)\) for \(b\ge4\). See the pinned pair and aggregate proofs included in this replay. Their source digests are in SOURCES.md.

Let \(P_r(z,x)\) be the one-label joint law of shift \(z\bmod r\) and tag \(x\). For fixed \(r\) it is the convolution of the two eventual power cycles with phase tags retained. The limiting matrix \(M_{xy}=\lim\mathbb E_J B_xB_y\) is
\[
 M_{xy}=\sum_r a_r K_{r,J}(x,y)
                 \sum_{z\bmod r}P_r(z,x)P_r(z,y).
\]
Off-diagonal entries distinguish the two tag orders. The pair theorem's total normalized error is \(o(1)\), even after restricting to any tag pair. The availability replacement uses \(W-D_I(q)\le s_\lambda+s_\nu\) and \(\sum_\lambda s_\lambda=O(U\log U)\). Each coefficient is \(O(1+\log\log U)\) for a nonzero gap, so the replacement is \(o(1)\) on both windows. The equal-shift portion is \(o(WN^2)\) before normalization by the pinned aggregate bound. The two labels of \(28\) remain separate in this portion as in every finite pair count.

For the infinite divisor expansion, put \(\ell_r=\operatorname{ord}_{r/3^{v_3(r)}}(3)\), with \(\ell_r=1\) at modulus \(1\). The pinned order envelopes bound \(\sum a_r/\ell_r\). For fixed second label and first exponent \(d\), the first exponent \(c\) is restricted to at most one class modulo \(\ell_r\). Thus the finite normalized collision count is at most \(1/\ell_r+O(1/\log U)\), uniformly in \(r\). Between a fixed cutoff and \(U^\eta\), the finite error sums to \(O(\eta)+o(1)\). Divisors above \(U^\eta\) contribute \(O_\eta(U^{-\eta/2})\) by the standard divisor bound on a nonzero gap. First taking \(U\to\infty\), then \(\eta\downarrow0\), and then sending the fixed cutoff to infinity yields the matrix. These arguments take absolute values, so every bounded signed contraction also converges.

For directionally bounding a score \(S=(S_{xy})\), let \(P\) denote the finite matrix prefix at \(r\le4096\). At a collision residue the total phase mass is at most \(1/\ell_r\) and each phase mass is at most \(1/(2\ell_r)\). The latter follows from pinning \(c\bmod4,d\bmod2\). The phase has mass \(1/8\), and the conditional \(c\) period is \(\ell_r/\gcd(4,\ell_r)\). For each fixed \(y\), choose the two largest of \(\max(0,-S_{xy}K_{r,J}(x,y))\) over compatible \(x\). Their sum times \(1/(2\ell_r)\) bounds the conditional loss. Sum over \(y\) using \(\sum_zP_r(z,y)=1/8\). For each base or deep \(2,3\) envelope, take the larger of its two \(5\)-part multipliers. The four directed bounds for \(\sum_{r>4096}a_r/\ell_r\) used here are \(0.001678724883,0.000411582467,0.001127462501,0.000433181481\). Their arithmetic can be recomputed from the pinned order recurrence with the replay's optional flag. The procedure gives a lower bound for \(\langle S,M\rangle\) by subtracting a single upper bound for the negative tail from \(\langle S,P\rangle\). Reversing the sign gives its upper bound.

At \(r=25\), tags \(8,28\) share \(c\equiv1\bmod4\) and the eventual \(5^d\) vanishes mod \(25\). The order of \(3\bmod25\) is \(20\), so these phases each take five common residues with mass \(1/40\) per residue. The joint collision mass is \(1/320\). By contrast, the marginal shift collision probability is \(1/20\) and the two tag masses are \(1/8\), which would give \(1/1280\). The actual \(r=25\) contribution has positive kernel in \(J\): both shifts match mod \(5\), the dyadic block for odd \(c\) is allowed, and the mod-\(3\) term is positive. This exact negative control certifies that the split-prime tag must remain coupled to the collision.

## Moment inequalities and exact optimization on a ray

For any nonnegative decomposition \(A=\sum_x B_x\), let \(u_x=\mathbb E_J AB_x\), \(Z=\mathbb E_J A^2\), \(h_x=u_x-\pi_x Z\). Weighted Cauchy–Schwarz gives \((\mathbb E_J AB_x)^2\le m_x\mathbb E_J A^2B_x\). Summing over phases gives the reusable lower-third inequality
\[
 \mathbb E_J A^3\ \ge\ \frac{Z^2}{m}+\sum_x\frac{h_x^2}{m_x}
 \ \ge\ \frac{Z^2}{m}+
       \frac{(g^\top M{\boldsymbol 1})^2}{m\sum_x\pi_x g_x^2}
\]
for every centered \(g\), using Cauchy–Schwarz again for the last step. In the limit the right side uses the known first and second moments and gives a liminf. The numerical claim below uses a strictly positive lower bound for the signed contrast so that it may be squared.

For support use the score vector \(v(t)={\boldsymbol 1}-t g\). It has the original first moment. On \(0\le t\le T=1/(2\max_x g_x)\) every weight is at least \(1/2\), so the score has exactly the original support. Let \(H_P=g^\top P{\boldsymbol1}\) and \(Q_P=g^\top Pg\). The exact prefix of the square drop \(Z-v(t)^\top Mv(t)\) is \(2tH_P-t^2Q_P\). The score of the drop is \(S_{xy}=t(g_x+g_y)-t^2g_xg_y\). After removing the common nonnegative factor \(t\), the tail loss at any \(x,y\) is the positive part of the affine function
\[
 K(x,y)(-g_x-g_y+t g_xg_y).
\]
For each row, adjoin two zero lines so that the sum of the largest two lines always takes only positive losses. Their sum is the maximum of pairwise affine sums. The sum over rows, maximum over the two \(5\)-parts for a type, and nonnegative sum over envelope types give a continuous convex piecewise affine function \(\mathcal L(t)\) bounding the tail after removing \(t\). Thus a directed lower bound for the drop is
\[
 d(t)=t(2H_P-tQ_P-\mathcal L(t)).
\]

There is a finite exact optimizer for \(d(t)\). First split \([0,T]\) at order changes of any row's affine lines. On each resulting interval the sum of the top two is affine. Add crossings of the two \(5\)-part sums for each type on that interval. The final pieces give a quadratic in \(t\). Evaluate both endpoints and each concave piece's stationary point if it lies inside. All calculations are rational. Tied lines or type values give the same boundary value by continuity. This certifies the best directed drop on the stated ray and interval. In particular, \(d'(0+)=2H_P-\mathcal L(0)\) is exactly twice the directed lower bound for the centered mixed moment. Whenever this lower bound is positive, nonzero support gain follows for a small positive step.

If \(d(t)\ge d>0\) and the class second moment has upper cap \(Z\le U_J\), the weighted score gives
\[
 p_J\ge \frac{m^2}{Z-d}
 \ge \frac{m^2}{Z}+\frac{m^2d}{U_J(U_J-d)}.
\]
This uses only first and second moments. The extra term is uniform over allowed \(Z\), which lets the same class increment be inserted into a coupled allocation that charges this class its coarse contribution.

## The two declared directions

The replay computes the matrix just in \(8\bmod60\), with prefix \(r\le4096\), and independently verifies the prior cap \(U_J=0.002315202\) using the all-ones contraction. Of the two directions from the preselection argument, the centered even-even minus even-odd direction gives the stronger Jensen and support certificates. Its score is \(27/35\) on even-even, \(-43/35\) on even-odd and \(-8/35\) on odd \(c\). The exact certified optimum step on the interval above is enclosed by \([0.347023908352,0.347023908353]\).

The directed square drop is at least \(0.000030398046001\). The resulting class contribution to the full-window support liminf is at least \(0.014354379867472\), compared with the coarse \(0.014165910308648\). The increase is at least \(0.000188469558824\) measured on the full denominator. On the class's own density scale this is about \(1.1308\) percentage points. Both interpretations follow by the integer progression mass \(1/60+o(1)\). These are asymptotic lower bounds on each physical window.

The directed centered mixed moment is at least \(0.000087596402638\). With score variance \(1208/3675\), the lower bound for the third surplus over the class's own Jensen value is \(0.000004076113449\). The previously established numerical-shift repeats have negligible normalized contribution on both windows, so the lower bound also holds for the distinct-shift part. There is no third main-term claim.

## Replay

The archive has the exact verifier, reusable ray optimizer, analytic inputs and isolated replay logs. The finite controls include the mod-\(25\) split-prime negative control, both exact real cuts at \(X=301/4\), the two tags at shift \(28\), and synthetic optimizer cases with an interior stationary point and a switch of the directed loss envelope.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --recheck-order | diff -u ORDER_REPLAY.txt -
    sha256sum -c SHA256SUMS
