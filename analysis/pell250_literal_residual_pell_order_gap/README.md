**Every prime divisor of the literal \(W_0\) has a quantitative gap in its Pell exponent relations.** Put \(m=R+MK\) at the frozen index \(b=0\), let \(E=20m\), and set \(\epsilon=19+6\sqrt{10}\). If \(p\mid W_0\) and \(d=\operatorname{ord}_p(\epsilon)\) in the norm-one torus, then
\[
\boxed{\min_{1\le j\le64}\|jE\|_d\ge65},
\qquad \|x\|_d=\min_{h\in\mathbb Z}|x-hd|.
\]
In particular, \(d\ge4225\) and \(\operatorname{ord}_p(\epsilon^E)>64\). The proof uses 4,160 exact gcd tests and no prime-bound scan.

### The exponent test

The original Pell unit is \(\epsilon^5\). If \(X=\epsilon^E\) and \(S=X+X^{-1}\), then \(S=4Y^2-2\), and direct substitution gives
\[
S^2+356S+3284=2000(t+2).
\]
For \(p\mid W_0\), the trace \(S\bmod p\) therefore satisfies the fixed quadratic on the left.

Let \(L_0(S)=2,\ L_1(S)=S,\ L_{j+1}(S)=S L_j(S)-L_{j-1}(S)\), and \(U_a=\epsilon^a+\epsilon^{-a}\). If \(jE\equiv\pm a\bmod d\), the same prime must divide
\[
Q_{a,j}=\operatorname{Norm}_{\mathbb Q(\sqrt{71})/\mathbb Q}
  \bigl(U_a-L_j(-178+20\sqrt{71})\bigr).
\]
These eliminants are nonzero for \(j>0\). The two conjugate arguments of \(L_j\) are negative with distinct magnitudes greater than two, so their images have distinct magnitudes. Neither value can equal the rational integer \(U_a\).

The replay certifies \(\gcd(W_0,Q_{a,j})=1\) for \(0\le a\le64\) and \(1\le j\le64\). It computes this gcd using \(t+2\bmod D|Q_{a,j}|\), where \(D=2(73\cdot1319)^2 C\), without expanding the literal cofactor. The lower bound on \(d\) follows by placing \(0,E,\ldots,64E\) on the residue circle modulo \(d\). A repeated residue gives a zero relation. Otherwise one of the 65 gaps is at most \(\lfloor d/65\rfloor\).

### What this settles about all-split compatibility

- **The order test detects a genuine split divisor of the raw target.** At \(4909\), the exact base order is \(4910\) and \(E\equiv1130\bmod4910\). The relation \(13E\equiv-40\bmod4910\) is caught even though the least signed residue of \(E\) itself exceeds 64. The prime was already removed from \(W_0\).
- **Passing the order test leaves a separate exact exponent gate.** The removed split divisor \(7342297\) passes the test and satisfies the literal trace equation. The known inert control \(69911\) also passes the order test, but \(t+2\equiv407\bmod69911\) at \(b=0\).
- **The preceding all-split Frobenius model still permits the order gap.** For fixed \(E\), only finitely many primes can violate the gap. Each such prime divides the norm of \(\epsilon^{jE\pm a}-1\) for one of the finitely many pairs in the test. The infinitely many split primes from the preceding compatibility theorem can avoid that finite set. This proves compatibility with the new *necessary* relation. It gives no divisor of \(W_0\) satisfying the full exact exponent equation.

The original 47 negative gates passed again, including \(2t+73\equiv4017\cdot4259\bmod4259^2\). The norm status of \(W_0\) remains open.

### Standalone replay


Run `python -I -S check.py`. The additional order gap holds for every actual prime dividing the frozen W0, but is a necessary condition and can be met by the merely locally compatible split primes from #887. No raw norm decision.
