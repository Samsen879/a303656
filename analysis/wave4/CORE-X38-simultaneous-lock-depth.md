# CORE-X38 — Exact finite-panel repair with simultaneous Wieferich primes

For a finite set P of primes p >= 7 with p = 3 mod 4, consider
R(i,j) = n - 9^(i+1) - 25^j. The physical exponents are c = 2(i+1)
and d = 2j. For n = 3 mod 12, R = 1 mod 4 and R = 2 mod 3.
We prove a pointwise finite-panel result on this progression. The argument
also applies to the P-screen alone for other n.

## Exact criterion and physical bound

Let A_p = ord_p(9), B_p = ord_p(25), and let U and V be the lcms of the
A_p and B_p, respectively, with an empty lcm equal to 1. Set
h_p = min(v_p(9^U - 1), v_p(25^V - 1)).
Enumerate 0 <= i0 < U and 0 <= j0 < V. A cell is forbidden at p
if the residue of R(i0,j0) modulo p^h_p is nonzero and has odd valuation.
This valuation is independent of the chosen integer representative.

A cell has an extension with even finite valuation at every p in P if
it is forbidden at none of them. Indeed, write i = i0 + U s and
j = j0 + V t. All shifts in the cell are constant mod p^h_p. If the
residual is zero mod p^h_p, pick the axis with depth exactly h_p.
With the other parameter fixed to zero locally, varying the active
parameter modulo p changes R/p^h_p by a nonzero linear coefficient
mod p. For even h_p, choose a digit giving nonzero and obtain exact
valuation h_p. For odd h_p, first choose the digit giving zero, then
vary the next digit. The difference for a change of p on the active
axis has valuation h_p+1 by the binomial expansion, so the second
digit can give exact valuation h_p+1. Parameters fixed modulo p
or p^2 preserve the respective achieved valuation. CRT on s and t
separately realizes all choices. This uses only the wild digits beyond
the tame cell, including when a panel prime divides U or V.

Let M be the product over p with R(i0,j0) = 0 mod p^h_p, with factor
p for even h_p and p^2 for odd h_p. Take 0 <= s,t < M. Then
1 <= i+1 <= UM and 0 <= j < VM, so R > 0 if
n > 9^(UM) + 25^(VM-1). In particular the same holds uniformly
using M = product(p^2 for p in P) in the bound. Conversely every
extension of a forbidden cell has its fixed odd valuation. The exact
criterion concerns positive residuals once the displayed uniform
physical bound holds.

## Pointwise escape

Only primes with h_p >= 2 can forbid a cell. If p divides n it cannot
hit even modulo p, since the two nonzero summands are squares and
-1 is a nonsquare. Otherwise the number H_p(n) of solutions of
9^(i0+1) + 25^j0 = n mod p on the A_p by B_p period torus is at most
min(A_p,B_p), since either coordinate determines the other whenever
a solution exists. Uniform sampling on the U by V torus projects
uniformly to this period torus. Thus a sufficient pointwise condition
is

    sum_{p in P, h_p >= 2, p does not divide n} H_p(n)/(A_p B_p) < 1.

The exact forbidden fractions may be used instead, and may be
smaller because of even valuations below h_p. The simpler budget
replaces H_p(n)/(A_p B_p) with 1/max(A_p,B_p).

Write alpha_p = v_p(9^A_p - 1) and beta_p = v_p(25^B_p - 1).
Then h_p = min(alpha_p + v_p(U), beta_p + v_p(V)) by the binomial
valuation formula. Consequently mixed-order contamination from
including other panel primes is explicitly accounted for. If every
ordinary (non-simultaneously-Wieferich) prime has h_p = 1, the
budget only charges simultaneous locks. A separate sufficient condition uses a two-stage repair. If all
ordinary primes exceed all simultaneous locks, repair the ordinary
primes in increasing order after the lock-only construction.
Use U,V for locks only in the first stage:
every such U,V is prime to each later prime. After each later
repair, include the two orders and the achieved wild modulus in
the steps used to preserve previous repairs. At a new largest
prime the previous steps are prime to it. First hold fixed the
current exponents modulo the new prime's orders by taking step
multiples of those orders. The resulting steps still have depth
one on at least one axis. Repair there as above. The bound for
this variant can be obtained by multiplying the lock-only exponent
bounds by the product of all later (p-1)p^2.

## A finite arithmetic certificate about the two actual bases

For a simultaneous Wieferich prime, p^2 divides both 9^A_p - 1
and 25^B_p - 1. Both orders are odd and coprime to p. In fact
max(A_p,B_p) >= 129. This follows from the following exact
certificate, which only checks bounded exponent orders. It does
not enumerate primes for Wieferich behavior.

```python
from math import gcd

orders = range(1, 128, 2)
powers9 = {a: 9**a - 1 for a in orders}
powers25 = {b: 25**b - 1 for b in orders}
reduced = set()
for a in orders:
    for b in orders:
        g = gcd(powers9[a], powers25[b])
        common = gcd(g, 30*a*b)
        while common > 1:
            g //= common
            common = gcd(g, 30*a*b)
        reduced.add(g)

assert len(reduced) == 70
for value in reduced:
    g = value
    d = 3
    while d*d <= g:
        if g % d == 0:
            g //= d
            assert g % d != 0
        d += 2
```

All remaining gcds are odd and squarefree. An inert p >= 7
with orders a,b cannot be among the stripped primes since
p does not divide 30ab. This verifies the asserted order bound.

Thus up to 128 arbitrary simultaneous locks can be escaped at the
same n, uniformly over its locked target cosets, with ordinary
primes of depth one free under the joint criterion. For a growing
version, every simultaneous lock has A_p > log(p)/log(3), since
9^A_p - 1 >= p^2. Any K such primes greater than or equal to 3^K
have total cost strictly less than one. Arbitrarily large finite
panels satisfying the stated budget are allowed, and the result
remains valid when the panel varies with n subject to the
explicit physical bound.

A303656 remains open here. The criterion leaves the problem of
coverage by the forbidden tame cells for unrestricted panels, and
positive finite-panel survivors can have odd valuations at primes
outside P.
