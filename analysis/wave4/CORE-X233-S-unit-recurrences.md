# CORE-X233 — Mixed cells and recurrence formulas for one S-unit family

This is a partial result for A303656. Everything below is proved directly.
The comparison point on wave4/integration is CORE-X59 on simultaneous
boundary obstructions. Here the target, obstructions, mixed squares and
classification all use the **same** coefficients.

## Theorem

Write
$$
 N=14\cdot3^u5^v+259,\qquad R(c,d)=N-3^c-5^d,\qquad u\ge2,\quad v\ge0
$$
with integer exponents. A cell is legal if $c,d\ge0$ and $R\ge0$.

1. Zero never occurs. Both exponent-zero axes fail for every member.
2. For every row of the following table, **each** choice $c\in\{1,5\}$
   gives a legal mixed cell with $R=a^2+b^2$, where $b=16$ at $c=1$
   and $b=4$ at $c=5$.

| $u$ | $v$ | $d$ | $a$ |
|---:|:---|:---|:---|
| 2 | even | $v+1$ | $11\cdot5^{v/2}$ |
| 2 | even | $v+3$ | $5^{v/2}$ |
| 2 | odd | $v$ | $5^{(v+3)/2}$ |
| 6 | even | $v+1$ | $101\cdot5^{v/2}$ |

In particular the whole $u=2$ ray is represented. For infinitely many
of these $v$, both upper edges also fail.

**3. Exhaustion in a class of formulas.** Take any nonconstant ray
   $u=u_0+\alpha t,\ v=v_0+\beta t$ with nonnegative integer slopes
   and $t=0,1,\ldots$ in the stated domain. Let $c,d$ be integer affine
   functions of $t$. Let $a,b$ be rational sequences satisfying fixed
   homogeneous linear recurrences over $\mathbb Q$ with constant
   coefficients, at least eventually. Outside the table's **cells**,
   the formula can hit $R(c,d)=a^2+b^2$ legally only finitely often.
   The same holds with arbitrary selection among finitely many such
   formulas. One can work on separate arithmetic progressions by
   reindexing.

If $u$ grows, each fixed finite list fails except at finitely many
indices, even when $v$ grows too. For fixed $u$, the only way a
finite list in this class covers all large $v$ is $u=2$. The theorem
does not classify isolated representations, all coordinate choices in a
cell, or solutions with unrestricted dependence on the exponents.

## Exact menu and cancellation

For $x\ge1$ let $L_p(x)$ be the largest $k\ge0$ with $p^k\le x$.
The full menu has $0\le d\le D=L_5(N-1)$ and
$0\le c\le L_3(N-5^d)$ in each column. The largest row index is
$C=L_3(N-1)$. This includes all tails since the other power costs at
least one. The target is odd, so every legal residual is positive.
Also $N\equiv1\bmod4$ and $N\equiv7\bmod9$.

* Every even $c$, including zero, gives $R\equiv3\bmod4$.
  It has an inert prime (a prime $3\bmod4$) of odd valuation by
  factoring modulo four.
* At $d\equiv0\bmod6$ the value $N-5^d$ is $6\bmod9$. Subtracting
  $3^c$ gives valuation exactly one at 3 for every $c\ge1$.
  This includes the entire rest of the $d=0$ axis.
* At $d\equiv4\bmod6$ the value $N-5^d$ is $3\bmod9$, giving
  valuation one for $c\ge2$. At $d\equiv2\bmod6$ it is $0\bmod9$,
  giving valuation one for $c=1$.

For any column put $H=N-5^d$ and $h=\nu_3(H)$. Off $c=h$ the exact
valuation is $\min(c,h)$, and at equality it is
$h+\nu_3(H/3^h-1)$, with a nonzero argument by positivity. These tests
are exclusions only. An odd valuation at an inert prime excludes even a
rational norm, since divisibility of a sum of two integral squares forces
both coordinates divisible by that prime (use Fermat's little theorem
on their quotient if one is a unit), and denominators contribute even
valuations. This also explains why an integer $3\bmod4$ cannot be a
rational sum of two squares.

### Exact slices at the shared inert factor 7

Since $N=7(2\cdot3^u5^v+37)$, for each column $d$ and $e\ge1$ there is a single
residue $r_e$ modulo $m_e=6\cdot7^{e-1}$ with
$7^e\mid R(c,d)$ exactly when $c\equiv r_e\bmod m_e$.
Indeed 3 has order 6 modulo 7 and $5\equiv3^{-1}$, so
$r_1\equiv3-d\bmod6$. Take least nonnegative residues.
Since $3^6=1+7\cdot104$, successive seventh powers give
$3^{m_e}\equiv1+104\cdot7^e\bmod 7^{e+1}$ by expansion. To lift
$r_e$ add $k m_e$, where $0\le k<7$ is uniquely determined by
$$
 104\cdot3^{r_e} k\equiv (N-5^d-3^{r_e})/7^e\pmod7.
$$
This congruence computation is valid even when a residue representative
itself exceeds the legal height. With $H_d=L_3(N-5^d)$ put
$$
 B_e(d)=\max\{0,1+\lfloor(H_d-r_e)/m_e\rfloor\}.
$$
Then exactly $B_e(d)-B_{e+1}(d)$ legal cells in this column have
valuation $e\ge1$. Sum these differences over odd $e\le L_7(N)$
for the exact count obstructed at 7. Higher powers exceed every
positive residual. In particular this test is silent on all odd-$c$,
odd-$d$ cells, including the entire mixed table above.

### Forced squares

The useful cancellation is
$$
 R(c,v+j)=(14\cdot3^u-5^j)5^v+(259-3^c).
$$
The two constant squares are $259-3=16^2$ and $259-243=4^2$.
The coefficients come from
$$
 126=11^2+5=1^2+125=5^3+1,\qquad
 10206=14\cdot3^6=101^2+5.
$$
These equalities prove the table including positivity. Direct comparison
with consecutive powers gives $D=v+3$ at $u=2$ and $D=v+5$ at $u=6$,
also at $v=0$. Thus even the largest $d$ is attained for $u=2$, $v$
even. No extension from a truncated menu is used.

### A subfamily with both upper edges blocked

Take $u=2,\ v\equiv3\bmod6$ and an even $C$ satisfying
$50<3^C/5^v<90$. Such pairs occur infinitely often. Indeed the
multiples of $3\log_3 5$ are dense modulo one since this number is
irrational by unique factorization. Equivalently vary $v=6k+3$ and fit
an even integer into $(v\log_3 5+\log_3 50,v\log_3 5+\log_3 90)$.
For the density fact, pigeonholing multiples gives arbitrarily small
nonzero steps modulo one in one direction or the other, and iterating
such a step gives an arbitrarily fine net, also from any starting index.

Here $v\ge3$, so $3^{C+1}>150\cdot5^v>N-1$ and $3^C<N-1$.
Every column through $D-1=v+2$ has the full range $0\le c\le C$
since $N-5^{D-1}=101\cdot5^v+259$. The last column $D=v+3$ has
$0\le c\le L_3(5^v+259)<C$. The row $c=C$ fails by parity modulo
four, and the entire shortened column fails since $6\mid D$.
Consequently every represented residual is at least
$$
 N-3^{C-1}-5^{D-1}>71\cdot5^v+259.
$$
Both displayed odd-$v$ cells are strictly interior. The two blocked
edges alone would miss them.

## Why infinitely many recurrence hits would give an identity

Suppose one formula hits infinitely many times outside the table.
Legality forces nonnegative slopes for $c,d$. Restrict to parity classes
of $v$ and $c$ retaining infinitely many such hits. In particular $c$
is odd throughout. The error
$R-a^2-b^2$ is eventually a rational linear recurrence. Indeed a
recurrence is a coordinate of powers of a rational companion matrix,
sums use block sums, and products use tensor products. After removing
the transient nilpotent part we can write the error as $lT^t w$ for an
invertible rational matrix $T$ (restrict to its stable image and
shift the initial index).

Here is a short zero-set argument to specify exactly the reduction used.
Choose an odd prime $p$ avoiding all denominators of $l,w,T,T^{-1}$.
Reduction of $T$ belongs to a finite group, so $T^m=I+pE$ with $E$
integral at $p$. Choose a residue $j\bmod m$ retaining infinitely
many off-table hits. On $t=j+mk$ the error interpolates as
$$
 f(z)=\sum_{h\ge0}lT^j E^h w\,p^h \binom{z}{h}.
$$
All coefficients of the $h$-th polynomial have valuation at least
$h-\nu_p(h!)\ge h-h/(p-1)$. Hence in the $p$-adic completion this is
a power series with coefficients tending to zero, equal to the error
at $z=k\ge0$ by the binomial formula.

For completeness, a nonzero series of this kind has at most $J$ zeros
in the unit ball, for $J$ the last index of maximal coefficient absolute
value. With $J=0$ the constant dominates. For a root $z_0$, division by
$z-z_0$ gives coefficients $\sum_{h>i} f_h z_0^{h-1-i}$ at degree $i$,
where $f_h$ are the power-series coefficients. They tend to zero and
their last maximum is at $J-1$ by the ultrametric inequality. Induction
proves the assertion. So the error vanishes on this whole progression.

We now have an identity on a ray, after discarding a finite prefix.
Further refinements below are taken to keep infinitely many off-table
hits. We reuse the exponent notation on the new ray.

## Two algebraic restrictions on such an identity

Write $F=a+ib$. Recurrence solutions are finite sums of
$P_\lambda(t)\lambda^t$ for nonzero algebraic bases and polynomials
with algebraic coefficients, by putting the matrix into Jordan form.
Include the bases of $F$, their complex conjugates, and $3,5$ in a
finitely generated multiplicative group $G$. Let $m$ kill its finite
torsion subgroup. On restricting the index to a progression of step
$m$ the bases belong to the free abelian group $\Gamma=G^m$.
In particular $3^m,5^m$ are independent in this group. Below they
are assigned $x^m,y^m$ respectively.

The identity $F\overline F=R$ is a formal identity in the group algebra
with polynomial coefficients in $t$. Indeed distinct
exponential-polynomial terms are independent after grouping equal
bases. The shift operator minus $\lambda$ lowers polynomial degree on
base $\lambda$ and is invertible on each other base up to any given
degree. Applying powers of these operators isolates each base.

**Positive characters.** Give the 3 and 5 directions arbitrary positive
values $x,y$. This extends to a multiplicative character on $\Gamma$
unchanged by conjugation. Extend the logarithms linearly on
$\Gamma\otimes_{\mathbb Z}\mathbb Q$, using independence of the two
directions, average with the conjugate functional, and exponentiate.
With $t$ in the polynomial coefficients set to zero, the left side
becomes a squared modulus. Thus, writing the new slopes of $c,d$ as
$\gamma,\delta$ and the new starting exponents as $c_0,d_0$,
$$
 14\cdot3^{u_0}5^{v_0} x^\alpha y^\beta+259
       -3^{c_0} x^\gamma-5^{d_0} y^\delta\ge0
              \qquad(x,y>0).
$$
Here all slopes include any progression step. If $\alpha,\beta>0$,
vary $x,y$ with $x^\alpha y^\beta=1$ to force
$\gamma=\delta=0$. If just $\alpha>0$, varying $y$ forces $\delta=0$,
and if just $\beta>0$, varying $x$ forces $\gamma=0$.

**One rational base.** We are left with $R$ supported on powers of a
single rational $q>1$ in $\Gamma$. Use $3^m$ or $5^m$ for a single
growing slope, and the product growth factor if both slopes are
positive. We need two facts on a possibly further refined progression.

* Its leading coefficient is a rational sum of two squares.
* If $R=Lq^{kt}+C_0$ with $L>0,\ k>0$, then $C_0\ge0$. For $C_0>0$
  the ratio $C_0/L$ is a rational square.

To see the first, use any rational linear functional on the group
vanishing at $q$. Its support width (maximum minus minimum) adds under
products. The extreme terms multiply without annihilation since a
finitely generated torsion-free group gives a Laurent polynomial
domain. The width of $R$ is zero, so that of $F$ is zero. Varying
the functional shows all ratios of bases of $F$ are rational powers
of $q$ in the tensor space. Clearing denominators by a further
progression gives actual bases $\lambda q^j$, $j$ integral, with the
same $q$. Indeed torsion-freeness converts the cleared relations
into equalities in the group.
Use the new starting exponents and slopes from here on.

There are no polynomial factors of positive degree in $t$ since the
degree of $F\overline F$ is twice that of $F$ in the polynomial variable.
Take a finite Galois extension of $\mathbb Q(i)$ containing all bases
and coefficients. Each of its automorphisms over $\mathbb Q(i)$
preserves the expression for $F$ by uniqueness and
$F(t)\in\mathbb Q(i)$. It permutes the bases by multiplication by
$\sigma(\lambda)/\lambda$. This ratio is positive rational and permutes
a finite nonempty set, so equals one. Each coefficient is therefore
in $\mathbb Q(i)$. The largest base in modulus is unique and the new
leading coefficient is the squared modulus of its coefficient.

For the second fact, positive characters give $C_0\ge0$ by sending
$q$ to zero through positive values. If $C_0>0$, factor out the
smallest base in modulus from $F$. Its modulus must be one by the
constant term of $R$. We obtain an ordinary polynomial identity
$$
 P(Z)\overline P(Z)=L Z^h+C_0,\qquad P\in\mathbb Q(i)[Z],\quad h>0,
$$
by setting $Z=q^t$ and using infinitely many distinct values. Here
$L,C_0$ are on the refined progression and conjugation acts on
coefficients only. Put $D_0=C_0/L$ and $h=2^e r$ for $r$ odd.
Multiply over substitutions $Z\mapsto\zeta Z$ for all $r$-th roots
of unity. The product of the $P(\zeta Z)$ is $G(Z^r)$ over
$\mathbb Q(i)$ by symmetry and invariance under rotation. Thus
$$
 G(W)\overline G(W)=L^r(W^{2^e}+D_0)^r.
$$
If $D_0$ is not a rational square, neither sign of it is square in
$\mathbb Q(i)$, since a Gaussian rational with real square has either
its real or its imaginary part zero.
Then $W^{2^e}+D_0$ is irreducible there. For $e=0$ this is linear.
For higher powers, adjoining successive square roots starting at
$-D_0$ doubles degrees at each step. Indeed if $\theta$ has minimal
polynomial $X^{2^j}+D_0$ for $j\ge1$, its norm down to $\mathbb Q(i)$
is $D_0$, itself nonsquare there, so $\theta$ cannot be a square.
The irreducible factor is fixed by conjugation and cannot occur to odd
multiplicity in $G\overline G$. This proves the square requirement.

Both facts are used **after** refinement. No invariance of square
classes under an arbitrary shift of the initial index is required.

## Reduction to two square equations

On a ray with both slopes positive, the leading coefficient of $R$ is
$14\cdot3^{u_0}5^{v_0}$ with valuation exactly one at 7. This is
impossible. The same argument applies on a one-base ray when both
subtractions grow strictly more slowly than the target. Faster growth
is illegal eventually. At equal growth the leading coefficient cannot
vanish, by the factor 7. It must be positive.

When only $u$ grows, equal growth requires $c=u+j$ with $d$ fixed.
Since $c_0$ is odd, the leading coefficient
$14\cdot3^{u_0}5^{v_0}-3^{c_0}$ is $3\bmod4$, again impossible.
When only $v$ grows, write $M=14\cdot3^u$. Now $c$ is a fixed odd
integer, $d=v+j$, and
$$
 L=(M-5^j)5^{v_0}>0,\qquad C_0=259-3^c\ge0.
$$
Thus $c=1,3,5$ and $C_0=256,232,16$ respectively. The coefficient $L$
is odd, whereas $\nu_2(232)=3$, eliminating $c=3$ by the square
requirement. For $c=1,5$ it requires $L$ to be a square.

If $j=-h<0$, then $L=(M5^h-1)5^{v_0-h}$. The first factor is
prime to 5 and $2\bmod3$, so cannot be a square, and the product
cannot be a square either. For $j\ge1$ the difference $M-5^j$ is
prime to 5, forcing $v_0$ even and $M-5^j$ a square. For $j=0$,
$M-1\equiv2\bmod3$ rules out even $v_0$. Odd $v_0$ requires
$M-1=5Y^2$. In the even case reducing $M-5^j$ modulo 3 forces $j$
odd. Reducing the two equations modulo 8 forces $u$ even in both
cases, since $M$ is 6 or 2 modulo 8 according as $u$ is even or odd,
and an odd square is 1 modulo 8. Write $u=2r,\ r\ge1$. We must solve
$$
 14\cdot9^r=1+5Y^2 \quad(v\text{ odd}),\qquad
 14\cdot9^r=X^2+5^{2s+1}\quad(v\text{ even},\ s\ge0).
$$

### Odd $v$

In $14U^2-5Y^2=1$ take $U=3^r$ and $Y>0$.
Put $\eta=3\sqrt{14}+5\sqrt5$ and $z=U\sqrt{14}+Y\sqrt5$.
The inverse is obtained by negating the second term. Multiplication
by $\eta^{-2}=251-30\sqrt{70}$ preserves the integral form and
equation. Reduce $z$ by such steps to $[\eta^{-1},\eta)$.
In the open interval the new positive integer
$U'=(z'+1/z')/(2\sqrt{14})$ is less than 3. Neither 1 nor 2 works.
Hence $z=\eta^m$ for a positive odd $m$.

For positive odd $k$, write $U_k=(\eta^k+\eta^{-k})/(2\sqrt{14})$.
Expansion gives $U_k\equiv3k\,125^{(k-1)/2}\bmod27$, so 3 divides
every $U_k$ and its valuation is one if $3\nmid k$. The identity
$U_{3k}=U_k(56U_k^2-3)$ increases this valuation by exactly one.
Thus $\nu_3(U_m)=1+\nu_3(m)$. A pure power of 3 would satisfy
$U_m\le3m$. For odd $m>1$ the terms of the expansion are positive
and even its first term $3m\,125^{(m-1)/2}$ exceeds $3m$.
This leaves $m=1,\ r=1,\ Y=5$.

### Even $v$

Put $\theta=\sqrt{-5}$ and $\omega=2+\theta$. All possible solutions
give
$$
 X_r+Y_r\theta=(3+\sigma\theta)\omega^r,\qquad
 \sigma\in\{1,-1\},\qquad |Y_r|=5^s.
$$
To verify this without unique factorization, start with $a+b\theta$
of norm $14\cdot9^r$ with $|a|=X,\ |b|=5^s$. Choose signs with
$a+b=0\bmod3$, so $a-b\ne0\bmod3$. As
$a^2+5b^2=(a-2b)(a+2b)+9b^2$, one has $9\mid a-2b$.
Division by $\omega$ gives the integral pair
$((2a+5b)/9,(2b-a)/9)$. Evaluation at $\theta=-1\bmod3$ stays
nonzero since $\omega$ evaluates to 1 there. While the norm remains
divisible by 9 the other evaluation must vanish, so repeat. The
remaining norm 14 gives $(\pm3,\pm1)$. Change overall sign if needed.

For $r\ge1$, evaluation at $\theta=-1\bmod3$ gives
$Y_r\equiv X_r-Y_r\equiv-\sigma\bmod3$, hence
$Y_r=-\sigma(-5)^s$. Here are the entire modular checks. Multiplication
by $\omega$ sends $(a,b)$ to $(2a-5b,a+2b)$.

| $\sigma$ | $Y_0,Y_1,Y_2,Y_3\bmod8$ | $5\mid Y_r$ iff $r\bmod5$ | $25\mid Y_r$ iff $r\bmod25$ |
|:---:|:---:|:---:|:---:|
| $+1$ | $1,5,3,7$ | 1 | 16 |
| $-1$ | $7,1,5,3$ | 4 | 9 |

Indeed $\omega^4=-79-8\theta\equiv1\bmod8$ and
$Y_r\equiv 2^{r-1}(2\sigma+3r)\bmod5$ for $r\ge1$.
For $r=5q+\ell$ use $\omega^5\equiv7+5\theta\bmod25$, giving
$7^{1-q}Y_r\equiv7Y_\ell+5qX_\ell\bmod25$.
The relevant pairs are $(1,5)$ for $\sigma=+1,\ell=1$ and
$(-277,55)$ for $\sigma=-1,\ell=4$, giving $q=3,1\bmod5$.

The signed value modulo 8 forces $r$ odd. If $s\ge2$, then $r$ is
41 or 9 modulo 50 for $\sigma=+1,-1$ respectively. Modulo 101,
$\omega^{25}=10$, $\omega^{50}=-1$ and the two relevant values
$Y_{41}$ for $+1$ and $Y_9$ for $-1$ are 50 and 29. Their 50th
powers are both $-1\bmod101$. This contradicts $Y_r=\pm5^s$
since $10^2=-1$ and $45^2=5$ modulo 101, so both signs of any
power of 5 have 50th power 1.

For $s=0,1$ the modulo 8 table fixes one class of $r\bmod4$ per
sign and value. Within a class the values $Y_r$ are injective.
In fact $\omega^4=1+8(-10-\theta)$ implies
$$
 \nu_2(Y_{r+4h}-Y_r)=3+\nu_2(h)\qquad(h\ge1).
$$
The linear term is $8h(-X_r-10Y_r)$ with $X_r$ odd, and terms
of degree $k\ge2$ have valuation at least
$3k+\nu_2(h)-\nu_2(k)>3+\nu_2(h)$.
For $\sigma=+1$, $Y_3=-1$ and $Y_1=5$ realize both cases.
For $\sigma=-1$, $Y_1=1$ works and $-5$ is impossible since
$Y_r$ alternates $-1,1\bmod7$ by $Y_{r+2}=4Y_{r+1}-9Y_r$.
This leaves exactly $(r,s)=(1,0),(1,1),(3,0)$.

These two descents recover precisely the table on the refined ray,
contradicting the retained off-table hits. This proves the exhaustion
claim.

## A full-menu check at one target

At $u=2,\ v=3$ the target is 16009, $C=8,\ D=6$. There are
$9\cdot6+6=60$ legal cells. A pair is a square decomposition.
A single prime means valuation exactly one, and $3^3$ means valuation
exactly three at 3. A dash is illegal.

| $c$ / $d$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16007 | 1231 | 11 | 7 | 15383 | 991 | 383 |
| 1 | 3 | (25,124) | 3 | (16,125) | (66,105) | 11 | 3 |
| 2 | 3 | 7 | 71 | 127 | 3 | 103 | 3 |
| 3 | 3 | (64,109) | (9,126) | (49,116) | 3 | 23 | 3 |
| 4 | 3 | 15923 | $3^3$ | 15803 | 3 | 7 | 3 |
| 5 | 3 | (40,119) | $3^3$ | (4,125) | 3 | (79,80) | 3 |
| 6 | 3 | 47 | $3^3$ | 7 | 3 | 11 | — |
| 7 | 3 | (19,116) | $3^3$ | (76,89) | 3 | 19 | — |
| 8 | 3 | 7 | $3^3$ | 9323 | 3 | 6323 | — |

For direct replay subtract $3^c+5^d$ from 16009. For a pair add its
squares. For a prime entry check the residue $3\bmod4$, trial divide
the prime through its integer square root (at most 126), then check
$p^e\mid R$ and $p^{e+1}\nmid R$. This gives 11 represented cells and
49 exact obstructions. In particular the two forced cells do not
exhaust this single menu. As an additional check on the lift, the
numbers of cells of odd valuation at 7, column by column, are
$1,2,2,2,0,1,1$.

## Remaining inference

The cancellation is sufficient on the displayed subfamilies. Even
inside this S-unit family the recurrence obstruction says nothing
against choosing new exponents and coordinates separately at each
target. A general proof still needs such a pointwise norm or a
different construction for arbitrary prescribed $n$. No target here
is certified to have a completely obstructed menu.
