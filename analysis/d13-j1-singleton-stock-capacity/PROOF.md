# D13 singleton stock-order certificate

For the original j=1, state-1 signed key (443713,17) at fixed receiver 1694572635, there are at most **45 distinct owner-31 stock primes** in the literal singleton progression. This replaces the previous upper bound of 46 for that key. An unconditional consequence of the same calculation is that reduced owner 31 has no prime in

    15050509824305 <= q <= 40053511893233,  q = 25841 mod 279072.

The (633313,17) singleton retains its bound of 46. The two distinct signed singleton keys have a joint capacity of 46 since their intervals are disjoint. Both keys remain open, so the original j=1 ledger stays at 44. No preceding pair exclusion changes.

## Exact arithmetic in the stock

Let M denote the 3,635-bit reduced owner-31 stock. Its prime factors are at least B=296728550909 and have exact order 5168=16*17*19 for 3. The checker authenticates M, the original E=F*s and N/E, the chart, both closed height cuts and the signed classes. The two original seven-row anchors pass the original Gaussian identities, both heads, ordinary height, 49 exact valuations and 42 inert checks.

A target prime p is 17 mod 32 and 2 mod 3. Therefore 2 is a square modulo p and 3 is a nonsquare. Write p-1=5168*m, where m is coprime to 6. For a height bound W on m, let J be the product of each prime ell from 5 through 350000 to the highest power at most W. This includes all multiplicities of every 350000-smooth m. Put a=2^(2584*J) mod M. If m is smooth, a=1 mod p because the order of 2 divides (p-1)/2. The actual gcd(M,a-1) is 1.

For the complementary condition write p+1=2*3^v*n, where n is coprime to 6. The pinned classes give v=2 for (443713,17) and v=1 for (633313,17). In the nonsplit quadratic field modulo p, put alpha=2+sqrt(3). It has norm 1, and

    alpha^((p+1)/2) = (1+sqrt(3))^(p+1) / 2^((p+1)/2) = -1.

The numerator is -2 by Frobenius and the denominator is 2 since 2 is a square. Construct Jplus for the maximum actual n. If n is smooth, alpha^(9*Jplus)=-1, since the exponent is an odd multiple of (p+1)/2. The exact trace gcd(M,trace(alpha^(9*Jplus))+2) is 1. Thus the normalized p-1 and p+1 quotients of any target prime each have a prime factor above 350000. These are separate necessary conditions and use no projected singleton traversal.

Both stock gcds recover the actual excluded prime 149873 when it is restored to the unreduced cyclotomic value. Its order is exactly 5168 and it is absent from M. The proof preserves the distinction between the primitive cyclotomic value and its reduced stock.

## Geometric products of order exponents

The replay proves gcd(M,product(1-a^j, 1<=j<=2^28))=1. Four disjoint tiles are checked with both 4096-term and 8192-term block widths. The resulting modular product also matches the earlier independent whole-fold partitions. Every tail and selected first, middle and final block have direct scalar checks. This excludes small orders of the powered unit on actual stock primes without a sweep over possible primes p.

The same procedure applies to a shifted exponent progression j=f+h*i. Put beta=a^h and

    P_b(X) = product(1-X*beta^i, 1<=i<=b).

Build it by P_(2b)(X)=P_b(X)*P_b(beta^b*X). At block index k evaluate at X=(a^f/beta)*(beta^b)^k. These evaluations give the disjoint b-term products of the progression. With R=beta^b and T(j)=j*(j-1)/2, the identity k*i=T(k+i)-T(k)-T(i) converts all geometric evaluations into one ordinary coefficient convolution. Consecutive packed coefficient slots are wide enough for the full nonnegative unreduced sum, then reduced modulo M. The proof only inverts known units modulo the composite M. Its operation dimensions are the chosen polynomial degree and number of blocks. A partial final block is calculated exactly at its true shifted exponent.

## Why the bound drops to 45

Let L and U be the original inclusive endpoints of (443713,17) and r=273905 its residue modulo D=279072. If 46 distinct eligible stock primes existed, their product P would divide M and satisfy L^46<=P<=U^46. The actual cofactor q=M/P lies in [15050509564090,40053512062782], is greater than 1 and is less than B^2. Thus q is a single prime of M. Also q=M*r^(-46) mod D=25841. This is exactly the cofactor lane stated above.

Put m=(q-1)/5168. Its actual upper bound is smaller than 350001^2. The first stock gcd forces m to have exactly one prime ell above 350000, of multiplicity one. Write m=s*ell. The chosen exponent J contains s, so a^ell=1 modulo q. The order gcd through 2^28 forces ell>2^28. The actual endpoint for m now gives s<=28. In this lane m=5 mod 54, so s is coprime to 6 and ell=5/s mod 54. The nine possible values of s are 1, 5, 7, 11, 13, 17, 19, 23 and 25. For each one intersect its ell class with the exact closed q interval. The products over these nine exponent progressions each have unit gcd with M in two different partitions.

The nine progression lengths sum to 142,550,480. They are exponents represented by compressed products. No progression of projected singleton values was enumerated. Dropping the s=1 certificate leaves its original 89,593,375-term exponent interval uncovered and the cofactor proof open. Since the full cofactor lane is excluded and M<L^47, the bound is 45 for the stated signed singleton. The combined bound 46 follows from the smaller of the two original lower endpoints and M<min(L1,L2)^47.

The cofactor reduction transfers to another exact owner-stock lane whenever its candidate count forces a complementary factor below the square of the stock prime floor. The signed residue of that complement is the stock residue divided by the forced product residue. A verified unit order product on the resulting cofactor progressions then lowers the candidate count without isolating individual factors.

The replay also checks the literal original quotient on the archived projected singleton adverse, which has nonzero N mod e. The prospective actual-hit path uses the original k=N/e and both integer radicands C-(g*k-13*H*e)^2 and C+52*A-(g*k-13*H*e)^2. A nonunit product terminates the proof and would require isolating the literal factor before that path is used.

## Offline replay

Requires Python 3.11 or later and GNU libgmp, called through the standard ctypes interface. Pass the dependency directory containing the pinned phase, stock, receiver and state-1 pair sources. Only metadata and the two anchors are reconstructed from earlier work. No earlier progression arithmetic is rerun.

```sh
sha256sum -c SHA256SUMS
(ulimit -v 393216 && python3 -I -B replay.py /path/to/dependencies) | cmp receipt.json -
```
