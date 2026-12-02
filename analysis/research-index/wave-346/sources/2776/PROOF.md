# The ordinary aggregate mod-3 second moments of A303656

Let \(r(k)\) count canonical pairs of nonnegative integers \(0\le a\le b\) with \(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). For an original exponent label \(\lambda=(c,d)\), put \(s_\lambda=3^c+5^d\), and let \(a(n)=\sum_\lambda r(n-s_\lambda)\). All sums keep the original labels. In particular shift \(28\) has both labels \((1,2),(3,0)\). [Public OEIS witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

On either \(I=[1,X]\cap\mathbb Z\) or \(I=(X,2X]\cap\mathbb Z\), let \(W=|I|\) and \(N\) be the number of labels with shift at most its upper cut. Then there are three limits
\[
 \frac1{WN^2}\sum_{\substack{n\in I\\n\equiv j\bmod3}}a(n)^2\longrightarrow C_j\qquad(j=0,1,2).
\]
The explicit positive series below give the directed intervals

| \(j\) | Lower bound for \(C_j\) | Upper bound for \(C_j\) |
| --- | ---: | ---: |
| \(0\) | \(0.095293024798\) | \(0.099537873191\) |
| \(1\) | \(0.039024695549\) | \(0.042208741467\) |
| \(2\) | \(0.039131175457\) | \(0.042315221375\) |

Using these three caps in the existing mod-\(60\) first-profile estimator gives a lower support limit above **\(87.494055\%\)** in both windows, improving the previous \(86.476316661\%\) certificate. The proof uses the same order and modulus cutoffs as the earlier total-moment certificate.

## Summing all original pairs with exact availability lengths

For integer \(h>0\) even, write \(v=v_2(h)\) and \(d=h/2^v\). The unconditional canonical pair main coefficient is
\[
 F(h)=\frac{2-3/2^v}{8}\sigma_{-1}(d),\qquad
 \sigma_{-1}(d)=\sum_{g\mid d}1/g.
\]
This is the signed coefficient divided by \(64\), from the known unrestricted formula. For two different shifts \(s,t\) with \(h=|s-t|\), the individual mod-\(3\) determinant theorem gives \(F_j(s,t)=F(h)\Lambda_j(s,t)\). If \(3\nmid h\), then \(\Lambda_j=2/3\) for the residue distinct from \(s,t\bmod3\), and \(1/6\) for each of their residues. If \(e=v_3(h)\ge1\), write \(S_e=\sum_{i=0}^e3^{-i}\) and \(S_{-1}=0\). Then
\[
 \Lambda_j=\begin{cases}
 S_{e-2}/(9S_e),&j\equiv s\equiv t\bmod3,\\
 2/(3S_e),&j\not\equiv s\bmod3 .
 \end{cases}
\]
The case \(e=1\) has exactly zero correlation in the common residue. These input formulas are the established uniform mod-\(3\) theorem for odd and even half-gaps. For odd half-gap the single determinant chart gives the shares; for even half-gap the two charts have the same shares, with summed coefficient \(F(h)\). [Published unrestricted coefficient](https://doi.org/10.1007/s00009-021-01959-3) · [Odd half-gap, nonsingular](../a303656-wide-mod3-twist.zip) · [Odd half-gap, valuation one](../a303656-singular-mod3-v1.zip) · [Odd half-gap, higher valuation](../a303656-mod3-higher-valuation.zip) · [Even half-gap](../a303656-even-half-gap-mod3.zip)

Write \(I=(L,U]\cap\mathbb Z\) with \(L,U\) integers, so \(L=0,U=\lfloor X\rfloor\) on the initial interval and \(L=\lfloor X\rfloor,U=\lfloor2X\rfloor\) on the physical window. For \(b=\max(s,t)\le U\), the exact number of available integers \(n\ge b\) in the window is
\[
 D_I(b)=(U-b+1)_+-(L-b+1)_+.
\]
The individual theorem can use \(D_I(b)\) in the main term \(D_I(b)F_j(s,t)\). Subtracting the two initial counts gives the window, and including the integer \(n=b\) in the main length changes it by at most one unit of coefficient absorbed in the error. The physical contribution of \(n=b\), including \(r(0)\), stays in the finite sum. Uniformly for all distinct numeric shifts in the original label set at \(U\), this gives per-pair error \(O_\epsilon((1+X)^{15/16+\epsilon})\). A relative asymptotic for each available length is unnecessary: all such absolute errors sum to \(o(WN^2)\) when \(\epsilon<1/16\).

Equal numeric shifts are handled by their exact separate contribution
\[
 \sum_b m_b^2
       \sum_{\substack{n\in I\\n\equiv j\bmod3}}r(n-b)^2 ,
 \qquad m_b=\#\{\lambda:s_\lambda=b\}.
\]
This includes \(m_{28}^2=4\), even at \(n=28\). For distinct coincident labels we can order them \(c<c'\), \(d>d'\). Then \(c=v_3(5^{d-d'}-1)=O(1+\log\log X)\) by the binomial valuation of powers of \(25\) when the exponent difference is even. For each \(c,d,d'\) there is at most one \(c'\). Thus \(\sum_bm_b^2=O((\log X)^2(1+\log\log X))\), including identical labels. The square correlation at one shift is \(O(X\log X)\): for two equal-norm vectors write their nonzero difference as \(g\) times a primitive vector, and count their sum on the perpendicular integer line. Each direction \(v\) contributes at most \(O((1+\sqrt X/\|v\|)^2)\) by the allowed lengths of the multiple and sum. Summing over shells gives \(O(X\log X)\), with identical vectors costing \(O(X)\). Hence the equal-shift term is \(o(WN^2)\).

Replacing \(D_I(b)\) by \(W\) costs \(O(X(\log X)^3(1+\log\log X))\) in the sum over unequal labels. The exact lost length is \((b-L-1)_+\le s+t\), the sum of the shifts is \(O(X\log X)\) by geometric summation, and \(F_j\le F\ll1+\log\log X\). The latter follows from the reciprocal-divisor bound by splitting its prime factors at \(\log(2X)\) and using the elementary \(O(\log y)\) Euler product over primes at most \(y\). Thus it remains to average \(F_j\) over ordered unequal-shift original label pairs, with the full \(N^2\) as denominator.

## Joint collision formulas

Put
\[
 a_q=\begin{cases}
 1/(16q)&q\text{ odd},\\
 0&q\equiv2\bmod4,\\
 3/(8q)&4\mid q .
 \end{cases}
\]
For even \(h\), the unrestricted divisor expansion is \(F(h)=\sum_{q\mid h}a_q\). The factor at odd divisors absorbs the paired \(d,2d\) terms. In particular, with \(e=v_3(h)\),
\[
 F(h)=S_e\sum_{\substack{q\mid h\\3\nmid q}}a_q .
\]

For \(3\nmid q\), denote by \(p_{q,i}(r)\) the joint probability of shift residue \(r\bmod q\) and \(i\bmod3\) on the original eventual exponent cycles, both from the same \(c,d\). Only \(i=1,2\) occur. In fact the exponent \(c=0\) labels are \(O(\log X)\) among \(N\asymp(\log X)^2\); their pair contributions are \(o(N^2)\) after the \(O(1+\log\log X)\) bound on \(F\). For all \(c\ge1\), the shift mod \(3\) is determined by \(d\)'s parity. In the limiting product distribution each of \(i=1,2\) has mass \(1/2\). Define
\[
 K_i(q)=\sum_r p_{q,i}(r)^2,\qquad
 G(q)=2\sum_r p_{q,1}(r)p_{q,2}(r),\qquad
 \kappa_q=K_1(q)+K_2(q)+G(q).
\]
The cross mass \(G(q)\) counts both orders. For \(9\mid m\), put \(\kappa_{m,i}=\sum_{r\equiv i\bmod3}\nu_m(r)^2\), where \(\nu_m\) is the ordinary shift probability vector mod \(m\). Both \(K_i\) and \(\kappa_{m,i}\) are normalized using all labels, so neither is rescaled by four.

The three limiting constants are
\[
\begin{aligned}
 C_0&=\frac23\sum_{3\nmid q}a_q\kappa_q,\\
 C_1&=\sum_{3\nmid q}a_q\left(\frac{G(q)}6+\frac23 K_2(q)\right)
       +\sum_{9\mid m}a_m\kappa_{m,1},\\
 C_2&=\sum_{3\nmid q}a_q\left(\frac{G(q)}6+\frac23 K_1(q)\right)
       +\sum_{9\mid m}a_m\kappa_{m,2}.
\end{aligned}
\]
Indeed \(S_e\Lambda_0=2/3\) for every pair with both shifts among \(1,2\bmod3\), whether they agree or differ in that residue. In class \(1\), unlike shift residues contribute \(G/6\); agreement in shift residue \(2\) contributes \(2K_2/3\). Agreement in shift residue \(1\) contributes only at \(e\ge2\). Its weight is \(S_{e-2}/9=\sum_{i=2}^e3^{-i}\), which gives the terms \(m=3^i q\) with \(9\mid m\). Class \(2\) exchanges the roles. This separates both the actual shift residues and the \(3\)-adic gap valuation. Summing the base expressions gives \(\sum_{3\nmid q}a_q(\kappa_q+(K_1(q)+K_2(q))/3)\), and \(K_1(q)+K_2(q)=\kappa_{3q}\) by CRT on the joint distribution. Adding the deep terms gives the unrestricted limiting series \(\sum_q a_q\kappa_q\).

To justify convergence, write \(q=3^v u\) with \(3\nmid u\), \(\ell(u)=\operatorname{ord}_u(3)\), and \(\ell(1)=1\). Freezing the second label and the first exponent of \(5\), the first exponent of \(3\) runs through an initial interval and at most one class mod \(\ell(u)\). Thus its limiting residue mass is at most \(1/\ell(u)\). The finite normalized pair counts have this bound plus \(O(1/\log X)\). For a fixed modulus the full exponent rectangle and both eventual cycles give the stated joint limits, with preperiods and the top edges negligible. All the coefficient tails are bounded absolutely by a fixed multiple of \(\sum 1/(q\ell(u))\), which is convergent by the order certificate below. For the finite limit transfer, between \(T\) and \(X^\delta\) the tail is bounded by the order-envelope tail plus \(O(\delta)\), using the harmonic sum. Above \(X^\delta\), each nonzero gap contributes at most \(O(\tau(h)X^{-\delta})=O_\delta(X^{-\delta/2})\). Let \(X\to\infty\), then \(\delta\downarrow0\) and \(T\to\infty\). This proves both physical-window limits.

## Directed tails at the existing cutoffs

For the base tail let
\[
 E=\sum_{3\nmid q}\frac{a_q}{\ell(q)}.
\]
For the deep tail, the corresponding full envelope is \(E/6\), because \(a_{3^i q}=3^{-i}a_q\) and \(\sum_{i\ge2}3^{-i}=1/6\). The bundled standard-library order replay uses the same cutoffs \(M=4096\), order \(U_0=16384\), and smooth-prime cutoff \(P=177147\). It supplies \(E^+\) by using weight \(q a_q\) on the \(3\)-free orders. This is the weighted order sum **before** any factor \(3/2\) from powers of \(3\).

For each \(n\le U_0\), factor the smooth part \(A_n\) of \(3^n-1\) and form its weighted reciprocal-divisor mass. Subtract exact smooth masses of proper divisor orders to obtain the mass at exact order \(n\). The residual integer \(R=(3^n-1)/A_n\) has at most \(k=\lfloor\log_{P+1}R\rfloor<P\) prime factors. Its extra reciprocal sum is bounded by \(k/(P-k)\) times the smooth mass, since its odd factors preserve the \(2\)-power weights. For high orders, use the public dyadic bound \(3773/122880\) on the unweighted order sum past \(U_0\). For each product of \(3^n-1\) in those blocks the weighted \(2\)-power divisor factor is no more than \(1/8\) of its unweighted factor. Indeed it is \(1/16\) at exponent zero, and \(1/4-(3/8)2^{-e}\) at exponent \(e\ge1\), compared with \(2-2^{-e}\). Thus the replay adds \(3773/(8\cdot122880)\) to its two upward rounded low-order sums. The same dyadic product bound gives convergence of the unweighted envelope. [Public #2743 order certificate](https://github.com/Samsen879/a303656/pull/2743/files)

Subtract the exact base envelope through \(M\) from \(E^+\) to get \(T_b\), and the exact deep envelope through \(M\) from \(E^+/6\) to get \(T_d\). Their verified upper values are below \(0.006367272589\) and \(0.002123243441\). For the \(C_0\) tail multiply \(T_b\) by \(2/3\). For \(C_j,\ j=1,2\) the base contribution at \(q\) before \(a_q\) is
\[
 \frac13\sum_r p_{\rm other}(r)(p_j(r)+2p_{\rm other}(r))
 \le \frac{1}{3\ell(q)},
\]
since \(p_1+p_2\le1/\ell(q)\) and \(p_{\rm other}\) has total mass \(1/2\). For the deep part \(\kappa_{m,j}\le1/(2\ell(m/3^{v_3(m)}))\) by the same total mass. Thus the \(C_j\) tail is bounded by \(T_b/3+T_d/2\).

The prefixes are computed by integer indicator polynomial multiplication with base \(2^{16}\), without carries, then folding the resulting coefficients. For \(q\) prime to \(3\), the \(5\)-cycle is split using the true parity of its preperiod index; if the period is odd each residue appears once at each parity in a double period. The verifier directly enumerates small cases and retains joint, rather than independent, residue probabilities. Exact prefix plus directed tail gives the intervals in the opening table.

## Mod-60 support consequence

For \(\mu=\pi/8\), the limiting first moment in a represented class \(r\bmod60\), normalized by \(WN\), is \(\mu f_r\), where
\[
 f_r=\frac{A_3(r)}2[\rho_4(r-2)A_{5,e}(r)+\rho_4(r)A_{5,o}(r)] .
\]
Here \(A_3(r)=4/9\) at multiples of \(3\) and \(5/18\) elsewhere, \(\rho_4=(1/4,1/2,1/4,0)\), and \(A_{5,e},A_{5,o}\) are \(4/25\) plus \(1/10\) on \(\{1,4\},\{2,3\}\bmod5\), respectively. The shifts mod \(4\) and \(5\) both depend on \(c\), while the mod \(3\) shift depends on \(d\). Counting disk points in residue cosets, and dividing the signed area by eight for canonical pairs, gives this first profile on either original window. The boundary error is \(O(\sqrt X)\) per label, and the area lost to shifts is \(O(X\log X)\).

Let \(z_r\) be a subsequential limit of the squared moment in class \(r\bmod60\) normalized by \(WN^2\). Its capacity is \(1/60\), so \(z_r\ge60\mu^2 f_r^2\). The aggregate theorem gives \(\sum_{r\equiv j\bmod3}z_r=C_j\le U_j\), the directed caps above. Cauchy–Schwarz across the 60 classes gives a lower support fraction \(\sum_r\mu^2 f_r^2/z_r\). It can be minimized independently in each mod-\(3\) group using \(U_j\), without an individual mod-\(60\) correlation theorem.

For each group put its largest desired first-profile classes at their floors \(60\mu^2 f_r^2\). Write \(K_j=60\sum f_r^2\) over those classes and \(b_j=\sum f_r\) over the remaining ones. Allocate the remaining energy in proportion to the remaining first masses, \(z_r=(U_j-\mu^2 K_j)f_r/b_j\). This is the minimum if \((U_j/\mu^2-K_j)/b_j\) lies between the largest \(60f_r\) in the free set and the smallest \(60f_r\) in the floor set. Indeed the objective derivatives are equal on the free set and at least that common derivative on the floor set, whose allowed displacements are nonnegative. The exact checks give

| Group | Number at the floor | \(b_j\) | \(K_j\) |
| --- | ---: | ---: | ---: |
| \(0\) | 12 | \(32/225\) | \(1558/3375\) |
| \(1\) | 4 | \(37/180\) | \(169/2160\) |
| \(2\) | 4 | \(37/180\) | \(169/2160\) |

Thus the lower bound is \(20/60+\sum_j\mu^2 b_j^2/(U_j-\mu^2K_j)\). Using rational lower and upper bounds for \(\pi\) from 24 and 25 alternating terms of \(\arctan(1/2)+\arctan(1/3)=\pi/4\) places the directed lower certificate in \([0.874940550065,0.874940550066]\). This is an asymptotic lower support bound without a numerical onset. The existing separate parity caps are not needed in this fit.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The bundled order input is standard-library Python. The new script checks finite exact availability lengths and the grouped divisor identity on the physical integer window \((26,53]\) from \(X=107/4\). It compares equal-shift square contributions before and after grouping by numerical shift with the square of the multiplicity. The other controls verify the joint local probabilities, the directed tails, and the exact support allocation.
