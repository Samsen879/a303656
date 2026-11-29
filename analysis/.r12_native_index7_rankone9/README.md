# Isolate the one native index-7 rank-one parent reaching level nine

**Only $s=7$ reaches $11^9$ on the rank-one $(x,Z)=(5,4)$ line.** The other ten parents first fail at $11^9$, with raw original row-30 carry $s+4\bmod 11$. The surviving parent has **$11^{18}$ ninth-layer roots**. Exactly $11^{13}$ of its $11^{17}$ eighth-layer roots extend.

### Ninth-layer coefficient certificate

Set $p=11$. Use catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The original rank-27 unit graph has free coordinates $27,\ldots,31$ and residual rows $14,15,28,29,30,31$, all zero-based. The free coordinates in the fixed branch are $y_{\rm free}+p\,a(s)+p^2h$, with
$
a(s)=(-95+20s,-10+2s,22+9s,s,0),\qquad 0\le s<11.
$
The replay reconstructs $y$ from the literal seed. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Keep the integer sections for $h$ from level eight:
$
\begin{aligned}
z&=s^2+4+pa,\qquad w=4+s+5s^2+5v+pc,\\
t&=-v-5(3z+161+38s+2s^2)+pb,\\
h&=(5(75+47s+8s^2)-t+4v-3w+5z+pd,\ t,\ v,\ w,\ z).
\end{aligned}
$
After regular elimination, put $G=(F_{14}/p^4,F_{15}/p^5,F_{28}/p^6)$. Its coefficient Jacobian in $(d,b,a)$ is triangular mod $p$, with diagonal $10,5,2$. The level-eight row-29 identity gives a coefficientwise divisible ninth-layer numerator
$
E=F_{29}-p^3(2+s)F_{14}-5p^2F_{15}-p(10+6s)F_{28}.
$
On the stated $w$-section, $E,F_{30},F_{31}$ are all divisible by $p^8$. It therefore suffices to evaluate their divided carries at the unique leading normal digits satisfying $G=0\bmod p$:
$
\begin{aligned}
a_0&=-4s^2-sv-5s-1,\\
b_0&=-4s^3-2s^2-sv-5s+v-4,\\
d_0&=5+6s+6s^2+7s^3+(4+4s)v.
\end{aligned}
$
The **exact projected coefficient identity** is
$
\boxed{\frac{(E,F_{30},F_{31})}{p^8}
 \equiv\bigl(-3s^3-5sv+s-4v+2-c,\ s+4,\ 0\bigr)\pmod p.}
$

The 94-node eighth-layer packet certifies the divisibility before substituting $a_0,b_0,d_0$. After substitution, the new numerator has weighted degree at most eight mod $p^9$, with weights $(1,2,3)$ on $(s,v,c)$. The 41 lower Newton nodes have unit factorials, so the normalized comparisons certify the identity on the full branch. Original Jacobian row 30 is zero mod $p$. Its raw carry therefore persists under every change of the top original digit.

For $s=7$, choose $c\equiv3+5v\bmod p$, then solve $G=0$ to precisions $p^5,p^4,p^3$. The three unit pivots give a unique correction at every required digit. Here $v$ runs mod $p^7$ and $c,a,b,d$ run mod $p^6$. The remaining choice count is $p^{7+5+3+2+1}=p^{18}$. Each extendible eighth-layer point has $p^5$ ninth-layer children by the full original rank-27 Jacobian.

### Original-coordinate controls

At $s=7,v=0$, the replay constructs a genuine ninth-layer root with $c=3$ and a genuine eighth-layer root with $c=4$ sharing its original residue mod $p^3$. The latter has sole failed equation $F_{29}=10p^8\bmod p^9$ and zero original Jacobian row 29. The replay also checks the full original digit system in all eleven parents. The previously exhibited eighth-layer root at $s=0$ has raw row-30 carry $4$ and no child.


Run `python3 -B index7_rank_one_ninth.py "$base/frozen"` using the pinned catalogue. The rank-zero line is not counted here.

The integer sections use the unreduced coefficients from the preceding eighth-layer chart. Replacing them with congruent mod-11 coefficients changes the lifts and does not preserve the higher carry formulas.
