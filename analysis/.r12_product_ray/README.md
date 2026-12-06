# Split coprime product orientations into independent integral ray tests

### Exact product criterion

Write $N_A=A$, $N_B=B$, $D_A=555$, $D_B=21$, $T_A=u$, and $T_B=5u$, so $N_i=H^2-4D_iT_i^2$. Since $5A-B=4$ and both factors are odd, $\gcd(A,B)=1$. Every square removal $g^2\mid AB$ therefore decomposes uniquely as
$
g=g_Ag_B,\qquad g_A=\gcd(g,A),\quad g_B=\gcd(g,B),\qquad
Q_i=N_i/g_i^2.
$

A product root $r^2\equiv-1\bmod Q_AQ_B$ supplies row roots
$
r_i\equiv r\,H/(2T_i)\pmod{Q_i},\qquad r_i^2\equiv-D_i\pmod{Q_i}.
$
The denominators are units on the frozen progression. In the respective maximal orders set $I_i=(Q_i,\sqrt{-D_i}-r_i)$. The exact test is
$
[(g_A)I_A]=1\text{ in the accepted $555$-row ray quotient},\qquad
[(g_B)I_B]=1\text{ in the $21$-row ray group}.
$
The first quotient allows the two generator residues $1,1+2\sqrt{-555}$ modulo $4\sqrt{-555}\mathcal O_A$. The second requires $1$ modulo $2\sqrt{-21}\mathcal O_B$.

Indeed, for each integral conic solution, divide $X_i+2J_i\sqrt{-D_i}$ by its coordinate gcd $g_i$. Its primitive coordinates give a root of $-D_i$ modulo $Q_i$. Dividing that root by $H/(2T_i)$ and applying CRT recovers the product root. Conversely, the two accepted ideals give the two integral generators and hence the conic coordinates. Given a product block $b$, split it by $\gcd(b,Q_A)$ and $\gcd(b,Q_B)$ before choosing signs. This is exact and requires no factorization. It makes the supplied orientation space a Cartesian product of the two row spaces.

### Literal compatibility and two restricted failures

At the stated index take $g_A=79$ and $g_B=10374487$. Here are simultaneous normalized solutions of $x_i^2+4D_i j_i^2=Q_i\bmod q$.

| $q$ | $(Q_A,Q_B)\bmod q$ | $(x_A,j_A)$ | $(x_B,j_B)$ |
|---:|---:|---:|---:|
| $7$ | $(2,4)$ | $(4,0)$ | $(2,0)$ |
| $79$ | $(49,33)$ | $(7,0)$ | $(31,2)$ |
| $10374487$ | $(9178620,9574514)$ | $(7235209,1)$ | $(4552720,2)$ |

Every displayed real coordinate is a unit, so the solutions lift by Hensel. At the other modulus primes $2,3,5,37$, one may take $j_i=0$. The residuals are $g_i^{-2}$ modulo the odd primes, and are $1\bmod8$ at $2$. The square roots can be chosen to meet the respective real rays. These simultaneous lifts glue to every finite precision at the stated places.

The two failures are exact:

- **Shared scale.** Multiplying both residual row generators by $g_Ag_B$ gives norm residues $289\bmod2220$ and $25\bmod84$. An accepted full row generator requires norm $1$ in each modulus.
- **Shared normalized real coordinate.** The bare ray residues $829\bmod1110$ and $37\bmod42$ agree modulo $6$. But modulo $7$, the $21$-row ray forces $x_B=2$, while the $555$ equation allows only $x_A\in\{0,\pm1,\pm3\}$. Thus $x_A=\pm x_B\bmod7$ is impossible.

A separate literal control identifies what a common real field can lose. At $k=47$, $v_{10374487}(B)=1$. At this prime, $21$ is square and $555$ is nonsquare. The common field $\mathbb Q(\sqrt{555},\sqrt{21})$ has residue degree two there, so $-1$ becomes square and a local sum-of-two-squares test on the product of the real conjugate factors loses the $B$ obstruction. This is a local failure of that test as a descent certificate.


The criterion tests the pair of integral conics, not the extra sum-of-two-squares requirements on S for a full back-lift. The former literal trial k=14809874775616 is already excluded for offset 9 by the independent valuation-one evidence in [#379](https://github.com/Samsen879/a303656/pull/379). Its local checks here are only contrasting controls: they show why these selected local tests do not detect that obstruction. Run `python3 -B replay.py`.
