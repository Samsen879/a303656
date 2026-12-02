# Individual ordinary two-square correlations modulo 5

Let \(r(k)\) count integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), including \(r(0)=1\), and let \(r(k)=0\) for \(k<0\). Fix integer shifts \(0\le s<t=s+h\) with \(h=2H>0\). For \(e=v_5(h)\), put \(S_e=\sum_{i=0}^e5^{-i}\). The represented integer \(n\) determines the class \(j\). Define
\[
 \lambda_j(s,t)=
 \begin{cases}
  3/10 & e=0,\ j\equiv s\ \text{or}\ t\pmod5,\\
  2/15 & e=0,\ j\not\equiv s,t\pmod5,\\
  1-8/(15S_e) & e\ge1,\ j\equiv s\pmod5,\\
  2/(15S_e) & e\ge1,\ j\not\equiv s\pmod5 .
 \end{cases}
\]
Write \(Y=(X-t)_+\), where \(w_+=\max(w,0)\), \(H_{\rm odd}=H/2^{v_2(H)}\), and \(\sigma_{-1}(k)=\sum_{g\mid k}1/g\). Uniformly for every positive \(H\), every \(X\), the count through \(X\) is
\[
 \sum_{\substack{n\le X\\n\equiv j\ (5)}} r(n-s)r(n-t)
  =Y\lambda_j(s,t)\frac{4-3\cdot2^{-v_2(H)}}{16}\sigma_{-1}(H_{\rm odd})
   + O_\epsilon((1+Y+H)^{15/16+\epsilon}).
\]
The even chart exists only for even \(H\), with coefficient \(3\sigma_{-1}(H/2)/32\) before the factor \(Y\lambda_j\). The odd chart always exists, with coefficient \(\sigma_{-1}(H_{\rm odd})/16\). Both errors have the stated uniformity, including in \(v_5(h)\). Summing over \(j\) recovers the canonical unrestricted coefficient in [Chamizo, equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3).

For any window \((L,U]\), subtract the two actual cuts and use the main length \((U-t)_+-(L-t)_+\). In particular the upper endpoint is included and the lower is excluded, also for real endpoints. An atom at \(n=t\) is included whenever in the window. The error has a power saving relative to \(Y\) throughout \(H\le(1+Y)^{16/15-\delta}\) for fixed \(0<\delta<1/15\) and small enough \(\epsilon\). Farther out the formula still has the stated absolute error.

## Integer charts and real volumes

Let \(U_1,V_1\) be the two integer vectors, with squared lengths \(n-s,n-t\), and put \(D=U_1-V_1,\ S=U_1+V_1\). Then \(D\cdot S=2H\) and \(D\equiv S\pmod2\). The two components of each are either both even or both odd because their common parity has zero squared norm mod \(2\). For \(X\ge t\), define \(M=(a,b;c,d)\), \(J=\det M\), and \(T\) in each chart as follows.

| Chart | \(D\) | \(S\) | \(J\) | \(\|M\|_F^2\) | \(T^2\) |
|---|---|---|---|---|---|
| even | \(2(a,b)\) | \(2(d,-c)\) | \(H/2\) | \(n-s-H\) | \(Y+H\) |
| odd | \((a+b,a-b)\) | \((d-c,d+c)\) | \(H\) | \(2(n-s-H)\) | \(2(Y+H)\) |

The even chart has no further parity conditions and requires even \(H\). In the odd chart each row of \(M\bmod2\) has exactly one nonzero entry. The supports agree for even \(H\) and differ for odd \(H\), exactly as forced by the determinant. The inverse recovers \(U_1=(S+D)/2,\ V_1=(S-D)/2\), so these are bijections, with the two canonical wedges imposed by linear inequalities. The physical residue is read from \(n=s+H+\|M\|_F^2\) in the even chart and \(n=s+H+\|M\|_F^2/2\) in the odd chart.

The four-dimensional slab volume \(\{\|M\|_F^2\le T^2,\ |\det M-J|\le\eta\}\), divided by \(2\eta\) and limited as \(\eta\downarrow0\), is \(\pi^2(T^2-2J)\) without wedges and \(\pi^2(T^2-2J)/64\) with both wedges. For the even chart \(dU_1\,dV_1=4\,dM\), the norm sum is \(2\|M\|_F^2\), and the norm difference is \(4\det M\). In squared radial variables the full polar measure is \(\pi^2\,dx\,dy\). The slab for \(x-y\) gives length \(8\eta\), and the limiting \(y\) range has length \(T^2-2J\). In the odd chart the change of variables is orthogonal, the norm sum is \(\|M\|_F^2\), and the difference is \(2\det M\). The corresponding lengths are \(4\eta\) and \((T^2-2J)/2\). In both charts each wedge allows \(1/8\) of its polar angle. These are volume fractions for the main term, including for the two charts separately.

## Uniform reduced-pivot count

Move a unique largest absolute entry to a positive top-left pivot \(a\) by one signed row and column quarter rotation and an optional overall sign. These operations preserve parity type, determinant, and Frobenius norm. Each of the eight sectors transports its own wedge inequalities. All ties cost \(O_\epsilon(T^{1+\epsilon})\). After moving a tied maximal entry to \(a\), a tie with \(b\) or \(c\) enforces \(a\mid J\) and gives \(O(a)\) choices at each such \(a\). A tie with \(d\) gives \(bc=\pm a^2-J\), with \(O_\epsilon(T^\epsilon)\) choices when the right side is nonzero, and \(O(T)\) in total otherwise, since \(a^2=J\).

Write \(a=gA,\ b=gB\), with \(g=\gcd(a,b)\mid J\) and \(\delta=J/g\). The odd chart requires \(g\) odd, and the even chart uses all divisors. Then \(Ad-Bc=\delta\). The case \(A=1\) has \(B=0,\ d=\delta\) and is charged with its main term at cost \(O(T\tau(J))\). For \(A\ge2\) the following product graphs use a unit first coordinate. The last row uses the affine second coordinate \(2w+1\), a unit-slope substitution modulo the odd \(q\).

| Case | \(q\) | Product and multiplier mod \(q\) | Entry constraints encoded |
|---|---:|---|---|
| even chart | \(A\) | \(Bc=-\delta\) | none beyond the determinant |
| odd chart, even \(A\), odd \(H\) | \(2A\) | \(Bc=-\delta\) | \(B,c\) odd, \(d\) even |
| odd chart, even \(A\), even \(H\) | \(2A\) | \(Bc=A-\delta\) | \(B,d\) odd, \(c\) even |
| odd chart, odd \(A\), odd \(H\) | \(A\) | \(rw=-\delta/4,\ B=2r,\ c=2w\) | \(d\) odd |
| odd chart, odd \(A\), even \(H\) | \(A\) | \(r(2w+1)=-\delta/2,\ B=2r,\ c=2w+1\) | \(d\) even |

The divisions in products are by units. In \(x=b/a,\ y=c/a\) coordinates the base weight per unit rectangle area is \(g\gamma\varphi(q)\), with \(\gamma=1\) in the even chart and \(1/4\) in the odd chart. Indeed the products of coordinate interval lengths are \(gA^2\) or \(gq^2/4\) per unit area, respectively, and the graph has \(\varphi(q)\) points mod \(q\).

For a fixed odd prime \(p\), prescribe a reduced class \((A_0,B_0;c_0,d_0)\bmod p\) with nonzero top row and determinant \(\delta\bmod p\). If \(p\nmid A\), the condition on \(d\) follows from the determinant and the other residues. Enforcing the two graph-coordinate residues by progressions divides the base weight by \(p^2\). These progression steps are units mod \(q\). If \(p\mid A\), lift the product graph to \(Q=pq\) and replace the numerator \(-\delta\) by \(A d_0-\delta\), retaining the same denominator \(1,4\), or \(2\). When \(q=2A\), use the representative of \(d_0\bmod p\) with the required parity, so reduction mod \(2A\) recovers the particular base line in the table. Now prescribe the first graph-coordinate residue, a unit mod \(p\). This forces the second graph-coordinate residue even when the multiplier vanishes mod \(p\). The zero-frequency count is \(\varphi(Q)/(p-1)\), which divides the base weight by \(p(p-1)\) after accounting for the denominator \(Q^2\) and \(\varphi(Q)=p\varphi(q)\).

For clarity, the rectangle error in either case is
\[
 O_{\epsilon,p}\big(g A^{3/4+\epsilon}(A,\delta)^{1/4}\big).
\]
Here are the completion details. The base multiplier has gcd with \(q\) at most \(2(A,\delta)\), so the lifted multiplier \(k'\) has gcd with \(Q\) at most \(2p(A,\delta)\). For complete Kloosterman sums use
\[
 |K(\ell,m;Q)|\ll_\epsilon Q^{3/4+\epsilon}(\ell,m,Q)^{1/4}.
\]
For a prime modulus the fourth moment over both frequencies is at most \(3Q^2(Q-1)^2\). Orthogonality requires equal sums and equal reciprocal sums of the two unit pairs. A nonzero common sum fixes the product and the pair up to order, and a zero common sum contributes at most \((Q-1)^2\) quadruples. Unit scaling contributes \(Q-1\) frequency pairs of the same absolute value when both frequencies are nonzero. With exactly one nonzero frequency the sum is \(-1\). At prime powers \(l^k,\ k\ge2\), first remove any common prime factor of the frequencies. In the reduced primitive case, split the unit variable into its residue modulo \(l^{\lceil k/2\rceil}\) and the remaining digits. Summing the latter imposes \(\ell z^2\equiv m\bmod l^{\lfloor k/2\rfloor}\). There are at most two unit roots at odd \(l\) and four at \(2\), by factoring the difference of two squares. This gives \(O(l^{\lceil k/2\rceil})\) when \(k\ge2\). Factoring out a common \(l^v\) multiplies the reduced sum by \(l^v\). CRT proves the bound.

In interval completion the centered frequency weights are \(O((1+|\ell|)^{-1})\) and \(O((1+|m|)^{-1})\). Unit-slope substitutions preserve the frequency gcds before a multiplier is applied. The restriction on the first coordinate mod \(p\) in the lifted case shifts its frequency by multiples of \(Q/p\). The gcd of the shifted frequencies with \(Q\), after inserting the multiplier, is at most \(2p^2(A,\delta)(\ell,m,Q)\): first compare modulo \(Q/p\), then restore the one factor of \(p\). Apart from the exact zero pair, the weighted sum of \((\ell,m,Q)^{1/4}\) is \(O_\epsilon(Q^\epsilon)\). Indeed sum \(d^{1/4}\) over divisors \(d\mid(\ell,m,Q)\). For two nonzero frequencies the logarithmic sums leave a convergent \(\sum d^{-7/4}\); for just one nonzero frequency they leave at most \(\tau(Q)\) times a logarithm. Splitting off full periods in the two intervals takes \(O(g)\) pairs of complete or residual intervals. Rounding their lengths adds \(O(g)\). This proves the claimed rectangle error also at singular multipliers.

The total progression weights \(\varphi(q)\) have summatory main coefficient \(\kappa Z^2\) at \(A\le Z\), where \(\kappa=1/(2\zeta(2))\) in the even chart and \(2/(3\zeta(2))\) in the odd chart. In the latter, \(\varphi(q)\) is \(\varphi(A)\) for odd \(A\) and \(2\varphi(A)\) for even \(A\). The leading share of a prescribed \(A\bmod p\) is \(1/(p+1)\) for zero and \(p/(p^2-1)\) for each nonzero class. These facts follow from \(\varphi(A)=\sum_{d\mid A}\mu(d)A/d\) and summing \(A/d\) in classes modulo \(p\), with an additional parity restriction for the odd-\(A\) weight. Excluding \(p\mid A\) changes the leading coefficient by \((1-1/p)/(1-1/p^2)\); the progression and reciprocal-square tail errors give \(O_p(Z\log(2Z))\). After multiplying the pivot-class share by its rectangle factor, every reduced class has the same factor \(1/[p(p^2-1)]\).

For completeness the wedge region causes a uniform error. In a positive-pivot sector let \(z=J/a^2\). The norm and max-entry bounds are
\[
 |x|,|y|<1,\quad |xy+z|<1,\quad
 1+x^2+y^2+(xy+z)^2\le T^2/a^2.
\]
A nonempty region has \(0<z<2\). At fixed \(x\) the norm bounds an interval in \(y\) with center \(-xz/(1+x^2)\) and squared radius \(T^2/[a^2(1+x^2)]-1-z^2/(1+x^2)^2\). On each half of \([-1,1]\) the real-radius domain is an interval, and the clipped radius has uniformly bounded variation since the squared radius changes monotonicity at most once there. The max-entry endpoint \((1-z)/x\) is monotone on each half. Each rotated wedge gives a linear inequality in \(y\), with a fractional-linear endpoint in \(x\), monotone on each side of a possible pole after clipping. Vertical exceptional lines can be covered by degenerate outer rectangles. Taking endpoint maxima and minima preserves the variation bound. Inner and outer rectangles on \(O(K)\) strips of width at most \(1/K\) then have area gap \(O(1/K)\), by summing endpoint oscillations. Open inner and closed outer rectangles handle boundary atoms.

The area \(f(a)\) in these coordinates has bounded variation too. For each fixed \(x,y\) the norm condition is a convex sublevel interval in \(u=a^2\), since its left side in unscaled coordinates is \((1+x^2)(1+y^2)u+2Jxy+J^2/u\). The max constraint is a lower bound on \(u\), and each wedge inequality becomes affine in \(u\) after multiplying its normalized expression by \(u\). The admissible \(a\)'s form an interval, giving variation at most eight after integration over \(x,y\). In the determinant slab, integrating the fourth entry \(d\) first gives density \(1/a\), while \(db\,dc=a^2\,dx\,dy\). Thus the sector slab derivative is \(\int a f(a)\,da\). The limiting step is dominated because \(a^2\ge J/4\) in sufficiently narrow slabs, and the boundary pieces are polynomial zero sets of measure zero in the free coordinates.

Partial summation now gives the main contribution of a fixed \(g\) and reduced class at a sector as
\[
 \frac{2\gamma\kappa}{g\,p(p^2-1)}\int a f(a)\,da .
\]
The progression error costs \(O_p(T\log(2T))\) per \(g\). For the completed-sum error, use
\[
 \sum_{A\le Z} A^{3/4+\epsilon}(A,\delta)^{1/4}
 \ll_\epsilon Z^{7/4+\epsilon}\sum_{b\mid\delta}b^{-3/4},
\]
by summing over divisors \(b\mid (A,\delta)\). Summing over \(g\) with \(Z=T/g\) gives \(O_{\epsilon,p}(T^{7/4+\epsilon})\) before the factor \(K\), using \(J\le T^2/2\). Area gaps cost \(O(T^2\sigma_{-1}(J)/K)\). Taking \(K=\lceil T^{1/8}\rceil\) gives \(O_{\epsilon,p}(T^{15/8+\epsilon})\) including the smaller tie, progression, and \(A=1\) errors. This count is uniform for all determinant classes and allowed \(g\) strata. Divisor bounds and the fixed number of classes remove any need for a separate error in \(v_p(h)\).

## Split local weights

Use \(p=5\). For \(e=0\), the original class ranges uniformly through the \(5(5^2-1)=120\) classes of nonzero determinant. The matrix-to-vector maps are invertible mod \(5\). The factorization \(x^2+y^2=(x+2y)(x-2y)\bmod5\) gives nine vectors of norm zero and four of each other norm. The two norms are \(j-s,j-t\). Thus the two endpoint residues have 36 classes each and the other three have 16 each.

For \(e\ge1\), remove the prime-to-five divisors once, with total weight \(W=\sum_{5\nmid g,\ g\ \mathrm{allowed}}1/g\). Both divisor sets contain each such divisor times \(5^i\) for \(0\le i\le e\). With \(i=0\) the original top row is nonzero, so each rank-one class of nonzero top row gets weight \(W\), in units of the common reduced-class coefficient. For a zero top row and nonzero bottom row, \(1\le i<e\) permits four nonzero top multiples in the reduced class, while \(i=e\) permits five top rows from a unit reduced determinant. Its weight too is \(W\), by \(4\sum_{i=1}^{e-1}5^{-i}+5\cdot5^{-e}=1\). The zero matrix has weight \(24W\sum_{i=1}^{e-1}5^{-i}\) because the bottom row vanishes and the reduced top row can then be any of the 24 nonzero rows only for \(1\le i<e\).

Each of the four nonzero common norms contains 16 rank-one classes. The norm-zero class contains 80 rank-one classes and the zero matrix, as its \(9^2\) vector pairs include the single all-zero pair. The total reduced weight is \(120WS_e\). This gives the claimed shares. In particular the common norm-zero share is \(5/9\) at \(e=1\), entirely from the rank-one classes. At \(e=2\) it is \(53/93\) and includes the zero class.

The sector main terms add because the represented residue is unchanged by the rotations. Multiply the wedge slab derivative by \(2\gamma\kappa\lambda_j\sum_g1/g\). In the even chart \(T^2-2J=Y,\ 2\gamma\kappa=1/\zeta(2)\). In the odd chart \(T^2-2J=2Y,\ 2\gamma\kappa=1/(3\zeta(2))\). Using \(\zeta(2)=\pi^2/6\) gives the stated coefficients. The two chart coefficients sum by the geometric series for the powers of two. The even and odd arithmetic at \(2\) is accounted for through their separate graphs; the mod-\(5\) norm-zero mass comes from the rank-one and zero strata just computed.

## Replay

The independent local test counts pairs of norms modulo \(5^m\) and compares them with products modulo the same modulus and with reduced determinant classes. To see why depth \(m>e\) suffices, each nonzero matrix class has a unit derivative of the determinant, hence \(5^{3(m-1)}\) lifts. The zero class for \(e\ge2\) comes from \(M=5M'\), imposing the reduced determinant modulo \(5^{m-2}\) with four free extra digits. Thus its normalized mass is \(5^{-2}\) times the total mass two levels down. There is no zero class for \(e=1\). The test runs through \(e=3\), and checks unit and singular product graphs on both pivot parities.

Native controls use the original exponents \(s=3^c+5^d\) and canonical ordered squares. In the shifts \(4,14\) at \(n=24\), both vectors \((2,4),(1,3)\) are nonzero isotropic modulo \(5\). At shifts \(2,52\) and \(n=52\), the pairs with first vector \((1,7)\) and \((5,5)\) exhibit a rank-one reduction and a zero reduction at the same atom. The controls also exercise both charts together at native gaps \(4,20,100\), both labels \((1,2),(3,0)\) of shift \(28\), and nonintegral and exact integer cut endpoints. [Original witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The verification is finite and exact. The error and gap range follow from the determinant estimate above.
