# X229 — Dynamic Gaussian pivots at a prescribed target

Partial results only. Base wave4/integration at
8f548b4f0b8222cc48808a6609aefc6d57b082e7. Inputs include
[X53](../core-x53-pair-product-obstruction.md) and the supplied
[X224](https://github.com/Samsen879/a303656/pull/3981).

* An actual transfer product gives a Euclidean descent with polynomially
  bounded, product-dependent coefficients. Its last positive value is
  exactly the content of the transfer matrix. This gives coordinates for
  both endpoints if the content is a norm.
* For homogeneous linear pivots, universal parity transfer forces the
  null cone. Joint coefficient and output size below $n^{1-\delta}$
  then fails at density one, even for an auxiliary output. There is
  also a height-free obstruction to landing a reduced pivot on the menu.
  We give extensions to affine pivots.
* [Growing components](components.md) proves that in each class modulo 12,
  a positive proportion of targets have large complete graphs of genuine
  transfers on which **every** parity-preserving descent is blocked.
  Their common odd inert support can avoid any fixed finite screen.
  On these graphs the minimum cost can be forced above $n^{1-\delta}$
  even for affine pivots, for any fixed $0<\delta<1$. The theorem
  separately supplies large graphs with successful
  descent to 1 or 2. [Exact replay](replay.md) gives both outcomes at one n.

## 1. The exact dynamic reduction

Take distinct shift values $s<t$ from $3^i+5^j$, $i,j\ge0$, with
$t<n$. Handle any zero residual separately. Put

$$
R=n-s=T+d,\qquad S=n-t=T-d,\qquad d=(t-s)/2.
$$

Here $d$ is a half-gap. Fix **any actual** $P=U+iV$ in the Gaussian
integers with $N(P)=RS$. The hypothesis does not include an individual
norm. Consider the auxiliary values

$$
W(x,y)=N(Rx+Py)/R=R N(x)+S N(y)+2\Re(P\bar x y),
\qquad x,y\in\mathbb Z[i].
$$

A zero of this form gives no conclusion about the target. For a positive
value $w$, every inert prime (a prime $3\bmod4$) has the same valuation
parity in $w,R,S$. Indeed $Rw$ and $RS$ are norms. This pivot is

$$
w=cT+ed+aU+bV,\quad c=N(x)+N(y),\quad e=N(x)-N(y),
\quad a-ib=2\bar x y,\quad a^2+b^2=c^2-e^2.
$$

The coefficient of the half-gap permits unequal Gaussian lengths.

**Exact range and terminal test.** Write $g=\gcd(R,S,U,V)$. Then

$$
\{W(x,y)\}=g\{N(z): z\in\mathbb Z[i]\}.
$$

To prove this, use nearest Gaussian division on $R,P$ until the last
nonzero remainder $\gamma$. Each nonzero new remainder has norm at most
half the divisor norm. Track the two coefficients by the same Euclidean
operations, so $\gamma=Rx+Py$. Put $\alpha=R/\gamma$, $\beta=P/\gamma$.
They are coprime, and with $g_0=N(\gamma)/R$,

$$
(R,S,P)=g_0(N\alpha,N\beta,\bar\alpha\beta).
$$

Here $g_0=W(x,y)$ is integral and divisible by $g$. The displayed
factorization gives $g_0\mid g$, proving equality. The linear form
$\alpha x+\beta y$ attains every Gaussian integer, proving the range.
Every nonzero Euclidean remainder $r$ carries the positive integer
$N(r)/R$ with the original parity vector. This integer strictly
decreases from divisor to nonzero remainder. Stop at the last positive
value, never at the following zero. Even the intermediate coefficients
have polynomial height. There are $O(\log n)$ divisions. With dividend
$r_0$ and divisor $r_1$ the largest absolute coefficient in the running
pair grows by a factor at most $1+|q|\le 3|r_0|/|r_1|$, where $q$
is the nearest Gaussian quotient. The ratios telescope to at most $R$.
The final coefficients admit a stronger bound.

Reduce a solution of
$\alpha x+\beta y=1$ by taking $y$ nearest to zero modulo $\alpha$
and adjusting $x$. Then $N(y)\le N(\alpha)/2$ and
$N(x)\le2/N(\alpha)+N(\beta)$. Thus $cw\le4T$ at $w=g$.
Since $N(\alpha)>1$, $y$ cannot vanish. If $x=0$, then $\beta$ is
a unit. Replacing $(x,y)$ by $(\beta,y-\alpha)$ keeps both nonzero
and gives $cw\le 3g+2R\le6T$. All four coefficients have size at most
$c$. This is an arithmetic choice with polynomially many possibilities.

If $g=N(z)$, then $z\alpha,z\beta$ give the two endpoint representations.
Conversely a norm endpoint forces $g$ to be a norm by exact inert
parity. In fact $g\mid 2d$, so only the primes of a genuine gap need be
tested once the product is supplied. A nonnorm $g$ rules out every
continuation preserving that vector, even through other products or
off-menu integers. At $n=31$, $s=4,t=28$, $P=9$ one has $R=27,S=3$,
$g=3$ and $W(1,-2)=3$. The valuations at 3 are 3 and 1. This is
failure of this component alone.

## 2. Which fixed linear identities transfer parity?

This section classifies the individual rules available to a selector.
It does not require that the selector choose the same rule twice.

Take integers $a,b,c,k$ with $D=a^2+b^2>0$. Call a rule universal on
a fixed pair if every nonzero absolute value of $cT+aU+bV+k$ has the
inert parity of $R$ for every integral transfer of that pair.
One may even restrict to transfers in any fixed residue class of
$(T,U,V)$ modulo $M\ge1$ containing a transfer with $T>d$.

**Rigidity.** Universality is equivalent, after an overall sign, to

$$
 k=ed,\qquad c>0,\qquad D=c^2-e^2,\qquad c+e\text{ a Gaussian norm}.
$$

In particular homogeneous rules must have $D=c^2$. For sufficiency
write $A=c+e>0$, $w=cT+ed+aU+bV$ and $Z=aV-bU$. Then

$$
2ARw=(AR+aU+bV)^2+Z^2.
$$

This proves nonnegativity and the stated parity when $w>0$. In this
case $A$ being a norm is also necessary if there is a nonzero value.

Here is the converse, including the nonvacuity detail. Write $h=D-c^2$.
Suppose $k^2+h d^2\ne0$. Choose an arbitrarily large prime
$p\equiv3\bmod4$ avoiding $2MdD(k^2+h d^2)$ and all other fixed
nonzero coefficients used below. Such primes are infinite by factoring
four times a product of proposed primes minus one. On the plane
$cT+aU+bV+k=0$, the equation $T^2-U^2-V^2=d^2$ over $\mathbb F_p$
becomes

$$
 Z^2=hT^2-2ckT-k^2-Dd^2.
$$

The change from $(U,V)$ to $(aU+bV,Z)$ is invertible. For $h\ne0$ the
discriminant is $4D(k^2+h d^2)\ne0$, so there are $p-\chi(h)$ solutions
where $\chi$ is the quadratic character. Indeed completing the square
reduces the character sum to $\sum_x\chi(x^2-b_0)=-1$ for $b_0\ne0$,
by factoring $x^2-y^2=b_0$. For $h=0$ the equation is linear in $T$
with nonzero coefficient and gives $p$ solutions. Discard at most four
with $T=\pm d$. The two gradients are independent at every remaining
point since the plane section is smooth. Adding multiples of $p$ to
the coordinates therefore solves the two linear corrections modulo
$p^2$ that keep the quadric exact and make the linear rule equal to $p$
modulo $p^2$.

We record why this is a **global** obstruction. Encode the starting
transfer in the given class by the positive definite integral matrix

$$
 H_0=\begin{pmatrix}T+U&V\\ V&T-U\end{pmatrix},\qquad \det H_0=d^2.
$$

Modulo $p^2$, both $H_0$ and the matrix of the corrected point equal
$d B^{\mathsf t}B$ for some $B\in {\rm SL}_2(\mathbb Z/p^2)$, possibly
different for each matrix. Indeed after division by $d$ a symmetric
matrix of determinant one has unit first diagonal entry $u$, since
$-1$ is nonsquare. Represent $u$ as the squared length of a vector $v$
by intersecting the two sets of squares and $u$ minus squares modulo $p$
and lifting a unit coordinate. For off-diagonal entry $b_0$, use
columns $v,(b_0v+(-v_2,v_1))/u$. Thus there is a determinant-one
change of basis carrying the first matrix to the second modulo $p^2$.

Lift that change to an integral unimodular matrix $L$ congruent to the
identity modulo $2M$. Over the local ring, elementary shears generate
$\mathrm{SL}_2$ by pivoting on a unit and eliminating. Explicitly the
three shears with upper, lower, upper parameters $u,-1/u,u$ multiply
to the matrix with rows $(0,u),(-1/u,0)$, giving swaps and, by products,
unit diagonal rescalings. Lift each parameter by CRT to vanish modulo
$2M$. Now $L^{\mathsf t}H_0L$ has integral $T,U,V$ in the required
class, is positive definite and has determinant $d^2$. It has $T>d$
by exclusion of $T=d$ modulo $p$. It gives an actual target
$n=T+(s+t)/2$ with $p\nmid RS$ and exact valuation one in the output.

Consequently $k^2=-h d^2$, which forces $d\mid k$ and the claimed
shape. The rule cannot vanish throughout the residue class. For instance
apply an upper shear of parameter $2Mj$ to $H_0$ for integer $j$.
The quadratic coefficient in the rule is proportional to $c-a$.
If this vanishes, use a lower shear, for which $c+a$ is nonzero.
This finishes necessity via the norm identity. Rigidity concerns
universal identities. A choice justified only for the particular
product by an extra test need not satisfy this classification.

## 3. Joint size obstruction

Take all legal pairs and all product representations at all $2\le n\le X$.
Allow any integers $c\ge1$, $|e|<c$, $a^2+b^2=c^2-e^2$, even dropping
the norm condition on $c+e$. Retain $w=cT+ed+aU+bV>0$.
There is no preassigned list of coefficients.

For $1\le B\le X$, the number of distinct targets with

$$
                     cw(1+|e|)\le B
$$

is $O_\epsilon(X^\epsilon\sqrt{BX})$. In particular, for the entire
homogeneous class the size being charged is just $cw$. In logarithms
this measures the sum of the pivot height and output bit lengths up to
rounding. With sign and the triple shape fixed, $c$ leaves at most
$4\tau(c^2)$ homogeneous orientations, by Gaussian factorization.
For **all** imbalances the weaker requirement $cw\le B$ has bound

$$
 O_\epsilon\big(X^\epsilon(\sqrt{BX}+B^2)\big).
$$

If only pairs with $d\le D_0$ and $T\ge Y$ are used, and $B\le Y/16$,
one may replace $B^2$ here by $B^2 D_0/Y$. Direct zero targets add
$O(\log^2(2X))$. Thus in every fixed arithmetic progression even an
auxiliary homogeneous step with $cw\le n^{1-\delta}$ is absent at
relative density one for $0<\delta<1$. The same holds with unrestricted
imbalance at $cw\le n^{1/2-\delta}$ for $0<\delta<1/2$.

**Proof.** There are $O(\log^4(2X))$ shift pairs. Fix one. For $e=0$
the quantity $Z=aV-bU$ satisfies

$$
 Z^2=2cwT-w^2-c^2d^2,\qquad |Z|\le\sqrt{2BX}.
$$

For given $c,w,Z$ there is at most one $T$ regardless of orientation.
Write $c=fC,w=fJ$ with $\gcd(C,J)=1$. Modulo $cw$ the number of
possible residues for $Z$ is at most
$4^{\omega(cw)} f\sqrt{\gcd(d^2,J)}$, because
$\gcd(w^2+c^2d^2,cw)=f^2\gcd(d^2,J)$. For the root bound at a prime
power $p^j$, zero has $p^{\lfloor j/2\rfloor}$ roots. A nonzero
square of valuation $2r<j$ has at most $4p^r$ roots by dividing out
$p^{2r}$ and counting unit roots. Use CRT. Since $cw\le B\le\sqrt{BX}$,
the total is bounded up to $X^\epsilon$ by

$$
 \sqrt{BX}\sum_{f^2CJ\le B}\frac{\sqrt{\gcd(d^2,J)}}{fCJ}
 \ \le\ \sqrt{BX}(1+\log B)^3\tau(d^2).
$$

The last bound follows by summing over divisors $l\mid d^2$ with
$l\mid J$, costing a factor $1/\sqrt l$ per divisor. Here and below
$\tau$ counts divisors and $\omega$ distinct primes. We absorb divisor
factors of polynomially sized positive integers and logarithms by
taking arbitrarily small epsilon losses. The elementary bound
$\tau(m)\ll_\epsilon m^\epsilon$ follows from $j+1\le p^{j\epsilon}$
for all sufficiently large primes and bounded ratios for the rest.

For $e\ne0$ a different completion gives

$$
 (e^2 T+ced-cw)^2+e^2 Z^2=(c^2-e^2)w(w-2ed).
$$

Each $(c,w,e)$ contributes at most $O_\epsilon(X^\epsilon)$ targets
by the sum-of-two-squares divisor bound, including at most one when the
right side vanishes. There are $O(B(1+\log B)^2)$ such triples under
the first charge by harmonic summation, or $O(B^2)$ under the second
since $|e|<c$. For the refinement use

$$
 (eT+cd)^2+Z^2=w(2cT+2ed-w)\le4BT.
$$

If $B\le Y/16$, then $|e|\le cD_0/Y+1/2$. The number of nonzero choices
is $O(cD_0/Y)$, proving the refinement.

**Near-linear cost is sometimes necessary even for unit output.**
There are $X^{1-o(1)}$ targets $n\asymp X$ admitting homogeneous
$w=1$ for $s=2,t=4$, yet for any fixed $\delta>0$ one can exclude
all targets with a homogeneous pivot of cost $\le X^{1-\delta}$ on
*any* legal pair and retain $X^{1-o(1)}$ such targets (take $0<\delta<1$).
On this particular pair even unrestricted imbalance cannot lower the
cost to that threshold, by the refinement with $d=1,T\asymp X$.

To see abundance, take primitive vectors $v$ with first coordinate odd,
second even and both in $[\sqrt X/10,\sqrt X/5]$. There are $\gg X$ by
odd-divisor Möbius inversion, with main density
$\frac14\prod_{p>2}(1-p^{-2})$ and error $O(\sqrt X\log X)$.
Complete to determinant one with second column $u$ even, odd in that
order. Adjust by multiples of $2v$ so its parallel component has
length at most $|v|$. Its perpendicular length is $1/|v|$. Put
$L=[v,u]$, $H=L^{\mathsf t}L$ with entries as in Section 2.
Then $d=1$, $T\asymp X$ and $n=T+3\le X$ for large X. The positive
factors $T\pm1$ have gcd dividing 2 and norm product, so are norms.
For $(r,l)^{\mathsf t}=L^{-1}(1,0)^{\mathsf t}$ we have

$$
 1=(r^2+l^2)T+(r^2-l^2)U+2rlV,\qquad r^2+l^2\le 2T.
$$

At each $T$ the divisor bound gives $X^{o(1)}$ possible matrices $H$,
and each has at most four oriented integral factorizations since two
differ on the left by an integral rotation. Apply the preceding bounds.

## 4. Exact return after reducing the homogeneous form

For any actual product the integral form with matrix $H$ from Section 2
has determinant $d^2$. A shortest nonzero vector gives a universal
homogeneous pivot of value $w\le2d/\sqrt3$. Indeed the vector is
primitive. Complete it to a basis and reduce the off-diagonal entry
to absolute value at most $w/2$ by a shear. The other diagonal entry
is at least $w$, proving $d^2\ge3w^2/4$. Swapping a shorter column
into first position after shear reduction strictly decreases the first
positive diagonal until these inequalities hold. At termination the form
is at least $w(r^2-|rl|+l^2)\ge w$ on any nonzero integer vector in the
new basis, so this indeed finds the minimum. The value at $(r,l)$
has coefficients as in Section 3, with $c=r^2+l^2$ a norm.

Allow **every** homogeneous pivot with $0<w\le Fd$, $1\le F\le X$,
with no height cap. If $w$ must equal $n-u$ for *any* legal shift $u$,
the count of targets is $O_\epsilon(F\sqrt X\,X^\epsilon)$. This
includes unrestricted tie choices, bounded-factor approximate reduction
and either endpoint as output. For $d\le\sqrt X$ just count possible
$w$ for each $u$. Otherwise
$w\ge c(T-\sqrt{T^2-d^2})\ge cd^2/(2T)$ gives $c\le2FX/d$.
Write $m=u-(s+t)/2$, so $w=T-m$. Now

$$
 [(2c-1)T-(c-1)m]^2-(2c-1)Z^2=c^2[m^2+(2c-1)d^2]>0.
$$

For each $c$ this gives $O_\epsilon(X^\epsilon)$ targets. For square
$2c-1$ use signed factor pairs. Otherwise the element with the two
left-hand coordinates in the real quadratic field generates an ideal
of the indicated positive norm. In the maximal order at most the
divisor count of that norm many ideals occur, by allocation at split
primes and uniqueness at the others. Both conjugates are polynomially
bounded and bounded below in absolute value by a reciprocal polynomial.
Generators of one ideal differ by units, whose absolute values up to
sign are spaced by a factor at least the golden ratio by integer trace
and norm $\pm1$. This costs only $O(\log(2X))$ per ideal. Summing over
the height range and the three shift choices proves the claim.

For the Gaussian reduction in Section 1, any output $0<W\le Fg$
landing on the menu occurs at only $O_\epsilon(F X^\epsilon)$ targets.
Indeed $g\mid2d$ and $W/g$ is a positive integer at most $F$. Each
choice of these and the shifts determines $n=u+W$. These landing bounds
do not apply when one finishes by certifying an off-menu norm.

## What remains

For positive residuals a universal proof via these products would need
to force a suitable component at the prescribed target. For instance,
producing a product with norm content suffices. Conversely even a single
represented residual need not supply a distinct second norm residual
(the only shift at $n=3$ is 2).
Neither a large blocked component nor the failure of a pivot size bound
excludes other components. Nothing here gives a full-menu counterexample.
