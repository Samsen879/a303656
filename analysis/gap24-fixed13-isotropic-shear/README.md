# Gap-24 fixed-13 cancellation on bottom-isotropic shear rows

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The local kernels, original word weights and physical smoothing conventions are those of [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). This note refines the fixed-\(13\) five-term comparison by keeping orientation labels until the first cancellation.

## Result and exact subfamily

Fix \(C>0\) and \(0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), and \(D=v^{29}\). Use the residual fixed-\(13\) original words \(b=13\) with a positive prime in box \(2\), no positive prime in either \((v/4,v/2]\) or \((v/2,v]\), and all other original positive choices. The bound below holds for any further original subcollection of these positive supports. This leaves the previously paid two-tag and moving-negative selections disjoint.

Inside the geometric five-term comparison use the matrices \(M=(A,B;C_0,E)\) with bottom row
\[
 C_0^2+E^2\equiv0\pmod {13},\qquad
 \sqrt{C_0^2+E^2}\le R_0 .
\]
Here \(R_0\ge1\) is a row cutoff and \(C_0\) is a matrix entry. At every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and separately in phases \(\alpha=73,181\bmod216\), their signed geometric contribution on the original kernel satisfies
\[
\boxed{
|\mathcal G^{\mathrm{iso},\,\le R_0}_{13,\alpha}(X,Z)|
 \ll (1+R_0)^2 D(1+\log D)^5 .
}
\]
In particular \(R_0=X^{1/5}\) gives \(O_{C,\epsilon}(Ha_v X^{-77/1920}(1+\log X)^6)=o(Ha_v)\). The endpoints in the bound are the original \(Z,Z+H\), with the original four-disk smoothing. The same bound holds for the hard annulus with either convention for including an endpoint atom. There is no intermediate smoothing change. The exact cancellation itself is in complete 13-element blocks, and nonempty such blocks occur in every admissible original window for either phase.

This is a signed geometric subfamily of the fixed-\(13\) open-band comparison. The row restriction is a geometric partition of the source and is not a separate spectral projector. The rest of that geometric source, and the fixed-\(13\) open-band little-oh for the full residual selection, remain open.

## 1. Orientation labels in the five-term identity

Write \(z=((A-E)/2,(B+C_0)/2)\), \(w=((A+E)/2,(B-C_0)/2)\). On the original parity class they are integral vectors of norms \(m,m+24\). Conversely the two vectors give \(M\) uniquely, with determinant 24 and the phase condition \(m\equiv\alpha\bmod216\). Interpret the vectors in \(\mathbb Z[i]\) and take \(\pi=3+2i\), \(\bar\pi=3-2i\). In the original local model the four incidence indicators are \(\pi\mid z,\bar\pi\mid z,\pi\mid w,\bar\pi\mid w\). At most one of the two norms is divisible by \(r=13\). Thus
\[
S_r=1_{\pi\mid z}+1_{\bar\pi\mid z}
       +1_{\pi\mid w}+1_{\bar\pi\mid w},\qquad
N_r=1_{r\mid z}+1_{r\mid w}=1_{S_r=2}.
\]
The exact complete negative normalizer kernel is
\[
k_r^-(M)=\frac{S_r}{r-1}-N_r-\frac{2}{r(r-1)}.
\tag{1}
\]

In the former norm identity the two conjugate linear divisions in \(z\) are combined, and likewise the two in \(w\). To refine that identity, lift every divided Gaussian representation back to its original orientation by multiplication by its specified \(\pi,\bar\pi\) or \(r\). Place the bottom-row selector on the lifted orientation. This partitions the five terms by original preimages: the unforced term has all original orientations, each linear side term has the two labelled lifts on its side, and each square side term has the integer-\(r\) lift. Every lifted representation is evaluated at its original physical \(m\), with its original positive coefficients and endpoints. Forgetting the labels and selector recovers the five norm terms by the independence of Gaussian allocations at distinct split primes. Thus it is legitimate to prove cancellation on the selected orientation-labelled subfamily before averaging over orientations.

For the isotropic row selector neither square lift is present. Indeed any normalizer state at \(r\) has \(A=E,\ B=-C_0\), or \(A=-E,\ B=C_0\), modulo \(r\), from preserving or exchanging the two isotropic lines. The determinant condition in the two cases respectively forces \(C_0^2+E^2=24\) or \(-24\bmod r\), both nonzero. The remaining cancellation below compares the unforced term to the two linear norm sides.

## 2. Exact complete-period cancellation at fixed row

Fix an integer bottom row \((C_0,E)\) with a determinant-24 partner. Its gcd \(d\) divides 24. The possible top rows form one affine integral progression parallel to \((C_0/d,E/d)\). Split it into the at most \(216d\) residue classes that are actually full shears
\[
 M(t)=
 \begin{pmatrix}1&216t\\0&1\end{pmatrix}M_0,\qquad t\in\mathbb Z.
\]
Every such class preserves the entire mod-216 matrix and hence the literal phase if present. Positive local values at a split prime \(p\) are periodic in \(t\bmod p\).

At a split prime \(p\ge5\), write \(i^2=-1\bmod p\). The four incidence equations are
\(C_0+sfB+i(sE-fA)=0\bmod p\) for \(s,f\in\{1,-1\}\), with shear slopes \(216 f(sE-iC_0)\). The bottom row cannot vanish modulo \(p\), because \(\det M=24\). When \(C_0^2+E^2=0\bmod p\), exactly two slopes vanish. In such an equation \(C_0=-siE\), so the constant is \(f(sB-iA)\), nonzero since \(AE-BC_0=E(A+siB)\ne0\bmod p\). The other two slopes are units. At \(r=13\) an isotropic row therefore gives a total of two ordinary incidences per complete cycle and no \(N_r\). Summing (1) gives
\[
 \sum_{t\bmod r} k_r^-(M(t))=2/(r-1)-r\,2/[r(r-1)]=0.
\]
Equivalently, \(m(t)\) is affine with unit slope modulo \(r\) on this row: its quadratic term is proportional to \(C_0^2+E^2\), and its linear term to \(AC_0+BE\), nonzero because the orthogonal complement of the nonzero isotropic bottom row is its own line. So the two incidences are one lift from each norm side.

For an original positive support \(a\), split \(t\) into classes \(t_0\bmod a\). Along any one class the entire positive kernel product is constant, and \(t=t_0+a n\) runs through all 13 residues in each 13-consecutive-integer block of \(n\), since \((a,13)=1\). Thus each complete block whose physical window weight is constant cancels exactly using its original signed word coefficient. In the orientation-labelled five terms this is cancellation of nonempty unforced and linear contributions with their literal weights. Neither square term was moved in from a different row.

## 3. Exact endpoints and the uniform short-row bound

Let \(s(t)=R(m(t))\), \(R(y)=\operatorname{arcosh}(1+y/12)\). The original radial kernel at distance \(s(t)\) is convolution of the exact annulus with the four-disk smoothing \(J_\delta\). The latter is a rotation-invariant probability kernel. Evaluate the annulus indicator around its integration point \(u\) on a fixed geodesic ray from \(i\), at distance \(s(t)\). This is valid for every \(t\) since the convolution is radial. Each disk of radius \(R(Z)\) or \(R(Z+H)\) around \(u\) intersects this ray in an interval by geodesic convexity. Their annulus difference is thus a union of at most two intervals in the ray parameter. The function \(m(t)\) is a convex quadratic and \(R\) is increasing; composing with \(t=t_0+a n\) gives at most four intervals of consecutive integers in \(n\). This works with literal endpoint atoms included or excluded.

On each of the four intervals complete 13-blocks vanish and at most 12 residues are left over. The bound is uniform in \(u,Z\) and all physical endpoints, and survives integration against \(J_\delta\). For the hard annulus take \(u=i\). This argument pays only a bounded residue-boundary remainder per progression, rather than replacing a literal endpoint by an approximate one.

It remains to sum the constant positive kernels over \(t_0\bmod a\). For every allowed split \(p\), the incidence equations above have total \(\sum_{t\bmod p}S_p\le4\), including the zero-slope case. Since
\[
 k_p^+(M)=\frac{p-2}{p-1}S_p-\frac{4(p-2)}{p^2-1},
\qquad
 \sum_{t\bmod p}|k_p^+(M(t))|\le8,
\]
CRT yields \(\sum_{t_0\bmod a}\prod_{p\mid a}|k_p^+(M(t_0))|\le8^{\omega(a)}\). This is why splitting by all original positive moduli does not cost a factor \(a\). Perform the block cancellation before applying this absolute bound.

The original coefficient formula has \(\rho_v(n)\in\{0,\pm1\}\) on squarefree support and \(y_pG_p=2/p\). Thus
\[
\begin{split}
\sum_{a:(a,r)=1}8^{\omega(a)}|B_{ar}|
&\le y_r\sum_{\substack{d\le D\\r\mid d}}\prod_{p\mid d/r}(8y_p+2/p)\\
&\ll D(1+\log D)^5 .
\end{split}
\]
Here \(8y_p+2/p<6\) for split \(p\ge5\) and \(6^{\omega(n)}=\tau_6(n)\) for squarefree \(n\). The sum of \(\tau_6(n)\) up to \(D\) is at most \(D(1+\log D)^5\) by summing over the first five divisor factors. Restrictions on the positive supports only decrease this last absolute bound.

There are \(O((1+R_0)^2)\) integer bottom rows and at most \(216d\le216\cdot24\) allowed classes per row. This proves the stated uniform bound. Since \(D\le X^{29/128}\) and \(a_v\gg(1+\log v)^{-1}\), the exponent saving at \(R_0=X^{1/5}\) is \(2/3-2/5-29/128=77/1920\) before logarithms.

## 4. Nonempty cancellation and the conditional obstruction for other rows

The two original phase seeds \((-12,-12;-4,-6)\) and \((-12,-24;4,6)\) have bottom norm 52 and are isotropic modulo 13. Their positive-\(t\) interval in the physical middle third of any original window has length \(\asymp_C H/\sqrt X\), and the exact radial ends are farther than \(\delta\), so the original smoothed annulus equals one there. Choose any split \(q\) in box 2 and the allowed positive word \(a=q,\ b=13\). Such primes exist eventually. The word coefficient is nonzero: the exact factor \((1-x_{13})\) may be removed because the fixed prime eventually belongs to an exact prefix box; in box 2 the remaining \(q\)-derivative has sign from \(-\lambda U_{15}^{(q)}-e_{16}^{(q)}<0\) with \(\lambda\ge19/20\). The odd truncation satisfies \(U_{15}^{(q)}\ge e^{-5}-3^{16}/16!>0\). The local \(k_q^+\) never vanishes at the three states, since \(4/(q+1)\) lies strictly between zero and one. As \(rq\ll v^{1/4}\ll H/\sqrt X\), each middle-third interval contains full 13-blocks in a \(t\bmod q\) progression. Each block has nonzero positive and negative summands and cancels exactly. This establishes genuine nonemptiness at every sufficiently large start and both phases.

For nonisotropic bottom rows all four shear slopes are nonzero modulo 13. Let \(\nu=1_{C_0^2+E^2=\pm24\ (13)}\). Exactly \(\nu\) top residues in the cycle preserve or exchange the two lines, by the unique explicit top rows above. Put \(g_r=-y_r k^-_r\). For these rows the complete-cycle sum is
\[
\sum_{t\bmod r}g_r(M(t))=y_r\left(\nu-\frac{2}{r-1}\right).
\]
At \(r=13\) this is \(-y_r/6\) or \(5y_r/6\), never zero. Among the 168 nonzero bottom residues there are 24 isotropic, 24 with norm \(\pm24\), and 120 other nonisotropic. Thus an extension by independent full shears on the rest of the rows has a nonzero row-conditioned main term; it would need a comparison across bottom rows. The all-row local mean does not supply that short-window comparison.

## Exact replay

Run python3 -I -B replay.py. It checks all 168 bottom residues at 13, including the conditional drifts, and the positive residue sum for the sample prime moduli 5 and 17. In both physical phases it produces an entire 13-block for the original nonzero word \(a=85,\ b=13\) at a fractional start, verifies the two separate Gaussian norm lifts, shows positive and negative nonzero entries cancel exactly, and verifies the literal endpoint margins. The quantitative estimate uses all permitted positive supports, by the CRT and coefficient summation above.

