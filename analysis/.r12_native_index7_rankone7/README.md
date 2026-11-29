# Isolate the sole native index-7 rank-one seventh branch

**Only $(x,Z)=(5,4)$ reaches $11^7$ among the thirteen rank-one branches from #410.** It survives for every $s\bmod 11$. The other twelve branches are blocked by original row 29. Thus 11 of the 77 rank-one parents that reached $11^6$ reach $11^7$, with **$11^{16}$ seventh-layer roots per surviving parent and $11^{17}$ total**.

### Exact projected carry

Set $p=11$. Use catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The original unit graph has rank 27, free coordinates $27,\ldots,31$, and residual rows $14,15,28,29,30,31$, all zero-based. Its free coordinates are $y_{\rm free}+p\,a(x,s)+p^2h$, where the original digit solve specifies $y$ and
$
a(x,s)=(50-29x+20s,\ 5-3x+2s,\ 7+3x+9s,\ s,\ 0).
$
The replay uses the literal parents and sixth-layer chart of [#410](https://github.com/Samsen879/a303656/pull/410) and the [pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero).

On that chart, $Z=z-s^2$. Define the two field polynomials
$
\begin{aligned}
Q_x(Z)={}&(6+9x)Z^2+(6+3x+5x^2+5x^3)Z\\
         &+10+10x+8x^2+7x^3+2x^4+7x^5,\\
P_x(Z)={}&4Z^3+(4+9x+8x^2)Z^2+(9+9x+8x^2+7x^3+2x^4)Z\\
         &+3+5x+8x^2+10x^3+6x^4+2x^5 .
\end{aligned}
$
The new coefficient identity, after solving the regular block, is
$
\boxed{\frac{(F_{29},F_{30},F_{31})}{p^6}
       \equiv \bigl(P_x(Z)+6sQ_x(Z),\,0,\,0\bigr)\pmod p.}
$
Every sixth-layer point has $Q_x(Z)=0$. The carry is therefore constant across the eleven $s$-values and all remaining digits of each old branch. Original Jacobian row 29 vanishes mod $p$, so a nonzero carry persists for every choice of the top original digit.

| $x$ | Sixth-layer $Z$ roots | Corresponding raw row-29 carries |
|---:|---|---|
| 1 | $0,9$ | $1,5$ |
| 2 | $0,8$ | $10,2$ |
| 3 | $10$ | $4$ |
| 5 | $4,10$ | $0,5$ |
| 6 | $0,5$ | $3,1$ |
| 7 | $1,4$ | $5,3$ |
| 10 | $3,9$ | $1,7$ |

**Precision and exact multiplicity.** In the section below, $(x-1,s,v,w,z,b,d)$ have weights $(1,1,2,2,2,3,3)$. The integral unit graph has weighted degree at most six mod $p^7$. The **160 lower Newton nodes** have unit factorials, so the raw node divisibilities and the normalized comparisons prove the row-29 identity coefficientwise.

For sufficiency on $(5,4)$, order the divided equations as $(F_{28}/p^5,F_{14}/p^4,F_{15}/p^5)$ and the variables as $(z,d,b)$. Their Jacobian mod $p$ is lower triangular with diagonal $Q'_x(Z),2x,9x^2$, all units on the thirteen old branches. Solve the three equations mod $p^2$, then use one additional $d$-digit for $F_{14}/p^4\bmod p^3$. This last change preserves the other divided equations mod $p^2$. At level seven $v,w,z$ run mod $p^5$ and $b,d$ mod $p^4$. Fixing $z,b\bmod p^2$ and $d\bmod p^3$ leaves $p^{16}$ original points per surviving parent. Exactly $p^{11}$ of its sixth-layer points extend, since each extendible point has $p^5$ children.

### Original-coordinate controls

For $(x,s,Z)=(5,0,4)$, the replay constructs a genuine $11^7$ root and a genuine $11^6$ root sharing its original residue mod $11^3$. The latter changes the next $z$-digit and has sole failed equation $F_{28}=2p^6\bmod p^7$, with zero original Jacobian row 28. The other branch $Z=10$ in the same mod-$121$ parent fails by original row 29 with carry $5$. The published sixth-layer positive for $(x,s,Z)=(1,1,0)$ also fails, with raw row-29 carry $1$.


Run `python3 -B index7_rank_one_seventh.py "$base/frozen"` using the pinned data above. Together with #412 the pinned whole field seed has 22 surviving parents and 11^21+11^17 roots mod 11^7. No level-eight conclusion.
