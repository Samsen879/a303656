**The true Boolean count admits a growing-order moment bound.** On either native short-window slice \(71,179\bmod216\), its normalized upper tail is at most \(C\exp(-c u^{2/5})\), uniformly in the threshold \(u\ge1\). This is an upper large-deviation estimate for actual two-square hits. It does not bound the zero event or determine the sign of the centered covariance.

## Uniform theorem

Fix \(A>0\) and \(0<\theta<1\). Write \(L=\log X\) and take \(I_r=(x,x+Y]\cap(r\bmod216)\), where \((x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), and \(r=71\) or \(179\). Let \(\mathcal S,\mathcal T\) be the native label rectangles \(s=3^c+5^d\). Both use \(c\equiv0\bmod8\) and \(\log_X5^d\in[\theta/12,\theta/6]\). The first uses \(d\equiv8\bmod216\) and \(\log_X3^c\in[\theta/4,\theta/3]\), the second \(d\equiv80\bmod216\) and \(\log_X3^c\in[\theta/2,2\theta/3]\). The labels are distinct for large \(X\), by the gap between consecutive allowed \(3^c\) and the separation of the height bands. [Native rectangles, #1819](https://github.com/Samsen879/a303656/pull/1819/files)

Put \(W(n)=\sum_{s\in\mathcal S\cup\mathcal T}b_2(n-s)\), and use the literal uniform average on \(I_r\). There are constants \(C,c>0\), depending only on \(A,\theta\), such that for all sufficiently large \(X\),
\[
 \boxed{\ \big(\mathbb E W^j\big)^{1/j}\le Cj^{5/2}L^{3/2}
       \qquad(1\le j\le L^{1/4},\ j\in\mathbb Z).\ }
 \tag{1}
\]
Consequently,
\[
 \boxed{\ \Pr_{I_r}\{W\ge uL^{3/2}\}\le C e^{-c u^{2/5}}
        \qquad(u\ge1).\ }
 \tag{2}
\]
The estimates also hold for any subfamily of the labels. The proof uses fixed-progression Mertens estimates and the finite Selberg upper sieve. It does not require the pair lower bound in #1819. [Williams, Mertens’ theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8) · [Selberg upper sieve, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

## Proof

The key is to omit selected primes from the **upper sieve** before summing over the square divisors. This buys two uniform estimates. The Euler product for square-divisor assignments remains bounded as \(j\) grows, and the remaining shared-exponent collision product has bounded average.

**1. The retained primes.** Write \(\ell=\log L\). Choose sufficiently large absolute constants \(D,D_1,C_1\), and put
\[
 P=e^{Dj^2},\qquad Z=e^{\ell/(D_1j^2)},\qquad B=L^2,\qquad
 R=X^{1/100},\qquad z=R^{1/(C_1j)}.
\]
Sieve only inert primes in \((P,Z]\cup(\max(P,B),z]\), with the first interval empty when \(P\ge Z\). Take \(X\) large enough that \(P>2j+3\) and \(z>\max(P,B)\) throughout the stated range. Mertens gives, for the retained set \(\mathcal P_j\),
\[
 \exp\!\left(\sum_{p\in\mathcal P_j}\frac1p\right)
 \gg \left(\frac{L}{j^5}\right)^{1/2}. \tag{3}
\]
When \(P<Z\), the logarithmic factors omitted below \(B\) multiply to \((\log P)(\log B)/\log Z=2DD_1j^4\). When \(P\ge Z\), \(\log\max(P,B)\ll j^4\). The remaining factor \(j\) in (3) comes from \(\log z\asymp L/j\).

**2. Shared-exponent collisions.** For \(k\le j\) distinct labels let \(\nu_p\) be the number of distinct residues among them modulo \(p\). Then \(k-\nu_p\le\sum_{i<i'}1_{p\mid s_i-s_{i'}}\). For any nonzero native difference \(h\), the sum of \(1/p\) over its prime divisors above \(B\) is at most \(L/(B\log B)\), since \(|h|\le X\). Hence the aggregate contribution of the upper retained interval to
\[
 \mathcal C=\exp\!\left(2\sum_{p\in\mathcal P_j}\frac{k-\nu_p}{p}\right)
\]
is bounded pointwise.

Here is the uniform check for the lower retained interval. Set \(a=3^8\), and choose an absolute \(C_0\) large enough that the \(\binom{k}{2}\)-th power of each pair factor is bounded by
\[
 F(h)=\prod_{\substack{P<p\le Z\\p\mid h}}(1+C_0j^2/p).
\]
This follows from \(e^t\le1+2t\) for \(0\le t\le1\), since \(p>P\). In the positive divisor expansion of \(F(h)\), the normalized mean log divisor is bounded by
\[
 C_0j^2\sum_{p\le Z}\frac{\log p}{p}\ll j^2\log Z.
\]
Choosing \(D_1\) large retains at least half the weight on \(e\le L^{1/2}\) by Markov. For fixed other exponents, \(e\mid s-t\) specifies at most one class of \(c/8\bmod\operatorname{ord}_e(a)\). Its normalized count over the original index intervals is therefore \(O_\theta(1/\operatorname{ord}_e(a)+1/L)\).

Both terms are summable uniformly here. For the order term, group \(e\) by \(\operatorname{ord}_e(a)\in[M,2M)\) with \(M\) dyadic. All possible primes of \(e\) divide \(\prod_{m\le2M}(a^m-1)\), whose logarithm is \(O(M^2)\).

- If \(M\le P^{1/4}\), the reciprocal sum of these primes above \(P\) is \(O(P^{-1/2}/\log P)\).
- If \(M>P^{1/4}\), split at \(M^4\). Mertens bounds the reciprocal sum up to \(M^4\) by \(\log(4\log M/\log P)+O(1)\). The part above \(M^4\) is \(O(1)\) by the product-size bound. Multiplication by \(C_0j^2\) gives at most \((\log M)/2\) for \(D\) sufficiently large, since \(\log P=Dj^2\).

The corresponding shell Euler products are \(O(1)\) and \(O(M^{1/2})\). Dividing by \(M\) and summing the dyadic shells gives a uniform constant. For the \(1/L\) term, the interval \(P<p\le Z\) can be active only when \(j^2\ll \sqrt{\ell}\). Its entire Euler product is \(\exp(O(j^2\log(2\ell)))=\exp(o(\ell))\), so the endpoint term is \(o(1)\).

Thus \(F(h)\), set to zero at \(h=0\), has bounded average over native pairs. Hölder over the \(\binom{k}{2}\) edges gives a uniform bound on the averaged \(\mathcal C\) over ordered distinct \(k\)-tuples, normalized by the total number of ordered tuples with repetition. The case \(k=1\) requires no collision estimate.

**3. Actual square divisors and both endpoints.** For a true hit \(n-s_i\), let \(d_i\) be the part of its inert square root supported on primes \(p>P\). Thus \(d_i^2\mid n-s_i\). If a retained prime divides \((n-s_i)/d_i^2\), the definition of \(d_i\) would be violated.

First take \(d_i\le X^{1/(100j)}\) and write \(v=\operatorname{lcm}(d_1,\ldots,d_k)\). The original congruences give an empty set or a single progression of modulus \(216v^2\). On that progression ignore retained primes dividing \(v\), and apply the Selberg square weights of support \(R\) to the actual interval. The resulting count is at most
\[
 C\,\frac{Y}{v^2}
     \left(\frac{Cj^{5/2}}{\sqrt L}\right)^k
     \mathcal C\, \exp\!\left(2k\sum_{p\mid v}\frac1p\right)
       +R^4. \tag{4}
\]
To verify the denominator in this bound, the local Selberg weight is \(\nu_p/(p-\nu_p)\) for \(p\nmid v\). Its Euler product has mean log divisor at most \(k\sum_{p\le z}(\log p)/p\ll k\log z\); choosing \(C_1\) large retains at least half its weight below \(R\). The full product is bounded below using (3), with losses at most \(\mathcal C\) and the stated factor for \(p\mid v\). For the error, the square weights have absolute value at most one. Each pair of divisors \(e,f\le R\) gives at most \(k^{\omega([e,f])}\le[e,f]\le R^2\) residue classes, each with endpoint error at most one. There are at most \(R^2\) pairs.

The square-divisor Euler product is bounded uniformly. At prime \(p>P\) and exponent \(b\ge1\), the number of possible assignments of the \(k\) exponents is at most \((b+1)^k\le2^{bk}\). Thus
\[
 \sum_{\substack{v:\ p\mid v\Rightarrow p>P}}
 \frac{\tau(v)^k}{v^{3/2}}\exp\!\left(2k\sum_{p\mid v}\frac1p\right)
 \ll 1.
\]
Indeed, its local nonconstant term is \(O(2^j/p^{3/2})\), and the sum of these terms is \(O(2^jP^{-1/2})\). This pays the \(v^{-2}\) sum in (4), including an \(O(H^{-1/2})\) factor on any marked branch with some \(d_i>H\).

The large-square cutoff is also uniform for the **full** inert square root. For any label, counting square multiples with \(d>X^{1/(100j)}\) gives
\[
 O(YX^{-1/(100j)}+\sqrt X)
\]
possible targets in the physical window. There are \(N=O_\theta(L^2)\) labels. Even charging the maximum \(N^j\) on every target in the union of these events costs \(O(e^{-cL/j})\) after normalization, since \(j^2\log L=o(L)\) in the range of (1). For the small-square branches there are at most \(X^{k/(100j)}\le X^{1/100}\) divisor assignments per tuple. The normalized sum of all \(R^4\) errors is therefore \(O(X^{-c})\). These estimates keep the hard endpoints and include the cutoff error before growing \(j\).

**4. Moment and tail.** Summing (4) over distinct tuples gives, simultaneously for \(1\le k\le j\),
\[
 \mathbb E(W)_k\le (Cj^{5/2}L^{3/2})^k+O(e^{-cL/j}),
\]
where \((W)_k\) is the falling factorial. The identity \(W^j=\sum_k S(j,k)(W)_k\) and \(S(j,k)\le\binom jk j^{j-k}\) give (1). The error remains negligible after summing those coefficients. In Markov’s inequality choose \(j=\lfloor (u/(eC))^{2/5}\rfloor\) when this is at least one. Every nonempty event has \(u\ll_\theta\sqrt L\) by the total number of labels, so this choice of \(j\) is within range. Enlarging the leading constant for small \(u\) gives (2).

The moment growth here is an upper estimate, with no matching lower bound. The \(H^{-1/2}\) marked estimate applies to the part of the inert square root supported above \(P\). For the full square root, the uniform estimate used here is the absolute cutoff error at \(X^{1/(100j)}\).

## Exact replay

The first control distinguishes a common root modulo \(7^2\) from a collision modulo \(23\) that cannot support a common square-divisor branch. Both use literal cross-phase labels. The second checks factorial moments against actual Boolean hits in a finite physical window. I verified the exact outputs shown in the assertions.

Run `python3 -I -B check.py`. Finite exact controls passed, and the analytic proof remains queued for independent verification. Method continuation of #1917, not an application of a fixed-j bound at varying j.
