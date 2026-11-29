**All 110 rank-one parents of catalog index 7 reach $11^5$, with exactly $11^{12}$ original-coordinate roots per parent.** The old $s$-translation changes fifth-layer compatibility when the other leading digits are held fixed. An explicit compensating shift in one digit restores it. I checked both outcomes in the original equations, including a live and dead pair in the same literal mod-$121$ parent.

### Scope and fifth-layer contract

Set $p=11$. This calculation uses the pinned index-7 seed, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The literal field seed is:

```text
(0,1,4,6,1,5,0,0, 5,8,8,9,8,4,0,0,
 3,7,1,10,10,9,0,0, 5,2,10,9,6,3,0,0)
```

Let $y$ and $K$ be the original rank-27 graph base and kernel frame, with identity on free coordinates $27,\ldots,31$. The 110 parents are $[y+pKa(x,s)]_{p^2}$, where $x\in\mathbb F_{11}^{\times}$, $s\in\mathbb F_{11}$, and
$
a(x,s)=(x,0,3x+7,0,0)
 +(5-3x+2s)(10,1,0,0,0)+s(0,0,9,1,0).
$
The calculation ends at level five on these parents. [Pinned original evaluator, catalog, and helper](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

The free-coordinate shifts are $pa(x,s)+p^2h$. **60 weighted Newton nodes** at weights $(1,1,2,2,2,2,2)$ and cutoff four recover the residual mod $p^5$. The original residual rows $14,15,28,29,30,31$ are coefficientwise divisible by $p^3$. Write $H=F_{\rm out}/p^3\bmod p^2$. Its field reduction has only one nonzero row,
$
\bar H_{14}=x\left(B(x,s)+3(-3h_0-3h_1+h_2+2h_3+4h_4)\right),
\quad B(x,s)=10+3x+2x^2+(2+9x)s+8s^2.
$
The $h_0$-pivot is $2x$, a unit. Write $t=(t_1,t_2,t_3,t_4)=(h_1,h_2,h_3,h_4)$ for the other leading digits and solve
$
h_0=5B(x,s)-t_1+4t_2-3t_3+5t_4\pmod p.
$
After this substitution, the exact coefficient identity for the five other rows divided by $p^4$ is
$
\bigl(x^2[9(t_1+t_2)+3t_4+\kappa(x,s)],0,0,0,0\bigr),
\qquad
\kappa(x,s)=1+7x+5x^2+(8+6x)s+2s^2.
$
The substitution has degree at most two. The resulting polynomial has total degree at most four, so its **210 coefficient-check nodes** use only the stored packet. Higher $h$-digits leave these five divided carries invariant. Row 14 has one further unit correction.

Thus the exact transport of the leading fifth condition is
$
(s,t_1)\longmapsto
\left(s+\sigma,\ t_1-\frac{\kappa(x,s+\sigma)-\kappa(x,s)}9\right).
$
For $x=1$, moving $s=0$ to $s=1$ changes the carry by $5$ if $t_1=1$ is held fixed. The compensated digit is $t_1=9$.

### Multiplicities and original controls

For each literal parent, the two independent leading equations leave $p^3$ choices. The next digit leaves $p^4$ choices after the row-14 correction, and the top digit contributes $p^5$. So the fifth-layer count is $p^{12}$ per parent and **$345{,}227{,}121{,}439{,}310$** over the 110 parents. Exactly $p^7$ of each parent's $p^9$ actual fourth-layer roots extend, since each extendible original point has $p^5$ children.

The two representatives below have the same literal parent $X(1,1)$. Both reduce to original roots mod $11^4$. Direct forward differences in the full original system verify that the uncompensated point has zero Jacobian row 15 and carry $5$, while the compensated point has a genuine child.

```text
Uncompensated t1=1, sole residual F15=5·11^4 mod 11^5
(128337,1,139407,114912,6711,67391,97900,73084,73793,51543,148640,
 42062,148948,59250,53790,151613,146765,70429,135928,42602,11604,
 20788,155012,42834,54653,91467,88483,30226,171,212,11,0)

Compensated t1=9, genuine mod-11^5 child
(27665,1,83142,115638,143199,104417,132627,47311,8695,89416,93222,
 4673,35450,28395,120219,18392,7978,62685,55100,57848,135629,87580,
 138677,112772,157382,111311,65614,11955,1139,212,11,0)
```

The replay also verifies the positive $s=0,t_1=1$ control and directly checks that the previously published rank-one fourth-layer witness has no fifth-layer child. Its original row-15 carry is $2$.


Use the pinned native data of [#394](https://github.com/Samsen879/a303656/pull/394); run `PYTHONPATH="$base" python -B index7_rank_one_fifth.py "$base/frozen"`.
