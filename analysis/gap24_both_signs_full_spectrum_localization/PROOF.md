# Physical localization of the full signed semiprime spectrum

Fix \(H=CX^{2/3}\), \(B=H/\log\log X\), \(L=1+\log X\), and \(v=X^\beta\) with \(0<\beta<1/87\). Use the original determinant bulk \(a_0\le Z-H\) for every real \(Z\in[X/3,X]\), the physical window \((Z,Z+H]\), and each original phase \(73,181\bmod216\) separately. Let \(\mathcal D\) be any set of distinct denominators \(D=pq\) with distinct split primes \(p,q\le v\). Use the complete original nonzero spectrum \(k/(108D)\), \((k,D)=1\), with **both signs taken together**. [Unbalanced reciprocal-mass baseline, exact #3071 head](https://github.com/Samsen879/a303656/commit/4e0f7d6ceb5ba49deac66dca6392199f9cbab2d1)

**Theorem.** The signed contribution of this complete spectrum is
\[
 O_{C,\beta}\!\left(\frac{H(1+\log L)}{L}
                   \sum_{D\in\mathcal D}\frac1D\right).
 \tag{1}
\]
In particular take \(q\in[Q,2Q)\) with \(Q=X^b\) and fixed \(0<b<\beta\), and \(p\in[P_0,P_0^{1+\delta}]\), \(P_0=\exp((\log L)^3)\), with fixed \(\delta>0\). The full signed spectrum for the requested family contributes \(O_{C,\beta,b,\delta}(H(1+\log L)/L^2)=o(H/\log v)\). The estimate remains \(o(H/\log v)\) for that one \(q\)-dyad with all eligible distinct \(p\le v\). Formula (1) concerns the complete spectrum in both signs, with each literal endpoint. No bound for a clipped frequency interval or for one frequency sign alone is used.

## Exact signed inversion and the canceled zero

On a native row use \(A=s^2+t^2\), \(g\in\{1,3\}\), \(n=6/g\), \(sb-tc=n\), \(x=(sc+tb)/A\), and \(a_0=g^2A+n^2/A-12\), so \(m(j)=a_0+A(x+j)^2\). At \(Y_i=Z+iH\) write \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\) and
\[
 \lambda_i=\sqrt{A/B}+\sqrt{A R_i}/B,\quad
 f_i={\bf1}_{[-F_i,F_i]}*J_{\lambda_i},\quad
 J_\lambda(u)=(2D_{16\lambda}(u)-D_{8\lambda}(u))\operatorname{sinc}^{8}(\lambda u),
 \qquad D_t(u)=t\,\operatorname{sinc}^2(tu).
\]
These are the literal #2353 kernels, with \(\operatorname{sinc}(u)=\sin(\pi u)/(\pi u)\). The profiles have mass one and compact Fourier support and the two frequencies of the disk transform are both included in \(f_i\). The two original physical endpoint numerators are upper minus lower with their respective \(\lambda_i\). [Original endpoint kernel and finite support](https://github.com/Samsen879/a303656/pull/2353/files)

Fix \(D\) and a Möbius term \(\ell\mid D\), \(r=D/\ell\). The coefficient for each projected mark is
\[
 c_{D,\ell}(A)=\mu(\ell)y(D)P_D(A)
                     \prod_{\pi\mid\ell}R_\pi(A)/\pi ,
\]
with the original signed extracted Brun polynomial \(P_D\) and the actual root counts \(R_\pi\). The projected marks \(a\bmod108r\) retain the phase and \(r\mid m(a)(m(a)+24)\). For each endpoint and mark, the exact two-sided nonzero Fourier sum with its projected normalization is
\[
 \frac1{108r}\sum_{k\ne0}
       \widehat f_i\!\left(\frac{k}{108r}\right)e\!\left(\frac{k(x+a)}{108r}\right)
   =\sum_{j\equiv a\bmod108r} f_i(x+j)-\frac{2F_i}{108r}.
 \tag{2}
\]
The identity follows by periodizing the continuous integrable convolution. The periodization converges absolutely by the decay below, and its Fourier series is finite since the actual profile vanishes outside \([-20\lambda_i,20\lambda_i]\). At a literal atom this is still the exact smoothed endpoint identity. [Original projected signs and lifts](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

Let \(K_\alpha\) be the number of phase marks modulo 108 for this row. The number of projected marks modulo \(108r\) is \(K_\alpha\prod_{\pi\mid r}R_\pi(A)\) by CRT, including zero when a surviving gate has no roots. Thus for each *fixed row, \(D\), and endpoint*, the subtracted mean term after multiplication by \(c_{D,\ell}\) and summation over \(\ell\mid D\) is exactly
\[
 -\frac{2F_i K_\alpha\,y(D)P_D(A)}{108D}
       \prod_{\pi\mid D}R_\pi(A)\sum_{\ell\mid D}\mu(\ell)=0.
\]
Both actual endpoints cancel independently in this calculation. Consequently the complete original nonzero contribution is the signed sum of the physical periodizations in (2) with weights \(c_{D,\ell}\). The zero-mode identity uses the actual phase, surviving marks, and omitted lifts jointly. No numerator restriction is inserted after this calculation.

## Replacing the long displacement envelope by a summable tail

The explicit kernel satisfies \(|J_\lambda(u)|\ll \lambda(1+\lambda|u|)^{-10}\). This follows from the squared sinc factors in \(D_t\) and the eighth power in the last factor, using their bounded versions near zero. Its integral is one, so for any real \(y\), with both disk endpoints taken closed,
\[
 |f_i(y)-{\bf1}_{[-F_i,F_i]}(y)|
   \ll (1+\lambda_i\,||y|-F_i|)^{-9}.
\]
At a boundary the right side is a constant and bounds the exact convolution error. For \(y=x+j\), let \(d_i=|m(j)-Y_i|\), \(w=||y|-F_i|\), and \(t=\lambda_i w\). The given endpoint scale includes both terms needed for
\[
 d_i\le2\sqrt{A R_i}\,w+Aw^2\le B(2t+t^2).
\]
Consequently the tail is \(O((1+d_i/B)^{-9/2})\) uniformly, also at large quadratic displacement. Subtracting the two closed disks gives exactly \({\bf1}_{\{Z<m(j)\le Z+H\}}\), including upper equality and excluding lower equality. We have the physical bound
\[
 |f_1(x+j)-f_0(x+j)|
 \ll {\bf1}_{\{Z<m(j)\le Z+H\}}
       +\sum_{i=0}^1(1+|m(j)-Y_i|/B)^{-9/2}.
 \tag{3}
\]
The summable tails in (3) explain the difference from the absolute \(H/d\) kernel summed across physical shells in #3071.

## The true surviving counts and the signed weight

For fixed \(r\), each projected mark and integer shift in its class is determined by its native determinant row and shift. These addresses inject into the ordered signed representation pairs of \(m,m+24\): the vectors are \((gs-b',gt+c')\) and \((gs+b',gt-c')\), where \((c',b')=(c+js,b+jt)\). Their half sum and half difference recover the scaled top and shifted bottom, hence the original primitive top and \(g\). The genuine test \(r\mid m(m+24)\) remains. The phase can be dropped only in the resulting positive upper bound.

For any real interval near \(X\) of length \(Y\ge B\), the gated representation count is \(O_C(Y/r)\), uniformly for \(r\mid D\), \(D\le v^2\). Indeed each surviving prime belongs to exactly one of the two norms since it does not divide 24. For one assignment \(r=ab\), write \(m=m_0+ru\); the divided forms are \(bu+m_0/a,\ au+(m_0+24)/b\). Their resultant is \(24\), discriminant \(24^2\), and height \(O(r)\). The starting scale \(\asymp X/r\gg r\) and length \(\gg B/r\gg(X/r)^{1/4}\) satisfy the same uniform Nair–Tenenbaum conditions as in #3039. The split-prime factors reinserted into \(r_2\) cost at most \(4\). This uses the numerical cutoff \(r\le v^2\), without a determinant-completion product restriction. [Fixed-resultant progression argument](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

Apply the count to the literal window in (3), giving \(O(H/r)\). For either tail, use an interval of scale \(B\) about the true endpoint followed by doubling shells while \(d_i\le X/100\); this costs \(O(B/r)\) after summing \(2^{-9j/2}\) against lengths \(O(2^j B)\). Endpoints may be included in these positive counting intervals. For \(d_i>X/100\) drop the gate and use \(r_2(m)r_2(m+24)\ll_\epsilon(m+24)^\epsilon\) for \(m\ge1\). The range \(m=O(X)\) costs \(O_\epsilon(X^{1+\epsilon}(B/X)^{9/2})\); the same bound follows by geometric summation over dyadic \(m\gg X\). A possible \(m=0\) costs \(O((B/X)^{9/2})\) in this enlargement. These terms are \(O(B/r)\), for instance with \(\epsilon=1/8\). This proves a total \(O(H/r)\) for the right side of (3), uniformly in the surviving modulus and every real start.

The original optional factor satisfies \(|y(D)P_D(A)|\ll_\beta W_g(A)/L\) with \(W_g(A)\ll_C1+\log L\), by the signed two-variable extraction of #3032. The extraction covers either marked bin arrangement with primes individually at most \(v\). Since \(R_\pi(A)\le4\), the absolute omitted factor is \(O(r/D)\). Apply these estimates after the exact mean cancellation, to obtain \(O(H(1+\log L)/(LD))\) per denominator, summed over its four projections. This proves (1). [Signed optional polynomial bound](https://github.com/Samsen879/a303656/commit/a963c7a587165003ef1a90d2931259d1d5b2578d)

For the requested \(p\)-interval the reciprocal sum over split \(p\) is \(O_\delta(1)\), while that over the \(q\)-dyad is \(O_b(1/L)\); distinctness gives the product upper bound. Even allowing all eligible \(p\le v\) in this one \(q\)-dyad makes the former \(O(1+\log L)\), giving \(O(H(1+\log L)^2/L^2)\). Keeping the complete spectrum and the two signs jointly is essential to the use of (2). The argument leaves frequency-clipped bounds, other row sets, and the full pointwise Boolean target separate.
