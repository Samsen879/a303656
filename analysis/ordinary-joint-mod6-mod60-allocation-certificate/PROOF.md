# Sharp mod-60 allocation with coupled mod-6 budgets

The limiting lower support fraction on each original window \([1,X]\) and \((X,2X]\) is at least \(0.879200648842\). The sharp value of the allocation from the supplied moment constraints is in
\[
[0.879200648842,\ 0.879200648843].
\]
Against the mod-\(3\)-only certificate this gains \(0.426009877668\) percentage points, rounded to twelve decimal places.

## Fixed input and the support inequality

Let \(a(n)=\sum_{(c,d)}r(n-3^c-5^d)\), with \(c,d\ge0\) and \(r(k)\) counting \(0\le a\le b\), \(a^2+b^2=k\). This retains both original labels \((1,2),(3,0)\) of shift \(28\). Take the same physical integer windows and moment normalization as the aggregate mod-\(3\) and mod-\(6\) certificates: if \(W\) is window length and \(N\) counts labels available at its upper endpoint, normalize moments by \(WN\) and \(WN^2\), respectively.

The limiting normalized first moment in class \(r\bmod60\) is \(m_r=\mu f_r\), with \(\mu=\pi/8\). The normalized first profiles can be obtained as
\[
 f_r=\frac{1}{8\cdot60^2}
      \sum_{c=1}^4\sum_{d=1}^2
      \#\{(i,j)\bmod60:i^2+j^2+3^c+5^d\equiv r\bmod60\}.
\]
Indeed the eventual shift exponents have cycles of lengths \(4,2\) modulo \(60\), and disk-area counting in each norm coset gives the indicated proportion. The exponent axes account for \(O(\log X)\) of \(N\asymp(\log X)^2\) available labels and disappear only in the limiting first profile. The factor \(1/8\) here averages the eight exponent states. The signed-to-canonical factor is already in \(\mu\). The verifier also computes the earlier CRT expression for all 60 values.

Let \(z_r\) be a subsequential limit of normalized second moments in these classes, which exists along a suitable subsequence by boundedness. Cauchy–Schwarz with class capacity \(1/60\) gives \(z_r\ge60m_r^2\) and the total support lower bound
\[
 \sum_{r\bmod60}\frac{m_r^2}{z_r}.
\]
Apply this on a subsequence approaching the support liminf. The moment statements apply on the same windows, so each \(z_r\) has to satisfy all the grouping constraints.

Put \(b_k=\sum_{r\equiv k\bmod6} z_r\). For each \(j\bmod3\), the even and odd second moments sum to the mod-\(3\) second moment exactly on each physical window. Thus each \(b_k\) has its own directed interval, while \(b_j+b_{j+3}\) must lie in the directed mod-\(3\) interval. The two parities share the same total cap \(0.184361195934\). The input intervals from [the aggregate mod-3 theorem](https://github.com/Samsen879/a303656/pull/2776) and [the aggregate mod-6 theorem](https://github.com/Samsen879/a303656/pull/2778) are bundled in the script as exact decimals. This optimization uses the existing directed moments as inputs, including the odd intervals already certified by subtraction and the positive series.

## Allocation lemma

Within any group sharing a fixed second-moment budget \(b\), with a common capacity \(1/D\) and first moments \(m_r=\mu f_r>0\), the minimizing moments have the form
\[
 z_r=\mu^2\max(Df_r^2,\lambda f_r),\qquad \sum_r z_r=b .
\]
If \(H\) is the set at its floor and \(F\) is its complement, write \(K=D\sum_{H}f_r^2\) and \(B=\sum_{F}f_r\). For \(B>0\),
\[
 \lambda=\frac{b/\mu^2-K}{B},\qquad
 \text{minimum}=\frac{|H|}{D}+\frac{\mu^2B^2}{b-\mu^2K}.
\]
The proposed sets are certified by \(Df_r\le\lambda\) on \(F\) and \(Df_r\ge\lambda\) on \(H\). If the budget is the sum of the floors, the only feasible moments are the floors.

As \(\lambda\) increases beyond the smallest floor threshold, the sum increases continuously from the sum of the floors to infinity. The derivative of \(m_r^2/z_r\) at a free coordinate is \(d=-1/(\mu^2\lambda^2)\). At a floor coordinate the derivative is at least \(d\), and its allowed displacement is nonnegative. Convexity then gives a supporting-line lower bound \(d\,\delta b\) on the objective change for any group displacement \(\delta b\).

For two groups with a shared upper cap and individual upper caps, consider a feasible allocation that saturates the shared cap and saturates the individual cap of group \(A\). It minimizes their combined objective if \(\lambda_A\le\lambda_B\). In fact changes obey \(\delta b_A\le0\), \(\delta b_A+\delta b_B\le0\), and the supporting-line bound is
\[
 d_B(\delta b_A+\delta b_B)+(d_A-d_B)\delta b_A\ \ge\ 0.
\]
The same argument with equal slopes certifies an interior split of a saturated shared cap. When several such pairs are present, the individual proofs establish a joint minimum as soon as the concatenated allocation is feasible for the remaining constraints. Strict convexity gives uniqueness of the mod-\(60\) vector.

## Exact certificate

The following physical moment budgets and active sets give a feasible optimizer. Each budget is exact as a terminating decimal.

| Class mod \(6\) | Budget \(b_k\) | Classes at floor | \(B\) | \(K\) |
|---:|---:|---:|---:|---:|
| 0 | 0.048738495591 | 0 | \(2/9\) | \(0\) |
| 1 | 0.020651139111 | 4 | \(1/15\) | \(169/2160\) |
| 2 | 0.021615427622 | 0 | \(5/36\) | \(0\) |
| 3 | 0.050799377600 | 4 | \(8/75\) | \(676/3375\) |
| 4 | 0.021557602356 | 0 | \(5/36\) | \(0\) |
| 5 | 0.020699793753 | 4 | \(1/15\) | \(169/2160\) |

In the floor groups take the four largest profiles. Classes \(3,1,5\) saturate their individual caps, and the verifier proves \(\lambda_3<\lambda_0\), \(\lambda_1<\lambda_4\) and \(\lambda_5<\lambda_2\). All pairs saturate their mod-\(3\) caps, giving the exact total \(0.184061836033\). The all-even and all-odd budgets are \(0.091911525569\) and \(0.092150310464\), so the earlier whole-parity caps also hold. As a negative control, allocating each of the six individual caps in full would violate all three mod-\(3\) caps and the total cap.

The exact optimum is
\[
 \frac15+\sum_{k=0}^5\frac{\mu^2 B_k^2}{b_k-\mu^2K_k}.
\]
Each term increases with \(\mu^2\). Alternating rational sums for \(\arctan(1/2)+\arctan(1/3)=\pi/4\) enclose \(\mu^2\) and verify the floor tests, slope ordering, lower bound and gain without floating-point arithmetic. The old benchmark is reconstructed by applying the same floor test to the three mod-\(3\) groups before imposing mod-\(6\) caps.

Sharpness here concerns the relaxed feasible moment vectors defined by the specified input inequalities. The support consequence is asymptotic on the stated windows, with no numerical onset.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The verifier uses only the Python standard library and reconstructs the profile independently by direct coset enumeration and by the CRT formula.
