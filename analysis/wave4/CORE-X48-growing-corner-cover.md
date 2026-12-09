# CORE-X48 — A semiprime corner with a growing exterior cover

Fix \(0<\beta<1\) and \(\epsilon>0\). There are infinitely many actual targets \(n\equiv3\pmod{12}\) with the following properties.

- Exactly one legal row has residual in \([0,\lfloor n^\beta\rfloor]\). Its residual is \(5pq\asymp n^\beta\), where \(p<q\) are primes congruent to \(7\bmod12\) and \(q/p<1+\epsilon\).
- Except for a fraction \(O((\log\log\log n)^{-1/3})\) of the entire legal menu, every row has an inert prime \(\ell=O(\log\log n)\) of valuation exactly one.
- The short exterior axes and the periodic class in #3875 can be covered at the same targets. Either corner prime divides at most \(O_\beta(\log n)\) legal residuals in total.

The absolute number of exceptional rows in the second claim can still grow. The result leaves full-menu completeness open.

## Physical menu

Use the physical interval of [#3875](https://github.com/Samsen879/a303656/pull/3875). Irrational rotation gives unbounded even \(c\) with \(T=3^c\) and \(T/3<5^k<T/2\). Choose \(5^d\) to be the least power of 25 above \(2(2T)^\beta\). Put \(S=T+5^d\), and allow \(1\le r\le T^\beta\) in \(n=S+r\). Then \(n/T\to1\) uniformly. The menu throughout this interval is the rectangle \(E=\{0,\dots,c-1\}\times\{0,\dots,k\}\) together with \((c,j)\) for \(0\le j\le d\). Indeed, larger exponents than \(c\) or \(k\) give a power exceeding \(n\), the rectangle has residuals greater than \(T/6\), and on the last segment every row before \(j=d\) has residual at least \(r+4\cdot5^d/5>n^\beta\). The later rows at \(c\) have negative residual. Hence there is no zero residual anywhere. The segment has \(O(\log T)\) rows, whereas \(|E|\asymp(\log T)^2\).

## Select the exterior classes before choosing either factor

Let \(Y=\lfloor\log\log T\rfloor\), \(B=\exp((\log Y)^{1/3})\), and let \(P\) consist of the inert primes in \((B,Y]\). Independently at each \(\ell\in P\) choose a uniform unit residue \(r_\ell\bmod\ell^2\). For a rectangle row \((i,j)\) set \(\Delta=S-3^i-5^j\). If \(\ell\nmid\Delta\), exactly \(\ell-1\) of the \(\ell(\ell-1)\) units give valuation one for \(r+\Delta\). If \(\ell\mid\Delta\), there are none. Distinguishing these cases is necessary because both corner factors will occupy reduced residue classes.

Write \(G=\prod_{\ell\in P}(1-1/\ell)\). The escape probability for the row is at most
\[
G+\sum_{\ell\in P:\,\ell\mid\Delta}1/\ell.
\]
This follows by replacing the factors \(1-1/\ell\) by 1 one at a time and bounding each product increment by \(1/\ell\).

At fixed \(j\), the equation \(3^i\equiv S-5^j\pmod\ell\) has no solutions or one residue class modulo \(\operatorname{ord}_\ell(3)\). Since \(3^{\operatorname{ord}_\ell(3)}-1\ge\ell\), the fraction of the rectangle where \(\ell\mid\Delta\) is at most \(\log3/\log(\ell+1)+1/c\). Thus the average escape probability is at most
\[
G+O\!\left(\frac1{\log B}+\frac{\log\log Y}{c}\right).
\]
Here partial summation with the prime counting bound gives \(\sum_{\ell>B}1/(\ell\log\ell)=O(1/\log B)\). The prime number theorem in the fixed progression \(3\bmod4\) gives \(G\ll(\log B/\log Y)^{1/2}\), by partial summation (the error is bounded uniformly in \(B,Y\)). The stated choice of \(B\) balances the two terms at \(O((\log Y)^{-1/3})\). Averaging over the independent unit classes proves there is one tuple of classes with this many or fewer escaping rows. Conditional expectations would also allow deterministic selection of that tuple.

To retain the axis witnesses, take \(L=\lfloor Y/\log Y\rfloor\). Use a disjoint pool of inert primes in \((Y,CY]\), with fixed \(C\) large enough that the pool has at least \(4L\) primes for large \(Y\), by the prime number theorem in the fixed progression. For the \(2L\) rows \((c-h,d),(c,d-h)\), \(1\le h\le L\), the displacement is \(3^{c-h}(3^h-1)\) or \(5^{d-h}(5^h-1)\). At most \(L\log5/\log Y=o(L)\) pool primes divide any one displacement. Greedily assign distinct primes, specifying the unit class \(r\equiv\ell-\Delta\bmod\ell^2\) for each. Include the class \(r\equiv7-(T-3^{c-1})\bmod49\) to retain the #3875 periodic class. It is a unit, and the common exponent period modulo 49 is a divisor of 42. Since \(n/T\to1\), \(L\) eventually exceeds the axis length \(K\) in #3875.

## Lift the whole tuple at the same height

Let \(M_0\) be 49 times the product of all prime squares used above and let \(M=12M_0\). The prime counting bounds give \(\log M=O(Y)\), including the axis pool, and thus \(M\le(\log T)^A\) for a fixed \(A\). Let \(R\) be the resulting unit CRT class modulo \(M_0\). Put \(x=T^{\beta/2}/5\) and fix \(0<\eta<\min(\epsilon,1/2)\). For each prime \(p\equiv7\bmod12\) in \((x,(1+\eta/3)x)\), specify
\[
q\equiv7\pmod{12},\qquad q\equiv (5p)^{-1}R\pmod{M_0}.
\]
Here \(p>CY\) for large \(T\), so inverses exist. Uniform Siegel–Walfisz in the reduced class supplies \(\gg_\eta x/(\varphi(M)\log x)\) primes \(q\) in \(((1+2\eta/3)x,(1+\eta)x)\). The polylogarithmic modulus and the fixed interval lengths allow a log-power error smaller than the main term. Consequently the construction yields \(\gg_\eta x^2/(\varphi(M)(\log x)^2)\) distinct targets per physical interval, by unique factorization and the disjoint prime intervals.

For each pair, \(r=5pq\) realizes the entire tuple of exterior classes, \(T^\beta/5<r<T^\beta\), and \(q/p<1+\epsilon\). Also \(S\equiv10\bmod12\) and \(5pq\equiv5\bmod12\). Both corner primes occur to valuation one there. Adding the last segment to the escape count costs at most \(O(1/\log T)\) in the exceptional fraction, even if its axis witnesses are ignored.

## How much can the corner factors witness directly?

For \(s=p\) or \(q\), divisibility of a legal residual by \(s\) requires \(3^i+5^j\equiv S\pmod s\). For each physical \(j\) the number of hits in \(0\le i\le c\) is at most \(1+c/\operatorname{ord}_s(3)\). Since \(s\asymp T^{\beta/2}\), the order bound above makes this \(O_\beta(1)\), uniformly in the chosen semiprime. Summing over \(j\le k\) gives \(O_\beta(\log T)\) hits per factor, including any hits off both axes and without assuming valuation one at those hits. In particular, adjusting the two large factors to divide both-base displacements directly can cover only a vanishing fraction. Their product can instead encode a growing family of small-prime congruences for the physical rectangle.
