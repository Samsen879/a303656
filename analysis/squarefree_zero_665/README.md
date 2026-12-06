# Squarefree terminal local zero mass below 0.0665%

For each of the 36 fixed phases of the genuine shared-exponent CRT model, the mean-one squarefree local martingale has
\[
 \mathbb P(S_\infty=0)<665/10^6.
\]
This is a strict positive upper bound, not zero. If one uses the earlier fixed-\(Q\) long-window bridge, it bounds the corresponding limiting no-edge fraction in that scope. It gives no short-window, varying-\(Q\), prescribed-target or all-integer theorem.

## Model and conditional variance

Use the same two Haar exponent indices in all rows and independent uniform target coordinates modulo \(m_p=p\) for inert primes and \(m_p=p^2\) for split primes \(p\ge5\). The two bases are 9 and \(5^{18}\); \(5^d=0\bmod25\) is the late-exponent row at 5. Set \(\delta_y=\prod_{5\le p\le y}(1-1/m_p)\); \(S_y\) is the surviving exponent mass divided by \(\delta_y\). Put \(A_5=1/10\) and \(A_p=1/\max(\operatorname{ord}_{m_p}9,\operatorname{ord}_{m_p}5^{18})\) otherwise. Fixing one exponent proves the terminal label atomic bound \(A_p\).

If the old unnormalized surviving mass is \(a=\delta_{p-}S_{p-}>0\), each new-row posterior atom \(w_t\le A_p/a\). The step ratio is \((1-w_{N_p})/(1-1/m_p)\); its conditional variance is \((m_p\sum_t w_t^2-1)/(m_p-1)^2\). Orthogonality and the martingale property give
\[
 \operatorname{Var}(S_\infty\mid\mathcal F_y)\le S_y C_y,\qquad
 C_y=\sum_{p>y}\delta_{p-}^{-1}m_p A_p/(m_p-1)^2 .
\]
The tail below is summable, also giving \(L^2\) convergence. Conditional Cauchy–Schwarz yields \(\mathbb P(S_\infty=0)\le C_y\,\mathbb E(1/S_y)\). The inverse moment checker independently replays all 3,802 rows through 35803, 36 phases, and the all-old-fiber covering/cost certificate; it gives \(10769/9040\) as an upper bound. Conditional Jensen gives the same bound at 35801. The scan through \(10^7\) computes coefficients only; it does not certify a viable full panel at that cutoff.

## Improved infinite tail

Let \(H=10^7\), \(r_H=\prod_{5\le p\le H,\ p\equiv1(4)}p/(p+1)\). The two exact finite sums use different order computations with upward enclosures. Beyond \(H\), [Rosser–Schoenfeld (3.9) and (3.29)](https://doi.org/10.1215/ijm/1255631807) give \(\delta_{p-}^{-1}<g\log p\), \(g=(r_H/3)(891/500)(513/512)\). The divisor 3 removes the factors 2 and 3 from the Mertens product, and \(\log H>16\). The accompanying arithmetic checker verifies the constants on Euler's constant.

On a dyadic inert block \((P,2P]\), the order \(d=\operatorname{ord}_p(9)\) is odd and primes of given order divide \(9^d-1\). For integer \(j\ge1\), summing the \(j\) small odd orders and bounding the rest by \(\pi(2P)-\pi(P)\) gives reciprocal order sum at most
\[
 [j\log9+(7/5)P/(2j+1)]/\log P.
\]
Taking \(j=\lfloor\sqrt{7P/22}\rfloor\), \(\log9<11/5\), gives less than \((5/2)\sqrt P/\log P\). Since \(\log p/p\) decreases on this block, the inert part uses exactly this reciprocal sum times \(g\,(\log P)/P\), with the common factor \((H/(H-1))^2\) for \((1-1/m_p)^{-2}\). Summing gives \(g(5/2)(2+\sqrt2)/\sqrt H\) times that factor. At split \(p\), the order of 9 modulo \(p^2\) is greater than \(2\log p/\log9\); sum \(1/p^2<1/H\). With \(2+\sqrt2<41/12\) and integral square root, the combined remainder is bounded by
\[
 g\left(\frac H{H-1}\right)^2
 \left(\frac{205}{24\lfloor\sqrt H\rfloor}+\frac{11}{10H}\right).
\]
Using the integer-enclosed \(r_H\) and the two rechecked exact finite sums, the inverse majorant times the full tail is strictly below \(665/10^6\). This tightens the earlier conservative \(719/10^6\) calculation without importing the separate stronger finite inverse-moment candidate.

## Replay

Run **python replay_665.py** with assertions enabled in a disposable checkout. Only the Python standard library is required. It rebuilds the full 35803 finite cost certificate, verifies a native true positive and two exact negative residual controls, reruns both 660,776-row tails, and checks the final rational bound. The two compressed files are the finite order rows and geometry certificate, not executable artifacts. The accompanying proof notes give the detailed martingale justification and original conservative tail; the sharper constant uses the monotonicity step above.
