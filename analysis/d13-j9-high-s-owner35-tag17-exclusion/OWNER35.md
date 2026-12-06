# Original fixed-$U$, $j=9$, high-$s$ owner 35, tag 17

For the original receiver with $U$ tag 1694572635 and $F=qp_3$, this
calculation excludes the high-$s$ one-prime case with prime owner 35
and signed tag $e\bmod96=17$. It uses the inherited prime floor and
pure-$F$ exclusion. The other eleven owner/sign sectors have an
exhaustive inventory of projected lanes here. Their stock products
are outside this check.

## From the original equations to an exhaustive inventory

Put $s=\gcd(e,P)$, $E=Fs$, $C=f_{28}p_2$ and let $R_i$ be the
six reduced residual blocks. The original one-prime reduction gives
$e=Ep$, $p\mid R_i$ prime, and $k=(P/s)(R/p)C$, where $R$ is the
product of those blocks. The source floor is $B=296728550909$.
Keep the raw known-divisor range
$1588372<s\le471315330545295571$. The two square equations are

$$
T=gk-13He>0,\qquad
L^2=\sigma-T^2,\qquad M^2=L^2+52A ,
$$

with original signs, $L<0$, and $v_3(L)=9$. Here $H=f_{34}f_{36}$,
$g=3^{22610}$, and the checker reconstructs $A,\sigma,N$ from the
pinned source. It reconstructs the true inclusive $k$-cut
$[K_L,K_U]$ and verifies $[E_L,E_U]=[\lceil N/K_U\rceil,
\lfloor N/K_L\rfloor]$ matches the pinned $e$-cut. For exact
$ek=N$ and positive $e,k$, these are equivalent. Thus the lane
for $s$ clips $p$ to
$[\max(B,\lceil E_L/E\rceil),\lfloor E_U/E\rfloor]$, with
upper endpoint strictly below $B^2$.

### Exhaustion of the known divisors

The checker reconstructs the 33 distinct prime bases of $P$ and
their exact exponents (17 has exponent two and the rest exponent one).
It verifies the original explicit Pocklington rows by modular
exponentiation and trial-divides the small leaves and five extra
bases. In each Pocklington row the certified product $D$ divides
$n-1$ and $D^2>n$. Each listed prime $q$ must divide the order of
2 modulo any prime divisor of $n$, since the gcd check forbids
that order from dividing $(n-1)/q$. Therefore $D$ divides that
order, and a prime divisor of $n$ exceeds $\sqrt n$. This rules
out a composite $n$. No archive code is executed.

Split the prime-power packets into two disjoint sets. Unique
factorization gives exactly one pair $(a,b)$ with $s=ab$.
Each half lists all its products at most $W=471315330545295571$.
Discarding a partial product above $W$ is safe since all later
multipliers are positive integers. In the sorted right list, for
each $a$, take exactly the half-open array slice from lower bound
$\lceil1588373/a\rceil$ through upper bound $\lfloor W/a\rfloor$,
both inclusive as values. This proves no missing or duplicate
divisors. A separate unsplit traversal must give the identical
sorted list. It has 3,260 values.

### Exhaustion of the lane addresses

Let $Q=32\cdot3^{19}$ and let $r_t$ join the original signed
residue modulo 32 with its $j=9$ residue modulo $3^{19}$.
A true candidate has unit $E$ modulo $Q$ and
$p\equiv E^{-1}r_t\pmod Q$. The source block order $O_i$ forces
$p\equiv1\pmod{O_i}$. The checker verifies each exact reduced
stock divides $\Phi_{O_i}(3)$ and is coprime to $O_i$, which
gives exact order for its prime divisors. The two CRT classes
intersect exactly when their difference is divisible by
$\gcd(Q,O_i)$. After division by this gcd the inverse gives
one class of step $\operatorname{lcm}(Q,O_i)$. Its first
address is the least class member at least the clipped lower
endpoint. Its count is one plus the floor of the difference from
that first address to the upper endpoint divided by the step.
A lane is omitted if the first address exceeds the upper bound.
This proves exhaustiveness at both inclusive endpoints. The
replay emits all twelve counts and their canonical lane digest.
Use the optional --emit-lanes flag to print the 188 selected lanes.

## Exact stock exclusion for owner 35, tag 17

For any selector prime $\ell<B$, an actual $p$ in the lane is a
unit modulo $\ell$. If $a=v_\ell(E)$, the **exact** quotient implies

$$
 k\equiv (N/\ell^a)\big((E/\ell^a)p\big)^{-1} \pmod\ell .
$$

The checker reads both original radicands modulo $\ell$ from this
trace and keeps zero as a square residue. This handles $s$ with a
nonunit 17 mark by cancelling before inversion. It preserves
every possible exact integer-square witness. The order 46,512
fixes $p\equiv1$ modulo 17 and 19. For every additional selector,
$p=\text{first}+\text{step}\cdot j$ gives an exact periodic mask
in $j$. The wheel combines three masks by pairwise-coprime CRT
and the other masks test each resulting index. The final period
is clipped to $0\le j<\text{count}$. Cold replay uses a second,
disjoint choice of wheel primes and requires identical indices
lane by lane.

The 188 raw lanes contain 194,079,653 addresses. Exactly 2,765
pass these necessary local tests. The product of their literal
$p$ values is a unit modulo the authenticated 21,879-bit
$R_{35}$. Direct integer multiplication agrees with the rolling
modular fold. Any true $p\mid R_{35}$ would also divide the
product, contradicting gcd 1. This excludes the named sector
before an exact integer-square witness can occur. Both original
square equations remain required in the other sectors.

The native allocation control $s=1893137=17\cdot193\cdot577$
is an exact divisor of $P$ and tests the depth-one cancellation
at 17. Its projected address $p=72319608570252922892929$ meets
the signed, height, order and local square constraints. The
opposite sign and exact stock membership both fail. The
separate archived exact tag-17 divisor
$e=6065816916062199861209125813070686788456503315399162885777$
has exact $ek=N$ and the $j=2$ residue. The checker reads the
two original integers and rejects both as nonsquares.

The sector result depends on the original witness-to-quotient
and stock interpretation, the inherited prime floor and the
pure-$F$ exclusion. The bounded enumeration, local filters and
selected stock fold are rechecked with exact Python integers.
The calculation makes no assertion about all high-$s$ candidates
or all of $j=9$. See the [caps and known-stock source](https://github.com/Samsen879/a303656/pull/2691)
and the [pinned height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Cold replay

Use Python 3.9 or newer and standard-library modules only. In an
empty directory apply the exact dependency file and this patch.
The dependency patch has SHA-256
9546e2043f65d287cdefbb1cccf565218ee9fb8d6d1b60812ed64d3b9ccb3295.
The caps archive and handoff bytes are pinned in the code.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply /path/to/D13-high-s-owner35-tag17.patch
bash replay-owner35.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
