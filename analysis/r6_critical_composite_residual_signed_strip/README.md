# A303656: squarefree composite signed strip completion

This is a scoped cancellation theorem for the early-only signed projection in the original mod-216 determinant-six gap-24 problem. It does not imply the full critical Boolean estimate. In particular, rows whose active conductor shares a prime with s and rows with 3 dividing s are excluded. This extends the exact native row controls in [#2385](https://github.com/Samsen879/a303656/pull/2385), which by themselves cannot yield signed cancellation.

**The signed completion extends to composite squarefree residual conductors.** On the fixed nonaxial sector of the \(X^{4/5}\) strip, it pays every early semiprime through normalized frequency \(X^{11/100}\). It also pays every supported squarefree composite \(f\le X^{2/25}\) through \(X^{7/250}\). Both bounds keep the exact phase gates, the original signed Brun derivatives, and the two endpoint weights.

Keep \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), and the previous endpoint cutoff. Use the common strip \(T\le R_Z\le2T\), \(T=X^{4/5}\), in a fixed sector with \(|s|,|t|\asymp\sqrt X\). Here \((s,t)\) is the primitive top row, \(g\in\{1,3\}\) its content, and \(n=6/g\). The estimate restricts each conductor \(f\) to rows with \((s,108f)=1\). Auxiliary \(q\) and inactive primes may share primes with \(s\).

For any collection \(\mathcal F\) of supported early squarefree conductors and \(1\le K\le X^{1/5}\), the signed slice \(0<|\xi|\le K\), with auxiliary weight \(\chi_q(M)\), satisfies
\[
\boxed{\displaystyle
 |E_{\alpha,\mathcal F}(K;\chi_q)|
 \ll_\epsilon C_0^{\omega(q)}H X^{-3/20+\epsilon}
 K(1+KX^{-1/10})^{1/2}
 \sum_{f\in\mathcal F}\sqrt f\, C_1^{\omega(f)}
                   \prod_{p\mid f}(8+4/\sqrt p).}
\tag{1}
\]
It holds uniformly in real \(Z\in[X/3,X]\) and separately for \(73,181\bmod216\). Summation against the original auxiliary coefficients \(b(q)\), for \(q\le Q\), costs a power of \(\log(2Q)\).

For semiprimes the conductor sum is \(O(v^3)\), so \(K=X^{11/100}\) leaves a power margin of at least \(3/5800\) before \(\epsilon\). For arbitrary squarefree \(f\le X^{2/25}\), the conductor sum is \(O_\epsilon(X^{3/25+\epsilon})\), giving margin \(1/500\) at \(K=X^{7/250}\). The latter includes addresses with \(fK\) above the earlier termwise threshold.

## CRT phases and multiplicative gate bound

Put \(r=108f\) and write \(h=(d/f)k\), \((k,f)=1\), so \(\xi=k/r\). The determinant condition and row coordinate give
\[
b=(n+tc)/s,\qquad
c\equiv-n\bar t\pmod s,\qquad
x=c/s+nt/(sA),\quad A=s^2+t^2.
\]
With \(e_m(u)=e^{2\pi iu/m}\), the exact CRT factorization of \(e(\xi x)\) on a gate branch is
\[
e_s(-kn\bar t\,\bar r)\,
e_{108}(k c_{108}\overline{sf})\,
\prod_{p\mid f}e_p(k c_p\overline{sr/p})\,
e\!\left(\frac{\xi nt}{sA}\right).
\tag{2}
\]
The phase branch modulo \(108\) uses \(b=(n+tc)\bar s\bmod108\), the evenness conditions, and \(g^2A+c^2+b^2-12\bmod216\). Integer squares modulo \(216\) are determined by their arguments modulo \(108\), so this is the literal phase gate.

At \(p\mid f\), the actual set of roots is the union of the four graphs
\[
c=\eta i gs-\varepsilon i n/(s+\varepsilon i t),
\qquad i^2=-1,\qquad\eta,\varepsilon\in\{-1,1\}.
\]
Each omitted pole has no solution for its corresponding linear factor, since \(n\) is a unit modulo \(p\). A repeated graph root can occur only within one norm, when both its Gaussian coordinates vanish, forcing \(g^2A=6\) or \(-6\bmod p\). There are at most four such \(t\)-values, each with at most one duplicate. Roots of the two different norms cannot coincide.

In a complete \(t\bmod p\) sum with any additive twist, changing variables to \(s+\varepsilon i t\) turns each graph into a Kloosterman sum with nonzero inverse coefficient. Deduplicating adds at most four in absolute value. Thus the **actual all-branch gate**, normalized by \(1/f\), has complete bound
\[
\frac1f\prod_{p\mid f}(8\sqrt p+4)
=\frac1{\sqrt f}\prod_{p\mid f}(8+4/\sqrt p).
\tag{3}
\]
This uses CRT across the active primes and counts each literal root once. [Weil’s prime-modulus bound](https://doi.org/10.1073/pnas.34.5.204)

Summing the original cofactor \(d/f\) first gives exactly \(y(f)\partial_f\mathscr L(t)\) times the reduced gate. Expanding this derivative at the four-root means introduces inactive squarefree products \(\ell\) with signed coefficients and the exact factors
\[
t_p-t_p^*=-y_p\chi_p(M)/p,\qquad p\mid\ell .
\]
The coefficient costs are bounded by \(C^{\omega(f\ell)}/\ell\), up to logarithmic factors, from the original bin derivative bounds. The sum of the inactive costs is polylogarithmic.

For fixed \(s\), each auxiliary prime imposes at most six \(t\)-classes. If it divides \(s\), expand its restriction into additive characters inside the modulus-\(s\) Kloosterman sum. The normalized Fourier \(\ell^1\) cost is at most the sum of its weights on those classes. If both auxiliary factors use the prime, this argument applies to their product. At a prime outside \(s\), bound the complete local factor by that same sum of weights. Thus shared auxiliary primes add only \(C^{\omega(q\ell)}\); the modulus-\(s\) bound remains \(O_\epsilon(s^{1/2+\epsilon}\sqrt{(kn,s)})\). [Composite Kloosterman bound and prime-power reduction](https://sites.math.rutgers.edu/~chanillo/kloosterman-sums-notes.pdf)

## Endpoint radius and the short-interval completion loss

For fixed \(s\), the allowed \(t\)-interval has length \(O(L_0)\), where \(L_0=T/\sqrt X\). For either endpoint \(Y\),
\[
F_Y=\sqrt{R_Y/A},\qquad
R_Y'=2t(-g^2+n^2/A^2),\qquad
F_Y'=\tfrac12F_Y(R_Y'/R_Y-A'/A).
\]
Since \(A\asymp X\) and \(R_Y\asymp T\), these give
\[
|F_Y'|\ll \sqrt{T/X}/L_0,\qquad
\operatorname{TV}(F_Y)\ll\sqrt{T/X}.
\]
The exact radius difference is
\[
\Delta=F_{Z+H}-F_Z=\frac{H}{A(F_{Z+H}+F_Z)},\qquad
|\Delta'|\ll \Delta/L_0.
\]
Both endpoint kernels are on their flat top throughout (1). Their paired transform is exactly
\[
2\Delta\int_0^1\cos(2\pi\xi(F_Z+u\Delta))\,du.
\]
After multiplication by the last factor of (2), its supremum is \(O(H/\sqrt{XT})\), and its derivative is bounded by that scale times \(O((1+|\xi|\sqrt{T/X})/L_0)\).

The short support gives a square-root completion loss. For a weight of size \(A_0\) and derivative \(O(A_0M_0/L_0)\) on the actual integer interval of length \(N\ll L_0\), subtract the affine interpolant of the first and last values. The interpolant costs \(O(A_0\log(2P))\) in normalized Fourier \(\ell^1\) on the completion period \(P\). The remainder vanishes at both ends. Parseval applied to it and to its cyclic first difference, with Cauchy–Schwarz at frequency scale \(P(1+NM_0/L_0)/N\), bounds its \(\ell^1\) norm by \(O(A_0\sqrt{1+M_0})\). This argument includes the chosen integer endpoints of the interval.

Apply it with \(M_0=1+|\xi|X^{-1/10}\). Summing the complete bound over \(s\) gives \(X^{3/4+\epsilon}\), and summing \(\sqrt{(kn,s)}\) over \(|k|\le108fK\) costs \(O_\epsilon(fKX^\epsilon)\). With (3), this proves (1).


## Independent exact replay

Run python3 verify.py. It independently checks both original physical norm identities, the exact phase and all local roots (including actual duplicates), all 32 admissible composite branches in each of two physical rows, both row-modulus arrangements (including the auxiliary prime 5 shared with s), and the additive CRT character for five signed frequencies per branch. It also verifies the two exact power margins. This finite test is for the native arithmetic; the analytic bounds are the weighted completion and complete-sum calculations above.
