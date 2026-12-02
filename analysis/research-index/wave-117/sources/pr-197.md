# Actual Gaussian shift correlation for native exponential labels

For (A,B)=(3,5) or (7,13), write s=A^c+B^d for the label of each pair c,d≥0. Keep all pairs with s≤2X, including multiplicities. Put M=(log X)^2/(log A log B). Let r(m) count signed ordered representations by two squares for m≥0, with r(0)=1, and let r(m)=0 otherwise. Let D(X) sum r(n−s)r(n−t) over integers X<n≤2X and all ordered pairs of labels with distinct values s≠t.

For q≥1, take the eventual cycles of A^c and B^d modulo the **whole** q, including nonunit bases. Convolve the two uniform distributions to get P_q, and let rho(q)=sum_v P_q(v)^2. Then, unconditionally,
```
D(X)/(X M^2) → L = 4 Σ_{q odd} rho(q)/q + 24 Σ_{4|q} rho(q)/q.
```
The series are convergent. The same limit holds including the entire equal-label diagonal or using only distinct numerical labels. These are real Gaussian integer counts, not a local model. Neither the unweighted indicator asymptotic nor pointwise representation follows.

## Actual endpoints and the shifted-convolution input

For h=t−s>0, the exact contribution from labels s<t is
```
S_+(2X−t,h) − S_+(X−t,h) + 1_{X<t≤2X} r(h),
S_+(Y,h) = Σ_{1≤j≤Y} r(j)r(j+h).
```
The main-term length is (2X−t)_+−(X−t)_+; in particular it is not a product of two lengths. [Chamizo, Theorem 1.1](https://doi.org/10.1007/s00009-021-01959-3), with the unconditional exponent 7/64, bounds the error uniformly by O(X^3/4) for 1≤Y,h≤2X. In the second branch use Y≥h^(89/64), which gives exponent 64/89 in Y; the third and fourth branches give X^(71/96+epsilon). The first gives X^(2/3+epsilon). Passing to the positive prefix removes one r(h)=O_epsilon(X^epsilon) term. At Y≤0 the prefix is empty.

For h=2^ku with u odd, the coefficient is 8 |2^(k+1)−3| sigma_{−1}(u)/2^k. All differences here are even, so this equals 4 Σ_{q|h, q odd} 1/q + 24 Σ_{q|h, 4|q} 1/q. Only O(log X) labels exceed X, because then at least one of the two powers exceeds X/2. By sigma_{−1}(h)=O(log log(3h)), replacing the pair lengths by X costs o(XM²). Summing the power-saving errors also gives o(XM²).

## The uniform divisor tail

Write C=log X, q=q_A q_0 with q_A supported on primes dividing A and gcd(A,q_0)=1. In the rectangular outer exponent box A^c,B^d≤2X, for fixed three exponents, the fourth on the A axis occupies at most one class modulo ord_{q_0}(A). The normalized count of pairs with nonzero difference divisible by q is O(1/ord_{q_0}(A)+1/C); the same bound holds in the actual label set. Set ord_1(A)=1.

For ord_{q_0}(A)≤u, q_0 divides the product of A^j−1 over 1≤j≤floor u. The product has logarithm O(u²), so the reciprocal sum over these q_0 is O(log(2u)) by the standard reciprocal-divisor bound. Dyadic summation in the order and the geometric sum in q_A imply convergence of
```
R_A(T) = Σ_{q>T} 1/(q ord_{q_0}(A)).
```
Splitting q_A>sqrt T and q_0>sqrt T and using ord_{q_0}(A)≥log(q_0+1)/log A for q_0>1 shows R_A(T)=O(log log(3T)/log(2T)) for T≥2.

To sum the finite-box 1/C error, first keep only q supported on primes ≤C². Mertens' product bound makes the cost O(log(2C)/C). For every actual nonzero h≤2X the complementary divisor mass is at most sigma_{−1}(h) Σ_{p|h, p>C²}1/p, which is O(log(2C)/C) since log h=O(C). This argument does not use a prime-wise independence assumption. The same proof gives a transferable tail for any constituent nonnegative divisor weights bounded by 1/q.

## Main coefficient and the diagonal

For fixed q, eventual cycles follow from deterministic periodicity and the cutoff removes only O(C) tuples from the full rectangle. Thus the normalized pair count tends to rho(q), with error O(q/C) for q up to sqrt C. To exclude equal labels, orient any nontrivial collision and fix its positive exponent differences u,v. Then A^{c'}(A^u−1)=B^d(B^v−1), and valuations at the two distinct primes A,B uniquely determine c',d. Thus the number of equal-label ordered pairs, including identical tuples, is O(C²). The diagonal contributes O(X C³): for m>0 put a(m)=r(m)/4, then a(m)^2≤(a*a)(m) prime-power by prime-power, and lattice counting gives Σ_{m≤Y}a(m)=O(Y), hence Σ r(m)^2=O(Y log(2Y)). For deduplication, the number of labels deleted is o(C²): valuations of A^u−1 at B and B^v−1 at A are O(log(2C)) by the order and the lifting-the-exponent lemma; choose c,c',d, then d' is unique. Removing their nonzero pairs costs O(X C³ log³(2C)) by the uniform shifted-convolution bound. Using the uniform tail and then taking q≤sqrt C gives convergence and error O(log log(3C)/log(2C)) for the normalized weighted moment.

## Reproduce
Run `python3 verify.py` (standard library). It uses literal Gaussian counts on a small real test, exercises the zero endpoint and a duplicate label, and checks that prime-wise splitting produces a false answer on both exponential families. It also computes two q≤512 partial sums; these are not claims about numerical convergence speed. The earlier [#177](https://github.com/Samsen879/a303656/pull/177) is a local result, not a substitute for the actual shifted-convolution step above.
