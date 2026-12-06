# Count index-7 rank-one sixth lifts

**Exactly 77 of the 110 rank-one index-7 parents from #397 reach $11^6$.** The 33 parents with $x=4,8,9$ first fail at $11^6$, by original row 28 alone. The surviving parents contribute $13\cdot11^{15}=54\,304\,226\,202\,403\,463$ original-coordinate roots.

| Parent parameter $x$ | Mod-$121$ parents | Mod-$11^6$ roots per parent |
|---|---:|---:|
| $1,2,5,6,7,10$ | 66 | $2\cdot11^{14}$ |
| $3$ | 11 | $11^{14}$ |
| $4,8,9$ | 33 | $0$ |

### Coefficient certificate

Set $p=11$, with catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The original rank-27 unit graph has free coordinates $27,\ldots,31$ and remaining original rows $14,15,28,29,30,31$, all zero-based. Write the free coordinates as $y_{\rm free}+p\,a(x,s)+p^2h$, where $y$ is the base from the original digit solve and
$
a(x,s)=(50-29x+20s,\;5-3x+2s,\;7+3x+9s,\;s,\;0)
$
for $1\le x\le10$ and $0\le s\le10$. These are the literal parents from [#397](https://github.com/Samsen879/a303656/pull/397). The replay uses the [pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero).

Define
$
\begin{aligned}
B&=10+3x+2x^2+(2+9x)s+8s^2,\\
\kappa&=1+7x+5x^2+(8+6x)s+2s^2.
\end{aligned}
$
Use the integer section
$
t=-v-5(3z+\kappa)+pb,\qquad
h=(5B-t+4v-3w+5z+pd,\;t,\;v,\;w,\;z).
$
The two leading congruences defining this section come from the fourth-layer row 14 and the fifth-layer row 15. The remaining fifth-layer row-14 condition fixes $d\bmod p$.

On this section, let $A,H$ be the residues of $F_{14}/p^4,F_{15}/p^5$ with $b=d=0$, after solving the regular block. The replay proves these coefficient identities mod $p$:
$
\begin{aligned}
F_{14}/p^4&=A+2xd,\\
F_{15}/p^5&=H+9x^2b+x(9+4s+4x)d,\\
F_{28}/p^5&=Q_x(z-s^2),\\
F_{29}/p^5&=F_{30}/p^5=F_{31}/p^5=0,
\end{aligned}
$
where
$
Q_x(Z)=(6+9x)Z^2+(6+3x+5x^2+5x^3)Z
      +10+10x+8x^2+7x^3+2x^4+7x^5.
$

The normalized row-14 slope $2x$ is a unit. Fix $d\bmod p$ to satisfy level five, then fix $b\bmod p$ using the row-15 slope $9x^2$. Finally, vary $d$ by a multiple of $p$ to satisfy row 14 mod $p^6$. This last step has the same slope $2x$ by the polynomial difference formula and leaves the other sixth-layer carries unchanged. Thus the only constraint on the remaining leading coordinates is $Q_x(z-s^2)=0$.

The exact $Z$-root sets for $x=1,\ldots,10$ are
```text
{0,9}, {0,8}, {10}, {}, {4,10}, {0,5}, {1,4}, {}, {}, {3,9}.
```
The original Jacobian row 28 is zero mod 11. Therefore its displayed carry is invariant under every change of the top original digit. For $x=4,8,9$, this gives an obstruction on every genuine fifth-layer root in the corresponding parent.

**Precision and weights.** The regular unit block gives an integral formal graph. After the integer substitutions, $(x-1,s,v,w,z,b,d)$ enter with weights $(1,1,2,2,2,3,3)$. At precision $p^6$ the original residual has weighted degree at most five. The 87 lower Newton nodes have unit factorials, so node divisibility proves coefficient divisibility and the normalized comparisons prove the identities. The replay also checks the two entry conditions on 25 and 52 nodes.

At level six, $v,w,z$ run mod $p^4$ and $b,d$ mod $p^3$. If $Q_x$ has $r_x$ roots, there are $p^8$ choices for $v,w$, $r_xp^3$ for $z$, $p^2$ for $b$, and $p$ for $d$. This gives $r_xp^{14}$ points per parent. Exactly $r_xp^9$ of the $p^{12}$ genuine fifth-layer roots per parent extend, since each extendible root has $p^5$ children by the original rank-27 Jacobian.

### Original-coordinate controls

In the same literal parent $(x,s)=(1,1)$, $Z=0$ gives a genuine sixth-layer root, while $Z=1$ gives a representative with sole failed equation $F_{28}=11^5\bmod11^6$. The previously published fifth-layer root in that parent has raw row-28 carry $7$ and no child. The replay checks all 33 original equations and prints the full vectors. The new positive vector is
```text
(1144011,1,303725,1548157,232981,1646804,667931,462583,
 821936,1051971,1573778,729463,993165,1712957,934912,448305,
 873854,391684,846319,950102,1499178,484581,628727,742335,
 370221,1043979,627417,1753992,1765561,212,11,121)
```


Run `python3 -B index7_rank_one_sixth.py "$base/frozen"` with #397's pinned data. With #403 and #407 this completes the named field seed through level six: 88 parents, 5614221539694634944 roots. No seventh-layer claim.
