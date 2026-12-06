**The residual Gaussian norm \(B=N((1+is)/\pi^m)\) can be neither a square nor a cube at any pole depth, for any of the six native cofactors.** The marks also exclude the full families
\[
B=397z^2,\qquad B=89z^3,\qquad B=97z^3,\qquad B=221z^3
\]
for positive integers \(z\). These are coordinate-independent obstructions. In particular, the square obstruction excludes every primitive rational residual slope with a rational Pythagorean hypotenuse.

An exact projection of all six reads also gives \(B\ge113\). The projection admits \(113\), which serves as a local control. No ordinary-height target is asserted.

### Two invariants independent of depth

Write \(A=1+s^2=5^mB\). All residue calculations below use the **actual** \(q=D/p\), reduced in \(\mathbb Z[1/5]\). At every read, let \(a=X+k\) and \(N=(n-H)/G=a^2+V^2\). The input congruences use
\[
D=\delta+Tk+Ak(k-1)=p(p+2V),\qquad
a=(T-A)/2-s(p+V)+Ak.
\]
At a prime dividing \(p\), the replay computes \(D\) at the extra depth needed before dividing. The six normalized marks on \(N\) are \((16,2,0,73,0,0)\) modulo \((64,27,103,127,131,151)\).

**Quadratic invariant.** For odd \(B\), use the signature
\[
\bigl((2/B),(B/103),(B/131),(B/151)\bigr).
\]
Multiplication by \(5\) flips the first two signs and fixes the last two. The exact native projections give the implication
\[
(B/131)=(B/151)=1
\quad\Longrightarrow\quad
(2/B)(B/103)=-1.
\]
In fact, the two positive last signs select \(r=22\). Its dyadic projection gives \(A\equiv5\bmod8\), and its \(103\) projection gives \((A/103)=1\). The product stays negative through every removal of a factor of \(5\). Thus the signatures \((+,+,+,+)\) and \((-,-,+,+)\) are excluded. These are the signatures of \(1\) and \(397=6^2+19^2\), respectively, and multiplying by a square preserves them.

**Cubic invariant.** Use cubic characters \(\chi_9,\chi_{103},\chi_{151}\) valued in \(\mathbb Z/3\mathbb Z\), with the conventions in the replay. Their values on \(5\) are \((2,2,1)\). The ternary read forces \(A\bmod9\in\{1,8\}\), so \(\chi_9(A)=0\). This also follows directly from
\[
4(Y-sX)^2\equiv8A-A^2\bmod9
\]
because \(\delta\equiv T\equiv0\bmod9\) and \(N\equiv2\bmod9\). Among \(A\bmod9\in\{1,2,5,8\}\), only \(1,8\) pass.

The \(103,151\) projections on the same cofactor give
\[
\boxed{\bigl(\chi_{103}(B)-\chi_9(B),\
              \chi_{151}(B)+\chi_9(B)\bigr)\ne(0,2).}
\]
Both entries cancel the depth contribution from \(5^m\). The primitive norms \(89=5^2+8^2,\ 97=4^2+9^2,\ 221=10^2+11^2\) all have the forbidden signature, which proves the three scalar-cube exclusions.

For a **pure cube** \(B=z^3\), the ternary read instead forces \(3\mid m\). Then \(1+s^2\) is a cube. Since \(s\) is even, \(1+is\) and its conjugate are coprime in \(\mathbb Z[i]\). Thus \(1+is=(a+ib)^3\), absorbing the unit into the cube. Its real part satisfies \(a(a^2-3b^2)=1\), forcing \(s=0\), outside the ordinary-height strip.

### Exact small-norm control

The same local table gives a reusable stronger test for a proposed norm \(B\). In each row, enumerate the permitted \(A\) residues and solve \(5^m B\equiv A\) in the finite cycle of \(5\). Join the resulting depth classes by generalized CRT, keeping the same \(r\). The periods are \(16,18,102,42,65,75\).

Every primitive odd Gaussian norm below \(113\) coprime to \(5\) fails this test. At \(B=113=7^2+8^2\), the projections pass with \(r=22,\ m\equiv2875661\bmod5569200\) and the six \(A\)-residues \((5,1,18,65,53,73)\). This certifies the minimum **of the projection**. The actual equality \(1+s^2=5^mB\), the pole cancellation, and ordinary height remain additional gates.

### Standalone replay


Run `python -I -S check.py`. Testing positive quotient sign in the finite projection loses no residue of A: the reflection negates (s,p,q,Y,V) and keeps A, X, k and all marks. The residual Gaussian integer is primitive, since a rational prime dividing both its coordinates would divide both original real and imaginary coordinates of 1+is. The residual is coprime to 5 by exact valuation. Hence no primitive odd norm omitted by the small-norm coprimality filter can be a real configuration. The minimum 113 is necessary only.
