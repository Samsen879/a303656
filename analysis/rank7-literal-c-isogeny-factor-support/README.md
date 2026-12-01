The literal progression admits a factor-supported descent. It reduces the possible shared squareclass to two coprime composite blocks of **402 and 1135 bits**, plus \(3,5,79\). A joint character test rules out using either block only through its whole squareclass. Every solution must select a proper part of at least one block. **The original \(C\) remains UNKNOWN.**

### Two-isogeny scope

For the frozen quartic \(Y^2=M[(U-d)^2-D][(U+d)^2-D]\), put
\[
a=-2M(d^2+D),\qquad b=M^2(d^2-D)^2.
\]
The map \((U,Y)\mapsto(MU^2,MUY)\) lands on \(E:y^2=x(x^2+ax+b)\). The dual-isogeny partner is
\[
E':\quad y^2=x(x+4Md^2)(x+4MD).
\]
The quartic has a rational point exactly when \([M]\) is in the \(x\)-coordinate image of \(E(\mathbb Q)/\widehat\phi E'(\mathbb Q)\). Recovering an **integer progression** point additionally requires \(U\in U_0+2h\mathbb Z\). The exceptional \(U=0\) and infinity points require \(M\) to be a square, and the frozen \(M\) is nonsquare.

A rational point on this quartic would force positive rank on the **literal** \(E\). Its only nonzero rational 2-torsion point is \((0,0)\), and this point has trivial \(x\)-coordinate class because \(b\) is square. A rational half would have \(x^2=b\) by duplication. At either such \(x\), \(y^2=x^2(2x+a)<0\). Thus the 2-primary torsion contributes only the trivial class, and odd-order torsion has trivial image in a group of exponent two. I did not determine the literal rank or certify the class in the Selmer group. [SageMath two-isogeny descent documentation](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/descent_two_isogeny.html)

### Factor-supported test on every integer in the progression

For the two frozen companion polynomials \(G_0,G_1\), the following divisions give primitive integer quadratics:
\[
P_0=\frac{G_0}{12wM_0},\qquad P_1=\frac{G_1}{3wM_1}.
\]
The quartic right side is \((4wM)^2P_0P_1\). Both \(P_i(z)>0\) on the progression. Thus the remaining equation is exactly
\[
P_0(z)=s\,v^2,\qquad P_1(z)=s\,u^2
\]
for a positive squarefree \(s\) and integers \(z,u,v\).

Write \(P_i=a_i z^2+b_i z+c_i\). At a prime where at least one leading coefficient is nonzero, a common finite root requires the quadratic resultant to vanish. If both leading coefficients vanish, primitivity requires two proportional, nonconstant linear reductions for a common finite root. This replaces the resultant condition there by \(b_0c_1-b_1c_0\equiv0\) and excludes primes dividing both \(b_i\). The replay implements both cases. The raw resultant has 3889 bits, while the resulting support multiple is
\[
K=3\cdot5\cdot79\,A^2B,\qquad
\gcd(A,B)=1,\qquad (\operatorname{bits} A,\operatorname{bits} B)=(402,1135).
\]
In particular \(s\mid3\cdot5\cdot79\,AB\).

The literal coefficients give \(P_0(z)\equiv23\pmod {61}\) and \(P_1(z)\equiv3\pmod8\). For the 396-bit odd modulus \(N\) computed below, \(P_1\) is constant modulo \(N\) with Jacobi symbol \(+1\). Hence
\[
s\equiv3\pmod8,\qquad (s/61)=-1,\qquad(s/N)=+1.
\]
The character \(\chi(q)=(q/61)(q/N)\) is \(+1\) on each of \(3,5,79,A,B\). Since \(\chi(s)=-1\), at least one of \(\gcd(s,A)\), \(\gcd(s,B)\) has negative character. That contribution is neither trivial nor the squareclass of the entire block. Moreover, every prime in a selected contribution from \(AB\) must split in \(\mathbb Q(\sqrt{39929C})\), by reducing the defining norm polynomial at its common root. The replay independently gives \((39929C/A)=-1\), so some support of the first block is necessarily unavailable.

The 1547-bit support multiple \(3\cdot5\cdot79\,AB\) has at most 184 distinct primes. The four character bits above leave at most \(2^{180}\) squareclasses, with zero if the support has no \(\chi=-1\) prime. Indeed, \(3,5,79\) generate three independent bits in the joint word, and a \(\chi=-1\) prime supplies the fourth. This bounds the **squareclass list**, with the simultaneous equations still to solve. The missing arithmetic is the primewise character support inside \(A,B\). That support is coprime to \(C\), so even a complete obstruction here would close this progression rather than decide the original two-square question.


Run `python3 -I -B check.py` for an independent standalone arithmetic replay.
