# CORE-X240 — How many mixed cells can a bivariate factorization certify?

Intermediate pointwise obstruction for A303656. No counterexample or universal representation is claimed. All cells in a calculation use **one prescribed integer** $n>1$ and
$$
R(c,d)=n-3^c-5^d.
$$
A legal cell has $c,d\ge0$ and $R\ge0$. Zero gives a representation. An odd valuation of a positive residual at a prime $p\equiv3\bmod4$ rules that cell out. The upper bounds below count even more liberally, without asking for an odd valuation.

The central distinction is between an identity and agreement at selected cells. An identity in the class below forces one factor to be a single exponential. The main arithmetic issue is that even this factor could be a large integer divisor at many cells. Sections 3 and 4 bound these divisibility events without imposing any size limit on the target or on the coefficients.

## 1. Class and bounds

Consider finite sums of the form
$$
F(c,d)=\sum_i P_i(c,d)\prod_p p^{Q_{ip}(c,d)},
\qquad P_i\in\mathbb R[c,d],\quad Q_{ip}\in\mathbb Z[c,d].
$$
The products run over finitely many rational primes. Negative exponents, mixed terms such as $cd$, arbitrary rational positive bases and arbitrary dependence of all data on $n$ are allowed. Degrees are total degrees. The integer-coefficient condition on the **exponent polynomials** matters. Call these exponential polynomials below. A pair $F,G$ scores at a cell if $R>0$, $F,G$ are both integers there and $FG=R$. The subset assigned to each pair may be completely arbitrary. Neither integrality elsewhere nor coprimality at a hit is required.

First take pairs for which both functions are nonconstant at the fixed target. Use a common degree bound $q\ge1$ on the exponent polynomials in a pair and $b\ge0$ on its coefficient polynomials. With $f,g$ summands respectively put
$$
t=fg+3,\qquad
Z=t\left(1+2b\binom{t+1}{2}+(q-1)\binom{t+1}{3}\right)-1,\qquad
C=2Z+256q^2.
$$
Write $\ell(M)$ for the least $j$ with $M\le T_j$, where $T_0=1,\ T_{j+1}=2^{T_j}$.

**Theorem.** In any square of $M$ consecutive nonnegative exponents on each side, the score of one pair is at most $CM$, with only the following possible exceptions. An exception requires both the identity $FG=R$ and a factor of the form
$$
A\,3^{P(d)}\quad\text{or}\quad A\,5^{P(c)}
$$
with $A$ a nonzero rational and $P$ a nonconstant integer-coefficient polynomial. Even these pairs score at most $CM(1+\ell(M))$, and at most $CM$ on the cells with $\gcd(R,15)=1$. The constants are deliberately loose.

Put $m=\lfloor\log_5(n/2)\rfloor$. The whole square $1\le c,d\le m$ has $R>0$ when nonempty, since $3^m<5^m$. Section 5 constructs a subpanel of at least $\lfloor m/8\rfloor^2$ cells with $\gcd(R,15)=1$ and odd part of $R$ equal to $1\bmod4$. Consequently **any full-menu cover** by such pairs requires
$$
\sum_i C_i\ \ge\ \lfloor m/8\rfloor^2/m\qquad(m\ge1).
$$
In particular a list of $o(\log n)$ pairs with uniformly bounded $f,g,b,q$ cannot work, even with arbitrary choices of formulas on different cells, auxiliary tests on the axes and free treatment of the complement of this panel. A split into residue pieces costs one pair per formula. Section 7 handles fractional exponents from such substitutions and arbitrary real polynomial phases. Section 6 treats constant divisors separately.

## 2. A formal identity or few hits

The difference $H=FG-R$ has at most $t$ terms, coefficient degrees at most $2b$ and phase degrees at most $q$, writing the products as real exponentials. A univariate specialization that is not identically zero has at most $Z$ distinct real zeros. Here are details to avoid any zero-set assumption.

Combine phases differing by constants and discard zero terms. The remaining functions $P_i e^{U_i}$ are linearly independent, by ordering the real polynomial phases at $+\infty$ and dividing any putative relation by its largest exponential. In fact any relation between the exponentials with polynomial coefficients is trivial, since after division its leading polynomial would tend to zero. For $j$ initial functions the Wronskian, divided by the product of their exponentials, is a polynomial of degree at most
$$
2bj+(q-1)j(j-1)/2
$$
by differentiation. It is nonzero. Indeed, in any linearly independent family of analytic germs one can use constant row operations to obtain distinct initial Taylor orders. The leading Wronskian coefficient then contains the nonzero Vandermonde in those orders, by the falling factorial determinant. Analytic continuation gives independence of the germs here.

Off all the zeros of the initial Wronskians, any nonzero combination of the first $r$ functions has at most $r-1$ zeros per interval. Divide by the first function and differentiate, then use Rolle's theorem inductively. The new initial Wronskians of size $j$ are the old ones of size $j+1$ divided by the first function to the power $j+1$, by the product rule. A constant quotient is immediate. Adding the removed points and summing the degree bounds gives $Z$. For a nonzero bivariate $H$, fix one real $c_*$ for which $H(c_*,d)$ is nonzero as a function. At most $Z$ horizontal lines can be identically zero, and each other line contributes at most $Z$ hits. This costs at most $2ZM$.

For an identity, absorb constant exponents into coefficients. Associate a separate Laurent variable with every prime and every nonconstant monomial $c^i d^j$ used as an exponent, including $X=3^c$ and $Y=5^d$. This gives an **injective** function model over $\mathbb R[c,d]$. Distinct formal monomials have phases distinct modulo constants by unique factorization of rational numbers. Restrict to a generic line $(c,d)=(z,\lambda z)$ avoiding the finitely many cancellations of nonzero coefficient polynomials or nonconstant phase differences, and use the growth argument above.

In this Laurent ring $n-X-Y$ is prime. Setting $Y=n-X$ in the quotient just inverts $n-X$ in the remaining domain. Thus one of $F,G$ is a unit, a scalar times a Laurent monomial (compare extreme powers of each variable, then units in $\mathbb R[c,d]$). If there is a hit, the scalar is rational since all monomial values are nonzero rationals. For any prime $p$ occurring with nonconstant exponent in this unit, its valuation $V(c,d)$ is a nonconstant integer-coefficient polynomial of degree at most $q$, including the scalar's valuation. Every hit satisfies
$$
0\le k=V(c,d),\qquad p^k\mid R(c,d). \tag{1}
$$
This is an inequality on the valuation of $R$. Equality would be unjustified. We may choose any such prime.

## 3. The two bases and the exceptional rows

A nonzero polynomial of total degree at most $q$ vanishes on at most $qM$ grid points, by counting roots on parallel lines and factoring out the identically zero lines. This disposes of $k=0$.

Take $p=3$ or $5$. Write $R=n-p^x-a^y$ with $(p,a)=(3,5)$ or $(5,3)$. For $k\ge1$ the order of $a$ modulo $p^k$ is $h p^{k-1}$, with $h=2$ or $4$ respectively. Indeed $v_p(a^h-1)=1$, and successive powering by $p$ raises this valuation by one by binomial expansion. Powering by an exponent prime to $p$ leaves it unchanged.

If $V$ depends on $x$, the hits with $k>x$ have $x=v_p(n-a^y)$, at most one per $y$. For $1\le k\le x$ we need $a^y\equiv n\bmod p^k$. Discard at most $q$ exceptional $y$ where $V$ is constant in $x$. For each $k\le1+\lfloor\log_p M\rfloor$ there are at most $M/(hp^{k-1})+1$ possible $y$ and at most $q$ roots in $x$ per $y$. Higher levels together force at most one $y$ by the order at the first higher level. Including zero, the total is at most $10qM$.

If $V$ depends only on $y$, fix $x$. At positive levels $k_i<k_j$, the two exponents $y_i,y_j$ satisfy $a^{y_i}\equiv a^{y_j}\bmod p^{k_i}$. Since $y_i-y_j$ divides $V(y_i)-V(y_j)$,
$$
k_j-k_i\ge hp^{k_i-1}\ge 2^{k_i}.
$$
Up to $1+\lfloor\log_p M\rfloor\le M$ there are at most $1+\ell(M)$ levels, each with at most $q$ roots. Higher levels together allow at most one $y$ for this $x$. On cells prime to $p$ only level zero is possible.

Finally, if both cross terms $V_3(d)$ and $V_5(c)$ are nonconstant, levels above $1+\lfloor\log_p M\rfloor$ cost at most $M$ hits per prime as just proved. On the remaining hits, including valuation level zero, the two coordinates have at most $q(2+\lfloor\log_2 M\rfloor)$ choices each. Their product is at most $16q^2 M$ since $\lfloor\log_2 M\rfloor\le 2\sqrt M$. This explains why a product of both exceptional types is no exception.

## 4. Linear bound for a prime outside the bases

Here $p=2$ or $p\ge7$. We prove that (1) costs at most $256q^2M$ points. All estimates are uniform even in primes with high lifting depth.

### Reduction to a short interval of levels

For $a=3,5$ and odd $p$, set $s=p-1$, $h_a=\operatorname{ord}_p(a)$ and $e_a=v_p(a^s-1)=v_p(a^{h_a}-1)<h_a$ (use $a<p$). For $p=2$ use $s=h_3=h_5=2$, $e_3=e_5=3$. For $k>e_a$ the order modulo $p^k$ is $h_a p^{k-e_a}$. This follows by the same binomial argument, starting at the square for $p=2$ where odd powers cannot be $1\bmod 8$ for either base.

Write $L=\lfloor\log_p M\rfloor$. We use $L\le 2M^{1/3}$ and $sL\le 2M$, directly from $p^L\le M$ (for the first, $L^3\le8\cdot 2^L$).

If $V$ depends on only one coordinate, let $a$ be the base of the other. For each positive $k$ the former coordinate has at most $q$ choices. For odd $p$ and $k\le e_a$, there are at most $\min(M,qe_a)$ choices in total for the former coordinate and at most $M/h_a+1$ choices for the latter per former, costing at most $(q+1)M$. At $p=2$ simply charge $3qM$. For $k=e_a+j$, $1\le j\le L$, sum $q(M/(h_a p^j)+1)$. For all higher levels there is at most one latter coordinate per former. With level zero this is at most $10qM$.

Now suppose that $V$ depends on both coordinates. Put $E=\max(e_3,e_5)$ and vary the coordinate for a base $a$ attaining $E$, fixing the other coordinate. Discard at most $q$ lines where $V$ becomes constant in the varying coordinate. For odd $p$ all hits with $k>0$ on each remaining line are in one class modulo $h_a$ in that coordinate, hence **their levels are also in one class modulo** $h_a$. Thus $1\le k\le4E$ costs at most $4q$ per line. At $p=2$ use $12q$ instead. Levels above $E+L$ together cost at most one per line. Including zero and discarded lines this costs at most $15qM$. It remains to treat
$$
4E< k\le E+L. \tag{2}
$$

### Nonlinear components of the level curves

For each such $k$ the nonlinear irreducible components of $V-k=0$ contain at most $60q^2 M^{2/3}$ grid points in total. We give the details.

Two coprime complex plane polynomials of degrees at most $r$ have at most $2r^2$ common affine points. In generic linear coordinates the leading coefficients in the second variable are constants and the Sylvester determinant is nonzero by coprimality (over the rational function field a kernel would give a relation of degrees smaller than the opposite degrees). Its degree in the first variable is at most $2r^2$ by the determinant expansion. This first proves finiteness, then a second generic projection separating the points proves the bound.

Take one complex irreducible component of degree $r\ge2$ with equation $g=0$. If $g$ is not proportional to its conjugate, use the intersection bound with its conjugate. Otherwise scale to real coefficients and partition the square into boxes of side at most $J=\lceil M^{1/3}\rceil$ with cuts at half integers. At most $8r(M/J+2)$ boxes meet the curve on their boundaries, by intersecting the grid lines. Each other occupied box contains an extremum of the first coordinate of the real curve inside it, thus a common zero of $g$ and its derivative in the second variable, by the implicit function theorem. There are at most $2r^2$ of these. The derivative is nonzero since a univariate polynomial of degree at least two is reducible over $\mathbb C$.

In each occupied box keep one grid point on the curve. Every extra point gives a nonzero integral translation from the retained point of sup norm less than $J$. Each translation accounts for at most $2r^2$ points by the intersection bound with the translate. Proportionality to the translate would force the curve to contain the full line through a point in the translation direction, by iteration and polynomiality. There are fewer than $4J^2$ translations. Summing the three bounds gives at most $60r^2 M^{2/3}$ points. Sum over components using $\sum r^2\le q^2$, then over (2) using $L\le2M^{1/3}$. This costs at most $120q^2M$.

### Lines and the possible long lifting depth of a ratio

Each level has at most $q$ lines. Lines containing at most one grid point cost at most $qL$. If only one level has lines left, charge $qM$. Otherwise **all remaining lines are parallel**, as lines from different levels cannot intersect. Horizontal or vertical lines of constancy of $V$ cost at most $qM$ in total by taking a nonzero coefficient of a positive power in the varying coordinate and counting its roots in the fixed coordinate. Here all these lines have one direction.

Take the remaining primitive direction $(u,v)$ with $uv\ne0$ and $H_0=\max(|u|,|v|)$. On each line the integral parameter $t$ ranges over an interval of span at most $M/H_0$ and the residual is
$$
g(t)=n-U a^t-W b^t,\qquad a=3^u,\quad b=5^v
$$
where $U,W$ are the powers at an integral point and are $p$-units. Negative components of the direction are allowed. Use the rational valuation and set
$$
A=v_p(a^s-1),\quad B=v_p(b^s-1),\quad D=v_p(a^s-b^s),\qquad T=A+B+D.
$$
By lifting, $A,B\le E+\log_p H_0$. The ratio $a/b$ is never a root of unity.

First count (2) up to $T$.

* At $p=2$, clearing denominators gives $D\le 2H_0\log_2 15<8H_0$, hence $T\le2E+10H_0$. At odd $p$ with $D\le\max(A,B)$ one has $T\le3E+3\log_p H_0$. In either case at most $10H_0$ levels remain above $4E$. Sum $q(M/H_0+1)$ over these levels, using also their number $\le L\le M$, for at most $11qM$.
* Suppose $p$ is odd and $D>\max(A,B)$. If $p\mid n$, reducing $g(t)$ modulo $p$ fixes $t$ in at most one class modulo $h=\operatorname{ord}_p(a/b)$. Also $D=v_p((a/b)^h-1)\le H_0 h\log_p 15<2H_0 h$ by clearing denominators. Since $T<3D$, summing $q(M/(H_0 h)+1)$ costs at most $7qM$.
* In the same large-$D$ case with $p\nmid n$, the levels up to $B$ above $4E$ cost at most $2qM$. For $k>B$, compare two hits separated by $\delta>0$ divisible by $s$. In
  $$
  g(t+\delta)-b^\delta g(t)=n(1-b^\delta)-U a^t(a^\delta-b^\delta)
  $$
  the two right-hand terms have distinct valuations $B+v_p(\delta)$ and $D+v_p(\delta)$. Hence $\delta$ is divisible by $s p^{k-B}$. Summing over the $s$ classes gives at most $M/(H_0 p^{k-B})+s$ hits per line. The geometric series and $sL\le2M$ add at most $3qM$.

### The remaining levels $k>T$

Three hits in one class modulo $s$, with parameter differences $si,sj$ from the first ($0<i<j$), imply
$$
p^k\mid (x^i-1)(y^j-1)-(x^j-1)(y^i-1),\qquad x=a^s,\quad y=b^s
$$
in the ring of rationals with denominator prime to $p$. Indeed the two difference equations annihilate a vector of two units modulo $p^k$. The determinant has exact valuation
$$
T+v_p(ij(j-i))-v_p(2). \tag{3}
$$
For clarity, expand in $X=x-1,\ Y=y-1$. Group terms of exponents $l<r$, $l\ge1$, using $X^lY^r-X^rY^l$. The coefficient times $l!r!$ is an integer polynomial in $i,j$ divisible by $ij(j-i)$, by the falling factorial formula. Divide the expansion by $XY(Y-X)ij(j-i)$. The $(1,2)$ term is $1/2$. Every other term has valuation at least
$$
(l+r-3)\min(A,B)-v_p(l!r!).
$$
For odd $p\ge7$ this is positive by $v_p(l!r!)\le(l+r-2)/(p-1)$ and $l+r\ge4$. For $p=2$ it is positive by $\min(A,B)\ge3$ and $v_2(l!r!)\le l+r-2$. The factorial bounds follow by summing the counts of multiples of prime powers, or expanding the argument in base $p$. This proves (3).

Thus one of $i,j,j-i$ is divisible by $p^w$ where $w=\lceil(k-T)/3\rceil$. In each class modulo $s$ the hits occupy at most two classes modulo $sp^w$, since any three different ones would contradict this conclusion. This gives at most $2M/(H_0p^w)+2s$ hits per line. Summing costs at most
$$
q\left(6M/(H_0(p-1))+2sL\right)\le10qM.
$$
Together the bounds are less than $256q^2 M$. This proves the theorem, including the cases of parameters and primes changing with the target.

## 5. Physical heights and sharpness

For the mixed panel choose the parity of $d$ so that $5^d\not\equiv n\bmod3$. Choose the parity of $c$ to give $R\equiv1\bmod4$ for odd $n$, or $R\equiv0\bmod4$ for even $n$. Of the two choices of $c\bmod4$ with this parity at most one has $3^c\equiv n\bmod5$. Keep the other and fix a lift modulo 8. Among the four lifts of $d$ modulo 8 of the chosen parity, $5^d\bmod32$ runs through all four numbers with its given residue modulo 8, since $25$ has order four modulo 32 and is $1\bmod8$. For even $n$ choose the lift giving $R\equiv4$ or $8\bmod32$ according as $R\equiv4$ or $0\bmod8$. For odd $n$ any lift works. Since $3^8\equiv5^8\equiv1\bmod32$, this proves the panel assertion on one pair of classes modulo 8. The panel does not assert that any of its residuals is a sum of two squares.

The linear size of a score is possible even for exact odd witnesses on such a panel. Take $n=309+588z$ with $z\ge0$ and pair $7^c,7^{-c}R$. On $c=1$, $d\equiv1\bmod168$ in the mixed square one has $R\equiv7\bmod49$ since $5^{42}\equiv1\bmod49$. The panel $c\equiv d\equiv1\bmod8$ has the properties above ($3\mid n$, $n\equiv1\bmod4$). Thus one pair scores at least $m/168-O(1)$ exact hits there.

For the full square the iterated logarithm really occurs. Put
$$
d_1=1,\quad d_{j+1}=d_j+2\cdot3^{d_j-1},\qquad
D=d_r,\quad n=5^D+3^D+3^{4D}.
$$
All $d_j$ are odd. For $j<r$, $v_3(D-d_j)=d_j-1$ by the unique lowest term. Hence $v_3(5^D-5^{d_j})=d_j$ by lifting from $5^2$. For **every** $D<c<4D$ and $1\le j\le r$, $R(c,d_j)>0$ and
$$
v_3(R(c,d_j))=d_j,
$$
including $j=r$ by the term $3^D$. Thus the one pair $3^d,3^{-d}R$ has at least $r(3D-1)$ hits with exact odd valuations. Even a cofactor test modulo 3 succeeds. The full legal menu is contained in $0\le c,d<M$ with $M=4D+1$, since $n<3^{4D+1}$. We have $d_{j+1}\le2^{2d_j}\le2^{2^{d_j}}$ and $4D+1\le2^{2^{2^D}}$, so $\ell(M)\le 2r+1$. This matches the order of the theorem. At the *same* $n$ the cell $(D,D)$ has $R=3^{4D}$, an explicit square.

## 6. Constant factors that supply an inert witness

If a formula is allowed to use a constant factor, a bare hit count can be meaningless (take $2,R/2$ at even $n$). Here allow up to $J$ additional pairs with a designated constant integer factor of absolute value $K\ge2$. Credit a hit to such a pair only if some inert prime dividing $K$ has **odd valuation in the whole residual**. This permits a varying choice of the prime and shared factors. No bound on the size of $K$ is assumed.

Define $B_0=8$ and $B_{j+1}=B_j\,5^{48J B_j^2}$ for $0\le j<J$. If $m\ge2B_J$, a full cover in this enlarged model implies at least one of the following:

* Some designated constant has an inert prime divisor $3<p\le B_J$ with $3^{p-1}\equiv5^{p-1}\equiv1\bmod p^2$.
* The nonconstant pairs satisfy $\sum_i C_i+J\ge m/(8B_J^2)$.

Here is the proof. Start with the two residue classes of Section 5 of common modulus 8. Given any finite set of inert primes $p>3$ failing the simultaneous congruences, we can preserve the panel and arrange valuation zero or exactly two at each prime. Process them in increasing order. Enlarge the current modulus $W$ to $w=\operatorname{lcm}(W,p-1)$ and take any lift of both classes. Then $p\nmid w$ since all previous primes are smaller. If $p\mid R$, one base $a$ has $v_p(a^w-1)=1$. Vary its exponent by $w t$. The powers $(a^w)^t$ run through all residues $1\bmod p$ modulo $p^3$ since the order is $p^2$. This lets us set $R\equiv p^2\bmod p^3$. In either case fix the resulting classes modulo $w p^2$. This operation multiplies the modulus by at most $p^3$. Prime 3 is already excluded.

For $J>0$ sort the designated constants by increasing absolute value. After a prefix of $j$ constants put
$$
W_j=8\prod_{p}(p-1)p^2
$$
over the distinct inert primes $p>3$ dividing that prefix. Rebuild the classes in increasing **prime** order for the chosen prefix, so their modulus divides $W_j$. Start with $W_0=8$. Stop if the next $K$ has $\log_5 K\ge16J W_j^2$, or if exhausted. Otherwise include it and continue. Inductively $W_{j+1}\le W_jK^3\le B_{j+1}$ and every included $K$ is at most $B_J$. In the absence of the first alternative the prefix is therefore neutralized on at least $m^2/(4W_j^2)$ cells.

For any remaining $K$, either its part prime to 3 or its part prime to 5 is at least $\sqrt K$ since the product of those two parts is at least $K$. Use that part $Q$ and its corresponding base $a$. For fixed opposite exponent, $K\mid R$ forces one class modulo the order of $a$ modulo $Q$, which exceeds $\log_5 Q$ by size. Thus the entire tail costs at most $Jm+m^2/(8W_j^2)$ cells, even before restriction to the panel. Indeed each remaining constant costs at most $m(1+2m/\log_5 K)$ cells. The variable pairs cost at most $m\sum C_i$. Subtracting proves the claim. For $J=0$ it follows at once from the panel count.

The first alternative is only a necessary escape when the second fails. A simultaneous congruence by itself supplies no cover. The thresholds in this extension are large and do not rely on a census of primes.

## 7. Fractional and real polynomial phases

The panel bound extends to exponential polynomials written in residue-class coordinates. More generally, take sums $P_i\exp(U_i)$ with **arbitrary real polynomial phases** of degree at most $q$. Keep the same $Z$ and the requirement that both factors be nonconstant. The following are upper bounds on a square of side $M$ restricted to $\gcd(R,15)=1$.

| Allowed phases | Hits of one pair |
| --- | --- |
| $U_i=\sum_p Q_{ip}\log p$ with $\Delta Q_{ip}\in\mathbb Z[c,d]$, common integer $\Delta\ge1$ | $(2Z+256\Delta q^2)M$ |
| Arbitrary affine $U_i$ | $(2Z+8+14\sum_{j=1}^M 1/j)M$ |
| Arbitrary $U_i$ of degree at most $q$ | $2ZM+(2q+4)M^{3/2}$ |

Thus bounded-format pairs in the last row still require a list of size $\Omega(\sqrt{\log n})$ for a full cover. In the affine row the lower bound is $\Omega(\log n/\log\log n)$. No constraint on denominators is used in either of these two rows.

**Proof.** Section 2 still treats nonidentities. For identities, take the finite rational span of all phases modulo constants including $c\log 3,d\log 5$. Start a basis with these two and divide all basis elements by a common positive integer $D$ clearing the denominators of the coordinates of the original phases. Represent the exponentials of the divided basis elements by Laurent variables. The resulting Laurent model is injective by the same restriction argument. The residual becomes $n-X^D-Y^D$. It is irreducible by Eisenstein in $Y$ at $X-n^{1/D}$, since the root of $n-X^D$ there is simple. Equivalently, in a monic factorization both positive-degree factors would reduce to powers of $Y$ modulo that linear prime, contradicting the simple factor of the constant term. Use the polynomial ring over the real numbers with the other indeterminates adjoined, then invert the Laurent variables, none of which divides this irreducible element. So a factor $F=A\exp(U)$ is a nonconstant unit.

For the first row one may instead use the prime and monomial model of Section 2 with variables for $1/\Delta$ times the original basis phases. Here $D=\Delta$. At a hit, $F^\Delta$ is an integer, so $A^\Delta$ is rational. Choose a prime occurring with nonconstant exponent. Then $\Delta V$ is an integer-coefficient polynomial where $V$ is the valuation of $F$ on hits, obtained by dividing the valuation polynomial of $F^\Delta$ by $\Delta$. For $p=3,5$ the panel forces $V=0$, costing at most $qM$. For other primes the only change in Section 4 is that the small positive levels on a line for odd $p$ lie in one class modulo $h_a/\gcd(h_a,\Delta)$, hence there are at most $4\Delta$ such levels. This proves the first bound.

For the other rows, if the hit set lies on a nonzero polynomial of degree at most $q$, charge $qM$. Otherwise evaluation there has full rank on polynomials of degree at most $q$. Choose a square invertible evaluation matrix on a subset of hits in the monomial basis. Its inverse is rational. Interpolate $\log|F|$ from these values. Each input is a finite sum $\sum_p v_p(F)\log p$, so the result has the form $\sum_p V_p(c,d)\log p$ with rational-coefficient polynomials of degree at most $q$. It equals the actual polynomial $\log |A|+U$ identically. At every other hit the evaluated $V_p$ are rational, so rational linear independence of logarithms of distinct primes gives $V_p=v_p(F)$ there too. Some $V_p$ is nonconstant because $U$ is nonconstant. If $p=3,5$ use level zero as above. Otherwise we have (1) with a rational-coefficient polynomial.

For $K=\lceil\sqrt M\rceil$, levels $0\le k<K$ cost at most $KqM$. At larger levels any two hits at fixed $d$ with distinct $c$ give $p^K\mid 3^{|\Delta c|}-1$, so $|\Delta c|>K/3$. This costs at most $M(1+3M/K)$, proving the last row.

For affine $V_p$, levels $k\ge M$ similarly cost at most $4M$, and zero costs $M$. For each $1\le k<M$ the hits lie on a line. If it is axis-parallel the same spacing argument gives at most $1+3M/k$ hits, using the varying base. Otherwise take three hits in order along the line and let $w$ be their largest coordinate span. The determinant with rows $(1,3^{c_i},5^{d_i})$ is divisible by $p^k$ by the residual column operation. Dividing out the minimum powers of 3 and 5 preserves this divisibility. The determinant is nonzero since the three real exponential rates along the line are distinct by multiplicative independence of 3 and 5 (use an integral direction and Rolle's theorem twice). Its reduced absolute value is at most $6\cdot15^w$, giving $k\le7w$. Order all hits by a coordinate of largest total span, so the same coordinate measures the span on every subinterval. Each consecutive triple spans at least $k/7$, and these spans sum to at most $2M$. Thus each level costs at most $2+14M/k$. Summation proves the middle bound.

## 8. Exact replay and boundary of the result

Run the following block with Python 3.9 or later, assertions enabled. The checks concern the specific identities, a complete residue calculation modulo 480 and the constructed rows. None is a search for exceptional targets. The uniform bounds are proved above.

```python
from fractions import Fraction as F
from math import lcm

def val(x, p):
    def integer_part(a):
        assert a
        e = 0
        while a % p == 0:
            a //= p
            e += 1
        return e
    return integer_part(x.numerator) - integer_part(x.denominator)

# Equation (3), including a negative direction, a deep ratio and p = 2.
for p, u, v, i, j in [(2, -2, 3, 4, 12), (7, 1, -1, 7, 21),
                       (7, 1, 22, 1, 8), (11, 5, 1, 11, 12)]:
    s = 2 if p == 2 else p-1
    x, y = F(3)**(s*u), F(5)**(s*v)
    det = (x**i-1)*(y**j-1) - (x**j-1)*(y**i-1)
    a, b, d = (val(z, p) for z in [x-1, y-1, x-y])
    observed = val(det, p)
    assert observed == a+b+d+val(i*j*(j-i), p)-val(2, p)
    print("det", p, a, b, d, observed)

# All possible local target residues for the mod-8 panel argument.
for n in range(lcm(32, 3, 5)):
    def good(c, d):
        r = n - 3**c - 5**d
        return r % 3 and r % 5 and (r % 4 == 1 or r % 32 in (4, 8))
    assert any(good(c, d) for c in range(1, 9) for d in range(1, 9))
print("local residues", 480)

ds = [1]
for _ in range(2):
    ds.append(ds[-1] + 2*3**(ds[-1]-1))
D = ds[-1]
n = 5**D + 3**D + 3**(4*D)
for d in ds:
    for c in range(D+1, 4*D):
        r = n - 3**c - 5**d
        assert r > 0 and val(r, 3) == d and d % 2
assert n - 3**D - 5**D == (3**(2*D))**2
print("rows", ds, "hits", len(ds)*(3*D-1), "square root", 3**(2*D))

# Exact depth one and the lift to depth two at a single legal height.
w = lcm(8, 6)
W = w*49
n = 309 + 588*5**(2*W)
assert (n-3-5) % 49 == 7
ts = [t for t in range(49) if (n-3**(1+w*t)-5) % 343 == 49]
assert len(ts) == 1
for c in (1+w*ts[0], 1+w*ts[0]+W):
    for d in (1, 1+W):
        r = n - 3**c - 5**d
        assert r > 0 and val(r, 7) == 2
print("lift", w, W, ts)
```

Expected output (determinant columns give $p,A,B,D$ and the observed valuation):

```text
det 2 4 3 3 16
det 7 1 1 1 6
det 7 1 1 3 6
det 11 2 1 1 5
local residues 480
rows [1, 3, 21] hits 186 square root 109418989131512359209
lift 24 1176 [32]
```

This obstruction concerns explicit bivariate exponential-polynomial factors. It leaves open more general rational-function divisions, unrestricted assignments of primes to cells, and decisions made from the cofactor after stripping a constant with no inert witness in it. It also permits sufficiently large lists. A point missed by all these formulas may still have an odd inert valuation. To conclude at a prescribed $n$ one still needs a zero residual or a positive residual with **all** inert valuations even, or else a target with zero excluded and an exact odd inert witness on **every** positive legal cell.
