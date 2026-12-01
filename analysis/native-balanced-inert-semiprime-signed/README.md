The signed estimate now covers a **balanced composite block of the actual inert Möbius coefficient**. Both variable factors can be inert primes of size \(\sqrt q\), with a sharp cutoff on each. The bound has a power saving through \(q\le X^{0.515}\). The analytic input is Bourgain–Garaev’s bilinear inverse-sum bound. Fouvry–Kowalski–Michel Theorem 1.7 alone leaves a support restriction that matters here.

### The coefficient and the physical estimate

Put \(\mu_-(u)=\mu(u)\) if every prime factor of \(u\) is \(3\bmod4\), and put \(\mu_-(u)=0\) otherwise. This is the coefficient after the inert square-root decomposition. For a positive remainder \(m\), sum \(\sum_{u\mid m/d^2}\mu_-(u)\) over inert-supported \(d\) with \(d^2\mid m\). The inner sum is one precisely when \(m/d^2\) has no inert prime factor. There is exactly one such \(d\) when all inert valuations of \(m\) are even, and none otherwise.

Use the earlier physical setup \(I=(X,X+Y]\), \(X/\log^C X\le Y\le X\), and \(n\equiv a_*\pmod W\), where \(W\) is polylogarithmic. Keep the actual distinct shifts \(s,t=3^c+5^d\) from a band with each power at most \(X^{b_1}\), \(b_1<1/2\), and write \(\Delta=t-s\). The cell may already include the two small square-root congruences and the original \(1\bmod4\) conditions.

Let \(q\) be prime with \(\sqrt X\le q\le X^{0.515}\). Take a polylogarithmic auxiliary integer \(g\), coprime to \(Wq\), and a polylogarithmic \(b\) with \((b,Wq)=1\) and \(\mu_-(b)\ne0\). Assume \((q,W)=1\). Use the unique products
\[
 u=br_1r_2,\qquad
 \sqrt q<r_1\le2\sqrt q,\quad 2\sqrt q<r_2\le3\sqrt q,
 \qquad r_1,r_2\text{ prime},\quad r_1,r_2\equiv3\pmod4 .
\]
Exclude primes dividing \(bWgq\). These exclusions are eventually vacuous, since \(b,W,g\) are polylogarithmic. Throughout the block, \(\mu_-(u)=\mu_-(b)\), including the negative sign when \(b\) is one inert prime.

Let \(N(u)\) count the physical integers in \(I\) and the cell with \(u\mid n-s\) and \(gq\mid n-t\). Write \(h=(b,g)\). If \(h\nmid\Delta\), the block has zero physical and CRT counts. Otherwise put \(B=Wg/h\) and \(\mathcal M=\sum_{r_1,r_2}Y/(Buq)\). Then
\[
 \boxed{\displaystyle
 \left|\sum_{r_1,r_2}\mu_-(u)\left(N(u)-\frac{Y}{Buq}\right)\right|
 \ll X^{-1/3000}\mathcal M .}
\]
The estimate is uniform over the admitted label pairs and cells. An optional prescribed residue of \(u\) modulo a polylogarithmic modulus can also be imposed in the proof. The same relative estimate applies when the retained block has a compatible reduced pair of prime classes with the required inert signs, by Siegel–Walfisz. The relative estimate without the optional residue uses only the fixed progression \(3\bmod4\).

### Proof

Fix the two prime classes modulo \(B\). Since \(n-s=uj\), the congruences modulo \(W\) and \(g/h\) become
\[
 j\equiv(a_*-s)u^{-1}\pmod W,\qquad
 j\equiv(\Delta/h)(u/h)^{-1}\pmod{g/h}.
\]
They fix \(j_0\bmod B\) on this class pair. Put \(j=j_0+Bk\). The physical intersection is then
\[
 k\equiv B^{-1}(\Delta/u-j_0)\pmod q,\qquad
 \frac{X-s}{Bu}-\frac{j_0}{B}<k\le
 \frac{X+Y-s}{Bu}-\frac{j_0}{B},
\]
where division in the congruence is modulo \(q\). This keeps the shared determinant constraint and the exact period \(Buq\). At every nonzero \(k\)-frequency \(\ell\bmod q\) the phase, up to a constant, is
\[
 e_q(A r_1^{-1}r_2^{-1}),\qquad
 A=\ell B^{-1}b^{-1}\Delta\ne0\bmod q .
\]
Indeed \(0<|\Delta|<q\) for sufficiently large \(X\). The two progression indicators and the inert primality indicators are separate bounded coefficients on \(r_1,r_2\). An optional residue of \(u\) can be enforced by retaining class pairs modulo the enlarged modulus. This construction uses no progression estimate for prime inverse sums.

Bourgain–Garaev Theorem 9, evaluated on two intervals of length \(\asymp\sqrt q\), bounds the bilinear sum by \(q^{15/16+o(1)}\) uniformly in \(A\). The exponent is \(1/8+3/4+1/16=15/16\) in their formula. The same bound holds for any subrectangle by zeroing the coefficients outside it. Completing a fixed \(k\)-interval costs \(O(\log q)\), with complete \(q\)-blocks contributing exactly and the zero frequency giving the rectangle main term. [Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, Theorem 9](https://arxiv.org/pdf/1211.4184)

Split each prime interval into \(J\) pieces and bracket the two moving \(k\)-endpoints by their extrema on each of the \(J^2\) subrectangles. Each endpoint changes by \(O(X/(BbqJ))\). There are \(O(q)\) candidate factor pairs, so after dividing the width error by \(q\), the total bracketing charge is \(O(X/(BbqJ))\). The completed rectangle errors give
\[
 O\!\left(\frac{X}{BbqJ}+B^2J^2q^{15/16+o(1)}\right).
\]
The positive prime-pair mass satisfies \(\mathcal M\gg Y/(Bbq\log^2 X)\). With \(J=\lceil X^{1/2000}\rceil\), the first relative error is \(X^{-1/2000}\) times polylogarithmic factors. The second has exponent at most
\[
 0.001+0.515(31/16)-1+o(1)=-0.0011875+o(1).
\]
This proves the claim. The same argument gives some fixed power saving for every fixed upper exponent strictly below \(16/31\), with a corresponding choice of \(J\).

### What Theorem 1.7 leaves open

Theorem 1.7 supplies cancellation for \(\mu(u)\) against the inverse trace function, including the additive progression reduction used in the prior turn. The coefficient here has the exact identity
\[
 \mu_-(u)=\sum_{v\mid u}\mathbf 1_{\{p\mid v\Rightarrow p=2\text{ or }p\equiv1\bmod4\}}\mu(u/v).
\]
The support in this identity cannot be supplied by the additive progression step. For example, on a split prime \(u\asymp q\) the two terms are \(-1\) at \(v=1\) and \(+1\) at \(v=u\). Every subpower truncation in \(v\) loses the cancellation at each such prime. There are \(\asymp q/\log q\) of them in a fixed dyadic interval. This is an obstruction to dropping the convolution tail on support grounds. The balanced inert block above avoids that tail by working directly with the correct coefficient. General inert-supported composites and the sum over all pair blocks remain unresolved. [Fouvry–Kowalski–Michel, *Algebraic trace functions over the primes*, Theorem 1.7](https://arxiv.org/pdf/1211.6043)

### Exact physical replay

The replay checks three actual shifts at the \(179\bmod216\) address. It includes the positive Möbius block \(b=1\), two negative blocks, and distinct shared-factor determinant zeros at \(43\) and \(67\). The small prime parameters test the exact geometry, independently of the asymptotic bound.

Run `python3 verify.py` for the exact arithmetic and physical controls.
