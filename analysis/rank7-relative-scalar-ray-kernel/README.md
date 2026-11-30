**The two literal \(53\)-branches are distinct ray classes, but every quadratic character gives them the same value.** The relative ray group is exactly cyclic of order \(52\). The branch difference is its unique order-two element, and is the square of an explicit order-four element. Thus genus characters can reject both branches together, but they cannot choose between them. **Literal \(C\) remains UNKNOWN.**

### The exact relative ray group

Keep \(M=C-u^2\), \(m=M/53\), and \(d=(z-u)/1908\) from the normalized line. In \(O=\mathbb Z[(1+\sqrt M)/2]\), write \(\tau_n(a+b\sqrt M)=a\bmod n\) for odd \(n\mid M\). This is a ring map because \(\sqrt M\) maps to zero and \(2\) is invertible modulo \(n\).

Use the same group of invertible fractional ideals prime to \(2M\) for both moduli. Let \(G_n\) be its quotient by principal ideals admitting a positive-norm generator \(\alpha\) with \(\tau_n(\alpha)=1\). This definition uses the actual order \(O\), even if it is nonmaximal. It is the scalar-residue version of the ray quotient. For fractional generators, the scalar maps extend through localization at rational integers coprime to 2M; invertibility and coprimality mean the generators are local units at the omitted primes.

A class in \(\ker(G_M\to G_m)\) has a representative \((\alpha)\) with \(N(\alpha)>0\) and \(\tau_m(\alpha)=1\). Its residual parameter is \(\tau_{53}(\alpha)\). This parameter is well-defined: two such generators differ by a norm-one unit with scalar residue \(1\bmod m\), and the literal unit obstruction excludes residue \(-1\bmod53\). Briefly, a totally positive unit with the forbidden signs forces \(53x^2-my^2=4\); a totally negative one, after negation, forces \(mx^2-53y^2=4\). Since \(5\mid m\), these require \(x^2\equiv3\) or \(y^2\equiv2\bmod5\), respectively. Both are impossible. Every nonzero residue at \(53\) is attained by a positive odd rational integer congruent to \(1\bmod m\). Therefore
\[
\boxed{\ker(G_M\longrightarrow G_m)\simeq\mathbb F_{53}^{\times}.}
\]

### What this says about the two absolute branches

Let \(r_+,r_-\) be positive odd integers with the required scalar residues
\[
r_\pm\equiv-ud\bmod m,\qquad r_\pm\equiv\pm ud\bmod53.
\]
For a proposed integral ideal of norm \(Cd^2\), membership in the ray class of \((r_+)\) or \((r_-)\) is exactly the positive-norm generator condition for that branch. The respective values of \(V\bmod53\) are \(21\) and \(0\).

Their relative class corresponds to \(-1\bmod53\). An explicit square root of that class is the principal ideal of a positive odd integer \(t\) with
\[
t\equiv1\bmod m,\qquad t\equiv23\bmod53,\qquad 23^2\equiv-1\bmod53.
\]
Thus \([(r_-)/(r_+)]=[(t)]^2\ne1\). **Every invariant factoring through \(G_M/G_M^2\) is blind to the branch difference.** In particular, the square correction in the preceding ideal decomposition disappears in a genus test, but so does this branch difference. A genus mismatch can eliminate a candidate ideal for both branches.

On the relative kernel, the character \(x\mapsto x^{13}\) sends the difference to \(-1\), whereas the quadratic character sends it to \(+1\). So quartic information distinguishes the two specified relative classes. This does not assert that the quartic character extends with order four to the full ray group, or that a quartic match alone certifies ray equality. The missing literal arithmetic is the actual ray class of a candidate ideal of norm \(Cd^2\). Taking the ideal norm or testing the local norm equation at the trace primes supplies no orientation by itself.

For comparison, at \(M=70013=53\cdot1321\) the unit \((1323+5\sqrt M)/2\) has relative residue \(-1\), so that relative kernel has order \(26\) and the branch difference is trivial there. On the genuine line with \(D=99391169\), the same ideal produces \(V=36\) and \(V=298602\equiv0\bmod53\). The target has verified coordinates \((1060,9913)\).

### Inline replay

Run `python3 -I -S -B verify.py`.

Verified output:

```text
literal relative 52 31 22 23 52 1 52
flip control 26 36 298602
```