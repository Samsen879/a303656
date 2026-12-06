# D=13 square-ratio pruning

Replay with `./replay.sh /absolute/path/to/lean-4.28.0-linux/bin/lean`.
Requires Lean Std and Python's standard library only. The release is Lean 4.28.0
x86_64 Linux commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, binary SHA-256
3e0d0d3d801675359f2d4cf9815bfdb417b20b92fdd9d48b3b14c95bbae28bbf. The project
baseline is 21ca85cc4eb2058ea165ceedabeb60425532a54d.

`D13Ratio.lean` verifies square products, even-power stripping, the linear
product lift, square-root lift, signed phase, and the native mod-73 rejection.
`D13RatioStock.lean` reconstructs the fixed stock exchange and verifies the
various local controls. `replay.py` independently reconstructs the original
factors, builds one CRT class, audits the exact masks and tests actual outputs.

`prune.py` implements an exact finite procedure for its stated gates. It
accepts positive integral allocations (x,j,K,t), with jt/13 integral. It uses
P=(13x)^2+t^2 and Q=j^2+K^2, B=xK+jt/13, with T=xj. Each returned candidate
carries the oriented X,Y, reduced denominators D,E, trace U, and both signed
Gaussian outputs. Additional allocation-specific gates belong to the caller.

For a selected small odd prime p coprime to 26, local_mask returns exactly the
pairs modulo p² satisfying the product, selected trace-shell conditions, and
the optional square-product constraints. Each mod-p product pair (r,s) lifts
via r*b+s*a=(M-r*s)/p modulo p. If both leading coefficients are zero, the
right hand side decides whether all lifts or none are allowed. Unit square
roots lift by the same linear relation applied to a square. A nonunit square
mod p² must be zero there. The gap expression differs from
676*(U²-H) by a multiple of the working modulus. For exact integer candidates
even powers of p in P*X can be stripped before checking its square class.

The finite height interval is the exact factor-pair interval for
26B<X+Y<=26 floor(sqrt(2B²+25)). Both orientations are emitted and then
tested. GCD(P,X) recovers the two positive coprime square denominators when
both quotients are squares. The signed outputs use the same fixed I,T and
gap Y-X, with denominators 338. Both coordinates of both outputs are checked
before division. None of the tested local survivors asserts that it is an
actual divisor pair of a large material product.
