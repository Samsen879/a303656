# A factorization-free inert character on reduced order-two forms

**The original rank-7 cofactor \(C\) remains UNKNOWN.** The signed class-group test gives a factorization-free way to decode an odd-inert obstruction from a supplied order-two class. On the literal discriminant \(-4C\), I verified that there is an order-two class outside the known dyadic subgroup. I did not obtain a representative of that additional class.

### Exact test on order-two classes

Let \(n>4\) be odd with \(n\equiv1\pmod4\), and let \(G=\operatorname{Pic}(\mathbb Z[\sqrt{-n}])\). A divisor \(d\mid n\) is *saturated* if \(\gcd(d,n/d)=1\), so it contains the full power of each prime it meets. Every element of \(G[2]\) gives an unordered saturated split \(n=de\) by reading its canonical reduced primitive form \([a,b,c]\):

| Reduced form | Saturated split |
|---|---|
| \(b=0\) | \(d=a,\ e=c\) |
| \(b=a\) | \(d=a/2,\ e=2c-a/2\) |
| \(a=c\) | \(d=a-b/2,\ e=a+b/2\) |

The sign \(\lambda=(-1)^{(d-1)/2}\) is a character on \(G[2]\). **It is trivial on all of \(G[2]\) exactly when \(n\) is an ordinary sum of two squares**, including imprimitive representations. A single negative value gives a rigorous obstruction. The extracted saturated block is \(3\bmod4\), so it contains some prime \(3\bmod4\) to odd valuation in \(n\). Verifying this certificate requires just division, a gcd, and a residue modulo four.

To prove the test, write \(w=\sqrt{-n}\), \(J_d=(d,w)\), and \(T=(2,1+w)\). The generators of \(J_d^2\) give \((d)\) because \(\gcd(d^2,n)=d\), and \(T^2=(2)\) because \(n+1\equiv2\pmod4\). The diagonal forms \([d,0,e]\) describe \(J_d\), with complementary divisors giving the same class since \(J_n=(w)\). The form \([2d,2d,(d+e)/2]\) describes \(TJ_d\), as \(TJ_d=(2d,d+w)\). In the \(a=c\) case, an integral change of basis gives \([2d,2d,a]\), reducing it to the second row of the table. Primitivity gives \(\gcd(d,e)=1\) in each case. These cases exhaust \(G[2]\), since inversion flips the middle coefficient and an interior reduced form is unique. [Canonical reduction and form composition](https://flintlib.org/doc/algorithms/number-theory/binary-quadratic-forms.html)

The diagonal classes are distinct up to complement by the same uniqueness. The dyadic class is outside the diagonal subgroup. If \(TJ_d\) were principal, choose \(d\le\sqrt n\). Its integral generator would have norm \(2d<n\), forcing its \(w\)-coordinate to vanish, whereas \(2d\) is a nonsquare. Multiplication of diagonal classes takes the symmetric difference of their prime-power supports. Since \(n\equiv1\pmod4\), complementary supports have the same sign. This proves the character formula. Testing a singleton \(d=p^{v_p(n)}\) proves the equivalence with the two-square theorem.

### What relation saturation would supply

Given a **certified generating set for \(G[2]\)**, successively split \([n]\) by gcd with each decoded \(d\). The final blocks are exactly the full prime powers of \(n\). If two distinct primes remained together, every generator would give them the same membership bit. Every symmetric difference would then keep them together, contradicting the singleton class. Thus a complete order-two basis provides enough information to factor \(n\). An incomplete basis can still give an immediate negative certificate.

A certified presentation of a subgroup \(H\) of **odd index** in \(G\) suffices, since \(H[2]=G[2]\). Smith normal form of its full relation lattice gives the needed generators. This identifies the missing input precisely. Verified relations and a bounded search do not certify that odd index. The \(n=69\) control below also shows that an order-two class which is itself a square can have negative sign. The new sign is therefore different from a test for membership in \(G^2\).

For the literal 832-bit \(C\), base \(2\) gives a Fermat compositeness witness, and exact integer-root tests exclude every perfect power. Thus \(C\) has at least two distinct prime divisors, so \(G[2]\) has at least four elements. The dyadic form decodes to \((1,C,+1)\), and the reduced nearby-\(M=C-2370^2\) anchor is strictly interior with nonzero middle coefficient. Those two computations leave the additional order-two direction and its sign undetermined.

### Standalone replay


Run `python -I -B verify.py`. Root replay passed all form controls and checked the literal composite, not-a-perfect-power input. The existence of another order-two direction is known; its representative and sign remain unknown.
