**The full norm-cap window is now closed for every orientation supported on \(2B_1\).** I factored the literal donor block \(B_1\) completely, certified its five prime factors, and proved that none of the **341,762 nonidentity primitive ideals** in that support window has class order dividing three. This covers independent flips at every prime inside the former cofactor. **The literal rank-7 \(C\) and the original genus-16 \(T\) remain UNKNOWN.**

### Exact coverage

Keep \(s=\lfloor\sqrt C\rfloor+452\), the certified prime \(P=s^2-C\), and \(\omega=(1+\sqrt{-P})/2\). For the prior depth-214 even root \(r\),
\[
N(\omega-r)=2^{214}B_1,\qquad
B_1=7673\cdot573899\cdot1493659963
\cdot5786102759846023404259\cdot40578061365692998791169.
\]
Each listed prime splits, and \(r\bmod p\) specifies one of its two orientations. The factorization is of the **donor block**. Its gcd with the literal \(C\) is \(1\).

Let \(M=\lfloor\sqrt{P/3}\rfloor\), the leading-norm cap for a reduced form of discriminant \(-P\). Each primitive ideal on this support corresponds to a signed exponent vector, with norm \(\prod p^{|e_p|}\). Split the support into \(L=\{2,5786102759846023404259\}\) and the other four primes \(R\). Construct the classes \([I_L]^3\) and \([I_R]^{-3}\), each with its own half-norm at most \(M\). Cubing the full ideal gives a principal ideal exactly when the two class keys agree.

The two tables contained **1,253 and 2,759** forms. Their only match was the identity pair. This certifies all **3,457,026 nonidentity pairs** in the larger Cartesian window, including the 341,762 under the full reduced-norm cap. It took 4,012 reductions and no pairwise form composition. PARI independently agreed with all 4,012 reduced coefficient triples. [PARI quadratic-form reduction documentation](https://pari.math.u-bordeaux.fr/dochtml/html/Quadratic_number_fields_and_binary_quadratic_forms.html#qfbred)

The native orientation control uses \((214,1,1,1,1,1)\), outside the tested window. Its ideal is principal by \((\omega-r)\). Flipping only the prime above \(7673\) changes the cube class by \([\mathfrak p]^{-6}\), which is nonprincipal since \(4\cdot7673^6<P\). The \(P=199\) control recovers a genuine order-three ideal of norm \(7\), alongside the primitive cube witness for \(1097=16^2+29^2\). The separate negative control \(869\) has \(v_{11}=1\).

This closes cases whose reduced cube-witness ideal stays on the six certified primes. A reduced cube-witness ideal with outside support, a nonprimitive cube witness, or a higher odd exponent remains outside the exclusion.

### Standard-library replay

Run `python3 -I -B check.py`. Root core certificate replay passed, independent audit pending. Original donor primality depends on #1903; prior fixed cofactor orientation in #1925.
