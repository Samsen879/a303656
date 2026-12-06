# The local centered second moment and its cross-row terms

Use the original mod-216 bulk rows and complete nonzero spectrum, both signs, of [#3099](https://github.com/Samsen879/a303656/commit/90f3e59a754a63cb30f8ba5b6c45889c35ba321b). The fixed denominator family, phases \(73,181\) separately, and \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), are as in [#3106, exact graded-affine cutoff](https://github.com/Samsen879/a303656/commit/c153f64423634d488cee8471364a8e9346dd98a5). In particular \(0<\beta<1/87\), \(\beta/2<b<\beta\), the anchor lies in \([X^b,2X^b)\), \(\mathcal M=\sum_D1/D\ll1/L\), and \(D,\#\{D\}\le X^{b+o(1)}\). The pinned #3106 proof SHA-256 is `c8390cc7a1efbbdf7723b443e578dcd272a0e9f74f4a5f5a0b61200f063a42bd`. The signed mean estimate of #3106 is unchanged.

## Statements

Let \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\), and \(\mathbb E_J=\Delta^{-1}\int_J\). A physical address \(i\) consists of one native row \(\rho_i\) and one shift with the actual phase. Write \(m_i\) for its norm and \(a_{0,i}\) for the row's bulk threshold. Let \(a_i\) denote its exact coefficient summed over the prescribed denominator family. This is the sum of the original signed terms
\[
 a_D(i)=y(D)P_D(A_i)\prod_{p\mid D}\bigl(\mathbf1_{p\mid m_i(m_i+24)}-R_p(A_i)/p\bigr).
\]
The physical sharp start support is \(I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). Keep the smoothed bulk sum \(T\) from #3099 and write \(T^0=\sum_i a_i\mathbf1_{I_i}\) on \(J\).

1. For every real \(\Delta\ge X^{17/20}\), the original \(\mathbb E_J |T|^2\ll H^2/L^4\), and \(\|T-T^0\|_{L^2(J,dZ/\Delta)}\ll B/L^2\). These imply the same upper bound for the centered second moment.
2. For every real \(\Delta\ge GX^{17/20}\) the following sharper reduction holds, with ordered pairs and the exact start overlap:
\[
 \operatorname{Var}_J T
 = \frac1\Delta
   \sum_{\substack{\rho_i\ne\rho_j\\ B<|m_i-m_j|<H-B}}
       a_i a_j\, |I_i\cap I_j|
   +O\!\left(\frac{H^2}{L^4G}\right).
 \tag{1}
\]
3. For each phase, all sufficiently large \(X\), and any \(\Delta\) between \(GX^{17/20}\) and \(X/10\), there are native distinct rows and an allowed \(J\) of that length with positive centered covariance \(\asymp H/(L^2\Delta)\), at norm separation \((1/2+o(1))H\). The lower bound applies to the original smoothed row functions for the full prescribed family when the later bins are chosen as in the native empty-bin control below. It rules out a uniform little-\(o(H/(L^2\Delta))\) termwise covariance bound even in the band in (1).

## Positive estimates with the actual graded cut

For the survivor \(r\mid D\), let \(i\in r\) mean the true gate \(r\mid m_i(m_i+24)\). In the signed expansion of \(a_D\), its projected magnitude at address \(i\) is bounded by \(O(r W_g(A_i)/(LD))\) on this gate, where \(W_g\) is the original exceptional row weight. In particular \(W_g\ll1+\log L\). Use the actual graded-affine argument with the positive envelope \(V_g^2\) for \(W_g^2\). The square has polylogarithmic Fourier norm by submultiplicativity. The weighted top sums used in that argument also hold for \(V_g^2\), by the same squarefree expansion with local excess \(O(1/p)\). For norm intervals of length \(E\ge H\) near \(X\), the bound is
\[
 N_{r,j}(E)\ll_\epsilon E/r+X/(rK^2)+X^{3/4+\epsilon}Kr,\qquad j=0,1,2,
 \tag{2}
\]
where \(j\) is the power of \(W_g\). The second term is the graded-strip zero mass, and the last uses actual shared-pivot averaging as in #3106. Take \(K=\lceil X^{3/40}\rceil\). With \(r\le X^{b+o(1)}\), the last term is \(o(X^{17/20}/r)\) by \(3/4+3/40+2/87+1/1024<17/20\). Thus the local band \([U-H,V+2H]\) has weighted count \(O(\Delta/r)\). We also use the fixed-rank unweighted short count \(O(Y/r)\) for any physical interval near \(X\) of length \(Y\ge B\), which retains the real gate using the divided forms of fixed resultant \(24\). [Fixed-rank short survivor count](https://github.com/Samsen879/a303656/commit/74a26c37bf13db41edd97b161033ebdb28d311b4)

The positive kernel \(Q_Z(i)=\mathbf1_{Z<m_i\le Z+H}+\mathcal E_Z(i)\), with \(\mathcal E_Z(i)=\sum_{Y=Z,Z+H}(1+|m_i-Y|/B)^{-9/2}\), majorizes the physical smoothed factor with an absolute constant. Keep the bulk indicator on the original sums. For either \(Q_Z\) or \(\mathcal E_Z\) alone, Cauchy–Schwarz gives the squared majorant
\[
 L^{-2}
 \left(\sum_{D,r\mid D}\frac rD\sum_{i\in r}Q_Z(i)\right)
 \left(\sum_{D,r\mid D}\frac rD\sum_{i\in r}W_g(A_i)^2 Q_Z(i)\right).
 \tag{3}
\]
Use \(Q_Z=\mathcal E_Z\) in both brackets for \(T-T^0\). The first bracket is \(O(H\mathcal M)\), or \(O(B\mathcal M)\) for the error kernel, by the unweighted short count with dyadic tails. For the second bracket, average over \(J\). Inside \([U-H,V+2H]\) the integrated kernel at one address is \(O(H)\), or \(O(B)\) for \(\mathcal E_Z\) alone. Apply (2) and divide by \(\Delta\). Outside this band the two tails have distances at least \(H\) on \(J\). The same short count gives \(O((H/r)(B/H)^{9/2})\) per survivor for the near-\(X\) part, uniformly in \(Z\). The divisor bound for the ordered norm representations gives \(O_\epsilon(X^{1+\epsilon}(B/X)^{9/2})\) for the remaining far part, including the summation over \(m\gg X\). Multiplication by \((1+\log L)^2\) still leaves these tails \(O(B/r)\). This proves statement 1. The same weighted-band argument with \(j=1\) bounds the averaged absolute physical expansion by \(O(H/L^2)\), and also applies to the sharp kernel. [Physical two-sided tails](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

## Exact overlaps and the two removable edges

For sharp individual terms the covariance kernel is exactly
\[
 \frac{|I_i\cap I_j|}{\Delta}-\frac{|I_i||I_j|}{\Delta^2}.
 \tag{4}
\]
The half-open supports encode the included upper physical atom and the excluded lower one. For \(|m_i-m_j|\ge H\) the first term vanishes. The second term in the aggregate is the square of the sharp mean. It is \(O(H^2/(L^4G^2))\) in statement 2 by the fixed signed mean from #3106 and \(\|T-T^0\|_2\ll B/L^2\). Centering is an \(L^2\) contraction. Therefore \(|\operatorname{Var}_J T-\operatorname{Var}_J T^0|\ll HB/L^4\).

The same-row sharp overlap sum is a power saving, even after replacing all individual coefficients by their magnitudes. For one bulk row, the number of sharp shifts at a start is \(O(1+H/\sqrt X)\). For \(A\le X/100\) this follows from \(Z-a_0\gg X\) and the length of the two intervals of \(x+j\) on the actual quadratic line \(m=a_0+A(x+j)^2\). For other rows \(A\gg X\), the square-root bound gives length \(O(\sqrt{H/A})\). Each address coefficient in absolute expansion is bounded by \(X^{b+o(1)}/L\), using \(W_g\ll1+\log L\), fixed rank and the number of denominators. Multiplying the maximum absolute row sum by the averaged absolute physical expansion gives
\[
 O\!\left(H(1+H/\sqrt X) X^{b+o(1)}/L^3\right)
   =o(H^2/(L^4G)).
\]
This discards all same-row terms, even those at different shifts.

Here is a uniform positive pair estimate for the two norm-separation edges. For \(B\le w\le H/2\), the total absolute overlap sum divided by \(\Delta\) for \(|m_i-m_j|\le w\) is \(O(Hw/L^4)\), and for \(H-w\le |m_i-m_j|\le H\) it is \(O(w^2/L^4)\). This holds with or without restricting to distinct rows. In the projected positive sum apply \(2W_g(A_i)W_g(A_j)\le W_g(A_i)^2+W_g(A_j)^2\). For the first summand fix \(i\) and its survivor \(r\), and count second addresses in the physical norm band of width \(O(w)\) with their own true survivor \(r'\). The unweighted short count is \(O(w/r')\), also for the two translated bands near distance \(H\). The first weighted count is \(O(\Delta/r)\) by (2) on the local band. Overlap length is at most \(H\) at the first edge and at most \(w\) at the second. After multiplying by \(rr'/(L^2 DD')\), the denominator sum is \(O(\mathcal M^2/L^2)\). Interchange the two addresses for the other summand. This proves both bounds without replacing either phase by a residue density. Taking \(w=B\) and combining with the smoothing, mean and same-row errors proves (1).

## Two genuinely different planted rows in the middle band

Use the native progression of [#3092](https://github.com/Samsen879/a303656/commit/d7d3615b041e8bff950fdd47752bbbe0b0cf4fcd), with \(g=1\), primitive top \((s,t)=(11+216z,8+216z)\), and bottom origin \((2,2)\). The determinant is six. Choose \(j_*=46\) or \(100\) according to the phase. Impose \(z=0\) modulo the product \(D_0\) of split primes at most \(L^\eta\). Then every marked prime in the selected fixed later bins contained in \([(\log L)^2,L^\eta]\) misses at \(j_*\) for large \(X\), since its norm pair reduces to the same fixed nonzero pair from \(z=0\). Impose one true hit at a split anchor \(q_0\) in the anchor dyad by the CRT condition of #3092. Its quadratic in \(s+t\) has discriminant \(-(3j_*^2-1)^2\) and a root at every sufficiently large split \(q_0\). The progression of allowed \(z\) has step \(q_0D_0=X^{b+o(1)}\).

At \(m(j_*)\sim X/2\) this quadratic norm is increasing, with derivative in \(z\) comparable to \(\sqrt X\). Place one allowed row just below \(X/2\) in norm, and another near \(m_1+H/2\), to within one progression step in each case. The norm mesh is \(O(X^{1/2+b+o(1)})=o(H)\), so these are distinct primitive top norms, with \(m_2-m_1=(1/2+o(1))H\), in the middle band of (1). Choose \(J\) centered at \(m_1\) of any length in the stated range. All starts in the two sharp supports are interior to \(J\) and in the bulk of their own rows.

The exact signed coefficient \(a_i\) at \(j_*\) on each row is negative and \(\asymp 1/L\) in magnitude. Indeed #3092's actual bin product bound gives \(P_D\) the sign \((-1)^{\omega(D)}\) and magnitude comparable to \(\prod_{p\notin D}(1-t_p)\) for the low occupancies, where \(t_p=y(p)R_p(A)/p\). The latter product is \(\asymp1/L\) here since the exceptional primes at most \(L^\eta\) divide the fixed \(185(185-6)(185+6)\) and the exceptional primes above that cutoff have bounded Mertens cost. Each hit-anchor term at the two addresses is negative because all later marks miss. The one true \(q_0\) term with no later marks already gives a lower bound of order \(1/L\). The misses at anchor primes have total size \(O(1/L^2)\) by reciprocal mass, and the number of hit anchors is bounded because they divide \(m_i(m_i+24)=O(X^2)\). The fixed later bins have bounded reciprocal mass. This uses the complete actual signed family.

On both rows \(-j_*\) has the wrong phase and every other shift in the actual phase has endpoint distances \(\gg X(1+j^2)\) on \(J\), by the quadratic formula as in #3092. Their smoothed row tails have supremum \(O(X^{b+o(1)}L^{-1}(B/X)^{9/2})\). For the two selected shifts the \(L^1\) kernel error on \(J\) is \(O(B)\), and the kernels are bounded absolutely. It follows from (4) that the original two smoothed row functions \(F_{\rho_1},F_{\rho_2}\) satisfy
\[
 \operatorname{Cov}_J(F_{\rho_1},F_{\rho_2})
 =a_1a_2\left(\frac{H-|m_1-m_2|}{\Delta}-\frac{H^2}{\Delta^2}
              +O(B/\Delta)\right)
    +o\!\left(H/(L^2\Delta)\right).
\]
This is positive of order \(H/(L^2\Delta)\). The conclusion concerns two distinct physical rows and still holds after their actual individual means are removed. It leaves cancellation in the full signed middle-band sum open.

## Offline replay

Run `python3 -I -B replay.py`. The exact finite replay tests both phases with the actual Brun variables at \(v=337\). It uses different native top norms at half a physical window's separation, checks a separated native pair with negative centered covariance, and retains both literal atoms. The replay checks sharp overlaps and signed coefficients. The smoothing transfer and the asymptotic assertions are proved above.
