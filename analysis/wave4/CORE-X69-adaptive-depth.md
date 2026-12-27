# CORE-X69 — Adaptive residue depth on the refined offsets

Use the actual refined corners and offsets of #3893 as in #3897. Let T=3^c, P=5^d, M=4*49*121*3^(L+1), and n(t)=T+P+r0+Mt for 0<=t<X, with r0 the least positive refined offset and X the number with r<=P/4. Then log X=(log 3)c/2+O(1), d=O(c), and the full menu has 0<=i<=c, 0<=j<=d. Its residuals are positive since each is at least r. The endpoint r=0 is outside this family and has an immediate representation with zero residual.

## Decision tree

At each node a deterministic policy selects a modulus using the corner and previous answers, and queries n(t) modulo that modulus. A terminal transcript outputs a legal residual or a finite product of legal residuals with at least one odd shift multiplicity after grouping equal shifts. The claimed guarantee is that the output is a Gaussian norm on every actual offset. Grouping makes the product case apply also to a quotient of residual powers when viewed modulo squares in the positive rationals. This model permits arbitrary computation with the answers. It does not include factoring the unknown target or residual, testing candidates with an additional oracle, or evaluating a transformation whose residual factors vary inside a transcript.

For a reachable transcript let q be the lcm of the effective moduli m/gcd(m,M) over its queries m. Each answer restricts t to one class modulo the effective modulus. Since the next query is determined by the prior answers, the actual offsets giving this transcript are exactly the intersection of one class t=a mod q with [0,X-1].

## Leaf obstruction

For every sufficiently large admissible corner, each reachable product leaf with q<=X/(4c^4) contains an actual offset where its output fails the two-squares test. For a single residual the stronger cutoff q<=X/(6c) suffices.

For the product choose a shift S* of odd multiplicity. Take an inert prime p in [c^4,2c^4] avoiding Mq and every nonzero difference S*-S among the output shifts. Each difference has absolute value O(3^c), so it rules out O(c/log c) primes in this band. There are O(c^2) distinct menu shifts, and q rules out only O(c/log c) more since log q<=log X=O(c). The prime number theorem in the fixed class 3 mod 4 gives asymptotically c^4/(8 log c) primes in the band. Thus such a prime exists uniformly over the leaf and its output.

Inside the leaf write t=a+qu where u ranges over consecutive integers. There are at least floor(X/q)>=2p of these, so among them there are two u values a distance p apart with n(t)-S* divisible by p. The two residuals differ by Mqp, which has p-valuation one. At least one therefore has p-valuation exactly one. At that same offset every residual with a different shift is a p-unit. The product has odd p-valuation. With one residual no shift differences need to be avoided. The band [c,3c] supplies (1+o(1))c/log c inert primes, while q can exclude at most log X/log c=((log 3)/2+o(1))c/log c. The same argument has room for two hits since floor(X/q)>=6c.

## Depth bound

If the effective modulus at every query is <=B(c), with B(c)>1, every successful reachable path of depth D must satisfy B(c)^D>X/(4c^4) in the product case, or B(c)^D>X/(6c) for single residuals. In particular if the cap is c^A for fixed A>0, then every path of a uniformly correct policy requires D>log(X/K)/[A log c], with K=4c^4 or 6c respectively. The leading lower bound in both cases is ((log 3)/(2A))c/log c up to additive O(1). The lcm bound also applies directly to repeated and unequal query moduli. The witness step spends a factor 2p in interval length, since it uses two physical hits to obtain valuation one instead of imposing a class modulo p^2.

For an exact finite sanity check, at (c,d)=(52,35),(58,39), take t mod 13 as the single effective query. In an odd class output the product for i=c-1,c-3 at j=d-1, and in an even class use j=d-3. The actual X values are 12069689 and 93130320. In all thirteen classes at each corner, p=59 divides the first residual for two physical offsets spaced by 13*59 in t, does not divide the shift difference, and has valuation exactly one in at least one of the first residuals. Compute the first u>=0 from (M*13)u=S*-(T+P+r0+Ma) mod 59 for the class t=a+13u, then test u and u+59.

This lower bound concerns residue-only policies with transcript-fixed outputs. It leaves adaptive exact transformations depending on more information, and the existence of a norm somewhere in the full physical menu, unresolved.
