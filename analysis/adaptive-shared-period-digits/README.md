**The bound improves at the same \(5/3\) exponent.** Let \(L=\log X\), \(\ell=\log L\), and let \(M_*(H)\) be the least deterministic local CRT certificate modulus for the actual shift \(H=3^c+5^d\). For absolute constants \(C>0\) and \(\alpha>0\), all but a vanishing fraction of the distinct shifts \(H\le X\) satisfy
\[
\boxed{\displaystyle M_*(H)>L^{5/3}\exp\!\bigl(-C\ell^{1-\alpha}\bigr).}
\]
This improves the previous loss \(\exp(-C\ell/\log\ell)\). It comes from exposing only the digits needed for each rejection and sharing small factors of the Euler periods. The proof reaches \(\xi=1-\ell^{-\alpha}\). The exact critical value \(\xi=1\) remains open here.

## Stopped exposure with a shared period

As before, an optimum modulus has form \(M=2^a m^2\), with \(m\) inert-supported. Expose all rows at primes \(\le Z\) in full. For a prime \(p>Z\), let \(2i_p\) be its currently exposed depth, initially zero. Take
\[
K=\prod_{3\le q\le y,\ q\ {\rm prime}}q,\qquad
G_p=\gcd(p-1,K),\qquad
V=\prod_{i_p>0}\frac{p^{i_p}}{\sqrt{G_p}}.
\]
The factor \(G_p\) is charged **once per prime**, including when a later step returns to that prime.

Here is the compression bound for a partial class that admits some actual shift. Put \(D_0=\operatorname{lcm}(2,K,\{p-1:p\text{ is a small odd row}\})\). The common period
\[
D=\operatorname{lcm}\bigl(D_0,\{\varphi(p^{2i_p}):i_p>0\}\bigr)
\]
satisfies \(D\le D_0V^2\). Indeed, adjoining each \(\varphi(p^{2i_p})\) to a multiple of \(D_0\) costs a factor at most \(\varphi(p^{2i_p})/G_p\).

For a small prime \(q\), write \(s_q^0=v_q(5^{D_0}-1)\) and \(s_q=v_q(5^D-1)\). Lifting gives \(s_q=s_q^0+v_q(D/D_0)\). The Euler period of the small-prime part \(\prod_{q\ne3}q^{s_q}\) therefore divides a fixed small-support constant times \(D\). Reduce the 3-exponent using this period and the transient at 3, and reduce the 5-exponent modulo \(D\). This preserves the exposed large-prime residues and the small digits through \(s_q\). Varying the 5-exponent by \(Dt\) supplies the two repair digits at each small prime. At odd inert primes they decide an even valuation or leave a legal zero at the available depth. At 2 they decide the odd part modulo 4. CRT on the repair digits gives an admitted label bounded by
\[
\exp(C_ZV^2),\qquad \log C_Z=O(Z^2),\quad y\le Z.
\]
The constant follows from \(\log D_0=O(Z\log Z)\), the bound \(s_q^0\log q\le(q-1)\log5+v_q(D_0)\log q\) at odd primes, and the two-digit repair.

Fix a cutoff \(X_0\) and put \(Q=(\log X_0/(2C_Z))^{1/2}\). While \(V<Q\), a successful class with first shift \(H\ge X_0\) has an earlier label passing all exposed digits. Choose the first such label. Some prime rejects it using further digits. If that rejection has valuation \(2(i_p+r)-1\), expose exactly the next \(2r\) digits, with \(r\ge1\). Continue until \(V\ge Q\).

For a **fixed ordered history of actions \((p,r)\)**, conditional on all exposed digits, a successful next action has probability at most
\[
\frac{p-1}{p^{2r}}.
\]
If the known prefix differs from the chosen label, that action is impossible. Otherwise the next \(2r-1\) digits must agree and the last must differ. These are fresh uniform digits even when the prime has appeared before. The bound applies before conditioning on eventual certificate success.

## Summing the histories

For a history that has crossed, the final exposed root \(v=\prod_p p^{i_p}\) divides \(m\). Summing over roots \(m\le Y=(B/2^a)^{1/2}\) costs at most \(Y/v\). With \(m^2\le Y^2\), the count for that history is at most \(2^aY^3\) times its rejection probability divided by \(v\).

Tilt by \(V^\xi\) and extract \(Q^{-\xi}\). At an action \((p,r)\), the remaining weight is
\[
(p-1)p^{-(3-\xi)r}
\begin{cases}
G_p^{-\xi/2},&\text{first use of }p,\\
1,&\text{return to }p.
\end{cases}
\]
At any state before crossing, \(\sum_{i_p>0}\log p\le2\log Q\le\ell\).

Take \(Z=\lfloor\ell^{1/3}\rfloor\). The total weight of return actions, summed over all increments \(r\), is at most \(\sum_{i_p>0}1/p\). The contribution from \(Z<p\le\ell\) is at most \(\tfrac12\log3+o(1)\) by partial summation of the prime-counting asymptotic in the inert class. Above \(\ell\), the marked log budget bounds the contribution by \(1/\log\ell\). Thus return actions cost at most \(0.6\) for sufficiently large \(X\). [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

For first-use actions set \(y=Z^{1/20}\), \(\delta=1-\xi\), and \(\xi\ge1/2\). Their total weight is bounded by
\[
\sum_{p>Z}p^{-1-\delta}G_p^{-1/4}.
\]
The shifted-prime estimate needed here is
\[
\sum_{x<p\le2x}G_p^{-1/4}\ll
\frac{x}{\log x\,\log y}\qquad(x\ge y^{20}).
\]

**Proof of the weighted estimate.** The part \(G_p>x^{1/20}\) follows from Chebyshev and the weight \(x^{-1/80}\). For \(d=G_p\le x^{1/20}\), sieve integers \(1+dn\) with \(n\le2x/d\). For every prime \(q\nmid d\), exclude the residue making \(1+dn\) divisible by \(q\). For odd \(q\le y\), \(q\nmid d\), also exclude \(n\equiv0\bmod q\). These are two distinct residues. Use sieve weight support through \(z=x^{1/16}\), with sieving primes through \(w=x^\kappa\) for a sufficiently small fixed \(\kappa>0\).

For completeness, if \(f(q)=\nu(q)/q\) is the forbidden density and \(h(q)=1/f(q)-1\), the Selberg main quadratic form is
\[
\sum_j h(j)\left(\sum_{m:j\mid m}f(m)\lambda_m\right)^2
\]
on squarefree products of sieving primes, with \(f,h\) extended multiplicatively. Set the inner sums to \(\mu(j)/(h(j)G(z))\), where \(G(z)=\sum_{j\le z}1/h(j)\). Möbius inversion gives \(\lambda_1=1\), \(|\lambda_m|\le m\), and main term \(1/G(z)\). The interval remainder is \(O(z^6)\), by bounding each CRT residue-count error by \(\nu([m,n])\le mn\).

The full Euler product for \(G\) loses at most half its mass when restricted to products at most \(z\). Under its normalized weights, the expected log product is \(\sum_{q\le w} f(q)\log q=O(\log w)\), at most \(\tfrac12\log z\) for the chosen \(\kappa\). The one-residue product contributes \(\gg\log w\), and the extra odd-prime product contributes \(\gg\log\min(w,y)\). Removing primes dividing \(d\) costs at most two factors \(d/\varphi(d)\). Hence the count at \(d\) is
\[
\ll \frac{x}{d\log x\log y}\left(\frac d{\varphi(d)}\right)^2+x^{3/8}.
\]
Multiplying by \(d^{-1/4}\) and summing over squarefree \(d\) proves the estimate, since \(\sum_d d^{-5/4}(d/\varphi(d))^2\) converges on squarefree \(d\).

Dyadic summation now bounds the first-use mass by
\[
\ll\frac{1+\log^+(1/(\delta\log Z))}{\log y}.
\]
Choose \(\delta=\ell^{-\alpha}\) for a sufficiently small fixed \(\alpha>0\). Since \(\log y\sim(\log\ell)/60\), this mass is at most \(0.2\) for sufficiently large \(X\). Thus the sum of weights of all stopped histories is bounded by a geometric series with ratio \(0.8\). This retains the order of exposure and avoids an unordered-independence assumption.

Summing \(2^aY^3=B^{3/2}2^{-a/2}\) gives a count of at most \(O(B^{3/2}Q^{-\xi})\) certifiable endpoints above \(X_0\). With \(X_0=\exp(L/\ell)\), the compression constant satisfies \(\log C_Z=O(\ell^{2/3})\), and
\[
Q^{-\xi}\le L^{-1/2}\exp\!\bigl(O(\ell^{1-\alpha})\bigr)
\]
after choosing \(\alpha<1/3\). The claimed modulus threshold makes the count \(o(L^2)\). There are only \(O(L^2/\ell^2)\) earlier labels below \(X_0\), and \(\Theta(L^2)\) distinct labels through \(X\).

## Exact native control

At \(H=32\), pin \(n\equiv0\bmod32\) and \(n\equiv0\bmod9\). The first admitted shifts are \(14,28,32\). The row \(28\bmod49\) rejects 14 while keeping 28, then \(371\bmod2401\) rejects 28. This gives the true first-shift target
\[
52057553184=32+5456^2+228096^2.
\]

Conditional on the exposed prefix \(28\bmod49\), the literal probabilities of a new rejection of 28 at depths four and six are \(6/49\) and \(6/2401\). The same prime is used again, with only its new digits charged. There is also an exact check on the period discount. With \(D_0=6\) and \(K=3\), the periods at the two exposures are 42 and 2058. The latter satisfies \(2058\cdot3\le6\cdot7^4\), while \(2058\cdot3^2>6\cdot7^4\). Charging the same \(G_7\) discount twice would invalidate the compression bound.

The result concerns certificate modulus. It gives no witness-height bound or prescribed-target exclusion.



## Replay

Run `python digits104.py` for the exact finite controls. The asymptotic modulus estimate is proved above.
