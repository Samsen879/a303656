**The scalar norm extends to every supplied good split prime while retaining the literal H91 branch.** At \(199\), the unlabelled norm vanishes modulo both \(199^2\) and \(199^3\) for both original controls. The branch-selected norm recovers their distinct exact depths, one and two. This gives a local test for a supplied prime and order. It excludes no new primes or coindices, and rational \(w_1\) remains open.

### Branch-selected norm

Use the literal data
\[
 A=(7969+2520\sqrt{10})/31,\quad B=39480499+12484830\sqrt{10},\quad
 Z=A^{2j}B^{2n},\quad d=31^{2j},
\]
with \(j=136817663614266234600099\) and \(n=14859089425478202632110960\) on the fixed escape phase. The original ordinate test satisfies
\[
 P(Z)=10000Z^2V/d^2,\qquad
 P(X)=X^4+356X^3+49286X^2+356X+1.
\]

Let \(r\notin\{2,3,5,11,23,31\}\) be split in \(\mathbb Q(\sqrt{10})\). Choose either split embedding, take \(m=\operatorname{ord}_r B\), and suppose \(B^m\equiv1\bmod r^s\). Verify that the **literal** \(z_0=Z\bmod r\) is a root of \(P\). Put \(k=m/\gcd(m,2n)\) and \(D=A^{2jk}\). The four roots are simple modulo \(r\), since the trace quadratic
\[
 Q(t)=t^2+356t+49284
\]
has discriminant \(-70400\) and values \(50000,48576\) at \(2,-2\). With \(\rho\) the unique lift of \(z_0\), the branch identity gives
\[
 \min(v_r(V),s)=\min(v_r(\rho^k-D),s).
\]
Indeed \(Z^k\equiv D\bmod r^s\), and the difference quotient of \(X^k\) at \(Z,\rho\) reduces to the unit \(kz_0^{k-1}\). Changing embeddings sends \((\rho,D)\) to \((\rho^{-1},D^{-1})\), which multiplies the contact by a unit. If \(m\mid 2T\), the test is constant on the coarse phase \(n\bmod T\).

In \((\mathbb Z/r^s\mathbb Z)[X]/P\), start with
\[
 e_0(X)=\frac{P(X)-P(z_0)}{X-z_0}\,(P'(z_0)^{-1}\bmod r).
\]
This evaluates to 1 at the literal root and to 0 at the other roots modulo \(r\). Apply \(e\mapsto3e^2-2e^3\) \(\lceil\log_2s\rceil\) times. The identities \(3e^2-2e^3=e^2(3-2e)\) and \(1-3e^2+2e^3=(1-e)^2(1+2e)\) double the precision at each root, including roots in the unramified splitting extension. The terminal \(e\) therefore gives
\[
 \operatorname{Norm}_{(\mathbb Z/r^s\mathbb Z)[X]/P}
       \bigl(1+e(X)(X^k-D-1)\bigr)
 =\rho^k-D\pmod{r^s}.
\]
The selected factor is \(\rho^k-D\). Each of the other three factors is 1, even if its projection under the \(k\)-th power collides with the selected one.

The scalar norm uses the same two quadratic steps. Put \(t=X+X^{-1}\), so \(Q(t)=0\) and \(X^2-tX+1=0\). The norm of \(u+vX\) to the trace algebra is \(u^2+tuv+v^2\). Reduce that to \(a+bt\bmod Q\) and take \(a^2-356ab+49284b^2\). Given \(D,z_0\), the procedure uses \(O(\log k+\log s)\) fixed-degree modular polynomial products and requires no quartic root lift.

### Exact controls and portable replay

At \(6367\), the original unlabelled trace norms modulo \(6367^3\) are \(73786838283\) and \(95225380461\), of depths one and two. At \(199\), the original unlabelled trace norm has depths four and five, and the derivative has depth two in both cases. The branch-selected residues at \(199\) are:

| Precision | Original address | Literal labels \(32,56\) |
|---|---:|---:|
| \(199^2\) | \(35101060\) | \(15721,\ 23880\) |
| \(199^2\) | \(25918386333357014101060\) | \(0,\ 0\) |
| \(199^3\) | \(35101060\) | \(1243352,\ 1172309\) |
| \(199^3\) | \(25918386333357014101060\) | \(3286883,\ 4593716\) |

The controls absorb a fixed power of \(B\) into the coefficient and use a powered clock at the same physical addresses. They calibrate the test at ordinary primes. Independent direct quartic lifts and multiplication determinants agree with all eight selected residues. The frozen nine positives, 47 negatives, and \(e=73\) safeguard passed at main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The coindex-\(128\) screen was left untouched.


