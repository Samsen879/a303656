# Exact modular order indicators for depth-capped H91 support

Extends #2583. The exact word-order circuit is conditional on a supplied modulus lying in a literal depth-capped slice. It does not construct such a modulus. Two actual native signed-depth controls exercise the arithmetic without assuming the literal support has been recovered.

### Exact modular split

Take $M$ dividing one of the three literal capped slices, after the prior full-block filter. For $q\mid d$, set
$
c_q=\gcd(M,J(d/q)),\qquad
e_q=\frac{M}{c_q}\left(\frac{M}{c_q}\right)^{-1}\pmod{c_q},
$
viewing $e_q$ as a CRT idempotent modulo $M$, with value zero when $c_q=1$. The assigned-trace and sign argument makes $c_q$ a unitary divisor. At each full local prime power, $e_q=1$ exactly when $q$ is absent from the actual reduced order $r$. The swapped trace contributes no depth.

One balanced Dickson tree supplies all deletion reads modulo $M$ in $O(\log d\log\omega(d))$ modular ring operations. The local integer values are then
$
r=\prod_q(q+(1-q)e_q),\qquad
\varphi(r)=\prod_q(q-1+(2-q)e_q),\qquad
\omega(r)=\sum_q(1-e_q).
$
Binary multiplication and comparison on the idempotents select entire order or Euler intervals in $O((\log d)^2)$ modular operations. If the final predicate bit is $b$, $\gcd(M,1-b)$ retains exactly the local prime powers satisfying the predicate.



For interval and comparison queries, use Boolean arithmetic in the CRT idempotents: multiplication is AND, $1-e$ is NOT, and $a+b-ab$ is OR. Lift the binary expansions of each known prime into those bits, then use ripple addition and multiplication by known constants. In a local component each computed bit is an exact 0 or 1, not the reduction of an out-of-range representative.

Replay: `python3 -I -B native.py --emit | python3 -I -B check.py`. The compact test verifies the literal signed cap at the two native folded controls, the assigned rather than swapped comparisons, and the actual order, Euler value and number of active primes.
