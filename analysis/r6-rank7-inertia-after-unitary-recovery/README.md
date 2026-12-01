# Recover true unitary blocks before reading first-difference inertia

**A first-difference gcd can certify odd inertia only after its prime powers are recovered from the target.** I give a factorization-free recovery rule and an exact obstruction to reading valuation parity from the raw gcd. The controls keep the native exponents, the coefficient \(7986363\) up to a square multiplier, the denominator, and the 832-bit size. **Literal \(C\) remains UNKNOWN.**

### Unitary recovery rule

For an odd target \(N\) and a nonzero first difference \(D\), put
\[
g=\gcd(N,D),\qquad k=\operatorname{bitlength}(N),\qquad
S=\gcd(N,g^k),\qquad B=\frac{S}{\gcd(S,(N/g)^k)}.
\]
Then \(S\) is the full unitary block supported by the first hit. The integer \(B\) is the **largest unitary divisor of \(N\) contained in \(g\)**. At \(p\mid S\), the denominator in the formula for \(B\) removes the entire \(p\)-part exactly when \(v_p(D)<v_p(N)\).

Either block, if congruent to \(3\bmod4\), certifies an odd Gaussian-inert valuation in \(N\). On the discarded block \(S/B\), the raw gcd records only a lower bound on each valuation.

### Exact obstruction with the native powers

Keep the original \(A=3^{113}, B_0=5^{200}, U=3^{427}, V=5^{70}\), and \(J=441\cdot39929\). The spacing-7 first difference
\[
D=AU(U-1)+B_0V(V-1)
\]
is independent of the constant coefficient. The genuine inert prime \(467\) divides \(D\) **exactly once**, and neither native rate has period at that prime. Literal \(C\) is \(79\bmod467\).

Now vary only the square multiplier in the constant:
\[
N(t)=\frac{AU+B_0V-A-B_0+7986363\,t^2}{J},
\qquad t\equiv1\pmod{16J}.
\]
The numerator has a simple root \(t=168\bmod467\). Hensel lifting, followed by choosing a residue that misses the next lift, permits any exact positive valuation at 467. Here are two verified controls:

| \(t\) | \(v_{467}(N(t))\) | \(v_{467}(\gcd(N(t),D))\) |
|---:|---:|---:|
| 7295068548433 | 1 | 1 |
| 23801850587316817 | 2 | 1 |

Both controls are 832-bit integers congruent to literal \(C\bmod16\), with exactly the same first difference. The first has an odd inert certificate at 467. The second has even valuation there. Thus neither the exact first difference nor its raw hit depth determines the target’s inertia parity, even in this constrained sparse family. On literal \(C\), the spacing-7 gcd is 1, so the recovery rule produces no block.


Run `python3 -I -B verify.py` for the native spacing-7 calculation and both exact comparison valuations. Neither comparison varies the first difference, but both vary the square multiplier of the constant. Hence this proof does not assert that both have the original literal formula or settle C. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`; related #2358.
