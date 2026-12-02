# Exact coprime overlap of the old H91 gates with the split-prime clock
Follow-up to #2586, scoped only to the actual selected D fibre.

**The actual overlap is $1$:**
$
\gcd\!\left(\operatorname{ord}_{AB}(\varepsilon^{LD}),217284433\right)=1.
$
The $24.9211\%$–$25.0789\%$ sign-pair interval therefore holds on the selected $D$ fibre **after conditioning on the old five Jacobi gates**. Those gates form a nonempty condition, as verified at the original $t_0$.

### Exact order certificate

A 445-bit integer $E$ satisfies $\varepsilon^{LDE}=1\bmod AB$ in the quadratic algebra with $s^2=10$. Its residues modulo $59$ and $3682787$ are $19$ and $2358548$, respectively. The order thus divides an integer coprime to both target primes. The proof is the direct power identity on the full composite modulus. The factor searches supplied a candidate exponent and no primality assumption about their outputs is needed.

Both the old-gate period and the previously certified residual cofactor period are coprime to $217284433$. Fixing their states therefore leaves the full split-prime coset available by CRT. This is why the earlier whole-fibre bound remains valid under the old-gate conditioning.

### Independent boundary audit

In the hypothetical index-$944$ case, write $W=w_0Y^{944}$. The pullbacks of $z$ and $h$ have disjoint simple finite zero sets of sizes $2\cdot944$ and $8\cdot944$. Their poles at $0,\infty$ have even orders. The degree-four joint cover therefore has genus $9437$.

The actual $w_0$ is a square because $w_0^{4n_q}=-1$ in the cyclic group of order $16n_q$, where $n_q=217284433$. Also $2$ is a square modulo $q=3476550929$. Thus the boundary contributes **eight rational points for the $++$ twist and zero for each other twist**. On the nonzero parameter domain there are no zeros, so the exact count is $4\cdot944\,N+b$, with $b\in\{0,8\}$. Using $\sqrt q<58963$, the two upper fractions are $143419331/434568866$ and $573677323/1738275464$, both strictly below $33.0027\%$. The actual overlap is $1$, so the index-$944$ fallback is unnecessary. [Weil’s finite-field point-count bound](https://doi.org/10.1090/S0002-9904-1949-09219-4)



Replay: `python3 -I -B check.py`. This reproduces the exact annihilator and boundary arithmetic using only integer modular exponentiation. The full fibre, old gate and original test controls are in #2586. No claim about the rational ordinate.
