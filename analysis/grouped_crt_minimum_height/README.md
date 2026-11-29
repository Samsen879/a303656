**Grouped CRT gives a new exact first-shift witness at \(H=22{,}186=3^8+5^6\).** Eight inert primes close the 32 lower shifts that survive a 2-adic guard. The first integer with exact minimum \(H\) in the resulting locked class is
\[
\boxed{13445475630449037062834
=6732762902^2+115758997638^2+3^8+5^6.}
\]
The grouped modulus is **73 bits**. Assigning a distinct inert prime square to each of those 32 shifts would require **at least 420 bits**, with the same 2-adic guard. This comparison is between certificate moduli.

I also obtained two general height bounds. Free second digits give a **near-linear bound in the added certificate modulus**. Fully prescribed inert prime-square digits admit an elementary \(M^{3/2+o(1)}\) bound.

### Free second digits

Suppose \(n\equiv a\bmod A\) admits the endpoint \(H\) locally. Assign every lower shift still locally possible to a group \(G_p\), using distinct inert primes \(p\nmid A\). Within \(G_p\), every shift is \(\rho_p\bmod p\), with \(\rho_p\not\equiv H\bmod p\). Let \(b_p\) count the distinct residues of \(G_p\bmod p^2\), and set
\[
P=\prod p,\qquad \eta=\sum_p b_p/p,\qquad M=AP^2.
\]
If \(\eta<1\), any integer \(B>\sum_p b_p/(1-\eta)\) gives a constructed target with exact minimum \(H\) and
\[
n-H\le AM\bigl((B-\tfrac12)^2+\tfrac14\bigr).
\]

Choose endpoint coordinates \(x_0,y_0\bmod AP\) by CRT, with \(x_0\) a unit at each new prime. This is possible because \(\rho_p-H\) is a unit norm and its coordinates can be exchanged. Use centered representatives and set \(n(t)=H+(x_0+APt)^2+y_0^2\). Modulo \(p^2\), the second digit of \(n(t)\) runs bijectively with \(t\bmod p\), since \(2x_0 AP/p\) is a unit. Exactly \(b_p\) digit classes are forbidden. Their union over all primes removes at most \(B\eta+\sum b_p<B\) values of \(0\le t<B\). A survivor gives exact valuation one at each assigned lower shift.

For \(K\) private readers chosen above \(2K\), one per surviving shift, this gives \(B=2K+1\) and \(n-H=O(AMK^2)\). The construction chooses the final second digits. Once chosen, the resulting class uniformly excludes every lower shift. The square construction supplies the endpoint on a subsequence of that class.

### Fully prescribed prime squares

Let \(M=\prod_{p\in\mathcal P}p^2\) for distinct odd inert primes, \(k=|\mathcal P|\), and \(\gcd(rA,M)=1\). For any coordinate offsets \(x_0,y_0\), there are integers \(u,v\) with
\[
(x_0+Au)^2+(y_0+Av)^2\equiv r\pmod M,\qquad
\max(|u|,|v|)\le 2^{k+1}M^{3/4}.
\]
Taking centered coordinates for an existing base modulus \(A\) gives \(n-H=O(A^2 4^k M^{3/2})=A^2M^{3/2+o(1)}\) for the constructed target, provided the prescribed congruences already exclude the lower shifts. A new prime square with zero endpoint remainder can be absorbed into the coordinate modulus by requiring both coordinates to be divisible by that prime.

Here is the elementary box estimate. Modulo \(p^2\), lift a point \((x,y)\) of the unit norm circle modulo \(p\). Its lifts form an affine line of length \(p\). At a frequency \((h_1,h_2)\) primitive modulo \(p\), the line sum vanishes unless the frequency is parallel to \((x,y)\). There are at most two such base points, so the absolute complete sum is at most \(2p\). At frequencies divisible by \(p\) in both coordinates the bound is \(2p^2\). CRT, including unit dilation and translation, gives the bound \(2^k\sqrt M\gcd(\sqrt M,h_1,h_2)\). The zero mode is \(MR\), where \(R=\prod(1+1/p)\), since the unit norm circle over \(\mathbb F_p\) has \(p+1\) points.

Use the autocorrelation of the interval \([0,B)\) as a weight on each coordinate. It is supported on centered differences of absolute value at most \(B-1\), and its Fourier coefficient is the squared modulus of the interval transform. For \(d\mid\sqrt M\), the Fourier mass at nonzero multiples of \(d\) is at most \((M/d)B\). Indeed, putting \(q=M/d\) and \(B=jq+s\), orthogonality gives total mass \(B^2+s(q-s)\), including the zero mode. Expanding the gcd via \(\sum_{d\mid g}\varphi(d)=g\), the weighted count is positive if
\[
R B^2>2^k\sqrt M\left(2B\prod_p(2-1/p)+M\prod_p(1+(p-1)/p^2)\right).
\]
For \(B\le M\), this follows from \(B>2^{k+1}M^{3/4}\). If that threshold exceeds \(M\), ordinary centered representatives suffice. This bound prescribes the full residues. The near-linear bound above uses freedom in their second digits.

### Exact fixture

For \(H=22186\), use \(n\equiv50\bmod128\) and the eight rows in the replay. They close all **66 distinct** lower shifts and give
\[
n\equiv a=3205879825934818308530
\pmod{M=5119797902257109377152}.
\]
The endpoint remainders at \(a\) and \(a+M\) contain coprime factors \(283\) and \(588743\), respectively, each \(3\bmod4\). A coprime factor of that form certifies an odd inert valuation without a primality assumption on the factor. At \(a+2M\) the displayed coordinates give the endpoint. Thus this is the first integer with **exact minimum \(H\) in the locked class**. The separate flexible-digit replay locks just the first two inert rows, has \(\eta=161610600/301163357\), and succeeds at \(t=0\) in its certified 26-step interval. These are constructions of targets in congruence classes.


### Replay

Run `python -B height91.py`. The fixture's first occurrence is within the locked class; it is not the smallest integer among arbitrary residue classes with this exact shift.
