# Support estimates from coupled moments and fourth-budget clipping

On either original integer window \(I=[1,X]\) or \(I=(X,2X]\), write \(U\) for the upper integer cut, \(W=|I|\), and \(N\) for the number of original exponent labels with shift at most \(U\). Let \(a(n)\) count the original A303656 witnesses and set \(A(n)=a(n)/N\). All averages in this note divide by \(W\), even when restricted to a residue class. Thus a class mod \(60\) has limiting mass \(1/60\). [Original witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

There are two conclusions with different inputs.

- The archived first profiles and directed second intervals give an exact optimizer of the coupled relaxation. Its support minimum is in \([0.897087968368,0.897087968369]\). This sharpens the earlier tangent bound using the same moment data and also includes the previous directed odd-mod-\(4\) caps.
- A strict further gain follows from a lower third moment above the third moment at that optimizer, given a finite clipped fourth budget. The clipping transfers the original third moment without a limiting loss. The needed extra lower third moment is an additional input.

## What upper third bounds can prove

On a class of mass \(q\), let \(m>0,z>0,c\) be the first, second, and third moments of a nonnegative variable. If its positive set has mass \(p\), Cauchy–Schwarz gives \(p\ge m^2/z\) and \(c\ge z^2/m\). Both are equalities for the same measure: put mass \(m^2/z\) at \(z/m\), and put the remaining class mass at zero. This requires \(z\ge m^2/q\), precisely the capacity condition. More generally, the size-biased measure \(x\,d\mu(x)/m\) has mean \(z/m\), so the \(k\)-th moment for \(k\ge2\) is at least \(z^{k-1}/m^{k-2}\), again attained by that measure.

In the scalar relaxation with second cap \(S\) and numerical upper third cap \(T\), the largest allowable second moment is \(\min(S,\sqrt{mT})\) as long as the range is feasible. The sharp support minimum is \(m^2/\min(S,\sqrt{mT})\). An upper third cap can therefore improve the scalar answer by cutting the allowed second interval. If \(T\ge S^2/m\), the scalar optimizer already satisfies the cap.

For class first profiles \(m_i\) and allowable second vector \(z\in\mathcal Z\), define
\[
 \Phi(z)=\sum_i\frac{m_i^2}{z_i},\qquad
 T_G(z)=\sum_{i\in G}\frac{z_i^2}{m_i}.
\]
The set \(\mathcal Z\) contains the individual second intervals, the capacity floors, and the overlapping directed group sums. For upper third caps \(U_G\) on any collection of groups, the exact relaxed minimum is
\[
 \min\{\Phi(z):z\in\mathcal Z,\ T_G(z)\le U_G\ \text{for all caps}\}.
\]
Necessity follows from the componentwise minimal third moments. Sufficiency follows by taking the two-point Cauchy measure separately on each class, which realizes **all** those minimal third moments at once and respects all overlaps. The same argument works for nonnegative linear combinations of class third moments, or for upper-only higher moments with their corresponding componentwise minima. Thus an upper-only third estimate changes a feasible relaxation's minimum precisely if it excludes its first–second optimizer. An \(O(1)\) upper bound with an unspecified constant excludes no such finite extremizer. These statements concern the moment relaxation, whose measures need only satisfy the stated budgets.

## An exact certificate for the archived budgets

The class first moments are \(m_r=\mu f_r\), \(r\bmod60\), with \(\mu=\pi/8\). The included `allocation_input.py` computes every \(f_r\) in rational arithmetic from the original exponent cycles and the norm residues. The input file contains the outward rational intervals from the aggregate mod-\(60\) and mod-\(15\) replays, the independently directed odd-mod-\(4\) caps, and the earlier mod-\(6\), mod-\(3\), parity and total caps. The capacity floor is \(z_r\ge60\mu^2 f_r^2\). Each bound is imposed on the same vector. [Canonical first profile](https://github.com/Samsen879/a303656/pull/2780) · [Directed mod-\(60\) intervals](https://github.com/Samsen879/a303656/pull/2792) · [Directed mod-\(15\) intervals](https://github.com/Samsen879/a303656/pull/2788) · [Odd-mod-\(4\) intervals](https://github.com/Samsen879/a303656/pull/2760)

The verifier uses a rational construction for the exact minimizing second vector \(z_*\). Within each class mod \(3\), divide by parity and by whether \(5\) divides the residue. The odd residues divisible by \(5\) are all at their individual caps. The class mod \(15\) with \(5\) dividing the residue saturates its cap, fixing the budget for the even residues divisible by \(5\). The even mod-\(6\) group and the entire mod-\(3\) group also saturate their caps. This fixes the remaining two budgets. In each of the three resulting free groups, allocate proportionally to \(f_r\), capping at the individual upper bounds. If \(b\) is the final free budget and \(s=\sum_{\mathrm{free}}f_r\), each free coordinate has \(z_r=b f_r/s\). The construction uses just rational numbers because the objective has the common factor \(\mu^2\).

For verification use the objective \(\sum f_r^2/z_r\). The three groups have prices \((s/b)^2\), in increasing order from odd nonmultiples of \(5\), to even nonmultiples, to even multiples. Assign the first price to the mod-\(3\) upper constraint, the first increase to the even mod-\(6\) upper, and the second increase to the mod-\(15\) upper. On every free coordinate the magnitude of its derivative equals the sum of those prices covering it. At a coordinate at its upper bound the derivative magnitude is at least that sum, including the odd multiples of \(5\). The code verifies those inequalities exactly and checks every directed bound, including the lower intervals and the capacity floors. For any feasible displacement, its scalar product with the objective gradient is nonnegative. Indeed the capped coordinate can only decrease, and every priced group is already at its cap. Convexity gives optimality, and strict convexity on the positive coordinate box gives uniqueness.

All three mod-\(3\) caps are reached. Thus their sum is also the largest projected scalar total, \(S=0.184061836033\). Ignoring the residue allocation and using only that scalar cap gives the sharp scalar-relaxed floor \(\mu^2/S\in[0.837830221031,0.837830221032]\). Its upper-third threshold \(S^2/\mu\) lies in \([0.086271552602,0.086271552603]\). The coupled floor is in \([0.897087968368,0.897087968369]\), with
\[
 T_{\rm all}(z_*)\in[0.092171949322,0.092171949323].
\]
The replay also reports the three thresholds \(T_G(z_*)\) for classes mod \(3\). The directed brackets come from adjacent alternating rational arctangent sums. These are thresholds for feasible moment allocations, not estimated values of the sequence's actual third moments.

## Clipping by the off-diagonal fourth budget

At each \(n\), set \(x_s=M_s r(n-s)/N\), so \(A=\sum_s x_s\). Define
\[
 D_3=\sum_s x_s^3,\qquad R_4=A^4-\sum_s x_s^4 .
\]
Both are nonnegative. The previously established repeat and fourth-moment estimates give \(\mathbb E_I D_3=O(1/\log U)\) and \(\mathbb E_I R_4=O(1)\) on each physical window. The raw normalized fourth moment instead grows on the order of \(\log U\). [Repeat-shift estimates](https://github.com/Samsen879/a303656/pull/2802) · [Uniform third moment](https://github.com/Samsen879/a303656/pull/2805) · [Fourth diagonal theorem and off-diagonal estimates](https://github.com/Samsen879/a303656/pull/2807)

For \(B>0\) set \(Y=\min(A,B)\). This preserves the positive set pointwise. Since \(\sum x_s^4\le A D_3\),
\[
 Y^4\le R_4+B D_3,\qquad
 \mathbf1_{A>B} A^3\le D_3+R_4/B .
\]
For the first inequality, at \(A\le B\) use \(A^4=R_4+\sum x_s^4\). At \(A>B\) use \(B^4\le (B/A)A^4\). For the second, use \(A^4-A D_3\le R_4\) and divide by \(A\) on the tail. Consequently, for \(1\le k\le3\),
\[
 0\le \mathbb E_G(A^k-Y^k)
 \le B^{k-3}\bigl(\mathbb E_GD_3+\mathbb E_GR_4/B\bigr)
\]
on any union \(G\) of residue classes, in the same physical normalization. In particular \(B=\sqrt{\log(3U)}\) gives vanishing loss through degree three and \(\limsup\mathbb E_GY^4\le\limsup\mathbb E_GR_4<\infty\). The third loss bound is stronger than the one from a uniform third-moment bound alone. Both original windows, including their integer endpoints and any zero atoms, retain the same positive set.

Along a subsequence approaching the support liminf, the finitely many class moments of \(Y\) through degree four are bounded, so one can take a further subsequence where they converge. The first and second limits agree with those of \(A\), an eventual lower third bound for \(A\) is carried over to \(Y\), and any uniform upper bound for the limiting off-diagonal fourth budget gives the corresponding upper bound for \(Y^4\).

## A sharp scalar certificate from a third lower bound

For first two moments \(m,z\), positive mass \(p\), third \(c\), and fourth \(d\), the Gram matrix of \(\mathbf1_{Y>0},Y,Y^2\) gives
\[
 (p-m^2/z)(d-c^2/z)\ \ge\ (z-mc/z)^2.
\]
If \(c\ge L>z^2/m\) and \(d\le D\), feasibility requires \(D>L^2/z\). Equality at a zero denominator would force \(Y^2\) proportional to \(Y\), hence a single positive height and \(c=z^2/m\). The lower support bound is
\[
 p_{\min}=\frac{m^2D-2mzL+z^3}{zD-L^2}
 =\frac{m^2}{z}+\frac{(m/z)^2(L-z^2/m)^2}{D-L^2/z}.
\]
This is sharp as a scalar moment inequality whenever the declared class mass is at least \(p_{\min}\). A signed polynomial certificate is
\[
 Q(x)=2\alpha x+(2\beta-\alpha^2)x^2-2\alpha\beta x^3-\beta^2x^4
 \ \le\ \mathbf1_{x>0}\quad(x\ge0),
\]
where \(\alpha=(mD-zL)/(zD-L^2)>0\) and \(\beta=(z^2-mL)/(zD-L^2)<0\). This follows by squaring \(1-\alpha x-\beta x^2\) at positive \(x\). The cubic coefficient is positive and the quartic coefficient is negative, so the lower third and upper fourth inputs give exactly \(p_{\min}\). For rational inputs this is a signed rational certificate.

For attainment, the polynomial \(x^2-u x+v\) with \(u=(mD-zL)/(mL-z^2)\) and \(v=(zD-L^2)/(mL-z^2)\) has two positive roots straddling \(z/m\): its value there is \(z^2/m^2-L/m<0\), and \(v>0,u>0\). Put size-biased probability on the two roots with mean \(z/m\). The root relation then gives second moment \(L/m\) and third moment \(D/m\) for that probability. Dividing its mass at a root \(x\) by \(x/m\) gives a measure with moments \(m,z,L,D\), with support \(p_{\min}\) by equality in \(Q\). Fill the remaining class mass at zero. Letting \(D\to\infty\) while holding \(L\) fixed yields the Cauchy infimum again, provided the class has positive slack over \(m^2/z\). This explains why the lower third input alone cannot force a strict scalar improvement without some tail control.

## A quantitative criterion with coupled second allocations

Use any convex feasible second set \(\mathcal Z\) as above, with \(z_i\le U_i\) and \(m_i>0\). For one group \(G\) assume a third lower bound \(L\) and fourth upper bound \(D\) after clipping. The componentwise Gram inequality and Cauchy–Schwarz over \(G\) show
\[
 p_{\rm full}\ \ge\ \Phi(z)+
 \frac{(L-T_G(z))_+^2}{K},\qquad
 K=D\max_{i\in G}(U_i/m_i)^2.
\]
Indeed \(g_i=c_i-z_i^2/m_i\ge0\) and
\(g_i\le (z_i/m_i)\sqrt{(p_i-m_i^2/z_i)(d_i-c_i^2/z_i)}\). Summing, bounding \(\sum_{i\in G}d_i\le D\), and using the fact that the remaining class gaps are nonnegative proves the formula.

Let \(z_*\) minimize \(\Phi\), define \(\gamma=L-T_G(z_*)\), and set
\[
 \sigma=\min_i m_i^2/U_i^3,\qquad
 \Lambda^2=4\sum_{i\in G}(U_i/m_i)^2.
\]
The gradient condition at the minimizer and the diagonal Hessian of \(\Phi\) give \(\Phi(z)\ge\Phi(z_*)+\sigma\|z-z_*\|_2^2\). The function \(T_G\) is Lipschitz on the box with constant \(\Lambda\). Thus if \(\gamma>0\), minimizing the expression \(\sigma v^2+(\gamma-\Lambda v)_+^2/K\) over \(v=\|z-z_*\|_2\ge0\) gives
\[
 p_{\rm full}\ \ge\ \Phi(z_*)+
 \frac{\sigma\,\gamma^2}{\sigma K+\Lambda^2}.
\]
The minimum follows by completing the square on \(v\le\gamma/\Lambda\), with the remaining half-line giving a larger bound. Every quantity admits a one-sided rational certificate from directed inputs. For the archived problem the required full-third lower threshold is the interval for \(T_{\rm all}(z_*)\) above, or the corresponding \(T_G(z_*)\) for a targeted class. The criterion gives a strict improvement once such a lower bound is supplied and a finite matching fourth budget is available. The project's upper-only third estimate supplies no such lower bound.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The deterministic replay checks all directed constraints and tangent signs using fractions, including the coupled thresholds. It checks sharpness of the signed scalar polynomial on a three-atom rational measure of support \(1/2\), compared with Cauchy support \(2/5\). It also checks a coupled two-class gap and the clipping inequalities on finite sums, including an all-equal single contribution and a zero vector of contributions.
