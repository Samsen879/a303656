**A four-reflection word gives a new target-side test for paired endpoint sums.** For the literal rank‑7 \(C\), it rules out a shared target prime between \(y+y'\) and \(z+z'\) after any positive number of legal repetitions of that word, from any primitive three-square witness. The test covers 131 possible repetition counts and detects collisions that occur away from the scalar spectral exceptional set. **\(C\) remains UNKNOWN.**

### A fixed-axis certificate for endpoint sums

Use the cyclic word
\[
(1,1,1),\ (1,1,-1),\ (1,1,1),\ (1,-1,1).
\]
Its quaternion product is \(q=5+2n\), where \(n=(2,3,1)\) is a pure quaternion and \(\|n\|^2=14\). One repetition acts by \(v\mapsto qvq^{-1}\). Write
\[
q^m=a_m+b_m n,\qquad
(a_{m+1},b_{m+1})=(5a_m-28b_m,\ 2a_m+5b_m).
\]
The scalar recurrence relevant to the two sums is
\[
F_m=a_m^2+10b_m^2.
\]

To see why, put \(D=v\cdot v\), \(v'=q^mvq^{-m}\), and \(w=v+v'\). Quaternion multiplication gives
\[
wq^m=2a_m v-2b_m(n\cdot v).
\]
Suppose \(p^e\mid D,w_y,w_z\), where \(v\) is primitive and \(p\nmid 6a_m\). Then \(w\equiv\lambda e_x\bmod p^e\). Taking imaginary parts gives
\[
2a_m v\equiv\lambda(a_m,-b_m,3b_m)\pmod {p^e}.
\]
Primitivity makes \(\lambda\) a unit, so \(p^e\mid F_m\). This direction is exact locally. Taking \(v=(a_m,-b_m,3b_m)\) gives \(w=2a_m e_x\) and \(D=F_m\). Thus \(F_m\) describes a collision even when \(a_m,b_m\) are both units at \(p\). For the no-hit certificate, primes dividing \(a_m\) are handled separately.

### Why 131 recurrence terms suffice

Over \(\mathbb Z_3\), split off the fixed axis using the orthogonal projection with denominator \(14\). On its perpendicular plane, \(J(u)=n\times u\) satisfies \(J^2=-14\). The roots of \(s^2=-14\) lift from the two distinct roots modulo \(3\), and the corresponding projectors are integral since their denominator \(2s\) is a unit. The rotation eigenvalues on that plane are \((5+2s)/(5-2s)\) and its inverse. One of \(5\pm2s\) is a unit and their product is \(81\), so the rotation eigenvalues have valuations \(4,-4\).

If the endpoint after \(m\) repetitions is integral, the expanding component of the starting vector is divisible by \(3^{4m}\). The two eigenspaces are isotropic, so the squared norm of \(n\times v\) is divisible by \(3^{4m}\) as well. For odd \(D\), this squared norm is nonzero: an integer vector on the primitive axis \(n\) would have norm \(14u^2\). Therefore
\[
3^{4m}\le\|n\times v\|^2=14D-(n\cdot v)^2\le14D.
\]

For literal \(C\), \(81^{131}\le14C<81^{132}\). The exact modular recurrence gives
\[
\gcd\!\left(C,\prod_{m=1}^{131}a_m\right)
=\gcd\!\left(C,\prod_{m=1}^{131}F_m\right)=1.
\]
This excludes both exceptional and non-exceptional prime support for the paired sums. The scope is this fixed word and these two endpoint sums. Single-line hits and other words remain outside the certificate.

### Actual integer controls

At \(m=2\), \((a_2,b_2)=(-31,20)\) and \(F_2=11^2\cdot41\). Both controls complete all eight reflections, and both hits have \(a_2,b_2\) units at the hit prime.

| Starting witness | Target \(D\) | \(\gcd(D,y+y',z+z')\) | Ordinary two-square verdict |
|---|---:|---:|---|
| \((7513,-73984,4488)\) | \(5550219569\) | \(41\) | \(7513^2+74120^2\) |
| \((538529,244,192)\) | \(290013580241\) | \(11\) | \(D\bmod121=33\), hence \(v_{11}(D)=1\) |

For \(C\), actual two-square coordinates or an odd inert valuation certificate would change the verdict. This recurrence produced neither.

### Standalone replay

Run `python3 -I -S -B verify.py`.

Verified output:

```text
literal 131 1 1
control 5550219569 41 1353
control 290013580241 11 33
```