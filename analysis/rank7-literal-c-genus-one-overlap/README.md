The frozen mixed-slope overlap is exactly a genus-one equation on one integer progression. The reduction rules out two entire squareclass branches on that progression without adding residue primes. I also verified an everywhere-locally-soluble control in the same quartic family that has no rational point. The literal \(C\) and the original genus-16 target remain **UNKNOWN**.

### Exact reduction on the frozen progression

Write \(T_{\rm P}=39929C\). Use the two primitive anchors at \((644,20267)\) and \((695,564)\), with signed norms \(m_0>0>m_1\), and set \(M_i=|m_i|\), \(M=M_0M_1\). The opposite-slope alignment with \(w=41428058655\) gives a common coordinate \(x=x_0+hz\), \(z\in\mathbb Z\). The first and second centered coordinates of the two anchors are
\[
(2x,\;2x-M_0),\qquad(-3x,\;-3x-M_1).
\]
Their companion norms are \(4SG_0/m_0\) and \(9SG_1/m_1\), where \(S=x^2-T_{\rm P}w^2\) and \(G_i\) is the square of the second centered coordinate minus \(T_{\rm P}(2w)^2\) or \(T_{\rm P}(3w)^2\), respectively. In particular, \(S\ne0\). The product is a negative rational square exactly when \(MG_0G_1\) is a square.

Put
\[
a=M_0/2,\qquad b=-M_1/3,\qquad d=a-b,\qquad D=4T_{\rm P}w^2,\qquad U=2x-a-b.
\]
Here \(a,b\) are integers. Direct substitution gives \(G_0=(U-d)^2-D\) and \(4G_1=9((U+d)^2-D)\). Thus the exact remaining test for this overlap is
\[
Y^2=M f_- f_+,\qquad f_\pm=(U\pm d)^2-D,\qquad U\in U_0+2h\mathbb Z. \tag{1}
\]
The quartic has four simple roots and hence genus one. It maps to the rational 2-torsion curve
\[
E:\quad V^2=X\bigl(X^2-2M(d^2+D)X+M^2(d^2-D)^2\bigr),
\qquad (X,V)=(MU^2,MUY).
\]
The inverse test on \(E(\mathbb Q)\) is exact. Recover \(U\) from \(X/M=U^2\), check one sign against the frozen progression, and set \(Y=V/(MU)\). The progression avoids \(U=0\).

Two global restrictions follow.

- **Finite squareclass support.** The gcd of \(f_-\) and \(f_+\) divides \(4d(d^2-D)\). Indeed, their difference is \(4dU\), and \(f_-=U(U-2d)+d^2-D\). In a solution of (1), any prime of odd valuation in either factor therefore divides \(4Md(d^2-D)\).
- **Both square-factor branches are excluded for every integer \(z\).** The exact least absolute representative \(\mu=\min_{z\in\mathbb Z}|U_0+2hz|\) satisfies \(2(\mu-d)>D+1\). Consequently each \(f_\pm\) lies strictly between \((|U\pm d|-1)^2\) and \(|U\pm d|^2\). Neither factor can be a square, so the squareclass of \(f_-\) can be neither \(1\) nor \(M\). The replay gives bit lengths \((610,920,1217,1008,1007)\) for \((d,D,M,2h,\mu)\).

### What the genus-one equation adds

Writing \(W=U^2-d^2-D\), equation (1) becomes the conic
\[
W^2-M(Y/M)^2=T_{\rm P}(4dw)^2
\]
with the additional requirement \(W+d^2+D=U^2\) on the frozen progression. The unrestricted conic \(W^2-MV^2=T_{\rm P}Z^2\) is equivalent over \(\mathbb Q\) to the original Gaussian-norm question. To see this, let the product of the two anchors be \(A+B\sqrt{T_{\rm P}}\), of norm \(-M\). A conic point gives
\[
W^2+(AV)^2=T_{\rm P}\bigl(Z^2+(BV)^2\bigr).
\]
Conversely, a rational two-square representation of \(T_{\rm P}\) gives a norm-\(-1\) element of \(\mathbb Q(\sqrt{T_{\rm P}})\). Multiplying the anchor product by it gives a norm-\(M\) element and hence a conic point. Since \(39929=173^2+100^2\), a rational Gaussian norm for \(T_{\rm P}\) gives one for \(C\), and the two-square theorem gives integer coordinates for \(C\).

The fixed square abscissa is an extra constraint. A directly checked true positive in the same family is d=2, D=8, M=7, U=6, Y=56. The literal dyadic progression gives a separate control: The polynomial \(H(z)=MG_0(z)G_1(z)/2^8\) is integral and reduces to \(1+z\) modulo 2. Its derivative is odd everywhere, so it permutes residues modulo every power of 2 by successive lifting. Exactly \(1/6\) of the progression in \(\mathbb Z_2\), in Haar measure, passes the square condition. The actual specialization \(z=6\) passes over \(\mathbb Q_2\) with valuation 8 and unit \(1\bmod8\), and fails the exact integer square test.

Rerun `python3 -I -B check.py`. This does not determine the rank or rational points of the literal progression curve, and does not resolve C.
