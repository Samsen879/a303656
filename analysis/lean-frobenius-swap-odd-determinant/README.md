# Odd-determinant Frobenius swap

This Lean 4.28.0 Std bundle formalizes the finite odd-half-gap interface of
[pinned #2790](https://raw.githubusercontent.com/Samsen879/a303656/910235b00ee22e5b9322266679ee0b4531e167ae/analysis/individual-ordinary-norm-mod60/PROOF.md#L31).

The diagonal type has odd $a,d$ and even $b,c$. Add $2$ to $b$ modulo 4.
The determinant equation forces $d=a(\delta+bc)$ because odd $a$ is its
own inverse modulo 4. Recomputing it after the toggle gives the same
residue because $2c=0\bmod4$. In the antidiagonal type, add $2$ to the even
entry $a$. Recomputing the forced entry $c=b(ad-\delta)$ gives the same
residue because $d$ is even.

Each toggle is an involution and adds $4$ to the squared Frobenius
norm modulo 8. Both parity types give exactly four classes at each of
residues 2 and 6 for each odd determinant modulo 4. Multiplying the
top row by an odd factor preserves the parity pattern and the squared
Frobenius residue.

The mod-60 specialization reconstructs an entry from its mod-4 residue
$x$ and mod-15 residue $y$ as $45x+16y\bmod60$. The lifted involution
preserves the full determinant modulo 60 and every mod-15 entry.
For either type and either Frobenius residue, the product filter has
four classes per eligible mod-15 matrix. The mathematical scope is
finite residue geometry.

## Controls

- The odd-determinant residue matrix $[[1,0],[1,1]]$ lies outside both
  permitted parity types. Applying the diagonal toggle changes its
  determinant from 1 to 3 and its Frobenius residue from 3 to 7.
- The matrix $[[33,0],[0,1]]$ has the diagonal pattern and determinant
  33 modulo 60. Its top row vanishes modulo 3. An unrestricted odd
  filter admits it, while the local primitive filter excludes it.
- The native left label $(0,2)$ has shift 26. The two right labels
  $(1,2)$ and $(3,0)$ both have shift 28. Each label has offset 0
  at $n=28$ with Frobenius residue 2, and offset 2 at $n=30$ with
  Frobenius residue 6. These are separate labeled occurrences.
  The swap preserves the parity type of a residue matrix.

The integer offset formula $n-t=\|M\|_F^2/2-H$ reuses the integer
determinant chart from the earlier mod-3 bundle. The finite Cartesian
product proof reuses the mod-15 CRT bundle. Both dependencies are
included as source files.

## Replay

From the extracted bundle, run `./replay.sh` with the pinned Elan toolchain,
or use the verified binary directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies source hashes, rebuilds in a fresh temporary directory,
audits 42 declarations, and runs the executable controls.
