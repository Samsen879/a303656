# A five-prime sieve and exact companion-factor veto on H91

Follow-up to #2562 and #2563. The reported percentage is over the whole original t phase, not conditional on the older Jacobi tests. The t=253 class, which passes those five tests and the new five-prime gate at its base point, is ruled out by a new exact sign on the same clock. Other joint classes still need a certificate.

### Exact replay of the five-prime sieve


The included checker verifies the exact projective periods $13,169,221,3151,2592151$. The first three have least common multiple $2873$. The last two are coprime to that block and to each other. The full regular period is coprime to $79\cdot6301$.

- At $79$, the unique zero address is $t\equiv2\pmod{13}$. Here $b=0\bmod79$ and the derivative of $F(1,y)$ at $y=0$ is $74\bmod79$. The checker verifies valuation-two lifts with square and nonsquare units $62$ and $29$.
- At $6301$, the unique zero address is $t\equiv992\pmod{3151}$. Here $a/b=5\bmod6301$ and the derivative of $F(x,1)$ at $x=5$ is $4782\bmod6301$. The corresponding lift units are $5601$ and $2514$.

In both disks the projective step has depth one. Raising the step to the $p$-th power raises its depth by one, and the projective coordinate has unit derivative. Thus the original integer exponents cover every finite layer of the simple-root disk uniformly. Counting the even valuation shells with square unit gives the exact disk fraction $1/(2(p+1))$.

The exact five-prime survival density on the **whole** $t$ phase is
$
\frac{14441437592834571}{347963583481657520}.
$
The finite-depth sieve excludes $95.8496536\%$. Neither quantity is a posterior density conditional on the old five Jacobi signs.

At $t=253$, the five residues of the original $F$ are $52,97,2704,3351,14448161$, all nonzero squares at their respective primes. The old five Jacobi signs are all positive, the $J_4/41$ test passes, and $F\equiv31\cdot41^2\pmod{41^3}$ retains the true $41$-adic square.

### Companion-factor obstruction on the same clock

Write $Z=x+y\sqrt{10}$, $P=x^2+10y^2$, $Q=2xy$, and $a=PJ_4$ as before. The frozen phase gives $P\equiv3\pmod4$, $(5/P)=+1$, and $P\equiv32\pmod{41}$, so $(41/P)=+1$. Since $K\equiv3\pmod4$, reciprocity gives the previously unused identity
$
\operatorname{Jacobi}(F(0,1),P)=-\operatorname{Jacobi}(P,K).
$
A negative left side certifies an odd-valuation prime divisor $p\mid P\mid a$ with $(F(0,1)/p)=-1$. Primitivity then makes $F(a,b)\equiv F(0,1)b^4\pmod p$ a nonsquare unit.

Both tests reduce to one scalar $z=P/31^{20}\bmod K$, because $P^2-10Q^2=31^{40}$ implies
$
J_4/31^{80}=16z^4-20z^2+5.
$
At $t=253$, the Jacobi signs of these two scalar tests modulo $K$ are **$(+1,-1)$**. The first sign therefore excludes every $t\equiv253\pmod{\operatorname{ord}_K(\varepsilon^L)}$. At $t=125$, the signs are $(+1,+1)$, so the two coprime factors each give a negative obstruction even though their product $a/41$ gives a positive sign.

The first four prime clocks divide the old $AB$ clock, and the fifth divides the $K$ clock. Thus the five unit passes at $t=253$ persist on the old joint progression, and the companion obstruction excludes that progression in full. No posterior percentage over all old Jacobi survivors is established.


### Reproduce

Run `python3 -I -B check.py`. It is standard-library and standalone. The proof below its trace table uses the explicit period and simple-root assertions, not sampling.
