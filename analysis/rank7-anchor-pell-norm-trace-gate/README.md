**The literal Pell line reduces to a specific norm and trace condition in the real order of discriminant \(M=C-u^2\).** Every integer solution loses a forced factor \(36\cdot53\) in the Pell coordinates. After that removal, a primitive solution requires a one-sided ideal of norm \(C\), a square correction, and a prescribed trace residue. I verified a control where the required ideal is narrowly principal but **every** positive-norm generator fails that residue. **Literal \(C\) remains UNKNOWN.**

### Exact normalization of the unrestricted line

Keep the literal anchors \(z,u\) from the preceding turn and write
\[
\delta=z-u,\qquad M=C-u^2,\qquad L=MV-u\delta .
\]
The integer line is equivalent to \(L^2-MB^2=C\delta^2\) with \(L\equiv-u\delta\bmod M\). The literal data give \(M\equiv5\bmod8\), \(v_2(\delta)=v_3(\delta)=2\), and \(\gcd(M,\delta)=53\), with \(v_{53}(M)=v_{53}(\delta)=1\).

The forced \(2\)- and \(3\)-adic valuations put \((L+B\sqrt M)/36\) in
\[
O=\mathbb Z[(1+\sqrt M)/2].
\]
Indeed, \(v_3(V)=2\) makes \(L,B\) divisible by \(9\). At \(2\), when \(v_2(V)=1\), both \(L\) and \(B\) have valuation one and give the half-integral branch in \(O\). When \(v_2(V)=2\), both are divisible by \(4\) and give the integer-coefficient branch. This uses the order \(O\), without assuming it is the maximal order.

The norm after dividing by \(36\) has valuation two at \(53\). Since \(v_{53}(M)=1\), reducing the norm first modulo \(53\) and then modulo \(53^2\) forces **both** coefficients to be divisible by \(53\). Thus the ramified ideal contribution is the rational factor \((53)\).

Set \(d=\delta/1908\) and \(m=M/53\). The resulting exact test is
\[
\boxed{\eta=a+b\sqrt M\in O,\qquad
N(\eta)=Cd^2,\qquad a\equiv-ud\pmod m.}
\]
Here half-integer coefficients are reduced using the inverse of \(2\) modulo \(m\). Conversely, any such \(\eta\) gives the integers
\[
V=\frac{36(a+ud)}m,\qquad B=1908b.
\]
For literal \(C\), \(|d|\) has 406 bits, \(Cd^2\) has 1,643 bits, and \(\gcd(Cd^2,2M)=1\). At \(53\), the two choices \(a\equiv -ud,+ud\) give \(V\equiv0,21\bmod53\), respectively. The former local gate therefore becomes a choice of generator residue after the forced ramified factor is removed.

### The necessary ideal and its orientation

On the branch \(\gcd(B,C)=1\), put \(\rho=(uV+\delta)/B\bmod C\). Then \(\rho^2=-1\bmod C\), and the ideal contribution at \(C\) must be
\[
\mathfrak p_C(\rho)=(C,\sqrt M-u\rho).
\]
Indeed, \(L\equiv-u(uV+\delta)\bmod C\), so the generator vanishes on the indicated side. Since \(\gcd(C,Md)=1\) and \(B\) is a unit at every prime of \(C\), the entire prime power at each such prime lies on just one side.

More precisely the required principal ideal has the form
\[
(\eta)=(c)\,\mathfrak p_C(\rho)\,\mathfrak b^2,\qquad
c\mid |d|,\qquad N\mathfrak b=|d|/c.
\]
To obtain this form, strip the common rational ideal factors from the part of norm \(d^2\). At split primes the exponents remaining on the selected side are even. At inert primes the contribution is rational and is stripped entirely. All these ideals are away from the order discriminant, by the verified gcd. The unrestricted norm-and-trace test above also covers nonprimitive solutions; the one-sided formula is for the branch with \(\gcd(B,C)=1\).

**Narrow principality alone is insufficient.** For a proposed ideal with one positive-norm generator \(\eta_0\), let \(\epsilon_+\) generate the positive-norm units up to sign, in this same order. The map \(a+b\sqrt M\mapsto a\bmod m\) is a ring homomorphism, and the image of a norm-\(+1\) unit squares to \(1\). Consequently all generators of the required positive norm give at most four scalar residues,
\[
\pm a_0,\qquad \pm a_0\,\tau(\epsilon_+)\pmod m.
\]
Testing for \(-ud\bmod m\) in that set is exact. If the order has a norm-\(-1\) unit, the set shrinks to \(\{\pm a_0\}\): the positive-norm subgroup is generated up to sign by the square of a fundamental negative-norm unit, whose scalar residue is \(-1\). This uses the unit group of the order, not that of an unverified overorder.

### Exact controls

- **Accepted half-integral generator.** For \(D=28667153,\ u=6,\ z=1914\), the normalized element is
  \[
  \eta=(540877+101\sqrt{28667117})/2,\qquad N(\eta)=D.
  \]
  It passes the trace gate and recovers \(V=18,\ B=96354\), hence the actual coordinates \((112,5353)\).
- **Rejected orientation on a narrowly principal ideal.** Take \(D=754862705,\ u=27474,\ z=25566\), so \(d=-1\), \(M=42029=53\cdot13\cdot61\), and \(m=793\). The element \(27487+4\sqrt M\) is totally positive and has norm \(D\). But \((205+\sqrt M)/2\) is a norm-\(-1\) unit, so the only scalar residues of positive-norm generators of this ideal are \(525,268\bmod793\). The required residue is \(512\). This rejects the **specified ideal**, not the target or every ideal of norm \(D\). The target itself has the verified representation \(24241^2+12932^2\).

For literal \(C\), the normalization and orientation tests are complete as interfaces. The missing arithmetic is a principal representative of the required norm that passes the residue test, or an independent literal factor or Gaussian witness.

### Inline replay

Run `python3 -I -S -B verify.py`.

Verified output:

```text
literal 406 1643 1 21
positive 28667153 540877 101 18684793
wrong orientation 754862705 (525, 268) 512
```