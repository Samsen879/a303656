**The balanced double-mark boundary is negligible in every subpower-width shoulder.** Uniformly for \(0\le W\le(\log X)/8\), the actual count with
\[
 uv\ge \frac X{49}e^{-W}
\]
is \(O((W+1)T/(\log X)^2)\) per cross pair on average, where \(T\) is the number of retained physical targets. Thus the whole region with \(uv=(X/49)X^{-o(1)}\) costs \(o(T/\log X)\). The saving comes from sieving one marked prime together with the **true opposite norm**. It does not require a long progression after fixing both cofactors.

## The one-axis bound

Keep the selected native rectangles, \(0<\theta<3/4\), the window \(Y\ge X/(\log X)^A\), and the retained cell
\[
 C^\times=(x,x+Y]\cap\{n\equiv r\bmod216,\ n\equiv341\bmod343,\
 n\not\equiv14\bmod43\},\qquad r=71,179.
\]
Put \(L=\log X\), \(z=\sqrt{X/49}\), and \(h=(t-s)/49\). In the stated height range \(0<h<z\) for large \(X\). [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

For a given pair \(s,t\), count targets with
\[
 (n-s)/49=pu,\qquad p>z\text{ prime},\quad p\equiv1\bmod4,\quad
 ze^{-W}\le u\le z,\quad b_2(u)=1,
 \qquad b_2(up-h)=1 .
\]
This includes every double mark in the product shoulder above, since both cofactors are at most \(z\). It also includes hits where the opposite norm has no large mark. The bound I obtain is
\[
 \boxed{\quad
 \ll F(h)\frac{T(W+1)}{L^2}+O(TX^{-c}),\qquad
 F(h)=\prod_{\ell\mid h}(1+6/\ell),
 \quad} \tag{1}
\]
with \(c>0\) absolute and the estimate uniform in \(W\) and both physical endpoints. The shared native exponent bound gives \(\mathbb E_{s,t}F(h)\ll1\).

### Extract the opposite inert square

Let \(d\) be the inert square root of the true opposite norm \(up-h\). The gcd gate survives this one-axis switch. Since \(p>z>|h|\),
\[
 \gcd(u,d^2)
   =\prod_{\ell\equiv3\bmod4}
          \ell^{\min(v_\ell(u),v_\ell(h))}.
 \tag{2}
\]
In particular, the displayed exponents must be even on every hit. To see this, \(\gcd(u,up-h)=\gcd(u,h)\), and the inert part of \(up-h\) is exactly \(d^2\).

For \(d>X^{1/100}\), direct square-multiple counting in the actual target window costs \(O(YX^{-1/100}+\sqrt X)\). There is at most one marked prime \(p>z\) for a given \(n,s\), so this bound incurs no multiplicity loss.

Now fix \(u\) and \(d\le X^{1/100}\), and let \(G=\gcd(u,d^2)\). The exact congruence \(up\equiv h\bmod d^2\) gives one \(p\)-class modulo \(d^2/G\) if compatible. On each retained \(43\)-residue, the physical cell adds one class modulo \(M=1512\cdot43\). These moduli are coprime since both quotients are units at \(2,3,7,43\). The prime interval has the literal endpoints
\[
 \left(\frac{x-s}{49u},\frac{x+Y-s}{49u}\right]\cap(z,\infty),
\]
so the progression has length at most \(YG/(49Mud^2)\), plus its floor error.

### Sieve dimension \(3/2\), and pay the shared divisor

Outside \(Mudh\), a split prime supplies one forbidden root from the primality of \(p\). An inert prime supplies two distinct roots, one from \(p\) and one from \(up-h\). The latter is forbidden because the complete inert square root is \(d\). The Selberg reference denominator therefore has dimension \(3/2\). With support \(D=X^{1/100}\), it is \(\gg(\log D)^{3/2}\), by Mertens and truncation of the positive Euler product. Omitting the exceptional primes costs at most \(F(udh)\). The floor errors sum to \(O(D^2(1+\log D)^5)\) per assignment, since the squarefree weights times the root count are bounded by \(6^{\omega(e)}\). There are \(O(X^{1/2+1/100})\) assignments \((u,d)\), so this error is power saving on the physical short window. [Selberg upper sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Mertens in fixed progressions](https://doi.org/10.1016/0022-314X(74)90032-8)

It remains to bound the main weight
\[
 \sum_{ze^{-W}\le u\le z}\frac{b_2(u)F(u)}u
       \sum_{\substack{d\le X^{1/100}\\G\mid h}}
              \frac{G F(d)}{d^2}.
\]
Expand \(G=\sum_{e\mid G}\varphi(e)\). For an inert-supported \(e\) put
\(e^*=\prod_{\ell\mid e}\ell^{2\lceil v_\ell(e)/2\rceil}\).
Since \(u\) is a true norm, \(e\mid u\) forces \(e^*\mid u\) and \(b_2(u/e^*)=1\). Since \(e\mid d^2\), the sum of \(F(d)/d^2\) for this branch is \(O(F(\sqrt{e^*})/e^*)\).

The needed dyadic cofactor estimate is
\[
 \sum_{B<u\le2B}\frac{b_2(u)F(u)}u\ll(\log(2B))^{-1/2}.
\]
To prove it, expand \(F(u)\) into squarefree divisors \(a\). For \(a\le B^{1/4}\), round every inert exponent up to two and divide out that factor. The remaining integer is still a norm, at scale at least \(B^{1/2}\), and the one-point norm bound gives the logarithmic saving. For \(a>B^{1/4}\), direct multiple counting gives a contribution bounded by the convergent tail of \(\sum_a6^{\omega(a)}/a^2\). [One-point norm asymptotics via Selberg–Delange](https://arxiv.org/abs/2010.12929)

Here \(e^*\le X^{2/100}\) and \(W\le L/8\), so every divided dyadic cofactor interval still has logarithm comparable to \(L\). The total main weight is therefore at most
\[
 \ll \frac{W+1}{\sqrt L}
       \sum_{e\mid h}\frac{\varphi(e)F(\sqrt{e^*})F(e^*)}{(e^*)^2}
 \ll \frac{W+1}{\sqrt L}.
\]
The last Euler product is bounded absolutely, since \(\varphi(e)\le e^*\) and the sum of the nonconstant local terms is \(O(\ell^{-2})\). Combining this with the \(L^{-3/2}\) sieve factor proves (1). The native mean of \(F(h)\) is bounded by the preceding shared-order argument: fix the other three exponent indices, use the one-class bound modulo \(\operatorname{ord}_e(3^{1176})\), and sum the positive squarefree expansion in dyadic order shells.

For example, \(uv\ge z^2\exp(-L^{9/10})\) contributes \(O(T/L^{11/10})\) per pair on average. The unresolved contribution is at fixed logarithmic distance from the upper boundary, where \(W\asymp L\) and (1) can still be of main order. This is an upper bound on the genuine double marks, with their \(A_{ST}/4\) weight. It gives no full signed coefficient.

## Exact replay

These finite witnesses use literal \(3^c+5^d\) labels, two marked primes, and both exact \(7^2\) valuations. Their common \(343\)-phase differs from the asymptotic selected phase. The controls include gcd \(1\), gcd \(41\), and a true \(19^2\) inert square on the opposite axis.

Run `python3 -I -B check.py`. Exact finite literal marks passed; independent analytic audit pending. Uses #1950/#1954; controls are explicitly a different finite phase.
