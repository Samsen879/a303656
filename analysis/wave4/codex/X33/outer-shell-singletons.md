# CORE-X33 — Outer-shell valuation budget and genuine singleton CRT panels

Inputs: [#3860](https://github.com/Samsen879/a303656/pull/3860) and
[#3857](https://github.com/Samsen879/a303656/pull/3857). The first charges
all hits of primes having a short exponent displacement. The second
bounds exceptional high primes with small stepped order or dividing n.

## 1. Fixed-target bound for distant sharing near the top of the shift range

Fix n and any finite set W of physical shift values s=3^c+5^d<n.
Write r_s=n-s, t=min W, and let P>=2 be real. Repeated exponent
representations of a shift can be collapsed since they have identical
residuals and are simultaneously covered. For each inert prime p>=P,
let m_p count the s in W with v_p(r_s) odd. Set
E={s in W:s>=t+P}. Define J to be the sum of v_p(r_s) log p over those
primes with m_p=1 whose unique odd hit s belongs to E.

Then
```
J + sum_(p>=P, m_p>=2) (m_p-1) log p
    <= sum_(s in E) log(n-s).
```
All shared-prime sums here are over inert primes. The same bound holds
with the shared term replaced by the following stronger sum. For each
p and integer j>=1, count the odd hits of valuation at least j, calling
the count m_(p,j), and use sum_(p,j) max(m_(p,j)-1,0) log p.

Indeed, at each level j, those hits are congruent modulo p^j. When
there are two or more, every one after the smallest shift is at least
t+p^j and lies in E. Charge one log p at this level to each such hit.
The total charged to a residual at p is at most its exact valuation
times log p. The singleton term uses disjoint primes at each residual.
A valuation of zero is never charged, and a zero residual would itself
give a representation before applying the bound.

For a rectangle with 3^c,5^d <= n^beta, 0<beta<=1, in one step-M
class, let L=log n and P=exp(beta L-L^gamma), where 0<gamma<1.
Every shell shift has a label with at least one of c log 3 or d log 5
in [beta L-L^gamma-log 2, beta L], since max(3^c,5^d)>=s/2.
Thus the shell has O_beta((1+L/M)(1+L^gamma/M)) labels. The same bound
applies to its number of values. For M=L^o(1), its residual log budget
is O_beta(L^(2+gamma)/M^2). The log mass of distinct shared primes
p>=P has this upper bound. Their total odd incidence count is
O_beta(L^(1+gamma)/M^2) by m<=2(m-1) for m>=2 and log P~beta L.
These estimates apply in particular to distant shared primes and
require no order or displacement cutoff. For beta=1 the rectangle
contains the full physical menu, and M=1 is allowed. For beta<1,
sharing is relative to the specified rectangle or subset W. At
P=exp(L^alpha), alpha<1, in a fixed-beta rectangle the same shell can
contain essentially the whole menu, so this argument alone gives no
power saving there.

## 2. A singleton CRT panel with a certified scale gap

Let S={s_1,...,s_K} be any nonempty finite set of distinct legal shift
values >2. Put B=K+ceil(log(max S))+10. For all sufficiently large B,
one can choose distinct inert primes p_i in [B^5,2B^5] such that:

* There exists n>max S with n=2+a^2+b^2 and v_(p_i)(n-s_i)=1 for every i.
* Each p_i divides the positive residual at exactly one distinct
  physical shift value on the ENTIRE menu of this n, namely s_i.
* Every m>max S satisfying the K assigned exact valuations obeys
  m>=product_(i<K) p_i. The assertion for K=1 uses the empty product.
* The constructed n satisfies log n <= 10B+40K log(2B).

To prove this, take X=exp(10B+40K log(2B)). For each s_i forbid all
primes dividing a nonzero difference s-s_i with s a legal shift
value <=X. There are O((1+log X)^2) labels below X and the absolute
value of each difference is <=X, so the forbidden set has
O((1+log X)^3)=O(B^3 log^3 B) distinct primes (using log 2 as a lower
bound on the log of any prime). The standard prime number theorem
for the fixed residue class 3 mod 4 gives asymptotically
B^5/(2 log(B^5)) choices in [B^5,2B^5]. This supplies the choices
after discarding the forbidden primes and earlier choices. These
existence bounds use no enumeration of targets.

For K>=2, let R be the product of the first K-1 assigned primes.
The first K-1 congruences m=s_i mod p_i have at most one simultaneous
solution m_0 in [1,R). On the last prime choice, also forbid divisors
of m_0-s_K if such a solution exists and the difference is nonzero.
This adds O(log R+log(max S)) primes. If the difference is zero,
m_0 already fails the last exact valuation. Hence the asserted lower
bound follows from excluding the actual smaller lift, with no
comparison between a modulus and the size of the shift differences
used as a substitute.

Impose n=s_i+p_i mod p_i^2. Since 2 is among the shift values <=X,
p_i does not divide s_i-2. The desired unit s_i+p_i-2 is a sum of
two squares modulo p_i^2. Indeed the norm on F_(p_i^2)^* maps onto
F_(p_i)^* (its exponent map is x -> x^(p_i+1)). Lift a solution by
adjusting a coordinate that is nonzero mod p_i, whose derivative
twice that coordinate is a unit. Apply CRT to the two coordinates
separately modulo Q=product_i p_i^2. Choose 0<=b<Q and take a
representative of the a class with sqrt(max S)<a<=sqrt(max S)+Q.
Then n=2+a^2+b^2>max S and n<=2+2 max S+3Q^2<X by the bounds on Q
and the definition of X. Every designated valuation is exactly one.
For any other legal shift value s<=n, p_i cannot divide s-s_i by
construction, so it cannot divide n-s. Thus the singleton assertion
holds on the actual full menu. If one shift has multiple labels the
prime hits all copies of its one residual, as it must.

For example, one can take S to be the distinct values with both
exponents in [1,h]. Here log(max S)=O(h) and K is of order h^2:
to see the lower bound, take c<=h and d>=ceil(0.9h), for sufficiently
large h. The entire range of the 3-powers is shorter than the
smallest gap between the corresponding 5-powers. This gives
Theta(h^2) distinct values. The constructed targets have log n of order
K log K by the upper and lower bounds. The actual physical menu has
Theta((log n)^2) distinct values by the same separated-rows argument
on a suitable inner rectangle. Thus the panel has vanishing relative
size even though each assigned prime is a genuine singleton and
every assigned hit has odd valuation. The shift 2 explicitly succeeds.

This proves a linked budget at the upper end of the prime range
and an exact scale separation for constructed local singleton panels.
It leaves intermediate distant sharing and arbitrary full-menu
singleton covers open.
