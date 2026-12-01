# Exclude a literal Xi height strip with four cubic lattice certificates

Uses a four-dimensional scaled polynomial lattice to rule out all four p=5301533 root progressions in the first p·2^4096 integer positions of one native Y-height allocation. Every cubic satisfies exact divisibility and strict size checks and is rootless modulo a small prime; root compiled GMP and replayed all four. Positive known-divisor control is outside ordinary height. No new factor or sixth row.

A four-dimensional integer lattice gives a new divisor obstruction for the original \(\Xi\). With \(u=353\), \(X=C_1Y\), and \(YZ=C_2\), it excludes **the first \(5301533\cdot2^{4096}\) consecutive integer positions in the native \(Y\)-height interval**, across all four roots of physical row \(5301533\). The proof uses four cubic polynomials and checks no individual candidate divisor in that strip.

The same method recovers the known genuine divisor \(353\) from a pre-stripping factor product and verifies \(D=353\) against the original \(53^2\) row. That positive control lies outside ordinary height. No new residual factor or sixth row was found. The existing five verified rows stand.

### Divisor criterion

Let \(Y=a+pt\), with \(0\le t<S\), \(\gcd(p,N)=1\), and \(Y\mid N\). Set \(c\equiv ap^{-1}\pmod N\). Suppose a nonzero integer polynomial \(Q\) satisfies
\[
 Q(-c)\equiv0\pmod N,\qquad \sum_i |Q_i|S^i<a .
\]
Then \(Q(t)=0\). Indeed, \(t\equiv-c\pmod Y\), so \(Y\mid Q(t)\), while \(|Q(t)|<a\le Y\). Thus a progression containing arbitrarily many positions reduces to the integer roots of a polynomial. Any such root still needs the actual divisibility check and the original physical readouts.

To find a cubic certificate, use the scaled coefficient vectors of \(N,\ x+c,\ x(x+c),\ x^2(x+c)\), scaling coefficient \(i\) by \(S^i\). Their determinant is \(NS^6\). Integer lattice reduction supplies candidate vectors. The checker verifies the strict size bound and modular identity directly, so the deduction does not depend on trusting the reduction routine.

For the native test, each base root \(d\) of row \(5301533\) gives a progression \(Y\equiv d/(353C_1)\pmod{5301533}\). Each has exactly \(2^{4096}\) positions in the same strip. The four cubics have no roots modulo **\(5,2,11,2\)**, respectively. The replay also regenerates the exact \(p^2\) holes from the literal labels. The rejection applies to the entire base progression, hence to every legal physical lift in it. The interior beyond this strip and other factor allocations remain open.

### Complete replay

Save the two blocks as `xi-poly.cpp` and `check.py`. Build with `g++ -O3 xi-poly.cpp -lgmpxx -lgmp -o xi-poly`, then run `python check.py ./xi-poly`. The native run takes several minutes. Add `--control` for the quick genuine-divisor check.

```text
known genuine divisor and physical row 353 2809
native tag 0 norm bits 35849 rootless mod 5
native tag 1 norm bits 35849 rootless mod 2
native tag 2 norm bits 35849 rootless mod 11
native tag 3 norm bits 35848 rootless mod 2
```
