A fixed positive-area rectangle of the **actual signed long-product expansion** now has a physical asymptotic. Every product in the rectangle exceeds \(X^{1.002}\). The signed contribution is positive and of main order \(Y/(W\log X)\) on a native cell where the determinant gcd is \(1\). The proof uses published Bettin–Chandee and Selberg–Delange inputs. It does not use Pascadi’s preprint.

### The covered rectangle

Take
\[
 \mathcal R=(0.430,0.431]\times(0.572,0.573],
 \qquad (\log_X u,\log_X v)\in\mathcal R .
\]
It has area \(10^{-6}\), and \(X^{1.002}<uv\le X^{1.004}\) throughout. The maximum published fraction-bound exponent on this rectangle is exactly \(19933/20000=0.99665\). Tiling by truncated dyadic rectangles and summing the preceding physical discrepancy bound gives an aggregate error \(O(X^{0.998})\), including absolute summation across determinant-gcd chambers. The strict exponent margin absorbs the \(O((\log X)^2)\) tiles. [Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1](https://arxiv.org/pdf/1502.00769)

Use \(N\equiv a\bmod W\), a physical interval \((X,X+Y]\) with \(X/\log^C X\le Y\le X\), and distinct native shifts \(s<t\) below the previous sub-square-root bound. On the exact chamber \(g=\gcd(N-s,t-s)\), put \(z=(N-s)/g\), \(\delta=(t-s)/g\), and \(w=W/(W,g)\). A compatible cell fixes \(z\equiv\rho\bmod w\). Call it live when \((\rho,\gcd(w,\delta))=1\), and set
\[
 L_g=\prod_{\substack{p\mid\delta\\p\nmid w}}(1-1/p),\qquad M=w\delta .
\]
Nonlive or incompatible cells contribute zero. In a live chamber the exact pairwise CRT main term, after the determinant filter \((z,\delta)=1\), is
\[
 \frac{Y L_g}{g w u v},
 \qquad (uv,M)=1,\quad (u,v)=1.
\]
Indeed, the primes of \(\delta\) already in \(w\) are settled by the cell, and each remaining prime removes one residue from the compatible progression modulo \(wuv\). The physical error estimate retains the literal Möbius expansion of this determinant filter and both open-left, closed-right endpoints.

### Signed mass with the growing exclusions retained

Write \(L=\log X\) and define
\[
 A_M=\prod_{\substack{p\mid M\\p\equiv3\ (4)}}(1-1/p)^{-1},
 \qquad
 P_M=\prod_{\substack{p\nmid M\\p\equiv3\ (4)}}
             \left(1-\frac1{(p-1)^2}\right).
\]
Let \(c_->0\) be the leading constant in \(\sum_{n\le x}\mu_-(n)/n\sim c_-/\sqrt{\log x}\). For a fixed exponent rectangle \(\mathcal R=(a_0,a_1]\times(b_0,b_1]\), write
\[
 J_{\mathcal R}
 =(a_0^{-1/2}-a_1^{-1/2})(b_0^{-1/2}-b_1^{-1/2}).
\]
The **signed** CRT contribution on a live chamber is
\[
 \boxed{\displaystyle
 (1+o(1))\,
 \frac{Y L_g}{g w L}\,c_-^2 A_M^2 P_M J_{\mathcal R}.}
\]
The \(o(1)\) is uniform over the native determinants and polylogarithmic physical cells in scope. For the covered rectangle, the physical signed contribution equals this CRT contribution plus the chamber discrepancy above. In particular, the formula is a physical asymptotic on live \(g\le X^{1/1000}\). If the chambers are summed with the true \(B(g)\) norm gate, the same aggregate asymptotic holds whenever such a live chamber with \(B(g)=1\) is present. All leading chamber terms are positive.

Here is the uniformity argument. Selberg–Delange and partial summation give the unrestricted signed harmonic prefix \(c_-/\sqrt{\log x}+O((\log x)^{-3/2})\). Its convergent infinite sum is zero, by the Euler product at \(1^+\). Removing the inert primes of \(M\) convolves this prefix with the indicator of integers supported on those primes, weighted by their reciprocals. The multiplier weights sum to \(A_M\). Their normalized logarithmic first moment is
\[
 \sum_{\substack{p\mid M\\p\equiv3\ (4)}}\frac{\log p}{p-1}
 =O((\log\log X)^2)
 \quad\text{for }M\le X^{O(1)}.
\]
Split the multiplier at \(\sqrt x\). Below it, partial summation gives the uniform prefix \(c_-A_M/\sqrt{\log x}\) with relative error \(O((\log\log X)^2/L)\) for \(x\ge X^c\), \(c>0\) fixed. Above it, Rankin’s bound gives a power-small tail using \(\prod_{p\mid M}(1-p^{-1/2})^{-1}\ll_\varepsilon M^\varepsilon\). [Granville–Koukoulopoulos, *Beyond the LSD method for the partial sums of multiplicative functions*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

Next insert \(\sum_{k\mid(u,v)}\mu(k)\) for the exact divisor gcd. For \(k\le L^6\), extract \(k\) from both moduli and apply the uniform prefix differences with exclusions \(Mk\). The signs from the two extracted inert squarefree factors cancel. Each prime in \(k\) contributes the factor \((1-1/p)^{-2}/p^2\) before its Möbius sign, giving \(P_M\). For \(k>L^6\), the trivial harmonic bound gives a total tail \(O(L^2\sum_{k>L^6}k^{-2})=O(L^{-4})\). This step uses exact gcd inversion on the CRT ledger.

### Native control and remaining range

For \(W=695533608,\ a=644012603\), take \(s=3^{10}+5^8\) and \(t=3^{12}+5^8\). I checked \(t-s=2^3 3^{10}\), and \(a-s\) is a unit at both primes. Thus every physical point has \(g=1\), \(L_g=1\), and the rectangle contributes the stated positive constant times \(Y/(W\log X)\). Since the primitive remainders are coprime, each divisor \(r=uv\) in this block has a unique allocation to the two actual remainders. The formula applies to the literal \(d=e=1\) component of the inert square-root expansion.

There is still an omitted main-order signed CRT block. For example, \((0.370,0.371]\times(0.640,0.641]\) has \(uv>X^{1.01}\), and the same CRT formula gives a positive term of order \(Y/(W\log X)\) on this cell. Its published fraction exponent exceeds one everywhere. The physical signed error there remains undetermined. The covered rectangle therefore supplies a genuine piece of the long-product estimate, while the full Boolean pair bound remains open.

In a general chamber the assertion is only for the terms with `(uv,M)=1`, as in [#2143](https://github.com/Samsen879/a303656/pull/2143). This restriction is automatic in the stated fixed native control: both `gcd(a-s,W)` and `gcd(a-t,W)` are 1. The checker verifies the native cell and the rational exponent margins; the signed asymptotic itself is analytical. Run `python3 verify.py`.

### Two explicit uniformity details

The physical endpoint estimate uses `Y <= X` (or `Y << X` with fixed constant). In coprimality inversion, normalize extraction at `k` by `A_M^2`. The weights `k^(-2)(A_{Mk}/A_M)^2` are uniformly summable over inert squarefree `k` coprime to `M`, by their convergent product with factors `1+(p-1)^(-2)`. Thus the normalized relative harmonic errors can be summed before extending the signed leading term to `P_M`; the direct tail beyond `(log X)^6` is `O((log X)^(-4))`. For the tiled physical estimate use the raw exponent `0.9979` and then absorb the logarithms into the stated `0.998`.
