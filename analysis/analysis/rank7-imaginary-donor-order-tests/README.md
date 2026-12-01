# Certify the rank-7 imaginary-donor twist and torus order veto

One 2547-bit scalar covers all six proposed donor-twist order divisors. Both literal elliptic points remain affine through invertible operations and the norm-one test gives gcd 1, excluding endpoint annihilation for those specific tested models. Root valid factor controls replayed; C/T still UNKNOWN.

The certified imaginary donor gives a practical factor test for the original 832-bit \(C\). One 2547-bit scalar tests every divisor of that scalar at once. On the literal \(C\), both elliptic calculations finished at affine points with all denominators invertible, and the independent norm-one calculation returned gcd \(1\). **\(C\) and the genus-16 class \(T\) remain UNKNOWN.**

### Exact scope

Put \(s=\lfloor\sqrt C\rfloor+452\) and \(P=s^2-C\). The certified donor has an ECPP row on a \(j=0\) curve with trace \(t\) and \(t^2+3v^2=4P\). Take
\[
H=\left\{t,\frac{t+3v}{2},\frac{t-3v}{2}\right\},\qquad
L=\operatorname{lcm}_{h\in H}(P+1+h,\ P+1-h).
\]
These are the six donor twist orders. The arithmetic test below needs only the explicit integer \(L\). [Gauss’s six-order formula, Theorem 3.2](https://arxiv.org/pdf/2103.03942)

- **Elliptic test.** From the donor point \((x,y)\), use the two exact integer models \(E_b:Y^2=X^3+b\) with \((b,Q)=(y^2-x^3,(x,y))\) and \((BK^3,(Kx,K^2))\), where \(B=(y^2-x^3)\bmod P\) and \(K=x^3+B\). The second model is a quadratic twist of \(E_B\) that supplies an integer point without extracting a root modulo \(C\). A proper gcd of a chord denominator with \(C\) gives a divisor. If all inversions succeed and \([L]Q\) is affine, the computation reduces correctly at every \(p\mid C\). Thus \(\operatorname{ord}(Q\bmod p)\nmid L\) for either tested point and every \(p\mid C\). This rules out annihilation by any \(d\mid L\). It leaves open what a different addition chain might reveal through its intermediate denominators.
- **Norm-one test.** Set \(\alpha=(t+v\sqrt{-3})/(2s)\) modulo \(C\). The identity \(t^2+3v^2=4(s^2-C)\) proves that \(\alpha\) has norm one. For every \(p\mid C\), the norm-one group has order \(p-\left(\frac{-3}{p}\right)\). Indeed, the split algebra gives \(\mathbf F_p^\times\) and the inert algebra gives the norm kernel in \(\mathbf F_{p^2}^\times\). Write \(\alpha^L=a+b\sqrt{-3}\). Modulo \(p\), \(b=0\) exactly when \(\alpha^L\) is scalar of norm one, hence \(\alpha^L=\pm1\). Therefore \(p\mid\gcd(C,b)\) exactly when \(\operatorname{ord}_p(\alpha)\mid2L\). The literal gcd \(1\) proves, in particular,
  \[
  p-\left(\frac{-3}{p}\right)\nmid 2L\qquad\text{for every prime }p\mid C.
  \]

The replay uses \(O(\log L)\) group operations per test, with no factorization of \(C\) or \(L\). The remaining gap is a link from the prime divisors of the literal \(C\) to an annihilated component, or an independent way to construct the odd norm witness. The computed order exclusions alone give neither.

The controls use the same construction with \(P=31\). The elliptic test extracts \(5\) from \(545=23^2+4^2\) and \(11\) from \(869\), where \(v_{11}(869)=1\). The norm-one test independently extracts \(5\) from \(2885\).

### Standalone replay

Run `python3 -I -B check.py` in this directory.
