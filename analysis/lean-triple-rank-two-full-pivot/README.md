# Exact rank-two primitive-pivot chart

This standalone Lean 4.28.0 Std bundle formalizes the integer chart of
[pinned #2797](https://raw.githubusercontent.com/Samsen879/a303656/f0c940c529166d2423a35159e66d8c49906afb24/analysis/ordinary-triple-rank-two-quadratic-band/PROOF.md#L9).
It imports the vector, Bézout, and floor-cut lemmas verbatim from the
previous #2794 bundle. Their hashes are pinned in the replay script's
second manifest.

With $D_1=gw$, $g>0$, supply an integral companion $q$ satisfying
$\det(w,q)=1$. The coordinate maps are inverse:
$$
D_2=aw+bq,\qquad (a,b)=(\det(D_2,q),\det(w,D_2)).
$$
The determinant of the two differences is $gb$. The first-gap check
requires $g\mid h_1$ and $h_1/g-g\|w\|^2$ even. It then constructs
$u_0=V\cdot w=(h_1/g-g\|w\|^2)/2$.

Let $A=\|w\|^2$, $C=w\cdot q$, $D=\|q\|^2$, and $L_1=2u_0$.
For $b\ne0$, write
$$
N=h_2-Aa^2-(L_1+2bC)a-b^2D .
$$
Lean proves the full condition $N\equiv0\pmod{2|b|}$ is equivalent
to existence of exactly one integral base satisfying the gaps.
It constructs $V$ from the dot coordinates $(u_0,N/(2b))$, using
signed exact division also for negative $b$. The reduced polynomial
$Aa^2+L_1a-h_2$ modulo $|b|$ is a necessary filter.

With $\eta=Aa+bC$ and $d_V=\det(w,V)$ the proof checks
$$
A\|D_2\|^2=\eta^2+b^2,\qquad A\|V\|^2=u_0^2+d_V^2,\qquad
2b d_V=Ah_2+u_0^2-b^2-(\eta+u_0)^2.
$$
For a half-open cut $(L/E,U/E]$ with positive integer denominator
$E$, the exact norm bounds are
$K_-=\max(0,\lfloor L/E\rfloor-t+1)$ and
$K_+=\lfloor U/E\rfloor-t$. The parameter filter uses
$A K_-\le u_0^2+d_V^2\le A K_+$ and the three canonical wedges.
The resulting maps are inverse between accepted $a$ and canonical
triples at fixed pivot, nonzero $b$, and cut. This is an exact
integer chart.

## Native controls

- At shifts $2,6,8$ and $n=10$, take $w=(-1,1)$, $q=(-1,0)$,
  $g=1$ and $b=-2$. The parameter $a=1$ gives numerator $4$,
  signed quotient $-1$, and vectors $(1,1),(0,2),(2,2)$. The reduced
  root $a=0$ gives numerator $2$, so it fails the full modulus $4$
  and has no compatible integral base.
- At shifts $8,26,28$, both labels $(1,2)$ and $(3,0)$ of shift $28$
  give the exact zero-base witness $(0,0),(1,1),(2,4)$. Its fixed
  endpoint chart has $b=2$ and unique admitted $a=2$. The cut
  $(27,28]$ gives norm interval $[0,0]$, and $(28,28]$ gives the
  empty interval $[1,0]$.

## Replay

Use `./replay.sh` with the bundled Elan pin, or use the verified binary.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies both manifests, rebuilds from source, audits 53
declarations, and compares the executable output with the controls.
