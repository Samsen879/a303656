# Count the complementary native index-7 rank-zero fifth lifts

**Exactly 22 of the 121 rank-zero index-7 parents reach $11^5$.** They contribute $11^{14}+11^{15}=4\,556\,998\,002\,998\,892$ original-coordinate roots. The two surviving lines have different fifth-layer translation kernels: the old three-direction compression survives on one line, and loses one direction on the other.

| Parent parameter | Literal mod-$121$ parents | Mod-$11^4$ roots per parent | Mod-$11^4$ roots that extend, per parent | Mod-$11^5$ roots per parent |
|---|---:|---:|---:|---:|
| $m\notin\{0,7\}$ | 99 | $11^{10}$ | 0 | 0 |
| $m=0$ | 11 | $11^{10}$ | $11^8$ | $11^{13}$ |
| $m=7$ | 11 | $11^{10}$ | $11^9$ | $11^{14}$ |

### Fixed parents and exact carry

Set $p=11$. Use catalog index 7, twist $1$, $k=(1740,1722,1688,1362)$, and gauge $x_1=1$, with zero-based coordinates and rows. The original unit graph has rank 27, free coordinates $27,\ldots,31$, and residual rows $14,15,28,29,30,31$. Let $y$ be the graph base mod $p^2$ and $K$ its original-coordinate kernel frame with identity on the free coordinates. The 121 literal parents are $[y+pKa(m,s)]_{p^2}$, with $m,s\in\mathbf F_{11}$, where
$
\begin{aligned}
a(m,s)&=(0,0,7,0,0)+(m+5+2s)D_1+sD_2+2mD_3,\\
D_1&=(10,1,0,0,0),\quad D_2=(0,0,9,1,0),\quad D_3=(3,0,5,0,1).
\end{aligned}
$
These are the previous $x=e=0$ parents. The last two coordinates of $a$ are $s,2m$, so the parametrization is injective. [Pinned original evaluator, catalog, and helper](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Take free coordinates $y_{\rm free}+p\,a(m,s)+p^2h$, with $h$ a five-vector, and solve the 27 regular original equations. On this graph the six remaining original rows are divisible by $p^4$. Write $H=F_{\rm out}/p^4\bmod p$. The exact coefficient identities are
$
H_{28}=2m(m-7)^3,\qquad H_{29}=H_{30}=H_{31}=0.
$
Thus only $m=0,7$ can lift. Put $u=h_0+h_1-3h_4$ and $\ell=h_2+2h_3-5h_4-3u$. On both lines $H_{15}=8e^2$, with $e$ as specified below.

- **$m=0$.** Set $e=\ell-(4+3s+s^2)$, $t=h_1-2h_3-6h_4$, and $\rho(s)=1+4s+6s^2$. Then
  $
  H_{14}=3e^2+(3u+1+4s+10s^2)e+10u+7t+\rho(s).
  $
  The leading $h$-digit must satisfy $e=0$ and $10u+7t+\rho(s)=0$. These are independent affine conditions. The coefficient translation kernel has dimension two, with basis $(9,2,9,1,0),(8,6,5,0,1)$.
- **$m=7$.** Set $e=\ell-(6+7s+s^2)$. Then
  $
  H_{14}=e(3e+3u+5+3s+10s^2).
  $
  The leading $h$-digit needs only $e=0$. The coefficient translation kernel is the span of $D_1,D_2,D_3$.

The coefficient check uses 60 weighted Newton nodes. The regular unit block gives an integral formal graph centered at the regular Hensel lift with free coordinates fixed to $y_{\rm free}$. In its residual expansion the variables $m,s$ enter with a factor $p$ and the five $h$-variables with $p^2$. Consequently only weighted degree at most four survives mod $p^5$. The lower Newton nodes have unit factorials, so the unnormalized node divisibility by $p^4$ proves coefficient divisibility and permits exact interpolation after division. Restricting to $m=0,7$ leaves 35 coefficient-check nodes per line. This verifies polynomial identities, including the factors and the zero rows.

At level five $h$ runs mod $p^3$, and each allowed leading digit has $p^{10}$ higher-digit choices. The regular graph gives one original point per choice. This yields $p^3p^{10}$ or $p^4p^{10}$ per survivor. Every extendible original fourth-layer point has $p^5$ children by the rank-27 Jacobian in 32 variables.

### Leading transport and original controls

For a leading shift $s\mapsto s'$, keep $u,h_3,h_4$ fixed and add the change in the prescribed value of $\ell$ to $h_2$. On $m=0$, also add $-(\rho(s')-\rho(s))/7$ to $h_1$ and subtract it from $h_0$. Those compensations transport the solution set. At fixed $m,s,h\bmod p$, higher free shifts $h\mapsto h+pz$ preserve fifth-layer compatibility after solving the regular coordinates again.

The original evaluator and a separate linear digit solve give these controls. The carries are shown in original rows $14,15$ **after** solving the regular block.

| $(m,s)$ | Leading $h$ | $(H_{14},H_{15})$ | Fourth-layer point has a fifth-layer child |
|---|---|---|---|
| $(0,0)$ | $(-3,3,4,0,0)$ | $(0,0)$ | Yes |
| $(0,1)$ | $(-3,3,4,0,0)$ | $(9,7)$ | No |
| $(0,1)$ | $(0,0,8,0,0)$ | $(0,0)$ | Yes |
| $(0,1)$ | $(10,1,8,0,0)$ | $(7,0)$ | No |
| $(7,0)$ | $(0,0,6,0,0)$ | $(0,0)$ | Yes |

The middle positive and the following negative differ by $D_1$ in the same literal parent, with identical $u,\ell$. This is an exact failure of the old two-coordinate quotient on $m=0$. The positive original $11^5$ root is
```text
(21813,1,48866,108202,149293,22137,142406,70664,
 90634,776? )
```
The complete vector, in coordinate order, is
```text
(21813,1,48866,108202,149293,22137,142406,70664,
 90634,111196,111010,50256,1742,102212,74899,116108,
 107411,145146,28346,23913,58683,13387,89661,114911,
 126997,63337,779,83,1147,11,0)
```
The inline replay prints the authoritative full 32-coordinate vector and independently verifies all 33 equations. It also verifies that the earlier published fourth-layer witness lies in $m=6,s=0$, with original row-28 carry $10$ and an incompatible full original digit system.


Use the pinned evaluator in [#394](https://github.com/Samsen879/a303656/pull/394), then run `PYTHONPATH="$base" python -B index7_rank_zero_fifth.py "$base/frozen"`.
Together with [#397](https://github.com/Samsen879/a303656/pull/397), the full pinned index-7 seed has exactly 4902225124438202 original fifth-layer roots and 132 distinct mod-121 parents reaching level five. No claim at higher precision.
