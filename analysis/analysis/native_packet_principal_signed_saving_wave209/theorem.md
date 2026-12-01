I obtained a signed bound for the part of the two-prime packet sum where **both packet frequencies are nonzero and the determinant frequency is principal**. On the original comparable-axis branch, this part is \(O_\epsilon(X^{171/200+\epsilon})\), uniformly for \(Y\ge X/(\log X)^C\). The same calculation gives a short-strip bilinear formulation for the remaining nonprincipal determinant frequencies. I did not obtain a main-order bound for that remainder.

### Bilinear formulation on the physical window

Write \(m=(n-s)/49\), \(J=(t-s)/196\) and \(R=\sqrt{X/49}\). Use \(au+bv=J\), with \(a,b\in[R/16,R/8]\), \((a,J)=1\), \(J=o(R)\), and the original fixed low-residue classes. For each \(a,b\), intersect the determinant congruence and the fixed \(v\)-class. On the nonempty branch this is \(v\equiv z_b\pmod A\), with \(A=aM\) for the fixed low modulus \(M\) coprime to \(a\). Take \(p,q\) from the original \((X^{.27},X^{.28}]\) and \((X^{.28},X^{.29}]\) split-prime bands, omitting \(p,q\mid AJ\). The two constructed norms are exactly \(m\) and \(m-(t-s)/49\). A packet hit forces \(pq\mid m\) and makes the left norm unmarked at the square-root cutoff. [Native determinant construction, #1819](https://github.com/Samsen879/a303656/pull/1819).

For a chosen root \(\omega_\ell^2=-1\bmod\ell\), define
\[
U_\ell(b)=\mathbf1_{b+a\omega_\ell\not\equiv0\bmod\ell},
\qquad
r_\ell(b)=J\overline{b+a\omega_\ell}-a\omega_\ell\pmod\ell .
\]
When \(U_\ell=0\), set the entire local read to zero. Since \(\ell\nmid J\), there is no hit on that branch. The packet read on the other branch is \(H_\ell=U_\ell\mathbf1_{v\equiv r_\ell}\). Set \(C_\ell=H_\ell-U_\ell/\ell\). Then
\[
H_pH_q=\frac{U_pU_q}{pq}+\frac{U_p C_q}{p}+\frac{U_q C_p}{q}+C_pC_q.
\]
In particular, the centering retains the two actual inverse-address exclusions.

Use the increasing \(v\)-branch and let \((v_-,v_+]\) be the literal pullback of \((x-s,x+Y-s]/49\) under
\[
m(v)=S+2J+J^2/S+\frac{S}{a^2}(v-Jb/S)^2,\qquad S=a^2+b^2.
\]
Here \(x\asymp X\) on the original window, \(H=v_+-v_-\asymp aY/X\), and \(c=(v_-+v_+)/2\). Take \(W_b\) to be the translate by \(c\) of \(\mathbf1_{[-H/4,H/4]}*\nu^{*N}\), where \(\nu\) is uniform probability on \([-H/(8N),H/(8N)]\) and \(N=\lceil20\log(2X)\rceil\). This weight lies in \([0,1]\), is supported strictly inside the physical window and has integral \(H/2\).

With \(e(t)=e^{2\pi it}\), the weighted \(C_pC_q\) contribution at \(a,b,p,q\) is exactly
\[
\frac{U_pU_q}{Apq}
\sum_{1\le i<p,\ 1\le j<q}
 e\!\left(-\frac{i r_p}{p}-\frac{j r_q}{q}\right)
\sum_{k\in\mathbb Z} e(kz_b/A)
 \widehat W_b\!\left(\frac{k}{A}-\frac{i}{p}-\frac{j}{q}\right). \tag{1}
\]
This follows by expanding the two centered reads and applying Poisson on the single progression of step \(A\). No completion in \(pq\) is used. Put \(\alpha=i/p+j/q\). The convolution gives
\[
|\widehat W_b(\xi)|\le \frac H2
 \min\!\left(1,\frac{4N}{\pi H|\xi|}\right)^N .
\]
Thus one can retain only \(|k-A\alpha|\le64NA/H\) in (1). The discarded part per \(\alpha\), after the \(1/A\) factor, is \(O(N16^{-N})\) by the integral bound for the power tail. Even summing absolutely over all \(a,b,p,q,i,j\) with the displayed normalization costs \(O(X^{-10})\).

For a second indexing of the retained bilinear form use
\[
d=A(iq+jp)-kpq,\qquad
i\equiv d\overline{Aq}\pmod p,\qquad
j\equiv d\overline{Ap}\pmod q.
\]
For fixed \(A,p,q\) this is a bijection between the mixed frequency triples and integers \(d\) with \((d,pq)=1\). The transform argument is \(-d/(Apq)\). The unresolved part of (1) has \(k\not\equiv0\bmod A\), both packet frequencies nonzero, and \(|d|\le64NApq/H\). It retains the common \(b\), the actual two inverse addresses, and the moving phase \(e(kz_b/A)\).

### Signed bound when \(k\equiv0\bmod A\)

On this sector the moving phase is exactly one. For fixed \(i,j,k\) the remaining \(b\)-phase is, up to a constant, a product of two reciprocal phases with unit numerators \(iJ,jJ\) and respective denominators \(b+a\omega_p,b+a\omega_q\). Complete **in \(b\)**. CRT and the Weil bound give \(O(\sqrt{pq})\) for every complete additive twist. The exclusions \(U_pU_q\) are already the inverse domains. Enforce \((b,a)=1\) by summing over \(e\mid a\) with \(e\mid b\). Every resulting compatible low progression has step coprime to \(pq\), because \(p,q\nmid AM\). Completion on the \(b\)-interval then costs \(O_\epsilon(\sqrt{pq}\,X^\epsilon)\), including the divisor and Fourier-log losses. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

Partial summation preserves the actual moving window. Differentiating the explicit endpoint formula gives \(c'(b)=O(1)\) and \(H'(b)=O(H/R)\) on a fixed original \(b\)-interval. For \(|\xi|\ll N/H\), the supremum plus total variation of \(\widehat W_b(\xi)\) is \(O(H+NR)\). Equivalently it is \(O(H(\log X)^{C+1})\) in the stated window range. This follows directly by writing the weight as a translate and dilation of a fixed profile for each \(N\), whose mass and first absolute moment are bounded uniformly. For the frequency truncation one may use a common cutoff \(O(NA/\inf_b H)\) on the interval, so no extra moving indicator enters partial summation.

Only \(k/A=0,1,2\) can remain. The fractions \(i/p+j/q\) are distinct on the \(1/(pq)\) grid, giving \(O(1+Npq/H)\) retained pairs of frequencies per \(a,p,q\). Therefore the \(b\)-averaged contribution costs
\[
\ll_\epsilon X^\epsilon\left(\frac{H}{A\sqrt{pq}}
                         +\frac{\sqrt{pq}}{A}\right)
\]
per \(a,p,q\). Summing \(a\asymp R\) and at most \(X^{.57}\) packets gives
\[
O_\epsilon\!\left(X^{.795+\epsilon}+X^{.855+\epsilon}\right).
\]
All estimates are uniform for the stated native \(J\), and allow bounded factorable packet weights independent of \(b\). The bound applies before adding a growing split-direction sieve. Additional \(b\)-dependent weights would need their own progression and variation budget. In particular, the result pays a sector of the mixed packet term, while the two singleton terms, the nonprincipal determinant sector and the bounded-multiplicity sieve still have separate proof obligations.

### Exact replay

The four targets below lie in the same literal hard window. They realize all signs of the correctly centered mixed term on the original \(71\bmod216\) cell. The last check also verifies the excluded inverse branch and the signed frequency indexing.

Run `python3 -I -B check.py`. Exact root replay passed; independent proof review pending.
