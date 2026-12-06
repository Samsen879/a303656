**Transferring \(68477\) excludes the two large rows together on the entire specified support.** The scope is the fixed-\(d\) middle \(D=13\) pair, with the previously selected 46 primes through \(65536\), and with the single native factor \(68477\) moved from \(b\) to \(a\). The replay verifies \(v_{68477}(b)=1\), \(68477\nmid a\), and \(\operatorname{ord}_{68477}(3)=1292\). It keeps the other marker valuations fixed.

The obstruction uses four multiplicative residue addresses and a height-imposed bound on the number of prime factors. It also gives an exact \(P^2,Q^2\) test for each address, without imposing cubic digits. Other additional primes of order \(1292\) remain outside the exhaustive count.

### The sparse product invariant

Write \(q=68477\), let \(C_b\) be the largest divisor of the source \(b\) on the 46-prime support, and put
\[
T=aqC_b,\qquad J=b/(qC_b),\qquad a'=T/D,\qquad b'=JD.
\]
Every genuine allocation in the forced-\(q\) branch corresponds to one divisor \(D\) of the product of the available old prime powers. In particular \(q\nmid D\). Exact ordinary height gives
\[
258373953504203332219950229\le D\le681935595391837320926441720.
\]
The product of the 15 smallest available prime occurrences exceeds the upper endpoint, so \(\Omega(D)\le14\), counting multiplicity.

For this branch the original orientation and dyadic head are \(D\equiv3\bmod13\) and \(D^2\equiv9\bmod32\). The mod-3 head holds throughout. At the two large primes, write \(s=D^2\). The base rows give
\[
\begin{array}{c|c}
p & s\bmod p\\ \hline
956353 & 645741,\ 886987\\
5301533 & 1693419,\ 3295143
\end{array}
\]
Thus the multiplicative map
\[
D\longmapsto \operatorname{CRT}\bigl(D\bmod13,\ D^2\bmod(32PQ)\bigr)
\]
has just **four** permitted addresses. Squaring removes the row signs and the dyadic sign choices together.

The exact square-level test also has a sparse form. For \(p=P,Q\), put
\[
F_p(w)=\frac{w^{p-1}-1}{p}\pmod p.
\]
For \(D=\prod_\ell\ell^{n_\ell}\), the sum \(\sum_\ell n_\ell F_p(\ell)\) is \(F_p(D)\). If \(D^2\equiv\xi\bmod p\), the next digit of \(D^2\) is
\[
\frac{D^2-\xi}{p}\equiv
\xi\left(F_p(\xi)-2\sum_\ell n_\ell F_p(\ell)\right)\pmod p.
\]
In the original row formula, \(26U\) is \(J^2s+R\) or \(169T^2/s+R\) modulo \(p^2\), depending on the marker placement. The derivative of \(U^2\) in \(s\) is a unit at every allowed base. Consequently each base forbids exactly four values of the sparse sum:

| Prime | Base \(\xi\) | Forbidden \(F_p(D)\) |
|---:|---:|---|
| 956353 | 645741 | 342722, 493160, 543374, 744516 |
| 956353 | 886987 | 149384, 163398, 638426, 658162 |
| 5301533 | 1693419 | 2634518, 2680587, 3862750, 5247675 |
| 5301533 | 3295143 | 1956846, 2048384, 2782292, 3920401 |

### Exact coverage and physical control

The sparse join excludes all \(\Omega(D)\le12\). It splits the sorted prime occurrences of a candidate into equal halves, or a right half longer by one, and matches only the four addresses. The smaller half is at most the square root of the upper height endpoint.

For the two remaining weights, consecutive smallest products bound every continuation. This leaves exactly **78,809** height-feasible products at weight 13 and **85** at weight 14. None has a permitted address. Every weight-14 product is divisible by \(5\cdot7\cdot19^2\cdot37\cdot41\cdot103\cdot109\cdot137\).

The \(q\)-transfer itself is compatible with the physical gates. The literal divisor \(D=277326818185287563283038035\) gives \(U\bmod2^{32}=3127792411\), both original heads, ordinary height, integral Gaussian coordinates, the original orientation, and all 42 inert passes. Its exact rows are \(29,53\), with \(U^2\bmod P,Q=(431431,4002503)\).


### Independent replay

`python3 -B verify.py stock13.py` replays the frozen source hash, the four sparse addresses, all divided-difference Fermat-quotient tables and the actual two-row control. The forced-q branch excludes the two large rows jointly, not either row singly, and no other exact-order-1292 primes are covered.
