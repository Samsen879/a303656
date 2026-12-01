I did not obtain a main-order lower bound for genuine unmarked pairs. I did prove a loss that rules out a natural smoothness certificate: **even allowing every Gaussian norm divisor in a band of logarithmic width \(o(\sqrt{\log X})\) around \(\sqrt{X/49}\) captures only \(o(T/\log X)\) true pairs on average.** Here \(T\) is the number of retained physical targets. The bound counts the union over divisors, so it also applies when the divisor is chosen adaptively.

A broader two-split-prime certificate avoids this loss. It has the right one-label mass and bounded multiplicity. The remaining input for it is a specific shifted Boolean lower bound.

## A narrow divisor band cannot supply main-order mass

Keep the native cross-label rectangles and the physical cell \(C^\times\) with \(n\equiv71,179\bmod216\), \(n\equiv341\bmod343\), and \(n\not\equiv14\bmod43\), on the original window \((x,x+Y]\), \(Y\ge X/(\log X)^A\). Write
\[
 L=\log X,\qquad z=\sqrt{X/49},\qquad m=(n-s)/49,\qquad h=(t-s)/49.
\]
A Gaussian factorization on the left supplies a divisor \(D\mid m\) with \(b_2(D)=1\). If \(D\) has no prime factor above \(z\) and \(m/D\le z\), it certifies that the left norm is unmarked. [Native rectangle definitions](https://github.com/Samsen879/a303656/pull/1819/files)

For \(0\le W\le L/8\), let \(B_W(s,t)\) count actual true pairs that have **some** norm divisor \(D\in[ze^{-W},ze^W]\) of \(m\). No smoothness restriction on \(D\) is imposed in this upper bound. Then
\[
 \boxed{\quad
 \mathbb E_{s,t} B_W(s,t)\ll
     \frac{T(W+1)}{L^{3/2}} .
 \quad} \tag{1}
\]
In particular, a fixed multiplicative band around \(z\) loses a factor \(L^{1/2}\) at the desired pair scale. Even a growing band with \(W=o(\sqrt L)\) cannot yield a main-order lower bound by this certificate.

### Proof of the loss

Write \(m=Dw\). Since \(D\) and \(m\) are true norms, \(w\) is a true norm as well. The two tests are \(b_2(w)b_2(Dw-h)\), with the literal endpoints for \(w\) obtained by dividing \(x-s,x+Y-s\) by \(49D\). The fixed physical progression gives one class for \(w\bmod1512\cdot43\) on each retained \(43\)-residue.

Let \(d_1,d_2\) be the complete inert square roots of \(w,Dw-h\). If either exceeds \(X^{1/100}\), then one of the original quotients \(m,m-h\) has an inert square divisor with root exceeding \(X^{1/100}\). Count those targets directly by square multiples, and charge at most \(\tau(m)=X^{o(1)}\) choices of \(D\) to each. The total is power-saving on the physical short window.

For the smaller roots the exact divisibility conditions are
\[
 w\equiv0\bmod d_1^2,\qquad Dw\equiv h\bmod d_2^2.
\]
They give one class of step \(d_1^2d_2^2/G\), where
\(G=\gcd(Dd_1^2,d_2^2)\), and require \(G\mid h\). All these moduli are coprime to the fixed physical modulus. Outside primes dividing \(Dh d_1d_2\), the two norm forms have two distinct inert roots. The dimension-one Selberg upper sieve gives the main bound
\[
 \ll \frac{T}{L}\,
     \frac{F(Dh d_1d_2)G}{D d_1^2d_2^2},
 \qquad F(k)=\prod_{\ell\mid k}(1+6/\ell).
\]
At support \(X^{1/100}\), the floor error per assignment is \(O(X^{2/100}(1+\log X)^5)\). There are at most \(O(X^{5/8+2/100})\) assignments in the stated band, so these errors are power-saving. This counts the actual endpoint classes even when a branch is shorter than its expected main term. [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

To sum the main bound, expand \(G=\sum_{e\mid G}\varphi(e)\). Let \(c=\prod_{\ell\mid e}\ell^{\lceil v_\ell(e)/2\rceil}\). The condition \(e\mid d_2^2\) forces \(c\mid d_2\). Since \(D\) is a norm, the condition \(e\mid Dd_1^2\) forces a split \(c=fg\) with \(f^2\mid D\) and \(g\mid d_1\). After dividing \(D\) by \(f^2\), the weighted Boolean harmonic sum in its band is \(O((W+1)/\sqrt L)\). Indeed \(f^2\le X^{2/100}\), so each divided dyadic interval still has logarithm comparable to \(L\). The dyadic bound follows by expanding \(F\), rounding its inert divisors to even powers, and applying the one-point norm bound. Large terms in the expansion are summable by direct multiple counting. [One-point norm asymptotics via Selberg–Delange](https://arxiv.org/abs/2010.12929)

Summing \(D,d_1,d_2\) now supplies the denominator \(f^2g^2c^2=c^4\). Since \(\varphi(e)\le c^2\), the sum over \(e\) and over its factor splits is absolutely bounded: its nonconstant local terms are \(O(\ell^{-2})\), including the \(F\)-weights. This gives \(O(F(h)T(W+1)/L^{3/2})\) per pair. The mean of \(F(h)\) is bounded by the native shared-order argument: fix the other three exponent indices, use the one-class bound modulo \(\operatorname{ord}_e(3^{1176})\), and sum the positive divisor expansion in dyadic order shells. This proves (1).

## A broader certificate with the right first moment

Take a forced split packet \(D=pq\), with split primes in the disjoint ranges
\[
 X^{27/100}<p\le X^{28/100},\qquad
 X^{28/100}<q\le X^{29/100}.
\]
Both primes are below \(z\) for large \(X\), and \(m/D<z\). Every true hit with such a divisor is therefore unmarked on the left. Also, an \(m\) can have at most three distinct primes above \(X^{27/100}\), so the packet multiplicity is bounded by an absolute constant.

For a single left label, the \(w\)-interval has height \(\asymp X/D\), length \(\asymp Y/D\), and a fixed unit residue class \(1\bmod4\). The fixed-progression norm asymptotic at both endpoints gives \(\asymp T/(D\sqrt L)\) true hits per packet. The packet harmonic mass \(\sum_{p,q}1/(pq)\) is bounded below by a positive constant by Mertens in \(1\bmod4\). Thus this certificate **does** supply \(\gg T/\sqrt L\) distinct one-label unmarked hits. [Mertens in fixed progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

The missing lower estimate is precise:
\[
 \sum_{s,t}\ \sum_{\substack{D=pq\\\text{in the packet above}}}
    \ \sum_{\substack{w:\ s+49Dw\in C^\times}}
          b_2(w)b_2(Dw-h)
 \ \gg\ |\mathcal S||\mathcal T|\,T/L.
\]
Bounded packet multiplicity would convert this directly into a native main-order unmarked-pair lower bound. The first norm and the smoothness certificate are already paid at the one-point level. The remaining loss is the lower estimate for the **shifted opposite norm on these moving coefficient progressions**. I did not establish it, so there is no new signed coefficient or global bound.

## Exact controls

These finite native witnesses share both exact \(7^2\) valuations and keep the physical \(43\)-unit gates. One has a balanced Gaussian norm factorization. Two others have both remainders unmarked, but the left remainder has no divisor at all in \([z/2,2z]\). Their common \(343\)-phase differs from the asymptotic selected phase.

Run `python3 -I -B check.py`. Exact controls pass; independent analysis audit pending. The broader packet has a one-label main scale only, not a proved pair lower bound.
