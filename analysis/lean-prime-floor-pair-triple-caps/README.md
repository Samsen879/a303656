# Prime floors and exact product caps

A prime-floor certificate for a stock is a proof that each of its prime
divisors is at least the stated floor. The pair and triple theorems apply
this premise separately to each labeled factor, then multiply the
bounds. A repeated value contributes once for each occurrence. Its
individual stock membership does not assert that a higher power
divides that stock.

If the resulting floor product is M, the rejection tests are U < M for
a closed cap product ≤ U and U ≤ M for a strict cap product < U. These
tests are exact feasibility criteria for the floor-only model. The
reverse implication in that model picks the floors themselves and
does not supply additional prime or stock membership facts.

One raised floor R among three factors with common floor B gives R*B*B
regardless of which factor has the raised floor. When two factors are
required to be equal and have different floors A and B, both
occurrences use max(A,B). A separate theorem handles exact cofactor
caps for a known positive multiplier d, using floor(U/d) in the closed
case and floor((U−1)/d) in the strict case with U > 0.

The tiny certified example uses prime 3 twice. The floor product 9
satisfies the closed cap 9 and fails the strict cap 9. The closed cap 8
also fails. A repeated triple (2,2,3) has product 12, illustrating why
one raised occurrence gives 12 rather than 18. The zero strict-cap
control checks the guard on natural subtraction.

## Replay

Use Lean 4.28.0 from this directory.

~~~sh
sha256sum -c SHA256SUMS.txt
lean --version
lean PrimeFloorCaps.lean
~~~

The file imports only Std and prints its declaration-level axiom audit.
