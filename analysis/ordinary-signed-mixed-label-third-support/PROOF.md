# Exact projection of the 61-cell bound and an independent signed label certificate

The earlier split of \(2\bmod60\) yields its strongest support bound by applying Cauchy–Schwarz in the two fine cells. The exact coupled first–second relaxation has minimum in \([0.897365774137136,0.897365774137137]\). Its projected third lower bound, even paired with a fourth cap equal to the fourth moment of the 61-cell extremizer, gives a weaker coarse relaxation.

There is a separate positive lower third constraint in \(10\bmod60\). It comes from the signed mixed pair moment of the original labels with both exponents odd. This input also improves support directly through a weighted Cauchy–Schwarz inequality. It uses the existing 60 physical classes.

## Physical normalization

For each real \(X\) use either \(I=(0,\lfloor X\rfloor]\cap\mathbb Z\) or \(I=(\lfloor X\rfloor,\lfloor2X\rfloor]\cap\mathbb Z\). Write \(W=|I|\), \(U=\max I\), and \(N=\#\{\lambda=(c,d): c,d\ge0,\ s_\lambda=3^c+5^d\le U\}\). Let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Write \(A(n)=N^{-1}\sum_\lambda r(n-s_\lambda)\). All averages, including restricted ones, divide by \(W\). Sums over original labels retain both occurrences of shift \(28\). [Public definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

## The exact projection

Let \(\mu=\pi/8\), so the old coarse first profile at \(j\bmod60\) is \(m_j=\mu f_j\). In class \(2\) let \(m_L=\mu(11/2400)\) and \(m_H=\mu(1/100)\) be the first moments of residues \(2,62\bmod120\). Set \(m=m_L+m_H\). Let \(Z\) be the coarse second moment and \(x\) the heavy fine second moment. The heavy second lower bound is the earlier positive prefix \(a=L_H=0.001871208158376\ldots\). Throughout the coarse feasible interval,
\[
 a>(m_H/m)Z,\qquad Z-a\ \text{meets the light capacity floor and its measured lower bound}.
\]
The replay checks both statements at the relevant endpoint. Also \(a\) meets the heavy capacity floor. Hence the permitted split \(x=a\) minimizes each of
\[
 S(x,Z)=m_H^2/x+m_L^2/(Z-x),\quad
 T(x,Z)=x^2/m_H+(Z-x)^2/m_L,\quad
 D(x,Z)=x^3/m_H^2+(Z-x)^3/m_L^2.
\]
Their derivatives in \(x\) are positive on \(x>(m_H/m)Z\). Denote their minima at \(a\) by \(S(Z),T(Z),D(Z)\). Setting \(g=Z-x\), the two fine Cauchy extremizers put masses \(m_H^2/x,m_L^2/g\) at heights \(x/m_H,g/m_L\) in their respective cells and the remaining masses at zero. At \(x=a\) this simultaneously attains all three bounds. The actual limiting third constraint from the split is therefore
\[
 c_3\ge T(Z)
   = Z^2/m +(a-(m_H/m)Z)^2(1/m_H+1/m_L).
\]
This retains the entire relative gap as a function of the actual \(Z\). [Prior two-cell prefixes](https://github.com/Samsen879/a303656/pull/2813)

The exact 61-cell relaxed optimizer minimizes
\[
 S(z_2)+\sum_{j\ne2}m_j^2/z_j
\]
over the old coupled coarse second intervals, with capacity floors and all aggregate caps. In this instance \(z_2\) is at its individual upper cap \(U_2=0.002500443\). A rational certificate fixes \(z_2=U_2\), allocates other free coordinates in the active groups proportionally to \(f_j\) subject to their caps, and verifies the tangent signs. The active aggregate caps used in the certificate are the three mod-3 caps, their even mod-6 classes, and the mod-15 class divisible by \(5\) in each. Away from \(2\) the derivative magnitude in the objective divided by \(\mu^2\) is \(f_j^2/z_j^2\). In that class it is \((11/2400)^2/(z_2-a)^2\). The replay checks that every free derivative equals the sum of the nonnegative active group prices and that capped derivatives are at least the corresponding prices. The convexity of every summand gives the claimed exact optimum. Strict convexity gives uniqueness of the optimal coarse allocation. [Old coarse exact allocation](https://github.com/Samsen879/a303656/pull/2809)

## What a coarse fourth cap can certify

For a nonnegative variable \(Y\) with first and second moments \(m,Z>0\), third at least \(T>Z^2/m\), and fourth at most \(D_0>T^2/Z\), the least possible support mass is
\[
 P(Z,T,D_0)=\frac{m^2D_0-2mZT+Z^3}{ZD_0-T^2}
 =\frac{m^2}{Z}+\frac{(mT/Z-Z)^2}{D_0-T^2/Z}
\]
when \(P\) is within the class mass. The inequality follows from the Gram matrix of \(1_{Y>0},Y,Y^2\) and the signs in this expression. For attainment take the quadratic
\[
 t^2-\frac{mD_0-ZT}{mT-Z^2}t+\frac{ZD_0-T^2}{mT-Z^2}.
\]
It has positive roots straddling \(Z/m\). Its value at \(Z/m\) is \(Z^2/m^2-T/m<0\), and the sum and product of the roots are positive. Give those roots size-biased probabilities with mean \(Z/m\). The quadratic relation supplies the next moments \(T/m,D_0/m\) for that probability law. Undoing the size bias and putting remaining mass at zero attains \(P\).

At any fixed admissible \(Z\), the two fine extremizers also give equality in this scalar inequality with \((T,D_0)=(T(Z),D(Z))\). They have two distinct positive heights. Thus \(P(Z,T(Z),D(Z))=S(Z)\). As \(D_0\) increases, the second summand decreases strictly. A numerical cap \(D_0<D(Z)\) would exclude this allocation of \(Z\) from the fine problem, since the fourth moment is at least \(D(Z)\). Without a directed cap the third bound alone has coarse Cauchy as its support infimum, by taking \(D_0\) arbitrarily large in the extremizer. The old coarse optimum has strict class capacity slack at the refined class, so that limiting observation applies to the coupled relaxation as well.

At the 61-cell optimizer the critical fourth cap is
\[
 D_* = D(U_2)\in[0.000501765861954,0.000501765861955].
\]
With the fine information retained, any valid uniform fourth cap at least \(D_*\) admits the 61-cell extremizer. Future caps below \(D_*\) would be independent inputs. Such a cap excludes the unique optimizer and increases the fine moment-relaxation minimum if the resulting feasible set is nonempty. This follows from compactness, continuity and the strict convexity result above.

For the projected coarse estimator, the exact replay gives a stronger separation. Keep every other second coordinate at the fine optimum and put \(Z=U_2-1/100000\). This still meets every directed coarse bound. Apply the scalar construction with \(T=T(Z)\), \(D_0=D_*\), and fill all other coarse cells with their two-point Cauchy measures. It is feasible even for the exact nonlinear third constraint. The resulting full support is in \([0.897355804055656,0.897355804055657]\), below the earlier explicit 61-cell certificate \(0.897361223691\ldots\). The same model satisfies every cap at least \(D_*\). Consequently even the critical uniform cap, used solely in the coarse nonlinear method, gives a weaker relaxation than the earlier explicit split bound. The previously proved off-diagonal \(O(1)\) estimate supplies bounded fourth mass after clipping without a directed cap below \(D_*\). [Fourth-budget clipping](https://github.com/Samsen879/a303656/pull/2809)

## An independent mixed-label input

Use the original physical class \(J=10\bmod60\). Define \(B(n)=N^{-1}\sum_{\lambda:\ c,d\ {\rm odd}}r(n-s_\lambda)\) and \(0\le B\le A\). Write \(m_J=\mu/90\), \(\mathbb E_J B\to \beta m_J\), with \(\beta=2/5\). These first quantities follow by counting norm vectors modulo \(60\) on the eight eventual exponent states \(c\bmod4,d\bmod2\), as checked by the replay. Define the new signed pair input
\[
 H=\lim_{X\to\infty}\big(\mathbb E_J AB-\beta\mathbb E_J A^2\big).
\]
This limit is positive on both windows. Original ordered pairs in this expression receive weight \((\eta_\lambda+\eta_\nu)/2-\beta\), where \(\eta_\lambda=1\) on the selected labels. The chosen eventual shift phases modulo \(120\) are \(8,32\). Selection at finite \(X\) is on the exponents, including the transient labels.

For the proof of the limit, apply the established mod-60 fixed-pair coefficient and positive divisor expansion, multiplying each term by this bounded score. Its unsigned bound is the same absolutely summable divisor envelope previously proved for the coarse second moments. For \(\lambda,\nu\) the length factor is \((U-q+1)_+-(L-q+1)_+\) with \(q=\max(s_\lambda,s_\nu)\) and \(L\) the lower integer cut. The aggregate proof's bound for the cost of replacing each availability by the physical window length carries over after taking absolute values. The signed equal-shift terms are bounded by the unsigned equal-shift terms, which are \(o(WN^2)\). The event \(n=q\) retains its actual zero atom in each finite count. The same joint collision law on \((s\bmod m,s\bmod120)\) is used for the label mask and the kernel. [Fixed-pair coefficients](https://github.com/Samsen879/a303656/pull/2790) · [Joint series and order envelopes](https://github.com/Samsen879/a303656/pull/2792)

For clarity the four reused omitted order envelopes at \(m>4096\), indexed by the base or deep \(2,3\) parts, have upper bounds \(0.001678724883,0.000411582467,0.001127462501,0.000433181481\). The code calculates the new directed multiplier for each. At any collision residue, put \(\ell=\operatorname{ord}_{m/3^{v_3(m)}}(3)\), taking \(\ell=1\) for modulus \(1\). The earlier anchored bounds give total phase mass at most \(1/\ell\) and each of the eight phase masses at most \(1/(2\ell)\) there. For each fixed second phase, discard the positive signed terms, then use the sum of the largest two remaining loss weights times \(1/(2\ell)\). Sum over the second phase with its marginal mass \(1/8\). Taking the maximum over the two allowed types of \(5\)-part gives an upper bound for each order envelope's negative contribution. This argument retains the compatibility constraints and the shared exponent clocks.

For this single class and single label subset, the signed prefix through modulus \(4096\) is \(0.000098084161701\ldots\), and the upper bound for the negative tail is \(0.000031490290797\ldots\). Hence
\[
 H>0.000066593870904 .
\]
The finite replay checks \(n=10\) with \(A\) and \(B\) before normalization equal to \(4\) and \(1\) on the small control label set. It checks the ordered-pair symmetrization on both real cuts, including four pairs between shift \(26\) and the two labels at \(28\). Those two labels are in the complement. In the target class the dyadic norm obstruction forbids a selected label from pairing positively with a label of shift \(28\), a native negative control.

## Why the mixed input adds information

Set \(Z_J=\lim\mathbb E_J A^2\) and \(u_J=\lim\mathbb E_J AB\). On the positive set of \(A\) use the complementary weights \(B/A\) and \(1-B/A\), and set both weights to zero off the positive set. Splitting the averages with these weights gives each component first and second moments \((\beta m_J,u_J)\) and \(((1-\beta)m_J,Z_J-u_J)\). Jensen under size bias gives the lower-third certificate
\[
 \liminf\mathbb E_J A^3\ \ge\
 \frac{u_J^2}{\beta m_J}+\frac{(Z_J-u_J)^2}{(1-\beta)m_J}
 = \frac{Z_J^2}{m_J}+\frac{H^2}{m_J\beta(1-\beta)}.
\]
The independent surplus is at least \(0.000004234868231\). The previously established repeat terms are \(o(WN^3)\) before normalization in the full window and nonnegative, so the same lower certificate applies to the distinct numerical-shift part in \(J\). This uses a signed mixed second coefficient as input. It makes no third main-term assumption. [Repeat-shift estimates](https://github.com/Samsen879/a303656/pull/2802)

The new datum excludes the old extremizers for a direct reason. In class \(J\) the 61-cell extremizer is constant on its positive set, at height \(Z_J/m_J\). For every subcount \(0\le B\le A\) of the declared first mass this forces \(u_J=\beta Z_J\). The rational replay also demonstrates two choices of \(B\) with identical \(A\) and equal first mass, one yielding zero contrast and the other strictly positive.

The weights give a support consequence without a fourth budget because their support masses sum to the original support mass. Weighted Cauchy–Schwarz yields
\[
 p_J\ \ge\
 \frac{(\beta m_J)^2}{u_J}+\frac{((1-\beta)m_J)^2}{Z_J-u_J}
 =\frac{m_J^2}{Z_J}+\frac{m_J^2H^2}{Z_Ju_J(Z_J-u_J)}
 \ \ge\ \frac{m_J^2}{Z_J}+\frac{4m_J^2H^2}{U_J^3}.
\]
Here \(U_J\) is the coarse second cap for \(J\), and both weighted second moments are positive by their positive first masses. The increment is uniform, so it adds to the exact 61-cell minimum. The proof uses only one new signed physical-class input. The replay gives the directed support increment and the resulting asymptotic support bound, with the normalization above. If a clipped version is desired, write \(Y=\min(A,M)\) and rescale the subcount to \(B\,Y/A\) on \(A>0\). The weights stay the same and the established \(o(1)\) total moment losses also bound the weighted losses.

## Replay

The archive includes the exact verifier and the needed excerpts of the prior rational inputs. The four omitted order bounds are directed inputs from the archived order proof. The new kernel multipliers and the signed prefix are evaluated in the replay.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
