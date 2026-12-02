# The eight-phase label matrix in one A303656 residue class

In \(10\bmod60\), four parity groups of original exponent labels give a stronger certificate than the previously used two-group split. The new reweighting has the same first moment and a smaller second moment. Its signed square difference is certified with one joint tail bound. The separate centered mixed-moment contrast strengthens the lower third bound in this class.

## Windows and exact phase matrix

For real \(X\), take \(I=(L,U]\cap\mathbb Z\) with \((L,U)=(0,\lfloor X\rfloor)\) or \((\lfloor X\rfloor,\lfloor2X\rfloor)\), and set \(W=U-L\). An original label is \(\lambda=(c,d)\) with \(c,d\ge0\) and \(s_\lambda=3^c+5^d\le U\). Let \(N\) be the number of labels. Write \(r(k)\) for the number of \(0\le a\le b\) with \(a^2+b^2=k\), where \(r(0)=1\) and \(r(k)=0\) for \(k<0\). The count \(A(n)=N^{-1}\sum_\lambda r(n-s_\lambda)\) has the same support as the original sequence on both windows. All averages on a residue class have the full denominator \(W\). [Original A303656 definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Partition the labels by \(c\bmod4,d\bmod2\). Denote these phase tags by the eight distinct eventual shift residues \(s_\lambda\bmod120\),
\[
 {\cal X}=(8,14,28,32,34,52,86,106).
\]
At finite \(X\) the tags are assigned by the exponents. The labels \((1,2)\) and \((3,0)\) of shift \(28\) consequently have tags \(28\) and \(52\). Write \(B_x(n)\) for the normalized subcount of a tag, so \(A=\sum_x B_x\). The limiting first vector in \(J=10\bmod60\) is
\[
 m_x=m\pi_x,\qquad m=\frac{\pi}{720},\qquad
 (\pi_x)=(1/5,1/5,1/20,1/5,1/20,1/20,1/5,1/20).
\]
This follows by counting norm vectors modulo \(60\) in the eight shift phases. Each canonical wedge has leading area \(\pi k/8\) for norms at most \(k\), and the fixed residue classes of the two coordinates each take their fraction of this area. For each fixed modulus the eligible exponent labels sample the full eventual rectangular phase law. Terminal strips have \(O(\log U)\) labels compared with \(N\asymp(\log U)^2\).

The actual symmetric second-moment matrix is \(M_{xy}=\lim_{X\to\infty}\mathbb E_J B_xB_y\). For \(m'\ge1\), let \(P_{m'}(r,x)\) be the joint probability that an eventual label has shift \(r\bmod m'\) and tag \(x\), obtained from the original exponent cycles. The individual mod-60 pair theorem and its nonnegative divisor expansion give
\[
 M_{xy}=\sum_{m'} a_{m'} K_{m',J}(x,y)
                  \sum_{r\bmod m'}P_{m'}(r,x)P_{m'}(r,y).
\]
Here \(m'=2^b3^i5^k q\) with \((q,30)=1\), \(b=0\) or \(b\ge4\), and \(i,k=0\) or at least two. The weight \(a_{m'}\) is \(1/(16m')\) for \(b=0\) and \(3/(8m')\) for \(b\ge4\). The kernel \(K_{m',J}\) is the previous product of the dyadic kernel and the odd prime kernels at \(3,5\), evaluated on the same \(x,y\). Its coefficients are replayed in units of \(1/720\). Each entry counts one ordered pair of tags. In a summed matrix contraction, two symmetric off-diagonal entries count both orders.

The unequal-shift theorem applies over the two actual integer cuts. For \(q_0=\max(s_\lambda,s_\nu)\) the availability is \((U-q_0+1)_+-(L-q_0+1)_+\), including the zero norm at \(n=q_0\). The uniform fixed-pair error tends to zero in the normalized total, also when restricted to tags. The aggregate proof controls replacement of this availability by \(W\) and the divisor tail. Tag restrictions can only decrease those absolute errors. The equal numerical shift contribution is nonnegative in each entry and bounded by the previously proved \(o(WN^2)\) full equal-shift sum before normalization. Thus the entrywise limits exist on both windows with the same series. Signed contractions use its absolutely convergent bounded-kernel extension. [Individual pair theorem](../a303656-mod60-individual.zip) · [Aggregate pair theorem and order tails](../a303656-aggregate-mod60.zip)

The modulo-\(9\) collision at tags \(28,34\) illustrates why a marginal-factor substitution changes this matrix. The two tags have the same \(d\)-parity and each has joint mass \(1/24\) at each of \(1,4,7\bmod9\), giving collision mass \(1/192\). Multiplication of the marginal collision probability \(1/6\) by the two tag marginals \(1/8\) instead gives \(1/384\). The modulus-\(9\) kernel in this entry is positive. There is also an exact zero block between \(\{8,32\}\) and \(\{28,52\}\) in \(J\). Both groups would require their residual norms to be \(2\bmod4\), so each norm must be \(2\bmod8\), but the two shift residues modulo \(8\) differ by four. These controls use the original labels.

## Multicomponent moment principles

For any finite nonnegative decomposition \(A=\sum_i B_i\), put \(m_i=\mathbb E B_i\), \(u_i=\mathbb E A B_i\), \(M_{ij}=\mathbb E B_i B_j\), \(Z=\sum_i u_i\), \(m=\sum_i m_i\), and \(p=\mathbb P(A>0)\). Here expectations can be with respect to any finite class measure. Components of zero mass can be removed. Set \(\pi_i=m_i/m\) and \(h_i=u_i-\pi_i Z\).

The complementary weights \(B_i/A\) sum to \(1\) on \(A>0\). Take them all zero on its complement. Cauchy–Schwarz with these weights gives
\[
 p\ge\sum_i\frac{m_i^2}{u_i}
     =\frac{m^2}{Z}+\frac{m^2}{Z^2}\sum_i\frac{h_i^2}{u_i}.
\]
With the weights \(B_i\), Cauchy–Schwarz gives \(\mathbb E A^2B_i\ge u_i^2/m_i\). Adding over \(i\) yields
\[
 \mathbb E A^3\ge \sum_i\frac{u_i^2}{m_i}
     =\frac{Z^2}{m}+\sum_i\frac{h_i^2}{m_i}.
\]
These formulas are also valid as limiting lower bounds when first and second moments converge. A signed contrast \(g\), with \(\sum_i\pi_i g_i=0\), gives the simpler directed third surplus
\[
 \mathbb E A^3-\frac{Z^2}{m}
 \ \ge\ \frac{(g^\top M{\boldsymbol 1})^2}{m\sum_i\pi_i g_i^2}.
\]
This follows by applying Cauchy–Schwarz to \(g^\top h\). The maximum over centered scores equals the full multicomponent surplus, achieved with \(g_i=h_i/m_i\) when \(h\ne0\). This is an optimization of the certified lower bound, independent of an estimate for a third main term.

For support the whole phase matrix supplies a stronger family of certificates. For any \(v\) with \(\pi^\top v=1\), the random variable \(v^\top B\) vanishes off the old support and has mean \(m\). Thus
\[
 p\ge \frac{m^2}{v^\top M v}.
\]
If the weights are positive its positive set is exactly the old one. The exact best linear score bound is \(m_{\rm vec}^\top M^+m_{\rm vec}\), where \(m_{\rm vec}=(m_i)\) and \(M^+\) is the inverse on the orthogonal complement of its kernel. This is the usual quadratic Cauchy maximization. The kernel is orthogonal to the mean because a score of second moment zero is zero almost everywhere. The full matrix bound dominates the fractional split bound. Indeed \(\operatorname{diag}(u)-M\) is the graph Laplacian with weights \(M_{ij}\ge0\), and hence positive semidefinite. Applying the ratio bound to scores proportional to \(m_i/u_i\) proves the dominance.

For use with directed data, a single signed square difference can certify a gain over the coarse floor. If \(Z\le U_J\) and
\[
 {\boldsymbol 1}^{\!\top}M{\boldsymbol 1}-v^\top Mv\ge d>0,
\]
then
\[
 p\ge \frac{m^2}{Z-d}\ge\frac{m^2}{Z}+\frac{m^2 d}{U_J(U_J-d)} .
\]
The denominator \(Z-d\) is positive for any feasible distribution with this mean. The proof uses the two second moments in one signed contraction and retains their correlation.

## Directed contraction of the joint tail

For any given symmetric score \(S=(S_{xy})\), contract the exact prefix matrix through modulus \(4096\) with \(S\). For each omitted modulus let \(\ell=\operatorname{ord}_{m'/3^{v_3(m')}}(3)\), taking \(\ell=1\) at modulus \(1\). In any collision residue \(r\), the full phase mass is at most \(1/\ell\) and each phase mass at most \(1/(2\ell)\) by the existing anchored count. For a fixed second phase \(y\), sort the losses \(\max(0,-S_{xy}K_{m',J}(x,y))\) over \(x\), with incompatible tags given zero weight. The sum of the largest two times \(1/(2\ell)\) bounds the conditional loss. Sum over \(y\) using \(\sum_r P_{m'}(r,y)=1/8\). This bounds the loss by \(a_{m'}/\ell\) times the sum of the two-largest losses over \(y\), divided by \(16\). To obtain applicable constants, maximize over the two possible \(5\)-parts inside each earlier base/deep \(2,3\) envelope. The replay uses the directed envelope values \(0.001678724883,0.000411582467,0.001127462501,0.000433181481\) in that order. Changing the score sign gives the directed upper bound. The same routine encloses each individual entry, with the output table in units of \(10^{-6}\). The directional calculation uses the whole score before taking the sign and is at least as sharp as replacing every matrix entry by its adverse endpoint separately.

## Certified score and comparison

The following four groups use only labels within the single class \(J\). The base score is centered by subtracting its first-profile mean \(-19/10\). Choose \(v=1-g/6\).

| Group | Tags | First mass share | \(g\) | \(v\) |
|---|---|---:|---:|---:|
| \(c,d\) odd | \(8,32\) | \(2/5\) | \(19/10\) | \(41/60\) |
| \(c\) even, \(d\) odd | \(14,86\) | \(2/5\) | \(-11/10\) | \(71/60\) |
| \(c\) odd, \(d\) even | \(28,52\) | \(1/10\) | \(-31/10\) | \(91/60\) |
| \(c,d\) even | \(34,106\) | \(1/10\) | \(-1/10\) | \(61/60\) |

The scores can be chosen from the small rational four-group family by inspecting the prefix and its directed tails. The certified conclusion uses the single displayed choice. The centered mixed moment \(g^\top M{\boldsymbol 1}\) is at least \(0.000266534447228\); the exact variance \(\sum\pi_x g_x^2\) is \(289/100\). This gives a lower third surplus over \(Z^2/m\) of at least \(0.000005633670887\), more than \(1.33\) times the earlier one. It is a lower bound for the third moment on both windows. The previously proved nonnegative numerical shift repeats have total \(o(WN^3)\) before normalization, so the lower bound also holds for the distinct numerical-shift part. [Earlier single-subset certificate](../a303656-mixed-label-third.zip) · [Third-moment repeat contribution](../a303656-third-moment-repeats.zip)

For support, use the score \(S_{xy}=1-v_xv_y\) directly. The directed drop in second moment is at least \(0.000046191501335\). The old coarse cap in this class is \(U_J=0.001381828\). The resulting uniform increment over the class's coarse Cauchy floor is at least \(0.000476490848142\), more than \(3.72\) times the earlier guaranteed increment. The replay applies the same signed-tail routine to the old centered indicator before comparing the two bounds in exact rational arithmetic. This new estimate replaces the older increment in the same physical class. Adding it to the exact 61-cell first–second optimum gives a support liminf of at least \(89.7842264985\%\) on both original windows.

The finite controls check the exact weighted count \(39/10\) against the unweighted count \(4\) at \(n=10\) on the supplied small label set. They also check the sign contraction at target integers on the two real cuts \(X=173/4\), the exact zero block, the joint mod-\(9\) negative control, and the four ordered pairs against the two labels of \(28\) at the zero atom.

## Replay

Run the following commands. The exact verifier evaluates all eight pair phases for \(10\bmod60\), computes each displayed matrix interval from the joint law and directed envelope, verifies the contrast and comparison, and rechecks the fine support optimizer used for the final support bound.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
