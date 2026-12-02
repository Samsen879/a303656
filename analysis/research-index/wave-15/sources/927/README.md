# Pell replacement and a logarithmic-workspace central digit gate

Depends on #924. The computational statement uses [Hesse–Allender–Barrington's uniform division and iterated-product theorem](https://www.cs.rutgers.edu/~allender/papers/division.pdf): space logarithmic in the numerical exponent, but time polynomial in that numerical value, not its bit length. The Python script is only a small exact identity replay, not the streaming implementation. The native digit remains unevaluated.

The #924 block has an **exact \(O(\log C)\)-workspace extraction algorithm**. A Pell convergent turns the square-root floor into integer division, and a uniform arithmetic circuit can be evaluated bit by bit without storing the giant operands. The time bound is polynomial in the *value* of \(C\), so this does not supply a short-running native evaluation or a short-time certificate. I did not extract the native residue.

### Exact replacement of the square-root floor

Keep \(h=5^{C/2}\), \(D=24P\), and \(N=3^K(3^U-1)\). Let
\[
a_j+b_j\sqrt2=(3+2\sqrt2)^j,\qquad j=C+1 .
\]
Then \(a_j^2-2b_j^2=1\) and \(b_j>2\cdot3^C>2N\). The latter follows from \(b_1=2\) and \(b_{j+1}>3b_j\).

If \(z=\lfloor\sqrt2 N\rfloor\), the next integer is separated by
\[
z+1-\sqrt2 N
=\frac{(z+1)^2-2N^2}{z+1+\sqrt2 N}
>\frac1{4N}.
\]
The Pell approximant errs upward by less than \(N/(2b_j^2)<1/(8N)\). It therefore cannot cross the next integer, giving the exact identity
\[
\boxed{z=\left\lfloor a_jN/b_j\right\rfloor.}
\]
In particular, the #924 mixed-radix block is
\[
\left\lfloor\frac{a_jN}{b_jh}\right\rfloor\bmod(250D).
\]
This removes the archimedean square-root operation. The #924 carry is still decided by the exact comparison
\[
(N-J)^2<4G(h^2+E)q_0^2,\qquad q_0=\left\lfloor\frac{a_jN}{b_jDh}\right\rfloor.
\]

### What can be streamed

The Pell coefficients can be specified without a long chain of matrix multiplications:
\[
a_j=\sum_{\substack{0\le i\le j\\i\ {\rm even}}}
\binom ji\,3^{j-i}2^{i+\lfloor i/2\rfloor},\qquad
b_j=\sum_{\substack{0\le i\le j\\i\ {\rm odd}}}
\binom ji\,3^{j-i}2^{i+\lfloor i/2\rfloor}.
\]
Each binomial coefficient is an exact quotient of two iterated products. These parallel sums, the powers in the labels, the block divisions, and the carry comparison form a fixed composition of uniform arithmetic circuits of size \(C^{O(1)}\). The circuit inputs can be supplied on demand from binary exponents and index comparisons. The division and iterated-product primitives are provided by the [Hesse–Allender–Barrington uniform arithmetic theorem](https://doi.org/10.1016/S0022-0000(02)00025-9).

To evaluate an output bit, visit one gate input at a time and count the threshold inputs. The circuit depth is constant, each gate index and counter costs \(O(\log C)\) bits, and the arithmetic operands never need to be stored in full. This proves the workspace bound, with \(C^{O(1)}\) time. Since the exponents are given in binary, that time bound is exponential in their input length. The actual native block and a short-time verification procedure remain unresolved.

The same bit-stream construction applies to the earlier small-\(k\) **rounding gates**, whose centers are rational and require no Pell step. That connects their storage obstruction to the central one. It does not provide the marked \(k\)-lifts or certify any ordinary-height target.

### Exact finite control

This checks the Pell replacement on the smaller actual \(3,5\) comparison from #924, including its boundary carry. The square-root oracle is independent of the Pell computation.

