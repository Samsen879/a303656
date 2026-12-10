# CORE-X117 — CRT rank and physical height

Source baseline is public wave4/integration at 56882bb144a90c3b959b66525ce9514bb529b44a. The P45 42-by-42 premise is taken from the task description. The argument does not depend on those certificate files. Logs below are natural.

## Necessary modulus for a rank certificate

Let W be any finite set of labels with positive residuals R_s(t)=t-s at a target t=n, where s denotes the corresponding sum of powers. Use distinct primes p=3 mod 4 as columns of the binary matrix with entries v_p(R_s(n)) mod 2. Suppose selected columns of rank r must have the same parity vectors at every sufficiently large target in n+H Z. For each of r independent columns choose a cell where its bit is one and put e_p=v_p(n-s) there. Then
```
product p^(e_p+1) | H,
H >= product_{i=1}^r (4i-1)^2.
```
Indeed if h=v_p(H)<=e_p, choose an arbitrarily large nonnegative k satisfying k(H/p^h)=(p^(e_p+1)-(n-s))/p^h modulo p^(e_p+2-h). This gives valuation precisely e_p+1 at n+kH, a contradiction. The rank step uses only that independent columns are nonzero. For a complete exact valuation matrix, the least progression step through the certificate target is exactly the product over its primes of p^(1+max_s v_p(R_s(n))). Necessity follows by the same test at a maximum entry, and sufficiency is immediate from congruence.

For a lift at or above one modulus, n>=H, this gives
```
log n >= 2 sum_{i=1}^r log(4i-1),
r <= (1/2+o(1)) log n/log log n.
```
The first inequality also bounds the guaranteed CRT height through the progression modulus independently of the choice of residue representative. For full row rank r=|W| it bounds both dimensions via their product. The physical menu has (log n)^2/(log 3 log 5)+O(log n) positive labels. For the upper count admit powers <n, and for the lower count admit powers <=n/3. Thus a full-row-rank window produced at n>=H occupies only O(1/(log n log log n)) of the menu. Even a positive proportion of the odd-by-odd interior requires log H=Omega((log n)^2 log log n). The single least positive representative can be below H. These estimates do not bound pointwise rank at such a representative or obstruct a low-rank covering of the physical menu.

## Construction achieving the scale in both directions

For every sufficiently large integer m, take c_0 to be the least odd integer greater than 1+floor(log_3 m). Use c=c_0+2i and d=1+2j for 0<=i,j<m. Write K=m^2. The K sums are distinct. In an equality with differing c and d, the 3-adic valuation of the 3-power difference is min(c,c'), whereas that of the 5-power difference is 1+v_3(|j-j'|), by the odd-prime lifting-the-exponent formula applied to 25. These valuations cannot agree. Equality with either exponent fixed forces the other fixed.

Let D be the product of absolute pairwise differences of these sums. Each difference has logarithm O(m), so log D=O(m^5). The number of distinct prime divisors of D is O(m^5). Use the standard prime number theorem for the fixed progression 3 mod 4, namely pi(x;4,3) ~ x/(2 log x), to obtain K different inert primes p_s<=m^6, excluding 3 and all divisors of D. (This is the only prime-supply input.) Assign one prime to each sum. Let M=product p_s^2 and impose
```
n = s+p_s (mod p_s^2) for each s.
```
At the matched cell the valuation is exactly 1. At every other cell it is exactly 0 because p_s does not divide D. These are exact valuations throughout the window.

The target can be made represented with c=d=0. For each p_s solve a^2+b^2=s+p_s-2 modulo p_s^2. The right side is a unit modulo p_s: extend the excluded primes to the divisors of the product of all s-2, which adds only O(m^3) to the logarithm bound. Over F_p, the squares and a translate of the negative squares each have (p+1)/2 elements, so the two sets meet. The unit condition gives a nonzero coordinate, which can be lifted by solving one linear congruence modulo p. Combine the coordinate lifts by CRT and impose a even and b odd. Choose M<=a<3M and 0<=b<2M, using the residue classes modulo 2M. The resulting n=a^2+b^2+2 is odd, with M^2<=n<13M^2+2. Moreover
```
2 sum_{i=1}^K log(4i-1) <= log M <= 12 K log m.
```
Hence log n=Theta(m^2 log m), and all window sums, whose logarithms are O(m), are less than n for sufficiently large m. Each side has order sqrt(log n/log log n). Its area reaches the lifted rank bound in order of magnitude. The remaining physical labels are outside this certificate. In particular the (0,0) residual is a norm by construction, so these are represented targets.
