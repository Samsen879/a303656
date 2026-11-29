# Distinguish field-only, absolute, and positive native jet certificates

The batch classifier gives **three different outcomes** on the pinned native packets. Index 6’s rows $29,31$ have a field-only obstruction. Its full four-row packet is infeasible over the algebraic closure. Index 7 has genuine original-coordinate lifts mod $11^3$.

| Packet | $\mathbb F_{11}$ points of the divided jet | Certificate |
|---|---:|---|
| Index 6, rows $29,31$ | 0 | Frobenius identity for nonexistence over $\mathbb F_{11}$, and a witness over $\mathbb F_{121}$ |
| Index 6, rows $28,29,30,31$ | 0 | Degree-three polynomial identity equal to $1$ |
| Index 7, all residual rows | $11^4$ | Field point and direct original-coordinate lift |

Across all 15 nonempty index-6 row masks, 11 have base-field points, one is field-only, and three are infeasible over the algebraic closure. The two infeasible triples are $(28,29,31)$ and $(29,30,31)$, each with a degree-four certificate.

### Reusable certificate test

For a quadratic packet over $\mathbb F_{11}$, the verifier first computes its **coefficientwise translation kernel**. A directional derivative that vanishes identically gives a translation symmetry over every extension, since the degree is below 11. The verifier counts field points on a linear complement and restores the free translation coordinates.

For a base-field-empty packet, it then tries two kinds of evidence.

- **Algebraic-closure infeasibility.** Solve for $1$ in the span of monomial multiples of the original rows, with a stated bound on the degree of each product. The verifier multiplies out the identity in the original polynomial ring.
- **Field-only infeasibility.** Search for a univariate row combination $q(X)$. An identity $Aq+B(X^{11}-X)=1$ certifies base-field infeasibility. A directly evaluated extension-field point certifies algebraic-closure feasibility.

The inline search uses degree cap four for the original-ring certificates and searches the quadratic extension with a finite budget. If neither provides evidence, it returns `undecided-over-closure`.

### Index 6: the subsystem and the full packet

The literal field seed is

```text
(0,1,0,10,0,6,0,3, 0,2,0,6,0,6,0,10,
 0,8,0,0,0,7,0,4, 0,2,0,7,0,0,0,5)
```

The replay reconstructs the ten-node jet on the rank-29 unit graph. In free parameters $(a,b,c)$, the normalized residuals are
$
G_{28}=8a(1+b),\quad G_{29}=1+8b+4b^2+4a^2,\quad
G_{30}=a(10+4b),\quad G_{31}=7+10b+2b^2+3a^2.
$
For the pair,
$
q(b)=G_{29}-5G_{31}=5b^2+2b+10.
$
The remainder of $b^{11}-b$ modulo $q$ is $4-2b$, and $q(2)=1$. Thus the two univariate polynomials are coprime. With $\theta^2=2$, an extension witness is $(a,b,c)=(5+5\theta,2+10\theta,0)$. The verified extension count for this **jet subsystem** is $4\cdot121=484$.

For the full packet, the verifier finds the identity
$
\boxed{2aG_{28}+(1+4b)G_{29}+9aG_{30}+3bG_{31}=1.}
$
It uses original rows alone. The full native counts remain $(N_1,N_2,N_3)=(1,11^3,0)$. The two index-6 original near-misses are independently replayed: one has sole residual $F_{29}=6\cdot121$, and the other has sole residual $F_{31}=2\cdot121$, each mod $1331$.

### Index 7: positive native control

The distinct literal field seed is

```text
(0,1,4,6,1,5,0,0, 5,8,8,9,8,4,0,0,
 3,7,1,10,10,9,0,0, 5,2,10,9,6,3,0,0)
```

Both seeds use twist $1$, gauge $x_1=1$ in zero-based coordinates, and $k=(1740,1722,1688,1362)$. Index 7 has a rank-27 graph and a 21-node quadratic packet. Its two-coordinate quotient has eleven roots, giving $11^4$ leading field roots and original counts $(1,11^5,11^9)$ through level three. Here is one child obtained by solving the full original Jacobian system from its mod-$121$ reduction and then directly evaluating all 33 equations mod $1331$.

```text
(1034,1,1082,292,34,82,957,1298,1193,723,195,867,448,1291,660,143,
 619,1107,826,989,1110,1120,1199,957,401,13,1198,9,6,80,0,0)
```


Use the pinned evaluator linked in [#387](https://github.com/Samsen879/a303656/pull/387), then run `PYTHONPATH="$base" python -B native_certificate_batch.py "$base/frozen"`. The extension witness is a jet-subsystem point, not a full lift or an integer witness.
