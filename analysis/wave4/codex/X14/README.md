# CORE-X14 · Shared large primes at the same physical target

Public inputs: wave4/integration at f1050a49aada90c8ba54ca72cb50d8cbfd6f2335
and #3844 at c2b9923cb20227dc2415fc4b90d2d8b0d0ed4cb4. The result below is an
actual-target exclusion for a growing class with prime 3 and a moving large-prime
panel. It is independent of the X11 gap and its prime cutoff.

## Physical matching bound

Let n>2 be an integer and let S be the set of distinct numbers 3^c+5^d<n for
nonnegative c,d. If n is itself a shift then it is represented with both squares
zero, so a counterexample must give positive residuals throughout its full
legal menu. Let P>max(3,sqrt(n-2)) be real and let e(n) be 1 for odd n and
2 for even n. Define

    A = {s in S : s<P and s != n (mod 3)},
    B = S intersect [2+2P, n-e(n)P].

For every n and P as above, at most |B| members of A have a shared inert witness
p>=P at n. Here shared means the same prime has positive odd valuation on
the residual of a second distinct shift anywhere in S. Consequently every
cover of S using 3 and inert primes p>=P requires at least
max(0, |A|-|B|) distinct such primes that each witness exactly one shift of
the full menu. This holds for every actual n, with no bound on the modulus
or on the number of singleton primes. In particular, if |A|>|B|, a cover
using only 3 and shared inert primes p>=P is impossible at that n.

Proof. Each positive residual is at most n-2<P^2 and hence has at most one
prime factor >=P, necessarily with valuation one. A prime p>=P witnessing
an anchor s in A has actual residue n mod p = s, which is nonzero. No two
anchors can see the same prime because their positive difference is <P.
A partner t is necessarily larger than s, and t-s is a positive even multiple
of p, since both shifts are even. Thus t>=s+2p>=2+2P. Also n-t is a positive
multiple of p, with quotient of the same parity as n, so t<=n-e(n)P.
Assign each shared anchor any one of its physical partners. Distinct anchors
have distinct witness primes, and no partner can support two primes >=P.
The assignment is injective into B. Prime 3 cannot witness any anchor in A.

## Growing two-dimensional consequence

Fix 1/2<alpha<1 and put P=n^alpha, which satisfies the size hypothesis for all
sufficiently large n. Uniformly in integer n as n tends to infinity, with
H=(log n)^2/(log 3 log 5), the matching bound gives at least

    max(0, (3 alpha^2/2 - 1) H - O_alpha(log n log log n))

required singleton primes in every cover using 3 and inert primes >=n^alpha.
Thus for each fixed alpha>sqrt(2/3), the actual-target exclusion applies to
a class whose singleton allowance can grow as a positive constant times
(log n)^2. More precisely, any allowance <= eta H with
0<=eta<3 alpha^2/2-1 is impossible for every sufficiently large n.
For P=n/(log n)^D, any fixed D>0, the same bound gives
H/2-O_D(log n log log n) required singleton primes.

Proof. For A count the exponent rectangle 3^c<P/2 and 5^d<P/2, restrict to
c>=1 and choose one parity of d such that 5^d != n mod 3. Remove all rows
with c<=1+log_3(log_5 n). The deleted rows contain O(log n log log n)
labels. Remaining labels are distinct. Indeed, if two distinct labels collide,
order their c coordinates by c<c', so d>d'. Factoring 3^c(3^(c'-c)-1)
shows c=v_3(5^d-5^d'). Odd d-d' yields valuation zero. For even d-d'=2m,
v_3(25^m-1)=1+v_3(m): factoring a power with exponent coprime to 3 preserves
the valuation by a geometric sum, and exponentiation by 3 adds one by
expanding (1+z)^3-1 for 3|z. Hence c<=1+log_3(log_5 n), a contradiction.
The rectangle with one d parity has (log P)^2/(2 log 3 log 5)+O(log n)
labels before deletion. Every member of B must lie outside the same
rectangle without parity or row restrictions. Subtract the rectangle's
label count from the encompassing rectangle 3^c<n, 5^d<n to get
|B| <= ((log n)^2-(log P)^2)/(log 3 log 5)+O(log n).
Inserting the two choices of P gives the stated bounds. The sufficient
threshold on n is asymptotic; the finite cardinality bound has no such threshold.

## Inverse lift list

Freeze a full positive menu S on an integer interval [L,U] and take
P>max(3,sqrt(U-2)). For any prescribed anchor s<P, compute the following
list from the entire S, before choosing a target:

- For each t>s in S, take even j with 2 <= j <= floor((t-s)/P).
  Retain it if p=(t-s)/j is an integer inert prime.
- For each integer k from max(j+1,ceil((L-s)/p)) through floor((U-s)/p),
  include (s+kp,p,t).

This is exactly the list of physical targets, witnesses and partners for
that anchor with p>=P. The necessity follows from the preceding proof.
Conversely j=(t-s)/p and k=(n-s)/p give positive divisible residuals,
with valuation one by the size constraint. Intersect the target projections
for any number of prescribed anchors, or group by target and count distinct
anchors to test an unspecified subset. This uses no scan over the interval
and gives the least actual lift by taking the minimum of the intersection.
Each pair contributes at most max(0,floor((U-s)/p)-j) targets. In particular
the cofactor loops are bounded by floor(U/P); they stay polylogarithmic for
P=U/(log U)^D. This is an exact reduction for the stated large-prime regime,
even when the full interval is very wide compared with an individual prime.
It gives no bound for primes <=sqrt(n-2).

## Controls and scope

On the frozen interval [35,48] with P=7, the prescribed anchors 4 and 6
have simultaneous lifts 39 and 48. At 39, p=7 witnesses shifts 4 and 32,
and p=11 witnesses 6 and 28. At 48, p=11 witnesses 4 and 26, and p=7
witnesses 6 and 34. Both primes have nonzero target residue in both cases.
The distinct-prime product 77 exceeds even the right endpoint, yet these
are physical lifts. The anchor conditions do not certify either target as a
counterexample: 39=5^2+0^2+3^2+5^1 and 48=5^2+3^2+3^2+5^1.
The full menu is frozen because the last shift below 35 is 34 and
the next is 52.

Run from the repository root:

    python3 -I analysis/wave4/codex/X14/verify.py

The bound leaves covers with enough singleton primes, other smaller
inert primes, and unbounded mixtures outside this class unresolved.
A303656 is unresolved.
