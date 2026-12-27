# CORE-X15 · Dyadic reach and the two-inert-prime threshold

Public input: wave4/integration at
`3527c651322b536cc2c9c5deb5c29955b66f9f09` and
[#3842](https://github.com/Samsen879/a303656/pull/3842) at
`b0eda167cac1d9e43fc2fbe5e2e9600e78e37826`.
The latter bounds raw midpoint charging on nearby odd parts
congruent to 5 modulo 8. Here the shifts and normalizations are
chosen at the target itself.

## 1. Actual large shifts in each reachable dyadic type

Let n >= 6 be an integer, e >= 0 with the parity restriction
that e=0 requires odd n and e>=1 requires even n, and let
r be 1 or 5. Set D=floor(log_5(n/4)). If
D+1 >= 2^(e+1), there are at least floor((D+1)/2^(e+1))
distinct actual shifts s in (n/18,3n/4] with
n-s = 2^e w, w congruent to r modulo 8.

Choose the parity of c to make n-3^c-2^e r congruent to 1
modulo 4. Such a parity exists because n-2^e r is even.
Take the largest 3^c <= n/2 in this parity, which exists and
is >n/18. The powers of 5 form exactly the group of residues
1 modulo 4 modulo 2^(e+3), and have period 2^(e+1).
Indeed, v_2(5^(2^j)-1)=j+2 by squaring, since the added
factor 5^(2^j)+1 is 2 modulo 4. Thus precisely one d class
modulo 2^(e+1) gives 5^d congruent to n-3^c-2^e r.
Count actual d in [0,D]. The claimed congruence forces the
specified valuation and odd part, since n-s>0.

## 2. An adaptive sufficient condition

At any n>1, accept a legal shift s=n directly. For each s<n,
discard an odd part w congruent to 3 modulo 4. In a remaining
row, remove any certified split prime powers and any certified
even inert prime powers. Here split and inert mean primes
1 and 3 modulo 4 respectively. Call the remaining odd integer u.
Then u is 1 modulo 4, and the row represents n if and only if
u is a sum of two squares, by the two-square theorem.

For any real B>=1, inspect inert primes <=B in u, rejecting on
any odd valuation and removing the even powers. Write v for
what remains, and let P<Q be the first two inert primes >B.
If v<PQ, accept. Indeed, the number of distinct inert primes
with odd valuation is even, since v is 1 modulo 4. A positive
number of such primes would force v>=PQ. This is an exact uniform
size threshold with the stated information: v=PQ survives the
screen and fails at equality. In particular, without any known
factorization, checking to sqrt(w) suffices for every row, while
the row-dependent product bound and certified stripping may
allow earlier acceptance. The zero residual and both odd-part
classes 1 and 5 modulo 8 enter this criterion.

## 3. Simultaneous failure of a fixed prime screen far from both ends

Fix real B>=1 and choose two distinct inert primes p,q>max(B,5).
Let L be the least common multiple of p(p-1)/2, q(q-1)/2, and
(ell-1)/2 for all inert primes ell<=B other than 3. Put R=2L
with L odd. There exist x0,y0 and M>0 such that for all
sufficiently large integers t the represented targets
n=(x0+Mt)^2+y0^2+10 have the following property.

For every e>=3, r in {1,5}, and positive c divisible by R, there
is one class of d/R modulo 2^e such that every nonnegative d
in that class with s=3^c+5^d<n has odd part w congruent to r
modulo 8 and v_2(n-s)=e. All such rows have v_p(w)=v_q(w)=1
and no inert prime <=B divides w. In particular, for every fixed
e and r the same targets have at least
floor((D_R+1)/2^e) distinct such shifts in
(n/(2*3^R),3n/4], where D_R=floor(log_5(n/4)/R). For any fixed
0<alpha<beta<1 they also have Omega((log n)^2) distinct such
shifts in [n^alpha,n^beta], with constants allowed to depend on
the fixed parameters.

Proof. Prescribe n=2 modulo 8, n=0 modulo each inert ell<=B,
n=2+p modulo p^2, and n=2+q modulo q^2. These are compatible
with n=x^2+y^2+10: use x=y=0 modulo 8. Modulo each odd prime
in the conditions, the required norm is a unit. For any odd
prime l and unit u, the sets of squares and of u minus squares
each have (l+1)/2 elements and intersect. At least one coordinate
of a resulting solution is nonzero and adjusting it by a multiple
of l lifts the norm to the required class modulo l^2 if needed.
Apply CRT to the two coordinates and keep y fixed. The shift
10=3^2+5^0 gives an explicit representation for every target.

For c,d multiples of R with c>0, Euler's theorem gives s=2
modulo p^2,q^2 and modulo each inert ell<=B other than 3.
Modulo 3, if tested, s=1 because d is even. This proves the
odd-prime conditions, also after dividing by 2^e. Because c is
even, 3^c=1 modulo 8. The powers of 5^R run through the group
1 modulo 8 modulo 2^(e+3), with order 2^e, since L is odd.
The residue n-3^c-2^e r is in that group. This determines
the single required residue of d/R, independently for each c.

For the macroscopic interval take the largest 3^c<=n/2 with
positive c divisible by R. Then 3^c>n/(2*3^R). Count d/R
from 0 through D_R in the prescribed class. For the rectangle
take all eligible c with n^alpha<=3^c<=n^beta/2, and choose
the eligible d with 5^d<=n^alpha/2. For sufficiently large n
each of these two choices has order log n possibilities, uniformly
over the possible classes of d/R for fixed e. The intervals
[3^c,3^c+n^alpha/2] are disjoint for distinct c since consecutive
eligible powers differ by at least (3^R-1)n^alpha. This proves
the distinct shift count and the stated bounds.

The construction shows why fixed small-prime information and
dyadic reach alone cannot certify those submenus, even when the
shifts are macroscopic. It leaves open whether at every target
some actual row passes the adaptive size test at an analytically
controlled cost. Its represented targets do not rule out a
full-menu positivity argument. The replay checks only constructed
controls and the given large target at shift 3128, through a
direct sum-of-squares identity.

Replay with `python3 -I verify.py`.
