A single modulus can certify every physically admissible exponent pair in A303656. I derived the **exact least modulus for a given residual height bound**. I also found a fixed-\(d\) counterexample to extracting bounded exponents from compatibility at every finite modulus. The exponent convention is \(a,b,c,d\ge0\), with \(a\le b\). [OEIS A303656](https://oeis.org/A303656)

## The sharp modulus-height bridge

For a positive modulus \(M\), put \(e=v_2(M)\). For each prime \(p\equiv3\bmod4\), define
\[
B_p=p^{\,2\lfloor v_p(M)/2\rfloor+1}.
\]
Let \(B_1<B_2\) be the two smallest of these values. Then the **least positive integer that is a sum of two squares modulo \(M\) but fails over the integers** is exactly
\[
\boxed{\min\!\left(B_1B_2,\;2^{\max(0,e-1)}B_1\right).}
\]

At an inert prime \(p\), an odd valuation is invisible modulo \(p^{v_p(M)}\) exactly when it is at least \(v_p(M)\). Thus \(B_p\) is the first invisible odd power. At \(2\), a number of valuation \(t\) and odd part \(3\bmod4\) passes modulo \(2^e\) exactly when \(t\ge e-1\). In that case the residue is either zero or the residue of \(2^t\). Odd units \(1\bmod4\) are local sums of two squares: use a square root of the unit or of the unit minus \(4\), according to its residue modulo \(8\).

A positive integer that fails Fermat’s two-square criterion has a nonempty set of inert primes of odd valuation. If that set has even size, its two smallest possible invisible contributions cost at least \(B_1B_2\). If it has odd size, its odd part is \(3\bmod4\), so it costs at least \(2^{\max(0,e-1)}B_1\). Both bounds are attained by their displayed integers. CRT combines the local ordinates. [Formal statement of Fermat’s two-square criterion](https://imperialcollegelondon.github.io/FLT/docs/Mathlib/NumberTheory/SumTwoSquares.html)

Consequently, for any \(n\ge2\) and **any** set of allowed exponent pairs satisfying \(3^c+5^d\le n\), choose \(M\) whose first false positive exceeds \(n-2\). Then the existence of a congruence solution modulo \(M\) with an allowed pair is equivalent to the existence of an integer solution with an allowed pair. In fact the implication holds for each pair individually.

The optimum is a finite calculation. Write
\[
A(T)=\prod_{p\equiv3\ (4)}p^{\,2\#\{j\ge0:p^{2j+1}\le T\}}.
\]
The least modulus detecting all residuals through \(X\) is the minimum of \(A(X)\) and the following candidates, one for each odd prime power \(b=p^{2j+1}\le X\) with \(p\equiv3\bmod4\):
\[
2^{\,2+\lfloor\log_2(X/b)\rfloor}\,
p^{2j}\!
\prod_{\substack{q\equiv3\ (4)\\q\ne p}}
q^{\,2\#\{i\ge0:q^{2i+1}\le\max(b,\lfloor X/b\rfloor)\}}.
\]
This fixes the first invisible power at \(b\) and imposes the two necessary thresholds on the dyadic part and every other inert prime. The separate candidate \(A(X)\) covers \(B_1>X\).

For scale, put \(Q=A(\lfloor\sqrt X\rfloor)\). For \(X\ge3\) the optimal modulus is between \(Q/X\) and \(4\sqrt X\,Q\). At most one inert prime can have an invisible power through \(\sqrt X\), so the odd part can drop at most one factor of \(Q\), of size at most \(X\). For the upper bound use \(Q\) and take \(2^{e-1}>X/(\lfloor\sqrt X\rfloor+1)\). The least moduli for \(X=76,77,100\) are respectively \(288,7056,14112\). The sharp failure at \(77\) is visible directly in \(77\equiv2^2+19^2\bmod288\), with \(77=7\cdot11\).

## Why unrestricted local exponents can escape

Take \(n=386\) and pin \(d=0\). For **every** modulus \(M=3^sM'\), with \(\gcd(3,M')=1\), choose \(c\ge s\) and \(c\equiv-2\bmod\operatorname{ord}_{M'}(3)\), treating the order as \(1\) when \(M'=1\). Modulo \(M'\),
\[
385-3^c\equiv 385-\frac19
=\left(\frac{10}{3}\right)^2+\left(\frac{58}{3}\right)^2 .
\]
Modulo \(3^s\), the residual is \(385\), a square because \(385\equiv1\bmod3\). CRT gives the ordinate pair for every \(M\).

The actual height bound permits only \(c=0,\ldots,5\). Their residuals are \(384,382,376,358,304,142\), with odd inert valuations at \(3,191,47,179,19,71\), respectively. Thus the entire pinned family fails over the integers. On the coherent inverse-power branch modulo \(2^t\), \(t\ge5\), the least exponent is \(2^{t-2}-2\), since \(3\) has order \(2^{t-2}\). The target itself is represented at a different label, \(386=6^2+18^2+3^0+5^2\).

#

Run `python3 verify.py` for independent small-modulus checks, exact optima by brute force for three reference heights, and the fixed-exponent counter-control. This proves a finite bridge only after imposing the actual height restriction; it does not produce any conclusion about unrestricted local exponent witnesses or pointwise Sun.
