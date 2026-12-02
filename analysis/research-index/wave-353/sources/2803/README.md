# Exact common-base projection

This isolated Lean 4.28.0 Std bundle formalizes the lattice projection of
[pinned #2800](https://raw.githubusercontent.com/Samsen879/a303656/27c937566034284bffa652f5e557b0f19eab4a38/analysis/ordinary-triple-common-base-projection/PROOF.md#L5).
The six reused source modules are byte-identical to the previous
#2797 primitive-pivot bundle.

For an integral basis \(w,q\) with \(\det(w,q)=1\), put
\(A=\|w\|^2\) and \(C=w\cdot q\). Lean proves that
\(Z\mapsto(X,Y)=(w\cdot Z,\det(w,Z))\) preserves addition and
integer scaling, and gives an equivalence onto exactly the lattice
\(A\mid X-CY\). Its inverse and norm identity are
\[
 Z=((X-CY)/A)w+Yq,\qquad X^2+Y^2=A\|Z\|^2 .
\]
The inverse uses exact integer division. The proof includes \(A=1\).

On the fixed line \(X=u_0\), the condition is the single class
\(\rho=Y\equiv-Cu_0\pmod A\). With \(q\) changed to \(q+\ell w\),
\(C\) changes by \(\ell A\), and the lattice, the base class, and the
inverse on that lattice are preserved. The old coordinates change by
\((a,b)\mapsto(a-\ell b,b)\). The old compatibility numerator changes
by \(2b\ell u_0\), preserving its full congruence modulo \(2|b|\).

For a base \(V\) with \(w\cdot V=u_0\), a projected upper point must be
in the lattice and have norm \(A(\|V\|^2+h_2)\). Its reconstructed
difference has
\[
 b=Y-\rho,\qquad a=(X-u_0-Cb)/A .
\]
The circle and lattice conditions imply the exact signed parity
identity \(h_2-\|D_2\|^2-2a u_0=2b(V\cdot q)\). With the three
canonical wedges and the base's half-open cut, the projected data and
the earlier chart's canonical witnesses are inverse at fixed \(b\).
The actual integer cut on \(\rho\) uses
\(A K_-\le u_0^2+\rho^2\le A K_+\), with the previous floor bounds
\(K_-\) and \(K_+\).

For the native shifts \(2,28,86\) on \((101,102]\), Lean verifies that
\(\rho=20\) is the only base ordinate. At \(n=102\), the point \((30,50)\)
recovers \(U_2=(0,10)\), \(a=-18\), and \(b=30\) for both original
labels of the middle shift. The point \((30,-50)\) has the same norm
\(3400\) and lies within the relaxed difference disk. It fails the
lattice condition and has no integral preimage. The scope is exact
algebraic equivalence and finite controls.

## Replay

Use `./replay.sh` with the included Elan pin, or use the verified binary.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies both manifests, compiles from source, audits 55
declarations, and runs the executable controls.
