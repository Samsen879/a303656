# Finite valuation-factor expansion

This standalone Lean 4.28.0 Std bundle formalizes the finite coefficient
algebra in the
[pinned #2788 proof](https://raw.githubusercontent.com/Samsen879/a303656/9f65ef1cf94edd0835b197f8437d0322f8406419/analysis/aggregate-mod15-ordinary-norm-moments/PROOF.md)
and exercises a gap from the
[pinned finite verifier](https://raw.githubusercontent.com/Samsen879/a303656/9f65ef1cf94edd0835b197f8437d0322f8406419/analysis/aggregate-mod15-ordinary-norm-moments/verify.py#L216).

For a local input, let $p>1$, $e\ge0$, $C$ be the product of the two norm
fiber sizes, and $D$ be the common zero-norm indicator. The validity
conditions are $D\le C$ and $D=0$ at $e=0$. The geometric factor is
$S=\sum_{i=0}^e p^{-i}$, the local mass is $\lambda$, and
$B=(C-D)/(p(p^2-1))$. Lean proves
$$ S\lambda = B + D\sum_{i=2}^{e}p^{-i}. $$
The positive-depth mass initially contains the sum from $1$ through
$e-1$. After multiplying by $S$, the denominator turns that sum into
$p^{-1}$ times itself, so it starts at $2$. Both $e=0$ and $e=1$ give
the singleton choice $0$. The theorem and its boundary control also
verify that inserting a level-one contribution changes the answer.

The generic ordered expansion chooses one depth per factor. It proves
that the Cartesian list contains exactly the legal depth vectors, each
once, and that the product of row sums equals the sum of ordered term
products. A nonnegative residual scalar preserves nonnegativity of each
term. The algebra permits arbitrary bounds without requiring primality
or distinct bases. For the concrete divisor interpretation at 3 and 5,
Lean also proves $a_{q3^i5^k}=a_q\,3^{-i}5^{-k}$ for the published
piecewise divisor coefficient. This identifies each term with the
corresponding regrouped divisor weight.

At a common zero-norm residue the exact base factors are $0$ at 3 and
$2/3$ at 5. The high-valuation fixture uses gap $20250=2\cdot3^4\cdot5^3$,
numeric shifts $(2,20252)$, and $j=2$. The raw local masses are $13/121$
and $67/117$. The scaled factors $S\lambda$ are $13/81$ and $268/375$.
There are 12 legal depth pairs and nine positive terms. With residual
$1/16$, the coefficient is $871/121500$. The executable replay separately
visits divisors of the fixture gap and compares the direct and regrouped
divisor sums with the kernel-checked expansion. The scope of the
formalization is the finite algebra.

## Replay

From the unpacked directory, run `./replay.sh` with the pinned Elan
toolchain or set `LEAN` explicitly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies the SHA-256 source manifest, builds from source in a
clean temporary directory, audits 39 declarations, and checks the
executable output. Lean 4.28.0 Release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` is enforced.
