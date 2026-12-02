# Exact rank-one divisor and line kernel

This standalone Lean 4.28.0 Std bundle formalizes the rank-one arithmetic of
[pinned #2794](https://raw.githubusercontent.com/Samsen879/a303656/2b91d9271bf66ff45d2103879d942c7dd89df9fe/analysis/ordinary-triple-correlation-rank-split/PROOF.md#L28).

All vectors have integer coordinates. Suppose $D_i=m_iw$ with distinct
nonzero signed integers $m_i$. The norm gaps are $h_i=\|V+D_i\|^2-\|V\|^2$.
Set $A=\|w\|^2$ and $q=V\cdot w$. The Lean proofs derive both integral
factorizations and the cross-multiplied relation
$$
h_i=m_i(2q+m_i A),\qquad
m_1h_2-m_2h_1=m_1m_2(m_2-m_1)A.
$$
The factorizations prove the two divisibilities and identify the signed
integer quotients. The first factorization and the cross relation suffice
to recover the second. These conditions determine $A$ and $q$ uniquely
when $m_1,m_2$ are distinct and nonzero. Using $q$ as the certificate
coordinate makes the paper's $b=2q$ even by construction.

For a supplied Bézout vector $u$ with $u\cdot w=1$, the integer bases are
exactly $V=q u+zJw$, where $J(x,y)=(-y,x)$. The inverse is
$z=\det(u,V)$. The code proves that a vector collinear with the supplied
direction has the unique signed multiple $m=u\cdot D$, and that
normalized primitive collinear directions agree. The geometric
identity is also available for any base vector $V_0$:
$$
\|w\|^2\|V_0+zJw\|^2=(V_0\cdot w)^2+
       \bigl(\det(w,V_0)+\|w\|^2z\bigr)^2.
$$
Each canonical wedge pulls back to two linear inequalities. The
positive-denominator cut $(L/D,U/D]$ gives inclusive integer norm
bounds $\max(0,\lfloor L/D\rfloor-t+1)$ and $\lfloor U/D\rfloor-t$.
Multiplying the bounds by the positive integer $A$ gives the exact
quadratic filter. The encoder and decoder are inverse between accepted
integer parameters and ordered canonical triples with the fixed
difference data and cut. The scope is finite algebra and exact cuts.

## Native controls

- At shifts $2,8,10$, labels $(0,0),(1,1),(2,0)$, the direction $(1,-1)$
  with multipliers $-1,-2$ is canonical exactly for $z\ge2$. Its
  physical point is $10+2z^2$. At $z=3$ the encoded vectors are
  $(3,3),(2,4),(1,5)$ at $n=28$, and the decoder returns $3$.
- For the same shifts, direction $(1,1)$ and multipliers $1,2$ give
  a canonical base exactly at $z=0$. Its zero atom at $n=10$ is
  included on $(9,10]$ and excluded on $(10,11]$.
- The separate pinned atom at $n=28$ for shifts $8,26,28$ has determinant
  two and is retained for both shift-28 labels $(1,2),(3,0)$. The
  half-open cut includes it on $(27,28]$ and excludes it on $(28,29]$.

## Replay

Use `./replay.sh` with the bundled Elan pin, or use the verified binary.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies the source hash manifest, compiles in a fresh directory,
audits 51 declarations, and runs the executable controls.
