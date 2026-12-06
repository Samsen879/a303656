The original adaptive signed test admits a decomposition into functions of smaller periods. It works on the literal real-\(X\) window without a condition \(Q_I\le X\). The key is to expand over **primes that reject any of the sampled labels**. A polynomial moment of degree \(j\) then costs one copy of each selected prime in its auxiliary period, even when that prime rejects several of the \(j\) labels.

For the frozen 24400-cut setup, I verified the transfer for \(2^{290\,000\,000}\le X\le 2^{293\,000\,000}\). The old transfer applies from the upper endpoint. Write \(N=\lfloor2X\rfloor-\lfloor X\rfloor\), \(\mathcal A_N=N^{-1}\sum_{X<n\le2X}\), and \(V_X=ab(Y_X-H)\) with the original marked weight \(ab\). The original clipped-or-unclipped test \(g_*\) satisfies
\[
\begin{aligned}
\left|\mathcal A_N g_*^2-\mathbb E_Q g_*^2\right|
 &\le \frac{2}{3(1500^2-1)}+2^{-1400},\\
\left|\mathcal A_N(g_*V_X)-\mathbb E_Q\!\left[g_*ab(J-H)\right]\right|
 &\le \frac{2}{4503}\|V_X\|_{L^2(\mathcal A_N)}+2^{-590}.
\end{aligned}
\]
For the existing one-sided head payment, \(\mathcal A_N g_*^2\le\mathbb E_Q g_0^2+2^{-1400}\), where \(g_0\) is the original affine test. Thus the mixed transfer can be charged directly to the existing weighted raw-square bound. I did not run a new exception-cap scaler at the earlier endpoint.  · 

### Decomposition of the actual test

Let \(q_0\) contain the augmented signed history through \(Z=2^{26}\). It contains the switch \(\mathbf1_{P_Z(bD^\star)\ge0}\), the threshold, and the marked weights. Fix an address \(n_0\bmod q_0\). Normalize the original surviving exponent law at that address, retaining each label’s simultaneous residues at all primes. Let \(y(n)\) be the probability under this law that a label survives all remaining inert primes. The original affine test is
\[
g_0(n)=x(n)=1-\gamma(n_0)y(n),
\qquad
\gamma(n_0)=\frac{S_Z(n_0)}{z(n_0)}
              \prod_{p>Z,\ p\mid Q_I}(1-1/p)^{-1}.
\]
On a zero-mass address take \(\gamma=0\). In the frozen threshold \(z\ge S_Y\), with \(Y=35801\). The directed sum of \(1/(p-1)\) over the new inert primes through \(Z\) is at most \(270760259111/10^{12}\). The retained-reservoir bound adds less than \(19/1000\). Consequently \(\gamma<10/7<2\), by \(\prod(1-1/p)\ge1-\sum1/p\). Thus \(|x|\le1\). The actual switch chooses \(x\) or \(x_+\) and stays fixed as a function of \(n_0\). 

For the clipped branch, truncate the Chebyshev series for \(|x|\) at degree 1500 and use \(x_+=(x+|x|)/2\). The uniform error is at most \(1/(3\cdot1501)\). For the square use \(x_+^2=(x^2+x|x|)/2\). If
\[
a_k=\frac4\pi\frac{(-1)^{k-1}}{4k^2-1},
\]
the coefficients of \(x|x|\) at degrees \(2k+1\), \(k\ge1\), are \((a_k+a_{k+1})/2\). Their absolute tail telescopes. Keeping through degree 1499 gives square error at most \(1/[3(1500^2-1)]\). The affine branch uses its exact polynomials. After substituting \(x=1-\gamma y\), the coefficient sum is bounded using \(\|T_j(1-\gamma y)\|_1\le7^j\) from the Chebyshev recurrence. The bound \(2^{4520}\) covers the polynomial tests, including multiplication by \(ab\) in the mixed term.

For the monomial \(y^j\), draw \(j\) complete labels independently from the conditional law at \(n_0\). At a remaining prime \(p\), let \(I_p\) indicate that the target equals at least one of those label residues. For each sample list, Bonferroni gives
\[
\left|\prod_p(1-I_p)
-\sum_{|E|\le1500}(-1)^{|E|}\prod_{p\in E}I_p\right|
\le\sum_{|E|=1501}\prod_{p\in E}I_p .
\]
Averaging the same sampled lists gives an actual periodic function for each \(E\), of period dividing \(q_0\prod_{p\in E}p\). This handles repeated labels and repeated residues exactly.

### Payment at the real endpoints

Under either modular profile \(J\) or \(H\), condition on the Gaussian shift and the low address. The fresh CRT target coordinates have their local Gaussian norm distributions. At an inert prime their density is at most \(1+1/p\), so a gate with \(j\) sampled labels costs at most \(j(1+1/p)/p\). This uses independence of the **target CRT coordinates conditional on the Gaussian shift**. The sampled exponent labels retain their shared clocks. The same bound covers ordinary Haar measure. Since \(\sum_{p>Z}(1+1/p)/p<1/50\), the total Haar remainder is at most
\[
2^{4520}\frac{(1500/50)^{1501}}{1501!}<2^{-1484}.
\]

The exact low inert count gives \(\log_2 q_0<52\,000\,000\). Every retained prime is below \(2^{44000}\) by the two full reservoir bounds. Hence every auxiliary period, including those in the positive error majorant, has logarithm below \(118\,044\,000\). There are fewer than \(2^{44000}\) subset terms. The shaped lattice comparison transfers each term against \(Y_X\) using its own small period, at both original endpoints \(X-\sigma,2X-\sigma\). The Gaussian shifts remain the literal finite multiset. For periodic averages use the integer interval directly, with residue-count error at most one per class. Each shifted floor difference is \(N\). In the shaped comparison \(X/N\le2\) and \(|N-X|\le1/2\) cover the conversion to the same denominator.

For multiplication by \(H\), use the primitive split at \(D=2^{120000000}\) with \(\tau(Q)<2^{22000000}\). Its low part has Fourier coefficient sum below \(2\tau(Q)\). Even after multiplying by an auxiliary function, the periods are at most \(2^{118044000}D\), and exact residue counting pays the low part. The physical and Haar norms of the high part are below \(2^{-1535984}\), including the physical \(1+Q/X\) factor. This pays the high part and also transfers the positive Bonferroni majorant. All the transfer errors for the polynomial tests, including their remainders, fit below \(2^{-1400}\) for each of the three measures \(1,Y_X,H\). Their modular counterparts are \(1,J,H\), respectively. The head bound follows by applying the same argument to either the square approximation or the exact quadratic \(g_0^2\).

For the mixed term, put \(V_Q=ab(J-H)\). The same raw split with the original low-period weight \(W=(ab)^2\) transfers both \(\mathcal A_N(V_XV_Q)\) and \(\mathcal A_N(V_Q^2)\) to \(\mathbb E_Q V_Q^2\), each within \(\delta=2^{-1200}\). This uses the primitive coefficient bound for \(J\) as well as \(H\), and the established finite-interval bound on \(\|Y_X\|_2\). Nonnegativity of \(\mathcal A_N(V_X-V_Q)^2\) then gives
\[
\|V_Q\|_Q^2\le\|V_X\|_{L^2(\mathcal A_N)}^2+3\delta .
\]
The uniform error of the \(g_*\) polynomial therefore costs at most \(4503^{-1}(\|V_X\|+\|V_Q\|)\). Adding the polynomial transfer proves the displayed mixed bound. No Fourier tail of the nonlinear switch is assumed small.


