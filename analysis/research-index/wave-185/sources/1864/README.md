# Transfer true two-square native moments with inert prime powers

Extends conductor uniformity to the genuine two-square indicator via inert-square decomposition and primitive Ramanujan harmonics. In four actual cells, the mixed conductor 11²·23 certifies a strictly positive omitted component of squarefree-only projection. Does not establish the centered signed pair remainder or global rate. Root exact fixtures passed; analytic audit queued.

The conductor transfer extends from \(\kappa\) to the **true two-square indicator \(b_2\)**, with all inert prime powers retained. On the original \(71/179\bmod216\) cells and their \(n\equiv0\bmod7\) refinements, the mixed moment and proxy Gram transfer uniformly through
\[
 D\le \sqrt T\,(\log X)^{3/4-\varepsilon}.
\]
Moreover, a squarefree-only projection leaves a strictly positive main-order component of the actual \(b_2\) residual. The single mixed conductor \(11^2\cdot23\) certifies it. This result concerns the covariance proxy and leaves the original near-square-root Selberg cutoff, its \(\pi/2\) comparison, and the exception bound unchanged.

### True Boolean transfer

Use the [original native rectangles](https://github.com/Samsen879/a303656/pull/1819), their label multiplicities and denominators \(N_i\). Write \(L=\log X\) and \(T=|C\cap(x,x+Y]|\), with the physical window in \([X/2,X]\) and \(Y\ge X/L^A\). The proof applies on a fixed cell of modulus \(M=216Q\), with \(Q\) supported on inert primes, to its open labels \(s\), meaning \((r-s,M)=1\). The four named cells have every label in these rectangles open. For other refinements the statement concerns the open contribution.

Define, for every inert-supported \(d\) coprime to \(M\), including prime powers,
\[
 Z_d(v)=(-1)^{\Omega(d)}\frac{c_d(v)}d,\qquad
 F^{(2)}_{i,D}(n)=\frac{b_M^{(2)}}{N_i}
       \sum_{s\ {\rm open}}\sum_{d\le D}Z_d(n-s),\qquad
 U_i^{(2)}(n)=\frac{\sqrt L}{N_i}\sum_{s\ {\rm open}} b_2(n-s).
\]
Here \(c_d\) is the Ramanujan sum, and
\[
 b_M^{(2)}=b_M^{(\kappa)}
             \prod_{\substack{p\equiv3(4)\\p\nmid M}}(1-p^{-2})^{-1}.
\]
Let \(\mathcal G^{(2)}_{ij}\) be the shared-period label average of the kernel sum \((b_M^{(2)})^2\sum_d c_d(t-s)/d^2\). For \(L^2\le D\le\sqrt T L^{3/4-\varepsilon}\), with all inner products normalized by the literal \(T\), I obtain
\[
\begin{aligned}
 \langle U_i^{(2)},F^{(2)}_{j,D}\rangle_I
 &=\mathcal G^{(2)}_{ij}+O(E_X),\\
 \langle F^{(2)}_{i,D},F^{(2)}_{j,D}\rangle_I
 &=\mathcal G^{(2)}_{ij}+O(E_X),
 \qquad E_X=\exp(-c\sqrt{\log L}).
\end{aligned}
\]
Thus the centered physical covariance is the genuine raw \(b_2\) pair moment minus \(\mathcal G^{(2)}_{ij}\), up to \(O(E_X)\). The signed raw pair remainder stays unresolved. The polylogarithmic character estimate used below gives an ineffective threshold.

**The true first moment on the head.** For the odd remainders here, use the unique inert-square decomposition
\[
 b_2(m)=\sum_{\substack{u^2\mid m\\u\ {\rm inert\text{-}supported}}}\kappa(m/u^2).
\]
Truncate at \(u\le L^B\), with \(B\) fixed and sufficiently large. For each label the omitted actual count is at most \(O(Y/L^B+\sqrt X)\), by counting multiples of each square in the literal window. For the retained terms use the polylogarithmic \(\kappa\) progression estimate at **both** divided endpoints, with modulus \(Md/(Md,u^2)\) for \(d\le L^2\). This modulus remains divisible by \(4\). On the applicable unit classes the two principal contributions are exactly the unconditioned \(\kappa\) count times \(2/\phi\) of the reduced modulus. All other characters give \(O_N(XL^{-N})\) for arbitrary fixed \(N\), by the zero-free Perron argument for \(L(z,\chi)^{1/2}L(z,\chi\chi_4)^{1/2}\) on polylogarithmic moduli. The retained scales satisfy \(\log(X/u^2)=L+O_B(\log L)\). [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

The resulting \(u^{-2}\) sum factors exactly. Relative to counting measure on residues modulo \(p^k\), the first-moment density has value \(1+1/p\) at valuations \(v<k\) that are even, zero at odd \(v<k\), and value \(1\) or \(1/p\) at the zero class according as \(k\) is even or odd. Indeed the normalized \(p\)-exponent \(j\) of the inert square root has weight \((1-p^{-2})p^{-2j}\), followed by the uniform unit cofactor. The difference between levels \(k\) and \(k-1\) is precisely \(Z_{p^k}\). In particular the true local mixed first moment against \(Z_d(n-t)\) is \(c_d(t-s)/d^2\) after removing \(b_M^{(2)}\). The relative \(O_B(\log L/L)\) height error can be summed absolutely over the head. The mean of \(|Z_{p^k}|\) against the local density is at most \(2(1+1/p)p^{-k}\); the sum of their multiplicative products up to \(L^2\) is \(O(\log L)\) by inert-prime Mertens. This yields an \(O_B((\log L)^2/L)\) error, plus the smaller square truncation and character errors.

**Prime powers in the moving tail.** Each \(Z_d\) has only primitive denominator \(d\), and its complete-period inner product with a translate is \(c_d(h)/d^2\). Expand it as
\[
 \frac{c_d(h)}{d^2}
 =\sum_{e\mid d}\frac{\mu(d/e)\mathbf1_{e\mid h}}{e(d/e)^2}.
 \tag{1}
\]
The native finite collision error is \(O_M(1/L)\) uniformly in \(e\), including prime powers. Freeing the index with the longer order gives the direct bound \(1/r_e+O(1/L)\), where \(r_e=\max(\operatorname{ord}_e3^8,\operatorname{ord}_e5^{216})\). When both periods fit, balancing the four index histograms costs relative \(O_M(r_e/L)\) times collision mass at most \(1/r_e\). When a period is longer, use the direct bound.

For the complete-period tail, the order shell \(V\le\operatorname{ord}_e3^8<2V\) forces \(e\mid\prod_{j<2V}(3^{8j}-1)\), including its full prime powers. The shell’s total divisor weight \(1/e\), even tilted by \(e^{1/\log(4V)}\), is \(O(\sqrt{\log(4V)})\). This follows by bounding each prime-power sum by the full geometric series, splitting at \((4V)^4\), and using the logarithmic size \(O(V^2)\) of the product for the upper range. The collision factor \(1/V\) and the summable half-power moment of \((d/e)^{-2}\) in (1) give a conductor tail \(O(\exp(-c\sqrt{\log Z}))\) above \(Z\).

The sum of absolute coefficients in (1) is \(d^{-1}\prod_{p\mid d}(1+1/p)\). Its cumulative sum is \(c_M\sqrt{\log U}+O_M((\log U)^{-1/2})\) by fixed Selberg–Delange. Hence the band \(\sqrt T<d\le D\) incurs only \(O_M(\log L/L^{3/2})\) finite-label energy error. On the physical progression, the large-sieve multiplier is \(O(1+D^2/T)\), giving \(O(L^{-2\varepsilon}\log L)\) squared physical norm on that band. Between \(L^2\) and \(\sqrt T\), the multiplier is bounded. The small head uses the actual finite geometric sum. [Montgomery and Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

To justify the Cauchy–Schwarz transfer against the true count, \(\|U_i^{(2)}\|_{2,I}=O(1)\) follows by applying the pair upper sieve after extracting both inert squares \(u,v\le L^B\). The compatible lattice has step \([M,u^2,v^2]\). For primes outside \(Muv\) the two quotient forms still have the exact root count \(2-\mathbf1_{p\mid h}\). Omitting primes dividing \(uv\) costs at most \(\prod_{p\mid uv}(1-2/p)^{-1}\). The resulting lattice-density factors sum absolutely:
\[
 \sum_{u,v}
   \frac{(u,v)^2}{u^2v^2}
   \prod_{p\mid uv}(1-2/p)^{-1}<\infty,
\]
because each Euler factor is \(1+O(p^{-2})\). The ordinary \(h\)-factor has bounded native average by the collision argument, and the omitted-square count is \(o(Y/L)\) per pair. Equal labels have diagonal multiplicity and use the true first-moment bound. This closes the transfer without a \(b_2\) pair asymptotic.

### A strict squarefree-projection obstruction

For \(d=2783=11^2\cdot23\), the exact shared-period energy after dividing out \((b_M^{(2)})^2\) is
\[
 \operatorname{Avg}_{s,t}\frac{c_d(t-s)}{d^2}
     =\frac{12}{203729515}
\]
for each of the two diagonal rectangle pairs and for their cross pair, on the four named cells. The complete periods use \(3^8\) and \(5^{216}\) modulo the **product**, retaining their shared exponent phases.

Let \(V_i\) be the single-conductor proxy at \(2783\). Every squarefree panel in the proved moving range has physical inner product \(o(1)\) with \(V_i\). This follows by head orthogonality and the uniform tail norm bound. Since \(\langle U_i^{(2)},V_i\rangle_I=\|V_i\|_{2,I}^2+o(1)\), the residual after any such squarefree projection has
\[
 \liminf_{X\to\infty}\|U_i^{(2)}-F^{(2)}_{i,\mathrm{sf}}\|_{2,I}^2
 \ \ge\ (b_M^{(2)})^2\,\frac{12}{203729515}.
\]
This lower bound comes from the actual Boolean mixed moment. It places no lower bound on the residual after the **full** prime-power projection.

The following standard-library replay checks the exact energy and the nonzero literal endpoint corrections on both mod-\(7\) refinements.

Run `python3 -I -B check.py` in this directory.

Executed output:

```text
[Fraction(12, 203729515), Fraction(12, 203729515), Fraction(12, 203729515)]
71 8192 619/704099
179 8192 498/704099
```
