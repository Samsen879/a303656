I obtained a matched-cofactor bound that pays **4,846,834 limiting primitive ticks** for a new part of the unpaid branch. It applies to every omitted-prime power in that branch, including mixed cofactors, and it also pays the prime-diagonal shifts across the entire branch. Under the revised ledger, **125,842,296 ticks remain available** for the low-image shifts. I found actual \(3/5\) collisions in that remainder. **The \(s=67\) gate remains open.**

### Match the cofactor through its ratio orbit

Assign each previously unpaid conductor \(d\) one of its unretained primes \(p>Z\), and write \(d=p^\nu r\). The assignment can be deterministic. All these conductors are coprime to \(30\). Define
\[
\Gamma_m=\langle3,5\rangle\subseteq(\mathbb Z/m)^\times,\qquad
D_p(m)=|\ker(\Gamma_{pm}\longrightarrow\Gamma_m)|\quad(p\nmid m).
\]
The same two exponents generate both CRT coordinates. In particular, \(D_p(m)\) may be much larger than the image available after fixing both ordered cofactor residues.

Write the two labels as \((c,e)\) and \((c+h,e+k)\) on their complete exponent periods. The initial point and the increment are independent uniform points on this torus. Put \(a=3^h-1,\ b=5^k-1\). At a cofactor hit, the truncated valuations of \(a,b\) agree at each prime power of \(r\). With \(g=\gcd(r,a,b)\) and \(r_*=r/g\), the cofactor condition becomes
\[
3^c5^{-e}\equiv -(b/g)(a/g)^{-1}\pmod {r_*}.
\]
If \(p\nmid ab\), the hit at \(p\) specifies one more value of the same ratio. After fixing the cofactor hit and the increment, the \(p\)-coordinate runs uniformly over a coset of size \(D_p(r_*)\). Thus the conditional probability of a hit at \(p^\nu\) is at most \(1/D_p(r_*)\). This argument averages across the ordered cofactor fibres and retains the common clocks.

The reduction also gives an exact signed projection check. For a low sum tag modulo \(m=2^i\) and the exponent tag \(c\bmod n\), use \(dm\) in place of \(r\), require \(n\mid h\), and cancel the common valuation as above. If the remaining ratio target lies in \(\Gamma_{dm/g}\), the conditional hit probability is exactly \(1/|\Gamma_{dm/g}|\). Otherwise it is zero. Writing \(C_{b,m,n}\) for the resulting tagged collision modulo \(b\) and averaging over the two tag characters, the primitive additive energy divided by \(d\) is
\[
\sum_{b\mid d}\mu(d/b)\frac b d C_{b,m,n}.
\]
The signs in this sum are essential. For example, independent enumeration at \((d,m,n)=(13\cdot29,8,4)\) gives \((1/8,7/288,2/343,1/882)\) for \(b=1,13,29,d\), with signed value \(6655/37241568\).

### Aggregate charge

Use the existing \(A(d)/d\le\beta\rho(d)\), with \(\beta=5/4-\Theta\), once on the complete unpaid conductor family. Two parts of its collision majorant are now paid.

- **Both increments vanish at \(p\).** Their joint probability is \(1/(k_3(p)k_5(p))\). Requiring the actual cofactor hit bounds their contribution by \(\min(1/(k_3(p)k_5(p)),\rho(r))\). The case in which exactly one increment vanishes has no hit.
- **Both increments are units at \(p\) and \(D_p(r_*)\ge p/2^{16}\).** The contribution is at most \(2^{16}\rho(r)/p\). This gate is checked on the active cofactor for each increment. It can apply even when \(D_p(r)\) is small.

For the first part, sum the complete cofactors using the frozen
\[
I(t)<\frac{(6/5)\log t+8/5}{t},\qquad I(1)<41/25.
\]
On \(2^jH_3< k_3(p)\le 2^{j+1}H_3\), use \(I(2^jH_3H_5)\) and the cumulative order packing bound at \(2^{j+1}H_3\). The frozen packing constants are \(H_3=57500^2,\ H_5=52200^2\), and the base-3 log-LCM coefficient is \(167/500\). Bounding the logarithm in the packing function by its first-bin value plus \(j\log4\) reduces the sum to the geometric moments \(2,2,6\). This costs **less than 40,895 ticks**. [Frozen whole-cofactor estimate](https://github.com/Samsen879/a303656/pull/2138) · [Order packing constants](https://github.com/Samsen879/a303656/pull/2284)

For the second part, \(\sum_r\rho(r)/r\le I(1)\) and
\[
\sum_{p>Z}\frac1{p(p-1)}<\frac{1.0003}{Z\log Z}.
\]
For the last inequality, sum the two mod-\(3\) estimates in BMOR and add the contribution of \(3\). On \(y\ge Z\) this gives \(|\vartheta(y)-y|<0.00009y\). Partial summation with \(1/[y(y-1)\log y]\) then gives the displayed bound, including the lower-endpoint term. The result costs **less than 4,805,939 ticks**. Both charges extend positive sums beyond the smooth support only for the upper bound. [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

The remaining estimate is on increments with \(p\nmid ab\), compatible cofactor valuations, an attainable joint ratio, and \(D_p(r_*)<p/2^{16}\). The exact probability for such a shift is \(1/|\Gamma_{d/\gcd(d,a,b)}|\) on attainment. Its \(\beta\)-weighted sum, at the original conductor weights, must fit the **125,842,296** remaining ticks. The shift split is inside the limiting collision bound. The finite-prefix error is still charged once to the full primitive measure, with both physical endpoints and denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\).

### Native controls and replay

For \(p=106457917692154146119\) and \(s=364998574944528500977\), the old conditional products are small and the shared clock is smooth. Nevertheless \(D_p(s)=|\Gamma_p|=53228958846077073059\). The local ratio forms have nonzero determinant modulo every shared clock prime, including \(7\), which eliminates the entire shared \(7\)-power quotient.

At the **same** omitted prime \(p\), let
\[
r=353\cdot72077\cdot64781\cdot86861\cdot143257\cdot30529.
\]
Each retained prime reads one distinct clock prime of \(p\) and matches the corresponding native ratio form. Their joint quotient has order \(1787394631\), giving \(D_p(r)=29780193989<p/2^{16}\). The two genuine labels \((h,0)\) and \((0,k)\) constructed below collide modulo \(pr\), with \(3^h=5^k\ne1\) at **every** prime of \(pr\). Hence this shift has \(r_*=r\) and stays in the low-image remainder. This control concerns the collision before primitive subtraction. It gives no lower bound on the aggregate signed remainder.


### Scope and independent checks

The budget is carried forward from #2291. Neither the ratio-orbit bound nor the full finite-window check pays the residual low-image shifts. `python3 -B verify.py` checks the numeric charge and literal matched/unmatched controls. `python3 -B verify_signed.py` separately enumerates the tagged signed Möbius control, using actual exponent periods. The prime-sum error bound includes both the integral and the lower endpoint: if f(y)=1/[y(y-1)log y] and the relative theta error is epsilon, its absolute contribution is at most epsilon times [2Z f(Z) + integral f].
