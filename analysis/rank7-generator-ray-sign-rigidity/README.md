**On the literal \(C\) line, a fixed ideal cannot switch between the two \(53\)-branches by changing its generator.** Once a positive-norm generator passes the trace condition modulo \(M/53\), its branch \(V\equiv0\) or \(21\bmod53\) is fixed for that ideal. The obstruction uses the known factor \(5\mid M/53\) and requires no fundamental-unit computation or further factorization. **Literal \(C\) remains UNKNOWN.**

### A test for changing the trace sign

Work in \(O=\mathbb Z[(1+\sqrt M)/2]\), where \(M\equiv5\bmod8\). For an odd divisor of \(M\), the scalar residue of \(a+b\sqrt M\) means \(a\) modulo that divisor, using the inverse of \(2\) for half-integer coefficients.

Let \(M=M_1M_2\) be a coprime factorization with both factors greater than one. A **totally positive norm-one unit** with scalar residue \(-1\bmod M_1\) and \(+1\bmod M_2\) exists exactly when
\[
M_1x^2-M_2y^2=4
\]
has a solution in positive integers.

To prove necessity, write the unit as \((A+B\sqrt M)/2\). Then
\[
(A+2)(A-2)=MB^2.
\]
The prescribed signs put the full prime powers of \(M_1\) into \(A+2\) and those of \(M_2\) into \(A-2\). The factors share no odd prime, so their remaining odd exponents are even. If \(A,B\) are odd, both factors are odd. If they are even, write \(A=2a,B=2b\). The norm equation modulo \(8\) gives \(a\) odd and \(4\mid b\). The smaller \(2\)-valuation of \(A\pm2\) is \(2\), and the sum of the two valuations is even, so both are even. Total positivity makes both factors positive. Thus \(A+2=M_1x^2\) and \(A-2=M_2y^2\). Conversely, these two expressions define
\[
A=(M_1x^2+M_2y^2)/2,\qquad B=xy
\]
with the correct parity and norm.

### Literal obstruction

For the normalized literal line, write \(m=M/53\) and \(d=(z-u)/1908\). The exact arithmetic verifies \(M\equiv20\bmod25\), \(v_{53}(M)=1\), and \(\gcd(Cd^2,2M)=1\). An accepted generator \(\eta=a+b\sqrt M\) has \(a\equiv-ud\bmod m\). Its scalar residue at \(53\) is \(a\equiv\pm ud\), which gives \(V\equiv21\) or \(0\bmod53\), respectively.

If two accepted generators of the **same** ideal gave opposite \(53\)-branches, their ratio would be a norm-one unit with residues \(+1\bmod m\) and \(-1\bmod53\). If this unit is totally positive, the test above forces
\[
53x^2-my^2=4.
\]
Modulo \(5\), this requires \(x^2\equiv3\), impossible. If the unit is totally negative, negate it. The sign partition reverses and the test forces \(mx^2-53y^2=4\), which requires \(y^2\equiv2\bmod5\), also impossible.

This rules out a **relative ray orientation within any one accepted ideal**. It does not choose the branch before a generator is known, and it does not rule out different ideals on the two branches.

### Exact controls

| Auxiliary \(M\) | Target \(D\) | Integer line points and unit action |
|---:|---:|---|
| \(7685=53\cdot5\cdot29\) | \(45408329=848^2+6685^2\) | \(V=36,\ B=30528\) is accepted. The same obstruction at \(5\) forbids switching to \(53\mid V\) within its ideal. |
| \(70013=53\cdot1321\) | \(99391169=1060^2+9913^2\) | The **same ideal** gives \((V,B)=(36,38160)\) and \((298602,79081830)\), with the latter \(V\) divisible by \(53\). The generators differ by the norm-one unit \((1323+5\sqrt{70013})/2\), whose residues are \(+1\bmod1321\) and \(-1\bmod53\). |

Both controls use genuine Gaussian anchors. The second shows that the literal obstruction depends on the arithmetic of the two factors, rather than on the ramified prime \(53\) alone.

### Inline replay

Run `python3 -I -S -B verify.py`.

Verified output:

```text
literal 20 0 21
rigid control 45408329 36 30528
flip control 99391169 (36, 38160) (298602, 79081830)
```