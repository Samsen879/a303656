# Recover native D=13 allocation before dividing the cofactor product

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This uses an exact gcd of a literal limb, quite different from assuming its modular two-product projection determines the marked row. The older #2440 projection remains correct. This adds no witness and does not compare runtime. Run `python3 -I -B replay.py` for the two exact interval masks, native positive summaries, and the same-ternary-choice rejection.

A single gcd with the native stock recovers the nonternary part of the allocation from either exact limb. The resulting joint mask rejected **all 32 candidates** in the previous off-center union before any division of the cofactor product. The replay used 23 negative-sign and 9 positive-sign gcd probes. That is a division-count improvement. Runtime was outside the comparison.

### Safe joint mask

Write $as=A,\ dt=S,\ a=13\alpha$, with $K=22610$, $A'=A/13$, $J=A'/3^K$, and $X=169ad,\ Y=st$. The original orientation gives $s\equiv8t\pmod{13}$. Since $S$ is a 13-unit and $v_{13}(A)=1$, this gives the exact factor of 13 in $a$.

The identities $S-A=3^K$ and $v_3(A)=v_3(S)=K$ give $\gcd(A,S)=3^K$. Consequently the nonternary part $h$ of $\alpha$ is
$
h=\gcd(X,J)\quad\text{from }X,\qquad
h=J/\gcd(Y,J)\quad\text{from }Y.
$
Every prime power of $J$ is allocated between $\alpha$ and $s$, and none can occur in $d$ or $t$. For the modular mask, the quotient on the $Y$ side is evaluated by a unit inverse.

Set $\sigma=v_3(ad)$. The head $U\equiv2\pmod3$ forces exactly one 3-unit among $a,d,s,t$. Thus the exponent $e=v_3(a)$ lies in $\{0,\sigma\}$ for $\sigma<K$, or $\{\sigma-K,K\}$ for $\sigma>K$. For each choice, set $\alpha=h3^e$ and $w=\alpha d$. Read $w$ as $X/2197$, or as $A'S/Y$ modulo the testing modulus. The **same** $e$ must pass:

- The original orientation condition $A'w\equiv8S\alpha^2\pmod{13}$.
- The exact 29 and 53 rows, computed from $a=13\alpha,\ d=w/\alpha,\ s=A'/\alpha,\ t=S/d$ and the trace $26U=169(a^2+d^2)+s^2+t^2$.

This is a necessary predivision test on any interval union for the fixed native stock. It uses exact limbs, so the previous periodic rank still bounds the number of gcd probes. The replay certifies the reduced signed ranks separately and preserves the original divisibility, height, orientation, Gaussian outputs, heads, all 49 marked cells, and all 42 inert checks at every surviving leaf.

### Native controls

| Tag | Result from either limb |
|---|---|
| `1694572635` | Retains $e=0$ and passes the full leaf |
| `337744603` | Both choices pass orientation. Only $e=22610$ passes the squared rows and the full leaf |
| `358215835` | The sole oriented choice passes the base 29 pattern and exact 53 row. Its sixth 29 cell has valuation 2, so the joint mask rejects it before division |

A separate CRT-local control makes the orientation and squared-row tests succeed on **different** exponents. The joint mask rejects it. This certifies the dependence of the two tests on the same allocation.


Dependencies: #1912, #2339, #2432, #2440.
