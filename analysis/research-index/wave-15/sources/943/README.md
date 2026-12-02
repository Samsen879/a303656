# Exact Catalan pole-lift and height decision for the native small-k branches

Depends on #927, #935 and #939. The formulas provide an exact decision in small theoretical workspace but still polynomial time in the numerical exponent (not input length). The sample script checks bounded instances and is not the streaming implementation. The literal branches have not been run.

**The full small-\(k\) lift can be tested exactly without storing the centered \(k\).** A finite Catalan sum supplies its residue bits. The literal six-mark test needs only its reduction modulo the physical read period and a centering bit. The exact quartic height test is a cleared integer comparison, so it needs no rounded quartic endpoints.

This removes the explicit-integer storage requirement for the two small-\(k\) branches. The evaluator still takes polynomial time in the **value** of \(C\), as in #927. I did not run it at native scale or decide either branch.

### Closed form for the full lift

Use the actual rounded slope \(s\) and put
\[
A=1+s^2,\quad B=T-A,\quad m=v_5(A),\quad
c=(T-A)/2,\quad g=5^\nu.
\]
Check the parity guard and the positive-depth range first. Define
\[
D=\big(4rcs(A/5^m)^{-1}\bmod5^m\big)\,5^{\nu-m},
\qquad u=D-\delta .
\]
The full pole cancellation is exactly \(Bk+Ak^2\equiv u\bmod g\). In the native small-\(k\) branch, \(\nu-m\ge5\) and \(v_5(\delta)=4\), so \(v_5(u)=4\). Also \(B\) is a unit.

Let \(C_i=\binom{2i}{i}/(i+1)\), and put \(J=\lceil(\nu-4)/(m+4)\rceil\). The least nonnegative lift is
\[
\boxed{\displaystyle
z=\left[uB^{-1}
  \sum_{i=0}^{J-1}(-1)^i C_i( AuB^{-2})^i\right]_{g}.}
\]
Indeed, \(\sum_i(-1)^iC_i x^i\) solves \(f=1-xf^2\). Substituting \(x=Au/B^2\) gives the quadratic root. The omitted terms have valuation at least \(4+J(m+4)\ge\nu\), and the unit derivative gives uniqueness. Every inverse of a unit \(a\) modulo \(5^n\) also has a finite formula. With \(\beta a\equiv1\bmod5\),
\[
a^{-1}\equiv\beta\sum_{i=0}^{n-1}(1-\beta a)^i\pmod{5^n}.
\]

### Exact test against #935 and #939

Set \(\varepsilon=\mathbf1_{2z>g}\), so the centered root is \(k=z-\varepsilon g\). If \(M_r\) is the #935 physical read period, the finite reads need only
\[
k\bmod M_r=(z\bmod M_r-\varepsilon g)\bmod M_r.
\]
Require this **same** residue in every literal fibre of the actual slope, including the extra non-\(5\) divisor guard.

For height, write \(F=\delta+Tk+Ak(k-1)\) and form
\[
Y_W=p(T-A)+2pAk-s(F+p^2),\qquad Y_V=F-p^2.
\]
These are exactly \(2pW_0,2pV\). Thus the remaining real comparison is
\[
|k|\le B_k,\qquad
0<G(Y_W^2+Y_V^2)\le4p^2H.
\]
This is equivalent to membership in the #939 height interval with the original endpoint conventions. The physical guards and full cancellation then make the three normalized norms integral, and the established rotation gives the three integer coordinate pairs. Conversely, every native small-\(k\) witness must use this lift and pass these tests.

The formulas use a fixed composition of iterated products, exact divisions, sums, and comparisons on polynomial-\(C\) bit lengths. The uniform bit-stream evaluation used in #927 therefore extends from the rounded slope to the **full marked height decision**, in \(O(\log C)\) workspace. Here the new step is the finite quadratic-lift formula, which avoids composing many Newton lifts. A supplied-block implementation still needs a certified \(z\bmod M_r\), centering bit, and height comparison. The formula specifies how to obtain them exactly, without a practical native runtime bound.

### Inline replay

The first check uses native coefficients at reduced precision and compares the two-term Catalan formula with digit-by-digit lifting. The second checks both signs in the smaller actual \(3,5\) fixture. The negative sign passes all six fixture marks and the rotation. The positive sign fails the real window.

