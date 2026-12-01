# Three-term valuation law for a sparse exponential progression
**The sparse exponent formula gives an exact valuation law for three equally spaced terms.** It separates the prime support from the valuation depth. For literal \(C\), every progression through the native index with spacing dividing 7 has trivial three-term gcd. A separate test of the first transition at spacing 7 also gave gcd 1. **Literal \(C\) remains UNKNOWN.**

### Sparse progression theorem

Write
\[
S_k=A X^k+B Y^k-W,\qquad
A=3^{113},\quad B=5^{200},\quad X=3^{61},\quad Y=5^{10},
\quad W=A+B-7986363.
\]
The literal numerator is \(S_7=441\cdot39929\,C\). Fix a spacing \(d>0\), and put
\[
a=AX^7,\quad b=BY^7,\quad u=X^d-1,\quad v=Y^d-1,\quad
D_1=au+bv,\quad D_2=au^2+bv^2.
\]
For any modulus \(n\mid S_7\) coprime to \(ABXYW\),
\[
\boxed{\gcd(n,S_{7+d},S_{7+2d})=\gcd(n,D_1,u^2).}
\]
The first two differences give the left gcd as \(\gcd(n,D_1,D_2)\). The exact identity
\[
bD_2-D_1^2+2auD_1=a(a+b)u^2
\]
proves the claim because \(a+b\equiv W\bmod n\) is a unit.

In particular, the valuation at \(p\mid n\) is exactly
\[
\min\bigl(v_p(n),\,v_p(D_1),\,2v_p(X^d-1)\bigr).
\]
The prime support is precisely the set on which **both** \(X^d\) and \(Y^d\) equal 1. Saturating either gcd inside \(n\) therefore gives the same unitary block. Every further term in the progression preserves the three-term gcd, by the monic recurrence with characteristic polynomial \((Z-1)(Z-X^d)(Z-Y^d)\).

For literal \(C\), the required coprimality holds. If \(d\mid7\), a prime on the common support would force \(X^7=Y^7=1\), hence divide \(7986363\), which is coprime to \(C\). Thus extending those progressions cannot expose a unitary block.

### One literal transition test

At spacing 7 the exact constant \(7986363=3\cdot449\cdot77^2\) gives a second certificate for the first-transition gcd. With \(u=X^7-1,\ v=Y^7-1\), set \(\theta=3^{56}5^{100}(u-v)/77\bmod C\). Then
\[
\theta^2-449W\equiv \frac{A+B}{3\cdot77^2}D_1\pmod C.
\]
This follows from the weighted square identity \(AB(u-v)^2=(A+B)(Au^2+Bv^2)-(Au+Bv)^2\). The coefficient is a unit on literal \(C\). The replay finds \(\gcd(C,\theta^2-449W)=1\), so **even the first transition at spacing 7 has no support in \(C\)**.


Run `python3 -I -B verify.py`. The determinant-free identity was checked independently, with exact gcd arithmetic on the literal 832-bit C; a separate finite small-data control tested the valuation pattern. This excludes only the stated sparse progressions and the specified first transition. It does not decide literal C. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
