# CORE-X101 — Small determinants for Gaussian norm triples

A303656 remains unresolved. Use the signed corner from [X98](https://github.com/Samsen879/a303656/pull/3925). Its shifts are $3^c+5^d,3^e+5^d,3^c+5^f$, all strictly below the same target $n$. Put $A=3^c-3^e$, $B=5^d-5^f$, and require both gaps to be nonzero. A successful triple is $z,z+U,z+V$ in $\mathbb Z^2$ with squared lengths $r,r+A,r+B$, where $r=n-3^c-5^d$.

**Theorem.** For $1\le D\le X^{1/12}$, the number of targets $n\le X$ with such a triple and $0<|\det(U,V)|\le D$ is $O_\epsilon((1+D)X^{11/12+\epsilon})$. This includes every Gaussian gcd. Consequently any selector confined to determinants of magnitude at most $n^\beta$, for a fixed $0\le\beta<1/12$, misses a relative density-one subset of every fixed arithmetic progression. All four exponents may be chosen adaptively.

## Coordinates and the quadratic band

Fix the four exponents, with only $O((1+\log X)^4)$ choices. A signed coordinate permutation puts $U=(q,v)$ with $q\ge |v|$ and $q>0$. Write $V=(s,t)$, signed determinant $d_0=qt-vs$, and $M=q^2+v^2$. Every offset coordinate has magnitude at most $2\sqrt X$, and $|z|\le\sqrt X$. If $q<X^{5/12}$, then the primitive part of $U$ has length at most $\sqrt2 X^{5/12}$. The bound of [X95](https://github.com/Samsen879/a303656/pull/3922) gives $O_\epsilon(X^{11/12+\epsilon})$ targets in this case. In brief, write $U=jh$ with $h$ primitive. The integer $j$ divides $A$, and the projection equation gives one lattice line with step length $|h|$. Summing $1+2\sqrt X/|h|$ over $0<|h|\le\sqrt2 X^{5/12}$, then allowing the divisors and exponents, gives the stated short-edge bound.

Hence take $q\ge X^{5/12}$. Write $V=(s/q)U+(0,d_0/q)$. The exact projection identities give
$$
q^2 B=M s^2+q(A-M)s+d_0(2qz_y+2vs+d_0).
$$
In particular $vs\equiv-d_0\bmod q$. Partition $[-q,q]$ into $O(X^{1/6})$ intervals of length at most $H=qX^{-1/6}$, and fix a representative $v_0$ in each. For $M_0=q^2+v_0^2$ a necessary condition is
$$
\left|\frac{M_0}{q^2}s^2+\frac{A-M_0}{q}s-B\right|\ll X^{5/6}.
$$
Indeed the error from replacing $M$ is $O(XH/q)$, using $|M-M_0|\le 2qH$, $|s|\le 2\sqrt X$, and $q\le 2\sqrt X$. The determinant error is $O(\sqrt X D/q+D^2/q^2)$. A quadratic with leading coefficient at least one has preimage of a band $[-E,E]$ in at most two intervals of total length $O(\sqrt E)$, by completing the square and taking differences of square roots. Thus $s$ ranges over at most two intervals of total length $O(X^{5/12})$. The bound includes a double root.

## Counting in the quotient modulus

For each $k=\gcd(q,v)$ one has $k\mid d_0$. Set $m=q/k, x=v/k, a=-d_0/k$. Then $x$ is a unit modulo $m$ and $s\equiv a x^{-1}\bmod m$. For an integer interval $I$ of length in residues at most $m$, and an integer interval $J$, the number is
$$
\frac{\varphi(m)}{m^2}|I||J|
+O_\epsilon\left(m^{1/2+\epsilon}\gcd(a,m)^{1/2}
       +(1+|J|/m)\tau(m)\right).
$$
Here $|I|,|J|$ count integers. To verify it, remove complete blocks of $m$ from $J$. Each contributes $\varphi(m)|I|/m+O(\tau(m))$ by inclusion-exclusion. For the remaining block, Fourier-expand both interval indicators on $\mathbb Z/m\mathbb Z$. The zero-zero frequency gives the displayed main term. The classical Weil bound for complete Kloosterman sums is
$$
|S(b,c;m)|\le \tau(m)m^{1/2}\gcd(b,c,m)^{1/2}.
$$
Apply it to $c=a\ell$ and use $\gcd(b,a\ell,m)\le\gcd(a,m)\gcd(b,\ell,m)$. The normalized interval coefficients are at most $1$ at zero and $O(1/|b|)$ at nonzero least signed residue $b$. For each $j\mid m$, the sum of absolute nonzero coefficients over multiples of $j$ is $O((1+\log m)/j)$. Expanding the gcd weight using $\gcd(b,\ell,m)^{1/2}\le\sum_{j\mid\gcd(b,\ell,m)}\sqrt j$, and excluding the zero-zero pair, bounds the weighted coefficient sum by $O((1+\log m)^2\tau(m))$. This proves the estimate, including signed or nonunit $a$.

In our intervals $|I|\ll H/k$, since $H\ge X^{1/4}\ge k$. For sufficiently large $X$, $I$ uses at most $m$ residues. Also $m\ge X^{1/3}$ and $|J|\ll X^{5/12}$. Hence the complete-block error is absorbed by the square-root error. The main term per interval is $O(X^{5/12-1/6})$, and the error is $O_\epsilon(X^\epsilon q^{1/2}\gcd(d_0,q)^{1/2})$. Sum over the $O(X^{1/6})$ intervals, over $k\mid\gcd(d_0,q)$ at divisor-bound cost, and over the two signs and $1\le |d_0|\le D$. The gcd weight averages by
$$
 \sum_{j=1}^{\lfloor D\rfloor}\gcd(j,q)^{1/2}
 \le D\sum_{\ell\mid q}\ell^{-1/2}\le D\tau(q).
$$
Summing over $q\le 2\sqrt X$ thus costs $O_\epsilon(DX^{11/12+\epsilon})$ for the main term and the same for the error.

For each counted pair $U,V$, the two real projection equations have at most one solution for $z$, since the determinant is nonzero. Exact selection would require both Cramer numerators divisible by $2d_0$, followed by $|z|^2=r$ and the legal height checks. The count deliberately retains pairs that fail those tests. The quotient congruence and quadratic band are necessary for a triple. The argument assumes no norm for any target.

The exact signed band identity, quotient congruence and oriented Cramer numerators were checked independently by enumerating the three original points in $[-2,2]^2$ and computing the gaps from their squared lengths. All 12,888 ordered triples with nonzero determinant agreed. The asymptotic estimate follows from the proof, with the classical Weil bound as its analytic input.
