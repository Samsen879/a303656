# X224 — Signed sections of a Gaussian descent step

Base wave4/integration 8f548b4f0b8222cc48808a6609aefc6d57b082e7.
This is a sharp obstruction for a class of adaptive steps. No settlement.

## Step and exact test

Fix n. Use any two distinct legal shift **values** s<t from 3^c+5^d,
c,d nonnegative. The move is from R=n-s to S=n-t>0. This includes
oppositely moving exponents, with t-s computed before ordering. A zero
residual wins separately. Equal values cannot decrease the residual.

Allow any multiplier in Q(i) of norm R/S. Equivalently choose any
Gaussian integer U+iV of norm RS. Indeed multiplying the rational
multiplier by S gives rational norm RS, hence integral representability
by clearing denominators and using the two-squares theorem. Conversely
divide U+iV by S. The class below asks for existence of an integral
product certificate with a specified projection, without requiring a
given rational multiplier to give this certificate directly.

Set T=n-(s+t)/2, d=(t-s)/2 (here d denotes the half-gap). Then

    T²-U²-V²=d²,   T>d>0.

This preserves the parity of every inert valuation between R and S.
It needs no starting norm. If either residual is a norm so is the other.
A rational square ratio is included by taking V=0.

Choose any signed integer triple (a,b,c) with D=a²+b²>0. Set

    w=aU+bV+cT,   Z=aV-bU,   h=D-c².
    Z²=hT²+2cwT-w²-Dd².
    (hT+cw)²-hZ²=D(w²+h d²).

The first equation for Z² plus

    U=(a(w-cT)-bZ)/D,   V=(b(w-cT)+aZ)/D

integral gives an exact converse for either sign of Z. For h=0 use
the first equation, since the last identity loses information.

## Adaptive obstruction

Count targets 2<=n<=X. Allow all zeros, and all steps for which
|w|<=W, 1<=W<=X. For **each** triple of height <=X^A (fixed A>0),
the counts including all exponent choices are, for every epsilon>0,

    h != 0       O_{A,epsilon}(X^epsilon W)
    h == 0       O_{A,epsilon}(X^epsilon sqrt(XW)).

For any predeclared dictionary of triples sum these bounds, even if
the shift pair, sign, triple and width within its cap are selected
after seeing n and all its factorizations. In particular with X^o(1)
triples and W=X^(1-delta), 0<delta<1, even a first step is absent
at relative density one in every fixed arithmetic progression.
This also holds for n-dependent caps n^(1-delta) with a common
dictionary up to X. Arbitrary further steps and terminal tests cannot
repair that first-step requirement. The counts include all pairs
without requiring that either endpoint is a norm.

For h nonzero this extends the small-coordinate factorization in
[X56](../core-x56-gap-factorization.md) to oblique projections, including
nonsquare D and a moving center -cT. For h zero the exponent changes.
For example T-U is half the squared distance between two Gaussian
representatives when U+iV is their conjugate product. The estimate also
applies when no such representatives exist.

### Proof

There are O(log²(2X)) labels since each power is <=X. This handles zeros
and costs at most a fourth power of a logarithm for pairs. Fix the pair.

For h nonzero set M=D(w²+h d²). If M=0 then h<0 and both squared
terms on the left of the last identity force hT+cw=Z=0, fixing T.
For positive square h and nonzero M, signed factor pairs of M suffice.
Otherwise work in the quadratic field Q(sqrt(h)) and its maximal order.
The element hT+cw+Z sqrt(h) generates an ideal of norm |M|.
Unique factorization of ideals gives at most tau(|M|) such ideals
(at a split prime of exponent e there are e+1 allocations, otherwise
at most one). Generators differ by units. In an imaginary field there
are at most six units. In a real field both conjugates are polynomially
bounded in X and bounded below in absolute value by the reciprocal
bound, since their product is a nonzero integer. Absolute values of
distinct generators up to sign in one embedding are multiplicatively
spaced by at least (1+sqrt(5))/2, by the integer trace and norm ±1
of their unit ratio. Thus O_A(log(2X)) suffice per ideal. Each element
fixes T. The elementary divisor bound tau(m)=O_eta(m^eta) for every
eta>0 now gives the claim after summing w.

For h=0, c is nonzero, cw>0 since |aU+bV|<|c|T. Put q=|c|, j=|w|.
Then |Z|<=sqrt(2qjX) and Z²=-j²-q²d² modulo qj.
The number of roots of x²=B mod m is at most
4^omega(m) sqrt(gcd(B,m)), where omega counts distinct prime factors.
Indeed at p^e a zero right side has p^floor(e/2) roots, and a
nonzero one needs even valuation 2r and has at most 4p^r roots
by reducing to unit roots. Write g=gcd(q,j), q=gQ, j=gJ.
Then gcd(j²+q²d²,qj)=g² gcd(d²,J), since Q,J are coprime.
Counting in the interval for Z and recalling each Z fixes T gives

    O(X^epsilon [1+sqrt(X/(qj))] g gcd(d²,J)^(1/2))

per j (with arbitrarily small epsilon). For the term with square root,
use g<=sqrt(qg) and j=gJ, then sum over g|q and J<=W/g.
The inequality

    sum_{J<=Y} gcd(d²,J)^(1/2) / sqrt(J) <= 2 sqrt(Y) tau(d²)

follows by summing over divisors of d². For the constant term use
sum_{J<=Y} gcd(d²,J)^(1/2)<=Y tau(d²) in the same way. This costs
O(X^epsilon (sqrt(XW)+W)) after absorbing divisor factors, as claimed.

### A logarithmic refinement off the null cone

For each fixed triple with h nonzero, even W=X/log(X)^200 gives
density zero. Here are details to avoid using a power loss in W.
Assume X large and X^0.8<=W<=X. Ignore the at most two w per pair
giving M=0. Write m=|w²+h d²|<=W³. Since D is fixed it suffices
to bound the sum of tau(m) over w. We have

    tau(m) <= 4 sum_{k|m, k<=W} tau(k)^5.

Indeed discard at most two prime factors >W with multiplicity, then
group the other prime factors greedily into consecutive blocks of
product <=W. Adjacent blocks together exceed W, so six blocks are
impossible. Use submultiplicativity and the largest block divisor
count, allowing the empty product.

Let rho(k) count roots of w²=-h d² modulo k. Summing the displayed
bound over |w|<=W costs at most

    12 W product_{p<=W} (1 + sum_{e>=1} (e+1)^5 rho(p^e)/p^e).

For odd p, rho(p)<=2 and rho(p²)<=p. At higher e use
rho(p^e)<=4p^floor(e/2) as above. The terms with e>=3 thus cost
O(1/p²) uniformly. The local factor is at most
1+(64+243)/p+O(1/p²), which by itself gives a larger exponent.
To retain the smaller exponent observe that rho(p²)<=2 unless
p divides h d. These exceptional primes contribute an extra factor
exp(O(sum_{p|hd} 1/p))=log(X)^o(1). Indeed split at log X, using
sum_{p<=Y} 1/p <= exp(1) * log(1+log Y) by comparison
with log zeta(1+1/log Y), and O_h(log X) prime factors above.
Applying that same bound
at Y=W gives a product <= log(X)^(64 exp(1)+o(1)). The four
logarithms for exponent choices and one for units still leave the
total o(X) at the stated width. This argument uses only the Euler
product for real arguments >1 and the integral bound for zeta.

## Sharpness in powers, with genuine norm endpoints

For every fixed 0<delta<1 and W=X^(1-delta), both exponents are
attained up to X^o(1) by single triples on the same progression n even,
already for s=2,t=4. We give the construction in detail.

Take a large scale L and 1<<B<=L. Choose a primitive vector e with
both coordinates odd in [sqrt(B)/10,sqrt(B)/5]. There are >>B such
vectors by Möbius inversion over odd common divisors (main density
one quarter times the product of 1-1/p² over odd primes, error
O(sqrt(B) log B)). Solve

    z dot e = 1-|e|²/2.

The solutions form a line of spacing |e| at distance <=|e|/2 from
zero for |e|²>=2. The annulus sqrt(L)/3<=|z|<=2sqrt(L)/3 contains
>>sqrt(L/B) solutions, since each chord on one side has length at
least sqrt(L)/3 and |e|<=sqrt(2L)/5. The dot product is even by
odd squares modulo 8, so |z|² is even. Put n=4+|z|², S=|z|²,
R=|z+e|²=S+2, U+iV=conj(z)(z+e). For fixed n at most X^o(1)
pairs occur for L<=X, by r_2(m)<=4 tau(m) at each endpoint.
Thus L=X,B=W gives >=sqrt(XW) X^(-o(1)) targets with
T-U=|e|²/2<=W, the null triple (-1,0,1).

For the non-null triple (1,1,0) start with L=B=W/4. This supplies
W X^(-o(1)) distinct seeds with |U+V|<=sqrt(2)T<W. Iterate

    (T,U,V) -> (3T+2U-2V, 2T+2U-V, -2T-U+2V).

This integral invertible map preserves T²-U²-V²=1, odd T and U+V.
First change both spatial signs if needed so U-V>=0. Then U'-V'
equals 4T+3(U-V), and 3T<=T'<6T. Stop at first T>=X/8, so n=T+3<=X
for large X. The positive even factors T±1 have gcd 2 and product
U²+V², hence are individually norms. Each final T has X^o(1)
possible spatial pairs and O(log X) iteration counts. Inversion thus
loses only X^o(1) in the number of distinct targets. In this family
both final coordinates have order X despite the small signed sum.

These are existence counts on a progression, not coverage of it.
The proof leaves unrestricted projections, arbitrary terminal norms
and the fixed-n existence problem open. A chain of parity-preserving
steps within a blocked class would remain blocked throughout.

## Replay

Run `python3 verify.py` in this directory without optimization.
Expected counts for negative, null and positive h are 1512, 192, 4848.
The vector fixture has 8 distinct seed targets and 18 final targets
from all orientations, with extrema 1387372 and 7256214. Trial
division verifies endpoint normhood separately. The blocked example
at n=31 shows why an edge need not certify a norm. These finite
checks illustrate the proof and do not sample a target interval.
