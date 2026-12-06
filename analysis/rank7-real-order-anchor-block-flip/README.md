**The real-quadratic block flip reduces to one exact negative norm equation.** For literal rank‑7 \(C\), I verified two available anchor blocks, \(5\) and \(25\), and proved a common denominator lower bound for both. A positive control succeeds by this bridge even though its ordinary negative Pell equation is insoluble. No literal witness emerged. **\(C\) remains UNKNOWN.**

### The real-order bridge

Let \(D\) be odd and nonsquare, \(M=D-z^2>0\) odd, and \(\gcd(M,D)=1\). Suppose \(M=BR\) with \(\gcd(B,R)=1\). In \(\mathbb Z[\sqrt D]\), put
\[
J_B=(B,z+\sqrt D),\qquad J_R=(R,z+\sqrt D).
\]
These ideals are invertible because their norms are coprime to \(2D\). Their product is \((z+\sqrt D)\), whose displayed generator has norm \(-M\).

Flip the ideal orientation only on \(B\). The resulting ideal \(J_R\overline{J_B}\) has a generator of positive norm **if and only if** there is an integer solution
\[
u^2-Dy^2=-B^2
\]
on the orientation of \(J_B^2\). To verify that orientation, lift \(-z\bmod B\) to a root \(r^2\equiv D\bmod B^2\) and check \(u+yr\equiv0\bmod B^2\). Since \(|N(u+y\sqrt D)|=B^2\), the containment in \(J_B^2\) is then equality. The two generators are related by
\[
\beta=\frac{B(z+\sqrt D)}{u+y\sqrt D},\qquad N(\beta)=M.
\]

For two-square recovery, the oriented ideal check is unnecessary once the integer norm identity is known. Since \(B\) is coprime to \(D\), \(\rho=uB^{-1}\bmod D\) satisfies \(\rho^2=-1\bmod D\). The Gaussian gcd of \(D\) and \(\rho+i\) has norm exactly \(D\), giving actual integer coordinates.

### Literal \(C\) and the exact obstruction range

Starting with the \(z=2370\) witness, one legal reflection with normal \((1,-1,1)\) gives an anchor \(M\equiv90\bmod125\) using the third coordinate. The reflection with normal \((1,-1,-1)\), using the second coordinate as anchor, gives \(M\equiv50\bmod125\). These verify the full \(5\)-power blocks \(5\) and \(25\), respectively. Both anchor norms are coprime to \(C\).

I used the real continued fraction of \(\sqrt C\) to exclude **every** equation \(u^2-Cy^2=-B^2\) in the range
\[
1\le B\le
15877509999108342605856077707086071235690300998141648217570966,
\qquad 0<|y|<2^{7439}.
\]
This includes both literal flips. The argument does not enumerate \(u,y\). Divide out their gcd first, which also divides \(B\). In the reduced equation, \(2B^2<\sqrt C\) forces \(|u|/|y|\) to be a continued-fraction convergent by Legendre’s criterion. If the complete quotient after convergent \(p_i/q_i\) has denominator \(Q_{i+1}\), its signed norm is
\[
p_i^2-Cq_i^2=(-1)^{i+1}Q_{i+1}.
\]
This follows by taking norms in the recurrence relating consecutive approximation errors. The first 4,096 convergents have minimum negative-norm magnitude \(Q_{\min}\), and the displayed block bound is \(\lfloor\sqrt{Q_{\min}-1}\rfloor\). The next convergent denominator has 7,440 bits. Thus the exclusion is on the stated **integer denominator range**. The full period of \(\sqrt C\) was not determined.

### Exact controls

| Target | Anchor and flip | Verified result |
|---:|---|---|
| \(1961\) | \(z=4,\ M=1945=3^2+44^2=5\cdot389\) | \(44^2-1961=-25\) lies on the required orientation. The flipped generator is \(357-8\sqrt{1961}\), of norm \(1945\). The resulting coordinates are \((5,44)\). The continued-fraction period is \(16\), so \(u^2-1961y^2=-1\) is insoluble. |
| \(161\) | \(z=4,\ M=145=1^2+12^2=5\cdot29\) | \(u^2-161y^2=-25\) is impossible modulo \(7\). Also \(161\bmod49=14\), so the target has an odd inert valuation and no ordinary two-square representation. |

The positive control shows what the block flip adds: a negative norm with a small square on the right can recover a genuine Gaussian witness when the integer negative Pell unit is unavailable.

### Standalone replay

Run `python3 -I -S -B verify.py`.

The literal receipts were `literal anchor 5 90`, `literal anchor 25 50`, and `literal cutoff 4096 407 7440`. A larger-denominator solution on either orientation would still supply a valid literal witness.

The root of −1 read from an exact negative-square norm with gcd(B,D)=1 proves a primitive two-square witness, a stronger positive statement than the ordinary norm question. Conversely, failure of this bridge is not a negative verdict for the ordinary norm question.
