[H91] Positive-density fixed index-five obstruction to the outer native Pell filter

A **fixed index-five Kummer obstruction** excludes the actual frozen Pell orbit on a positive-density set of primes that pass the enlarged \(2M\)-th-power test. The prime \(181751\) certifies that this set is nonempty. The proof uses a joint Frobenius condition in one finite extension, so it does not require independence of the power-residue tests or an Artin hypothesis. [Frozen #1400 evaluator](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

## The fixed-power obstruction

Write \(B=2M\), \(a=\varepsilon^{2R}\), and \(g=\varepsilon^B\), with the frozen values unchanged. The exact \(5\)-valuation of \(B\) is two. For a prime \(p\) split in the Pell field \(\mathbb Q(\sqrt{10})\), let \(G_p\) be its cyclic norm-one group, of order \(p-1\). Consider the following conditions:

1. \(p\equiv181751\pmod{\operatorname{lcm}(2500,B)}\).
2. \(\varepsilon\) has a fifth root in \(G_p\).
3. At least one norm-one determinant root lies in \(aG_p^{50}\), and none lies in \(aG_p^{125}\).

The congruence gives \(p\equiv3\bmod4\), \(v_5(p-1)=3\), and \(\gcd(p-1,B)=50\). Thus \(aG_p^{50}=aG_p^B\), and condition 3 passes the enlarged test. But condition 2 gives \(g\in G_p^{125}\), so the actual orbit \(a\langle g\rangle\) contains no determinant root. Inside \(G_p^{50}\), the further restriction is exactly index five, since \(G_p^{50}\cap G_p^{125}=G_p^{250}\).

At \(p=181751\), take \(\theta=\sqrt{250}=104949\bmod p\) in the split projection. The scalar image of \(\varepsilon\) is \(80936=57742^5\bmod p\). For each norm-one determinant root \((U,Z)\), the table gives the two exact tests on \(d=(U+Z\theta)/a\).

| \((U,Z)\) | \(d^{(p-1)/50}\bmod p\) | \(d^{(p-1)/125}\bmod p\) |
|---|---:|---:|
| \((24233,27743)\) | \(1\) | \(141561\) |
| \((24233,154008)\) | \(155888\) | \(4144\) |
| \((157518,27743)\) | \(25863\) | \(4144\) |
| \((157518,154008)\) | \(181750\) | \(141561\) |

The first column of powers admits one root and the second admits none.

## Positive-density transfer

Over \(\mathbb Q\), take the norm-one torus for \(\mathbb Q(\sqrt{10})\). Use the three finite schemes
\[
r^5=\varepsilon,\qquad W(Z(ar^{50}))=0,\qquad W(Z(ar^{125}))=0.
\]
Over the split torus, the last two equations are \(P(a^2r^{100})=0\) and \(P(a^2r^{250})=0\), with
\[
P(Y)=Y^4+356Y^3+49286Y^2+356Y+1.
\]
Their geometric degrees are \(5,400,1000\). All three have good reduction at \(181751\). For the determinant equations, \(P\) is separable there because the quadratic in \(Y+Y^{-1}\) has discriminant \(-70400\), and \(P(1)=50000,\ P(-1)=48576\) are units. The power-map degrees are also prime to \(181751\).

Take the compositum of their splitting fields, the Pell field, and the cyclotomic field for \(C=\operatorname{lcm}(2500,B)\). In its Galois group the required conditions are jointly conjugacy invariant: split in the Pell field, act by \(181751\bmod C\) on the cyclotomic field, fix a point in each of the first two schemes, and fix no point in the third. The verified prime supplies one such conjugacy class. Chebotarev therefore gives positive natural density among primes. A crude explicit lower bound is \(1/(2\varphi(C)\,5!\,400!\,1000!)\), from the finite permutation actions. [Chebotarev theorem statement, Thorner–Zaman §1.1](https://arxiv.org/pdf/1803.02823)

This separates a positive-density set of **false positives of the enlarged filter**. It does not estimate the density of primes that meet the actual orbit, or decide convergence of the actual weighted tail.

## Pinned replay

I ran the fixed-prime arithmetic against the [frozen evaluator directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane). The check exhausts the finite-field determinant roots.



Run `python3 -I -B verify.py` in this directory.
