# A targeted mod-120 lower third-moment test

Refine only \(2\bmod60\) into \(2,62\bmod120\). On each original real-cut window, the fine moments give a uniform third-moment gain over the Jensen bound at the actual coarse second moment. A finite two-point allocation shows that these directed inputs still fall short of the fixed absolute thresholds from the 60-class optimizer. The same refinement gives a direct support liminf of at least \(89.7361223691\%\) using the first two moments.

## Windows and normalization

For real \(X\), take \(I=(L,U]\cap\mathbb Z\) with \((L,U)=(0,\lfloor X\rfloor)\) or \((\lfloor X\rfloor,\lfloor2X\rfloor)\). Write \(W=U-L\) and \(N=\#\{(c,d):c,d\ge0,\ s_{c,d}\le U\}\), where \(s_{c,d}=3^c+5^d\). For \(k\ge0\) let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), and put \(r(k)=0\) for \(k<0\). Thus \(r(0)=1\). Set \(A(n)=N^{-1}\sum_{c,d}r(n-s_{c,d})\). Every class moment divides by \(W\). Each label is retained, including both at shift \(28\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Let \(f_j\) be a first profile, so the first moment for class \(j\) tends to \(m_j=\mu f_j\), where \(\mu=\pi/8\). The subscripts \({\rm L},{\rm H}\) refer to residues \(2,62\bmod120\), and \(f=f_{\rm L}+f_{\rm H}\) is the coarse profile.

## Exact use of the even physical cut

For each ordered unequal-shift pair let \(h=|s-t|\), \(v=v_2(h)\), and use residue \(j\bmod120\) with \(j\) even. Canonical norm halving preserves both factors pointwise:
\[
 r(n-s)r(n-t)=r(k-s/2)r(k-t/2),\qquad k=n/2.
\]
The cuts for \(k\) are \(L/2<k\le U/2\) with \(k\equiv j/2\pmod{60}\). Write \(q=\max(s,t)\). The finite product includes \(n=q\) exactly when the original cuts and residue include it. The original availability is \((U-q+1)_+-(L-q+1)_+\).

For \(v\ge2\), the reduced shifts differ by a nonzero even gap. The archived joint mod-60 fixed-pair theorem applies to any pair of even-difference integer offsets in these reduced cuts. Its determinant estimates use their difference and translated residue. The length coefficient in the original cut acquires a factor \(1/2\), with \(O(1)\) difference between the integer and continuous availabilities. Division by \(2\) preserves both odd-prime gap valuations and the zero or nonzero status of both norms modulo \(3,5\). This preserves their local coefficients.

For \(v=1\), the two reduced norms have opposite parity. The odd norm must be \(1\bmod4\). In each admissible original class mod \(60\), the parity of each reduced norm is already fixed, and this test selects exactly one lift to mod \(120\). The full coarse pair count goes to that lift, by a pointwise zero in the other one. The existing coarse coefficient for that lift has dyadic factor \(1/32\). This step uses the even-gap theorem through an exact support constraint. For native pairs \((4,26)\) and \((6,32)\), the products at \(n=62,122\) are respectively \((1,0)\) and \((0,1)\). [Earlier fixed-pair theorem](https://github.com/Samsen879/a303656/pull/2790)

## Two positive second-moment prefixes

Write \((\alpha,\beta)=((j-s)/2,(j-t)/2)\bmod4\). The base dyadic coefficients below are in units of \(1/128\), with the odd reciprocal divisor factors still to be multiplied.

| Original gap stratum | Base numerator |
|---|---|
| \(v=1\) | \(4\) if one of \(\alpha,\beta\) equals 1 and the other is even, otherwise \(0\) |
| \(v=2\) | \(2\) if \(\alpha\) is even, otherwise \(0\) |
| \(v=3\) | \((2,8,0,0)_\alpha\) |
| \(v\ge4\) | \((1,8,4,0)_\alpha\) |

For \(v\ge5\) and \(j\equiv s\equiv t\bmod8\) add \(\sum_{\ell=5}^{v}3/(8\cdot2^\ell)\). This is the dyadic tail of the reduced mod-60 theorem with its length factor \(1/2\). For \(v\ge4\) it makes the coefficient at \(\alpha=0\) equal \(1/32-3/(8\cdot2^v)\). For \(v\ge3\), \(\alpha=\beta\). The base kernel uses \(s,t\bmod16\) and the tail uses true gap divisibility. With anchor \(134=3^2+5^3\), the shifts \(6=3^0+5^1\) and \(3126=3^0+5^5\) give the same phase modulo \(240\) and dyadic gap valuations \(7,4\). At \(j\equiv6\bmod8\) their full dyadic coefficients are \(29/1024,1/128\).

For \(p=3,5\), let \(N_p(u)\) be the number of norm vectors modulo \(p\). The values are \(N_3(0)=1, N_5(0)=9\), and \(N_p(u)=4\) for \(u\ne0\). The base factor is
\[
 \frac{N_p(j-s)N_p(j-t)-\mathbf1_{j\equiv s\equiv t\ (p)}}{p(p^2-1)}.
\]
Add \(\sum_{\ell=2}^{v_p(h)}p^{-\ell}\) in the common zero class. This is the earlier local share times the full \(p\)-part of the reciprocal divisor sum. Multiply both local factors, the expanded dyadic factor, and the reciprocal divisor sum of the part of \(h\) prime to \(30\).

Each term is nonnegative and corresponds to a modulus \(m=2^b3^i5^k d\mid h\), \((d,30)=1\), with \(b=0\) or \(b\ge5\), and \(i,k=0\) or at least two. Its weight has denominator \(m\), multiplied by the displayed base or deep local factors. The code evaluates the kernel on the joint shift law modulo \(\operatorname{lcm}(m,240)\) from the two eventual exponent cycles. For each collision residue modulo \(m\) it multiplies the phase masses of the two ordered labels in that same cell. In the limiting law the \(16\) mod-\(240\) phases come from the complete \(c\bmod4,d\bmod4\) grid. The \(3,5,16\) data and divisor projection stay coupled.

The uniform error from the fixed-pair theorem is \(O_\epsilon(U^{15/16+\epsilon})\) per unequal pair after the constant-size changes of scale. The normalized aggregate error tends to zero. For the finite positive prefix, replacing the availability by \(W\) costs \(O(\sum_\lambda s_\lambda/(WN))=O(1/\log U)\). The sum \(\sum_\lambda s_\lambda\) is \(O(U\log U)\) by geometric sums over the two axes. The full exponent rectangle exceeds the eligible label set by \(O(\log U)\) because pairs with both powers at most \(U/2\) are eligible, and powers larger than \(U/2\) occur in \(O(1)\) rows or columns. This gives \(N\asymp(\log U)^2\) and the full cycle laws in the limit.

In replacing unequal numerical shifts by all cycle pairs, the normalized count of excluded pairs tends to zero. Given one label, there is at most one first exponent for each second exponent of another label having that same shift, so there are at most \(O(N\log U)\) such pairs. This comparison concerns only the bounded finite divisor prefix. The equal-shift contribution to the second moment itself is nonnegative, so it may be dropped for a lower bound. The two labels of \(28\) remain separate throughout the finite physical sums. Their four ordered pairs against shift \(26\) contribute at the atom \(n=28\).

Consequently the \(45\) terms through \(m=128\) give lower second-moment bounds
\[
 L_{\rm L}\in[0.000386783956037,0.000386783956038],\qquad
 L_{\rm H}\in[0.001871208158376,0.001871208158377].
\]
These intervals enclose the computed positive prefixes. The omitted terms can be discarded. The fine first profiles come from counting \((a,b)\bmod120\) in the canonical wedge. Each residue vector has wedge area \(\pi x/(8\cdot120^2)\) for norms through \(x\), with \(O(\sqrt x+1)\) boundary error at this fixed modulus. The same availability and cycle comparisons give
\[
 f_{\rm L}=11/2400,\qquad f_{\rm H}=1/100,\qquad f=7/480,\qquad
 \rho=f_{\rm H}/f=24/35.
\]
The archived coarse cap is \(U_2=0.002500443\). [Earlier aggregate directed caps](https://github.com/Samsen879/a303656/pull/2792)

## The relative third bound and the direct support gain

Along a convergent subsequence of the bounded fine second moments, write their limits as \(z_{\rm L},z_{\rm H}\), with \(Z=z_{\rm L}+z_{\rm H}\). They satisfy \(z_{\rm H}\ge L_{\rm H}\), \(Z\le U_2\), and \(m_{\rm H}=\rho(m_{\rm L}+m_{\rm H})\). The replay checks
\[
 \delta=L_{\rm H}-\rho U_2>0.000156618672662.
\]
The second-moment prefix improves on the heavy-class capacity floor, which is less than \(0.001850550825205\). Jensen applied through size bias, or Cauchy–Schwarz between the first and third moments, now gives the following limiting lower bound for the coarse-class third moment:
\[
 \frac{Z^2}{m_{\rm L}+m_{\rm H}}
       +(z_{\rm H}-\rho Z)^2(1/m_{\rm L}+1/m_{\rm H}).
\]
The extra term is at least \(0.000019874790136\) uniformly over the coarse allocation. The identity applies on both windows and survives the earlier fourth-budget clipping, which loses \(o(1)\) in all three moments. [Clipping and moment relaxation](https://github.com/Samsen879/a303656/pull/2809)

An independent support bound follows directly from the same first–second imbalance. Put \(m=m_{\rm L}+m_{\rm H}\). The fine Cauchy lower bound in class \(2\bmod60\) exceeds the coarse one by
\[
 \frac{m_{\rm H}^2}{z_{\rm H}}+\frac{m_{\rm L}^2}{z_{\rm L}}-\frac{m^2}{Z}
   =\frac{m^2(z_{\rm H}-\rho Z)^2}{Z z_{\rm H} z_{\rm L}}
   \ \ge\ \frac{m^2\delta^2}{U_2 L_{\rm H}(U_2-L_{\rm H})}.
\]
Indeed \(z_{\rm H}\ge L_{\rm H}>U_2/2\), and \(x(U_2-x)\) decreases on this half-interval. The denominator uses \(Z\le U_2\) and \(z_{\rm L}=Z-z_{\rm H}\). Exact arithmetic bounds the guaranteed increment below by \(0.000273255323\) in support mass. Adding it to the coarse functional lower bound gives a support liminf of at least \(89.7361223691\%\) on each window. The support result is asymptotic.

## The fixed-threshold obstruction

The fixed absolute threshold at the 60-class support optimizer \(z_*\) for \(2\bmod60\) is in \([0.001057438760,0.001057438761]\). The best absolute Jensen bound from the stated directed data and this refinement lies in \([0.000980163925,0.000980163926]\). The full absolute bound moves from \(0.082739270534\ldots\) to \(0.082819343214\ldots\), below the fixed full threshold \(0.092171949322\ldots\).

There is a common feasible extremizer for these absolute bounds. Set every coarse second moment to its archived individual lower endpoint and write \(Z_0=0.002270396\) for class \(2\). There take \(z_{\rm H}=L_{\rm H}\), \(z_{\rm L}=Z_0-L_{\rm H}\). The replay verifies all overlapping coarse lower and upper bounds. The fine split meets both capacity floors \(120m_j^2\) and both prefix lower endpoints. The point minimizes the fine Jensen expression under \(z_{\rm H}\ge L_{\rm H},\ Z\ge Z_0\). Its two partial derivatives have \(2L_{\rm H}/m_{\rm H}>2(Z_0-L_{\rm H})/m_{\rm L}>0\). The tangent difference is the smaller derivative times \(Z-Z_0\) plus the derivative difference times \(z_{\rm H}-L_{\rm H}\). In every other coarse class the Jensen expression increases with its second moment.

Assign on each fine class and each other coarse class mass \(m_i^2/z_i\) at \(z_i/m_i\), with its remaining mass at zero. This attains all the Jensen floors simultaneously. In that allocation the class \(2\bmod60\), all three mod-\(3\) classes, and the total third moment fall below their respective optimizer thresholds. This obstruction is exact for the archived coarse budgets and the two new positive prefixes. The positive relative third gain and the direct support conclusion concern the actual moments. A fixed-threshold crossing from additional moment data remains open here.

## Replay

Run the following commands with a standard-library Python. The script verifies the exact prefixes, directed certificates, feasibility of the extremizer, finite pair expansion, and native controls on both cuts.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
