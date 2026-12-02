# Exact Chebyshev action on an H91 clock and a real countermodel to a truncated sieve

Extends #2573. The Jacobi relationship and conditional fractions use the genuine 15552907 component. They are not claims for the unresolved complementary cofactor or for all surviving exponents.

**$t=4491$ passes both exact $K$-Jacobi tests, the five-prime screen, and the old five Jacobi gates.** It retains the original true square at $41$. The original quartic is nevertheless a nonsquare at $3803$. Thus the combined gates admit actual exponent classes, and a universal exclusion using only those gates is false.

### Exact Chebyshev action on the known prime clock

Write $K=3pc$, where $p=15552907$ and $\gcd(c,3p)=1$. The two signs at $3$ are constantly $+1$. Set
$
W_t=\frac{(x+y\sqrt{10})^2}{31^{20}}=W_0H^t,\qquad
H=(3+\sqrt{10})^{2L},\qquad h(z)=16z^4-20z^2+5.
$
The first coordinate of $W_t$ is the original $z_t$. Modulo $p$, $H$ has exact order $o=2592151=19\cdot136429$, $W_0^o$ has order $3$, and $H^{333444}=W_0^{-6}$. Consequently $W\mapsto W^{-5}$ permutes the actual orbit by
$
\phi(t)=333444-5t\pmod o,\qquad z_{\phi(t)}=z_t h(z_t).
$
Thus the sign of $h(z_t)$ is exactly the product of the $z$-signs at $t$ and $\phi(t)$. Each cycle has an even number of negative $h$-signs. The cycle lengths, with multiplicity, are $1,18,34107$ four times, and $204642$ twelve times. This permutation is proved on the $p$ component. Its extension to $K$ requires $W_0^6\in\langle H\rangle\bmod K$ and $5$ coprime to the order of $H$, which remain unverified on $c$.

| Signs of $(z,h)$ at $p$ | All addresses | Original $F$ a nonzero square mod $p$ |
|---|---:|---:|
| $+,+$ | 649021 | 324636 |
| $+,-$ | 647630 | 324173 |
| $-,+$ | 647870 | 323892 |
| $-,-$ | 647630 | 324100 |

Fix a progression $t=t_*+vs$ on which the two Jacobi signs at $c$ are constant. The two required negative signs at $K$ prescribe the opposite pair at $p$. With $d=\gcd(v,o)$, the exact worst-case bounds for that prescribed pair **and** the true $F\bmod p$ square gate are:

| $d$ | Fraction of addresses | Fraction conditional on the $p$-square gate |
|---:|---:|---:|
| $1$ | $324636/2592151$ | $324636/1296801$ |
| $19$ | $17336/136429$ | $17226/67981$ |
| $136429$ | $11/19$ | $1$, attained |

For $d=o$, the address is fixed. These are bounds on the specified progressions. A posterior density over all old Jacobi survivors still requires their clock overlaps and sign distribution at $c$.

### The actual surviving address and its obstruction

At $t=4491$, the two signs at $(3,p,c)$ are $(+,+),(+,+),(-,-)$, giving $(-,-)$ at $K$. The five original quartic residues are $52,640,4104,2151,12522779$, all nonzero squares at the respective primes. The old five Jacobi signs are positive, and $F\equiv31\cdot41^2\pmod{41^3}$.

The paired $a+5b$ Jacobi test also passes. However, $3803\mid F(-5,1)/25$ is prime and $F\equiv2419\pmod{3803}$ is a nonsquare. This obstruction persists for $t\equiv4491\pmod{1901}$. Separately, the exact negative symbol $(F(1,1)/(a-b))=-1$ certifies an odd-valuation prime divisor of $a-b$ where $F$ is a nonsquare unit. The norm equation forces this witness to split in $\mathbf Q(\sqrt{-249})$.



Replay the included standard-library checker with `python3 -I -B check.py`. It enumerates the exact finite-order clock, gives conditional maxima for the stated divisors, and checks the same true t=4491 before and after adding the two new obstructions. The isolated rational ordinate remains open.
