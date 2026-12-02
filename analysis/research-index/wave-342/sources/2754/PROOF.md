# Obstructions to parity reweighting of the ordinary A303656 witnesses

The exact shifted-correlation matrix gives two obstructions. For every fixed positive \(2\times2\) table of weights on the parities of \(c,d\), the resulting limiting Cauchy–Schwarz factor is below \(88.927\%\). More concretely, the pure-mode weights
\[
  W(c,d)=1+t\chi(c,d),\qquad |t|<1
\]
strictly worsen that factor relative to uniform weights in each of these ranges.

| \(\chi(c,d)\) | Worsens for either sign of \(t\) |
| --- | ---: |
| \((-1)^c\) | \(|t|\ge1/4\) |
| \((-1)^d\) | \(|t|\ge2/5\) |
| \((-1)^{c+d}\) | \(|t|\ge1/2\) |

The verifier also checks a small perturbation that improves the truncated calculation only. The certified tail leaves the limiting sign of that perturbation unresolved.

## Weighted moments on the original labels

A label \(\lambda=(c,d)\) contributes the shift \(s_\lambda=3^c+5^d\). Let \(\mathcal L_X=\{\lambda:s_\lambda\le X\}\) and \(N_X=|\mathcal L_X|\). Let \(r(k)\) count the canonical lattice pairs \(0\le a\le b\) with \(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). For a fixed bounded positive table \(W\) periodic in each exponent, normalize its mean on its period rectangle to one. Define \(a_W(n)=\sum_\lambda W(\lambda)r(n-s_\lambda)\). All weights are positive, so this count has the same support as the ordinary count. Each of the two labels \((1,2),(3,0)\) at shift \(28\) is present with its own weight. [Public witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

Write \(p_q^W(r)\) for \(\mathbb E[W(c,d)\mathbf 1_{s_\lambda\equiv r\bmod q}]\) on the common eventual exponent periods of the weight and of the two powers. This is a probability vector. Let \(p_q=p_q^1\), \(\kappa_q=\|p_q\|_2^2\), and
\[
 \alpha_q=\begin{cases}
   1/(16q)&q\text{ odd},\\
   0&q\equiv2\bmod4,\\
   3/(8q)&4\mid q.
 \end{cases}
\]
The limiting moment formulas are
\[
 \frac{\sum_{n\le X}a_W(n)}{XN_X}\longrightarrow\frac{\pi}{8},\qquad
 \frac{\sum_{n\le X}a_W(n)^2}{XN_X^2}\longrightarrow
 \mathcal C(W)=\sum_{q\ge1}\alpha_q\|p_q^W\|_2^2.
\]
The first follows from the canonical disk count, the periodic mean one, and \(\sum_{\lambda\in\mathcal L_X}s_\lambda=O(X\log X)\). The limiting scalar Cauchy–Schwarz lower factor for support is \(\mathcal R(W)=\pi^2/(64\mathcal C(W))\).

For the second formula, Chamizo's gap main term for signed ordered squares, after division by \(64\), gives \(F(h)=\tfrac18|2^{j+1}-3|2^{-j}\sigma_{-1}(h/2^j)\) with \(j=v_2(h)\). It has divisor coefficients \(1/(8q),-1/(8q),3/(8q)\) in the three cases for \(q\) above. Since all shifts are even, for odd \(d\) the weighted residue distribution modulo \(2d\) is the lift of the one modulo \(d\) to even residues. Hence the terms indexed by \(d,2d\) combine exactly to \(\alpha_d\|p_d^W\|_2^2\). The same pairing holds in the finite labelled collision sums before taking limits. Theorem 1.1 gives a uniform \(O_\epsilon(X^{71/96+\epsilon})\) error per distinct-shift pair for \(0\le X-\max(s,t)\le X\), \(1\le|s-t|\le X\). The axes, diagonals, and zero-radius endpoint cost \(O_\epsilon(X^{1/2+\epsilon})\) in canonical conversion by the Gaussian divisor bound. Multiplying by fixed bounded label weights preserves these estimates. [Chamizo, equation (1.2), Theorem 1.1 and Lemma 2.3](https://doi.org/10.1007/s00009-021-01959-3)

The order envelope used to justify passage to the limit is \(1/\ell(u)\) for \(q=3^v u,\ 3\nmid u,\ \ell(u)=\operatorname{ord}_u(3)\), with \(\ell(1)=1\). Freezing the second label and the remaining exponent \(d\) bounds the unweighted \(q\)-collision probability by \(1/\ell(u)+O(1/\log X)\), since an initial interval for \(c\) hits at most one residue class of that period. The weighted collision sum over unequal numeric shifts is bounded by \(\|W\|_\infty^2\) times the unweighted bound. The series \(\sum_q 1/(q\ell(u))\) converges by the dyadic order bound in #2743. To control the passage to the limit, for \(T<q\le X^\delta\) this gives the convergent envelope tail past \(T\) plus \(O_W(\delta)\). For \(q>X^\delta\), a nonzero gap \(h\le X\) contributes at most \(O_W(\tau(h)X^{-\delta})=O_{W,\delta}(X^{-\delta/2})\). For fixed \(q\), eventual cycle counts in the exponent rectangle give \(p_q^W\). Take \(X\to\infty\), then \(\delta\downarrow0\) and \(T\to\infty\). [Public order certificate](https://github.com/Samsen879/a303656/pull/2743/files)

For completeness, the equal numerical shifts cost \(o(XN_X^2)\). A distinct equal-shift pair can be ordered with \(c<c'\), \(d>d'\), and then \(c=v_3(5^{d-d'}-1)=O(1+\log\log X)\). Thus at most \(O((\log X)^2(1+\log\log X))\) pairs are equal-shift, including identical labels. Their square correlations are \(O(X\log X)\) by counting primitive difference directions and integral points on the perpendicular sum lines for vectors of equal squared length. The direction with zero difference costs \(O(X)\). Fixed bounded weights preserve the estimate. Replacing \(X-\max(s,t)\) by \(X\) costs \(O_W(X(\log X)^3(1+\log\log X))\) by \(\sum_\lambda s_\lambda=O(X\log X)\) and \(\sup_{h\le X}\sigma_{-1}(h)=O(1+\log\log X)\). The latter follows by splitting the Euler factors at \(\log X\) and using the prime-product estimate in #2743. Both errors vanish after normalizing by \(XN_X^2\).

## Exact parity matrix

Write \(\chi=( (-1)^c,(-1)^d,(-1)^{c+d})\). Every mean-one parity table has the form \(W=1+t\cdot\chi\) for a real vector \(t\in\mathbb R^3\); positivity requires \(1+t\cdot\chi>0\) on all four cells. Define \(\eta_{q,i}(r)=\mathbb E[\chi_i\mathbf 1_{s_\lambda\equiv r}]\). Write \(\mathcal C_M(W)\) for the series through modulus \(M\). Then
\[
 \mathcal C_M(1+t\cdot\chi)=C_M+2A_M^\top t+t^\top B_Mt,\qquad
 (A_M)_i=\sum_{q\le M}\alpha_q\langle p_q,\eta_{q,i}\rangle,\quad
 (B_M)_{ij}=\sum_{q\le M}\alpha_q\langle\eta_{q,i},\eta_{q,j}\rangle .
\]
Each summand of \(B_M\) is positive semidefinite. The script enumerates the eventual cycles in each parity class and combines the four joint residue counts with their true signs. In an odd-length cycle both parity classes run through the entire orbit. For an even-length cycle the preperiod's parity determines which index belongs to which class. The packed integer convolution is checked by direct modular exponent loops through \(q=33\). At \(q=13\), the contribution to the \(d\)-parity entry of \(A_M\) is exactly \(1/14976\), while that linear contribution is zero at \(q=8\). Neither weights nor their signs are assigned by deduplicated numerical shift.

Use \(M=4096\). The exact row dominance certificate for \(B_{128}\) gives \(B_{128}\succeq (1/32)I\), with the smallest row margin in \([0.034992902985,0.034992902986]\). Since \(B_M\succeq B_{128}\), completing the square gives
\[
 \mathcal C(W)\ge\mathcal C_M(W)\ge C_M-32\|A_M\|_2^2 .
\]
The verifier compares the resulting rational factor bound, using a rational upper bound for \(\pi\), to \(0.88927\). The factor certificate is enclosed in \([0.889264575896,0.889264575897]\). It uses positive finite terms and holds for all parity tables in scope, even if the remaining terms could lower the relative energy of some particular parity table compared with \(W=1\).

There is also a weaker bound for **any fixed positive periodic table**. If \(S_q\) is the size of the support of \(p_q\), then \(\|p_q^W\|^2\ge1/S_q\) by Cauchy–Schwarz. Summing this through \(M=4096\), and using \(S_q\le q\) for odd \(q\) and \(S_q\le q/2\) for \(4\mid q\) afterward, adds at least
\[
 \frac{1}{32(M+1)}+\frac{3}{64(M/4+1)}
\]
to the finite energy floor by the decreasing integral bounds. The resulting universal upper certificate for \(\mathcal R(W)\) is in \([0.891863184184,0.891863184185]\). It is a bound on this limiting scalar Cauchy–Schwarz method, with a fixed table. It leaves other estimators and weights depending on scale outside its scope.

## Certified comparison with uniform weights

The bundled order-tail replay gives
\[
 0\le \mathcal C(1)-C_M \le T_M,\qquad
 T_M<0.010943577375 .
\]
Here \(T_M\) is the directed rational bound obtained by inserting the positive paired coefficients into the #2743 order envelope. As in the weighted tail proof, the reciprocal divisor sum of \(2^e\) with weights \(q\alpha_q\) is \(1/16\) for \(e=0\), and \(1/4-(3/8)2^{-e}\) for \(e\ge1\). This factor is at most \(1/8\) times the unweighted reciprocal divisor sum of \(2^e\). The replay uses this factor in the small-order exact recurrence and the high-order dyadic bound. The residual smooth-part correction keeps the same weights because all remaining primes are odd. It uses \(U=16384,\ P=177147\) and subtracts the exact weighted envelope through \(M\). [Unweighted order inputs in #2743](https://github.com/Samsen879/a303656/pull/2743/files)

For the pure-mode weight \(W=1+t\chi_i\), put \(x=|t|\). Every coordinate of \(p_q^W\) is at least \((1-x)p_q\). Therefore
\[
 \mathcal C(W)-\mathcal C(1)
 \ge x\left[x\bigl((B_{128})_{ii}+T_M\bigr)
           -2\bigl(|(A_M)_i|+T_M\bigr)\right].
\]
In fact, the finite difference is \(2t(A_M)_i+t^2(B_M)_{ii}\), which is at least \(2t(A_M)_i+t^2(B_{128})_{ii}\) since the omitted summands are positive semidefinite. The tail difference is at least \(- (2x-x^2)T_M\). The bracket is increasing in \(x\). At the three rational thresholds in the opening table, it has positive certified lower endpoints \(0.003789165249,0.000991955031,0.001046748215\), in order. This proves a strict loss in the support factor in those ranges for either sign.

The \(d\)-parity perturbation \(t=-1/400\) decreases the exact finite energy by an amount in \([0.000000847142,0.000000847143]\). The upper allowance for a tail increase is \((2x+x^2)T_M<0.000054786285\), from \(p_q^W\le(1+x)p_q\). Thus the finite improvement leaves the sign of the limiting difference unresolved with this tail certificate. The absolute ceiling and large-bias loss do not require any sign assertion about that small perturbation.

## Comparison and replay

Since \(N_{2X}/N_X\to1\), differencing the two weighted moments gives the same limiting scalar factor in \((X,2X]\) using the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor=X+O(1)\).

The separate whole-window certificates give safe support fractions above \(89.1250663988996450\%\) from \(X\ge2^{584240000}\) and above \(91.2038072242257870\%\) from \(X\ge2^{769856518}\) in the actual window \((X,2X]\). Every fixed parity table falls below the former as a limiting scalar Cauchy–Schwarz guarantee, and every fixed positive periodic table in the broader bound falls below the latter. These are comparisons of guarantees. The support itself is the same for all positive weights. [First explicit window](https://github.com/Samsen879/a303656/pull/2631/files) · [Second explicit window](https://github.com/Samsen879/a303656/pull/2623/files)

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The bundled `certify_order_tail.py` supplies the same standard-library order-tail routine used for the effective interval. The new verifier independently computes the full finite parity matrix, the residue support sizes, and the exact rational inequalities.
