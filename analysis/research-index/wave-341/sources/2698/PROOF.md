Both strict scalers passed at the fixed onset **\(X\ge 2^{79\,000\,000}\)**. For every real \(X\) in that half-line, the A303656 exception fraction in \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Scaler | Ceiling | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **56.1665052810295292%** | `561665052810295292` |
| Safe moment | **56.1775279270377071%** | `561775279270377071` |

The physical ceiling improves by **1.6168 percentage points**. The new deduction uses a jointly counted mass of actual retained conductors. Both replays used the original Gaussian weights, full \(Q,Q_I\), and complete tail `375913635795596043` at scale \(10^{-24}\).

### Joint credit on the same conductor

In the coupled prefix bound, the available credit at a conductor is \((R_3+R_5-\Delta)_+\). The preceding ledger takes the two marginal credits \((R_3-\Delta)_++(R_5-\Delta)_+\). Their exact difference is
\[
G(a,b)=\min(a,\Delta)+\min(b,\Delta)-\min(a+b,\Delta),
\qquad (a,b)=(R_3,R_5).
\]
For \(a,b\ge0\), this lies in \([0,\Delta]\) and increases in each coordinate. Thus one may lower-bound it using **two period bounds on the same \(d\)**. Adding this lower bound to the marginal ledger is valid even when its counted conductors coincide with marginally counted conductors, because the pointwise total is the sum of those three credits. (see pinned predecessor)

I partitioned \(d\mid q_Z,\ d>Z,\ 8\nmid d\) by the dyadic class \(j\), the two divisibility bits \(g_b=\mathbf1_{b\mid d}\) for \(b=3,5\), and \(t=\min(2,\#\{p\in\mathcal P:p\mid d\})\) for the frozen panel \(\mathcal P\). The dummy weight at \(v_2(d)=1\) is zero. After the frozen pure-one and pure-two panel exceptions are removed, the two period ceilings on \(d\le KZ\) are
\[
x_b=\frac{KZ}{s_0(b/2)^{g_b}},\qquad
(s_0)_{t=0,1,2}=
\begin{cases}
(2,2,4),&d\text{ odd},\\
(4,8,16),&v_2(d)=2.
\end{cases}
\]
The preperiod bounds are \(16g_3,11g_5\). At each right endpoint, price the pair by \(G(1/A_3-U_{16g_3}(x_3,A_3),1/A_5-U_{11g_5}(x_5,A_5))\) using the frozen conditional cap \(U\). This price decreases with \(K\), so Abel summation applies to each joint cumulative. It is zero in every group at \(K=64\), which closes the later bins for this pricing rule. (see pinned predecessor)

### Directed mass count

For a squarefree odd panel divisor \(P\), the reciprocal count with \(P\mid d\) in \((Z,KZ]\) has main term \(\log K/(2P)\). Its error is at most \(1/Z\) for odd \(d\) and \(4/Z\) for \(v_2(d)=2\), by partial summation of the odd-integer counting function. Inclusion–exclusion gives the required joint class. For the 12 panel primes other than 3 and 5, the coefficient \(\ell^1\) norms for exactly zero, exactly one, at least one, and at least two hits are respectively \(2^{12},12\cdot2^{11},2^{12}-1,12\cdot2^{11}-2^{12}+1\). The two fixed bits multiply this norm by \(2^{2-g_3-g_5}\).

From each cumulative I deduct the \(p>Z\) prime union using the frozen theta bounds, the first omitted power of each panel prime, the non-panel deep-power union, and the enumerated pure-panel exceptions. These deductions leave a lower mass on the actual \(q_Z\). Abel pricing gives the following downward-rounded deductions **inside \(\Phi\)** at scale \(10^{-18}\):

| Conductors | Deduction |
|---|---:|
| Odd | `16267800356` |
| \(v_2(d)=2\) | `39070621126` |
| Combined, rounded once | `55338421483` |

A native control reaches the full joint credit \(\Delta\). The retained conductor \(3^8 5^4\cdot53=217333125\) has periods \(6500,113724\) and lies in the \(K=4\) joint bin with both bits set. Both certified rebates in that bin exceed \(\Delta\).

The revised prefix row is `415542047836350675`, the raw sum is `557400827664810884`, and the mixed approximation charge is `3814011813497138`. Both strict scalers exited zero. The proof uses the original literal label multiset and shifted endpoints \(X-\sigma,2X-\sigma\), whose floor difference is exactly \(\lfloor2X\rfloor-\lfloor X\rfloor\).
