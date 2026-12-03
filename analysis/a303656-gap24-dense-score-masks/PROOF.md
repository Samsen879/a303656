# Dense three-row score masks in the native Gap-24 fixed Legendre form

Work separately in either original phase \(73,181\bmod216\), with \(m=3\bmod5\), primitive high top \(Q,u\), \(Qw-uz=6\), and the original high-top band \(A=Q^2+u^2\in[X/10^6,X/1000]\). Keep the two marked leg norms \(m,m+24\), their own nonzero split orientations, and the true prime labels in \([X^b,2X^b)\), \(\beta/2<b<\beta<1/87\). Work on the full private source-partner pool of the pinned full-pivot result. A pair is private if each anchor misses both norms of the other row. Extra partner-to-partner privacy may be retained using the positive error bound below.

Put \(H=CX^{2/3}\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\), and use the original range \((\log\log X)X^{17/20}\le\Delta\le X^{7/8}\). Let
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty),\qquad
 w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i),
\]
\(f_i(Z)=w_i{\bf1}_{I_i}(Z)\), \(\bar f_i=w_i|I_i|/\Delta\), \(c_i=f_i-\bar f_i\), \(F=\sum_i f_i\), and \(\mu=\mathbb E_JF\asymp H/L^2\), with \(L=1+\log X,\ W=1+\log L\). All weights are the original Brun weights. Let \(s_{ij}\) be the product of the fixed Legendre tests at the two actual anchors on the determinant of the marked source and partner legs. For an ordered triple mask \(M\) define
\[
 \mathcal T_M(Z,Z',Z'')=
 \sum_{i,j,k}^{\rm private,\ distinct} f_i(Z)c_j(Z')c_k(Z'')\,
                                     s_{ij}s_{ik}\,M(i,j,k).
 \tag{1}
\]
Each source-partner pair in the sum is private, and the three anchors are distinct. The mask acts on the already-centered factors, exactly as the earlier distinct-anchor form does. No choice of mask changes either \(I_j\) or the measure used in \(\bar f_j\).

## 1. Transfer for a bounded tensor decomposition

Suppose the mask, on the native row labels, has a representation
\[
 M(i,j,k)=\sum_\alpha\lambda_\alpha a_\alpha(i)b_\alpha(j)d_\alpha(k),\qquad
 |a_\alpha|,|b_\alpha|,|d_\alpha|\le1,\quad K=\sum_\alpha|\lambda_\alpha|.
 \tag{2}
\]
The factors may be complex. Then at all three separate real starts in \(J\),
\[
             |\mathcal T_M|\ll_\epsilon
                    K\,\mu^3 LW^3 X^{-b+\epsilon}.
 \tag{3}
\]
In particular this bound applies on the diagonal and after integrating against the original probability measure on \(J\).

Here is the needed extension of the native source-first argument to a bounded source multiplier. Fix the source's anchor \(q\), branch, and own orientation. For a product \(a(i)b(j)d(k)\), multiply the two true partner coefficient arrays by \(b(j)\) and \(\overline{d(k)}\), respectively, inside their row sums. The resulting arrays \(B,D\) keep the true norms, private tests, orientations, and centered time factors, and their per-prime envelopes are still controlled by the same positive one-anchor masses. The source-only unit factor at \(q\) cancels in the pair of forms. Put the source multiplier \(a(i)\) on the diagonal \(A_0\) of the actual weighted source operator. In the notation of the pinned proof the resulting matrix is \(T_Z^* A_0 T_Z\) or its equivalent transpose convention. Its norm is at most \(\|T_Z\|^2\), since \(\|A_0\|\le1\). Removing the within-partner-prime blocks costs at most a factor two in operator norm: the block diagonal compression of any operator has norm at most the operator norm. This remains valid for complex \(a(i)\), so the positivity used to obtain the original bound for \(\|T_Z\|\) is preserved. The exact \(f_i(Z)\), \(c_j(Z')\), and \(c_k(Z'')\) remain inside this computation. Summing the three-label factorization proves (3). [Pinned weighted source operator](../a303656-gap24-source-first-legendre/PROOF.md) · [Full-pivot and three-start audit](../a303656-gap24-full-pivot-audit/PROOF.md)

## 2. Source-dependent intervals of a combined partner score

Let \(b_j,d_k\) be integer keys, and for each source let \(K_i\) be any interval of integers. Suppose the whole range of the combined partner score \(b_j+d_k\) has integer span less than \(N\). Then the genuinely three-label mask
\[
                   M(i,j,k)={\bf1}_{b_j+d_k\in K_i}
 \tag{4}
\]
has a decomposition of cost \(O(\log(2N))\). The source may choose both limits of its interval. This applies in particular to polynomial-size native norm or pivot keys, and to a fixed number of simultaneous conditions, with the costs multiplied.

For the proof intersect \(K_i\) with the full integer score range; its image in \(\mathbb Z/N\) is a single cyclic interval, possibly empty. There is no aliasing because distinct scores in the full range differ by less than \(N\). At each frequency \(h\), write \(\widehat u_i(h)\) for its normalized Fourier coefficient. Uniformly in the source and the positions of both endpoints,
\[
 |\widehat u_i(0)|\le1,\qquad
 |\widehat u_i(h)|\le \min\bigl(1,\,[2\min(h,N-h)]^{-1}\bigr)
       \quad(0<h<N).
\]
The second inequality is the finite geometric sum for a cyclic interval. Take \(\lambda_h\) to be the stated upper bound and \(a_h(i)=\widehat u_i(h)/\lambda_h\), using the two partner phases \(e_N(hb_j),e_N(hd_k)\). This gives (2) exactly, including both integer endpoint conventions. Multiplication of two such expansions for two tests multiplies their costs. Thus the original signed three-start bound loses only a logarithm per combined-score interval. Nothing in this argument requires the signed split determinants to have an independent distribution inside the interval.

One useful literal example is
\[
        M_{\rm strip}={\bf1}_{\,|m_j+m_k-2m_i|\le H/4}.
 \tag{5}
\]
The keys \(b_j=m_j,d_k=m_k\) have total span \(O(X)\). Use the integer interval between \(\lceil2m_i-H/4\rceil\) and \(\lfloor2m_i+H/4\rfloor\). This mask is dense on the actual sharp triples, not just a sparse additive coincidence. At each real start \(Z\), partition the physical norm window \((Z,Z+H]\) into eight half-open bins of width \(H/8\). If all three active norms are in one bin, (5) holds. Before the private and distinct-anchor restrictions, the weight of those triples is at least \(F(Z)^3/64\) by the convex cube inequality. Averaging the real starts gives at least \(\mu^3/64\).

The forbidden triples cost \(o(\mu^3)\) in this positive comparison. Equal anchors are bounded by the per-anchor envelope. For a nonprivate direction, for each fixed row only \(O_b(1)\) dyadic primes divide the product of its two actual norms, after which the same envelope applies to its partners. Own-zero marks have total pointwise weight \(O_\eta(\mu W X^{-b+\eta})\): for a fixed anchor \(p\) the marked vector must be \(0\bmod p\), giving \(O(H/p^2+\sqrt X/p+1)=O(H/p^2)\) vectors, and each has \(O_\eta(X^\eta)\) mates. Use the true weight bound and sum over \(p\). These losses remain power savings after multiplication by the third factor's pointwise envelope. In particular this reasoning works if partner-to-partner privacy is also required. For (3) with that additional test, fix the actual row \(k\); only \(O_b(1)\) dyadic partner anchors \(q_j\) divide its product of norms. Reverse the sum on that gate, or swap \(j,k\) for the other gate. The signed difference is bounded at the same three real starts by \(O_b(F(Z)(F(Z'')+\mu)\max_p(F_p(Z')+\bar F_p))\) plus its swapped copy, using \(|c_j(Z')|\le f_j(Z')+\bar f_j\). Thus (5) retains \(\gg\mu^3\) positive mass while its prescribed signed form is \(O_\epsilon(\mu^3 LW^3X^{-b+\epsilon}\log(2X))\).

## 3. A dense native obstruction to unrestricted tensor cost

The low-cost conclusion does not extend to all dense masks. There is an explicit native sign-selective mask **inside** (5) that gives a power-scale lower bound on the cost in (2).

Choose an open real-start chamber \(C\) of \(J\) between consecutive atoms of the actual row intervals such that the sharp native private triple mass admitted by (5) is \(\gg\mu^3\). Such a chamber exists by the integrated positive lower bound above and the finite piecewise-constant supports. Put \(u(j)={\bf1}_{C\subset I_j}\) and \(u(k)={\bf1}_{C\subset I_k}\). This is a fixed mask on the native labels once \(C\) is chosen. At any three starts \(Z,Z',Z''\) in this chamber, including three distinct real starts, restrict the base mask to \(M_0=M_{\rm strip}u(j)u(k)\). The two retained centered factors are positive and each is at least its true weight times \(1-H/\Delta\). Hence the unsigned weight \(P_0\) of this triple sum is \(\gg\mu^3\). The fixed signed sum \(\mathcal T_{M_0}\) is \(o(\mu^3)\) by Section 2, since multiplying individual partner factors by \(u\) has no added cost.

Now take
\[
                  M_+(i,j,k)= M_0(i,j,k)\,
                          {\bf1}_{s_{ij}s_{ik}=1}.
\]
The signs are nonzero on the retained private pool with nonzero own marks. At the selected three real starts,
\[
                     \mathcal T_{M_+}=\frac{P_0+\mathcal T_{M_0}}2
                                          \gg\mu^3.
\]
Thus the sign-selective mask is dense relative to the actual positive sharp triple mass scale. For any representation (2) of this mask, (3) implies
\[
                     K\gg_\epsilon \frac{X^{b-\epsilon}}{LW^3}.
\]
This is a quantitative obstruction to extending the small tensor-cost conclusion to arbitrary dense native interactions. It is a three-start obstruction; it does not assert a lower bound for the signed integral over all of \(J\) with this mask. The dense geometric strip estimate and the signed-adaptive obstruction both concern the fixed Legendre form. Neither is an unsigned Boolean estimate.

Run `python3 -I -B verify.py` for both native phases, with a genuine source and two choices at each of the two distinct partner anchors. The raw physical-norm strip has an exact off-diagonal \(2\) by \(2\) mask on those four triples. The replay checks its cutoff, a complete symbolic Fourier expansion on integer keys of those same rows, the sign-selective positive and negative contributions, original weights, and both literal endpoint atoms at separate starts.

Local source pins

- [Source-first fixed Legendre operator](../a303656-gap24-source-first-legendre/PROOF.md) · f142ebf0d68424eff2ca42c7fe0a8ba6aa5fa39039a72212337be51150645c9e
- [Full-pivot and three-start audit](../a303656-gap24-full-pivot-audit/PROOF.md) · 78f8fca7ca3cb02a4cd85da7c6a2fe14d0725c70e8bd8367d4c90a0ac781025a
- [Native true weights, anchor envelopes and labels](../a303656-gap24-private-anchor-phases/PROOF.md) · 4302914a8411f5255017fcf2bd1dad8e3b82ab8c233c87a054aa84d29a3a6c00
