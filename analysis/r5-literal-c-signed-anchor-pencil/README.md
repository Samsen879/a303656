**The two literal signed anchors have no common primitive eigenline modulo any nontrivial divisor of \(C\).** Each anchor still gives a split matrix model modulo \(C\), with the same canonical kernel. Comparing the signed operators gives an exact root-extraction rule for their quadratic pencil. On literal \(C\), finding a primitive zero of that pencil is equivalent to finding a root of \(-1\). No root or odd inert divisor was obtained. **\(C\) remains UNKNOWN.**

### Signed-anchor comparison

Let \(n>1\) be odd, \(\gcd(n,2d)=1\), and \(E=(\mathbb Z/n)[i]\). Suppose two integral anchors satisfy
\[
N(A_+)-dN(B_+)=N(A_-)+dN(B_-)=n,
\qquad \gcd(n,N(B_+)N(B_-))=1.
\]
The literal anchors in #2275 have \(d=4881\), \(B_+=4+4i\), and \(B_-=746\). [Frozen draft #2275](https://github.com/Samsen879/a303656/pull/2275)

Independently for each sign, set \(q_\pm=A_\pm/B_\pm\) in \(E\) and define \(J_\pm(z)=q_\pm\bar z\). Then \(J_\pm^2=\pm d\). Using multiplication by \(i\) and \(J_\pm\) gives the corresponding split quaternion representation on \(E\). In either model the anchor acts as \(z\mapsto A_\pm(z+\bar z)\), with kernel \(i(\mathbb Z/n)\) and image \(A_\pm(\mathbb Z/n)\).

For either sign, a primitive invariant line is equivalent to a scalar root \(\lambda_\pm^2=\pm d\). One direction follows by reading the eigenvalue on a primitive generator. In the other direction, \((1+J_\pm/\lambda_\pm)/2\) projects onto a rank-one direct summand. Two **separately supplied** eigenlines give a root of \(-1\) via \(\lambda_-/\lambda_+\).

Now put
\[
\eta=q_-/q_+=r+si,\qquad N(\eta)=-1.
\]
For any \(m\mid n\), the two operators have a **common** primitive invariant line modulo \(m\) if and only if \(s\equiv0\bmod m\) and \(d\) has a square root modulo \(m\). Indeed, on a common line both \(\eta=J_-J_+^{-1}\) and its conjugate by \(J_+\) act by the same scalar. Their difference is multiplication by \(2si\). Primitivity forces \(s\equiv0\bmod m\). Conversely, with \(s=0\) the two operators are scalar multiples, so the projector for \(J_+\) supplies the common line.

For the actual \(C\), the replay gives \(\gcd(C,s)=1\). It also checks that neither anchor’s canonical kernel nor its image is an eigenline for its own signed operator modulo any nontrivial divisor. This closes the common-line construction for these anchors. The separate eigenline construction still requires the two scalar roots.

### Factorization-free pencil rule and its limit

The signed pencil satisfies the exact identity
\[
(XJ_++YJ_-)^2
=d\,N(X+Y\eta)
=d\bigl((X+rY)^2+s^2Y^2\bigr).
\]

- Saturate the prime support of \(\gcd(n,s)\) in \(n\). On this block, \(r\) is already a root of \(-1\) modulo every prime. Newton lifting gives a root on the entire block, including repeated powers.
- On the complementary block, \(s\) is a unit. Given a primitive pair \((X,Y)\), take the gcd of the pencil norm with that modulus. On any resulting nontrivial divisor, \(Y\) is a unit and \((X+rY)/(sY)\) is a root of \(-1\). This root also lifts to the saturated block. In particular, a primitive pencil gcd can only select split primes.
- Conversely, a root \(\rho^2=-1\bmod m\) on the unit-\(s\) block gives the primitive zero \((X,Y)=(s\rho-r,1)\bmod m\). Thus passing to the pencil preserves the scalar root problem exactly.

The extraction uses \(O(\log b)\) modular multiplications and inversions after reduction of the inputs, where \(b\) is the bit length of \(n\), including saturation and lifting. A conservative schoolbook bit bound is \(O(b^3\log b)\). This bound assumes a supplied primitive pencil pair or a nontrivial gcd with \(s\).

The limitation is sharp. For **every** odd \(n\) coprime to \(2d\), modular data \(q_+,q_-\) with the two prescribed norms and unit \(s\) exist. Over \(\mathbb F_p\), the Gaussian norm is surjective on units. Its norm-\(-1\) fiber has \(p-1\) elements at split primes and \(p+1\) at inert primes. At most two have zero imaginary coordinate, and at \(p=3\) none do. A nonzero partial derivative lifts the chosen norms through prime powers. CRT combines them, and \(q_-=\eta q_+\) sets the second sign. The replay also gives two **actual integer signed-anchor controls**. At \(5345=4^2+73^2\), both signs have separate eigenlines and the pencil gives a root, while the common line fails. At \(5089=7\cdot727\), the same signed-anchor and unit-\(s\) hypotheses hold, while \(v_7=1\) rules out a two-square norm.


### Independent replay

`python3 -B verify.py` recomputes C, both raw norm identities, all three unit tests, and three independent controls. The matrix pencil yields a root only when it is given a primitive nontrivial zero or picks up a nontrivial split block. Literal C still has neither a two-square certificate nor an exhibited odd inert valuation.
