# Exact common component depths on the D13 Kummer stock

The result concerns the fixed receiver with tag 1694572635 and the original
j=1 state-1 signed key (633313,17). Its reduced owner-31 stock M has 3,635
bits. Both original seven-row anchors replay. The computation certifies
no new divisor of genuine M and leaves all 44 open signed keys as they were.

## The threshold theorem

Let P be a monic integer polynomial of degree d, let M be a positive
integer, and put A = Z[X]/(P). For any f,g in A let T_f,T_g be their
multiplication matrices on the power basis, and let C=[T_f T_g M I_d].
Let s_1 | ... | s_d be the positive Smith invariants of C. All divide M.

For each p^e exactly dividing M at which P mod p is squarefree, write its
distinct irreducible factor degrees as d_i. Write f_i,g_i for f,g on
the corresponding unramified p-adic components and set

    h_i = min(e, v_p(f_i), v_p(g_i)),    v_p(0) = infinity.

The valuations v_p(s_j) are exactly the sorted list of h_i with each h_i
repeated d_i times. In particular v_p(s_1) is the common depth on every
component and v_p(s_d) is the maximum depth attained on one component.
At level a, 1 <= a <= e, there are sum_{h_i >= a} d_i geometric roots
over the corresponding unramified splitting ring. Their labels can be
recovered by factoring P modulo the given p and lifting the distinct
roots. The invariant factors give the degrees-weighted histogram
without factoring M. If every d_i=1, they give the exact number of
ordinary scalar roots of P,f,g modulo p^a by the same count. If P is
irreducible of degree greater than 1 modulo p, there are zero ordinary
scalar roots, while the depth on its extension component is still
measured. At a mixture of residue degrees the histogram can forget
which components have degree one.

Indeed A tensor Z_p is the product of the rings of integers of the
unramified extensions of degrees d_i, by the coprime Hensel
factorization. In each factor the ideal (f_i,g_i,p^e) is (p^h_i).
As a Z_p-module the quotient in that component is (Z_p/p^h_i)^d_i.
This proves the formula and the root count. A lifted simple root is
unique through the given residue root at every level. Exponents above
e are truncated by construction. The Smith quotient remains exact at
ramified primes, but this interpretation as simple component depths
requires squarefree reduction.

A second description of s_d is the least positive scalar in the ideal
(f,g,M) in A. It annihilates A/(f,g,M) exactly when it kills 1, and the
annihilator of the finite abelian quotient is (s_d). In fact s_1 is
gcd(M, all coefficients of f and g in the reduced power basis).

For D13 take P=X^17-3. Every genuine prime of M has exact order 5168
for 3. In particular it exceeds 34 and P is separable there. The original
order proof gives the alternatives of 17 linear factors when p=1 mod 289
and a single irreducible degree-17 factor otherwise. Thus the complete
prime-power part of M supported on uneven common depths is obtained as

    gcd(M, (s_d/s_1)^bit_length(M)).

Use a modular power for this gcd. Every prime in that divisor is in the
split class, so the divisor is coprime to its complement and misses the
entire p=188 mod 289 native singleton class. A unit tells us that all
components agree in depth at each stock prime for the supplied f,g.
Split primes can also have equal depths. The formula extracts uneven
depths only, and it is a criterion for seeking a split, with no guarantee
that a chosen input realizes one.

## Why even a joint resultant can confuse depth

Write N_P(u)=det(T_u)=Res(P,u). Assume P has squarefree reduction at each prime dividing M and every such prime exceeds 2d. Then

    gcd(M^d, N_P(f+j*g+j^2*M) for j=0,...,2d) = product_j s_j.

For each fixed p and component i, divide f_i+j*g_i+j^2*M by p^h_i.
At least one coefficient reduces to a nonzero element of its residue
field, including when both values are above the cutoff e. Each reduced
degree-at-most-two polynomial excludes at most two scalar residues.
There are at most d components, so at least one of the 2d+1 distinct
test residues avoids every exclusion simultaneously. All evaluations
have norm valuation at least sum_i d_i*h_i, and the selected one
attains equality. The minimizing j can depend on p. The gcd computes
the sum for each p independently.

The squarefree hypothesis is necessary for this volume formula, not for the Smith quotient. For ramified P=X², f=X, g=0 and M=p^e with p>4, the Smith invariants are (1,p^e), while the norms of X+j²M are j⁴M² and the displayed resultant gcd is M².

The linear family f+j*g without the M term can accumulate depth above
the cutoff from a single component. The augmented identity corrects
that effect and returns volume rather than the scalar threshold.
At the certified projected split prime q=290232266016971801777 with
cutoff four, two common components at depths (1,1) and a single
common component at depth (2) both have resultant valuation 2.
Their maximum common root depths are respectively 1 and 2. In a
third control two raw valuations of 6 produce linear gcd depth 12,
capped volume 8 and maximum depth 4. Two individually vanishing
norms on disjoint split components have common depth zero. The exact
certificate also shows why the mixed-degree profile alone cannot
recover scalar roots. For P=X(X-1)(X^2-2) at p=3, selecting both
linear components and selecting the quadratic component yield the
same profile (0,0,2,2), yet respectively have two and zero scalar
common roots modulo 9.

## Proof-carrying computation

The determinant gcd of f and g removes only primes where at least
one multiplication matrix is invertible. Saturating the remainder
inside M preserves the full p^e on all remaining primes. Call that
modulus m. The generator works over Z/m with [T_f T_g], using modular
invertible row and column moves. It reduces new pivots to gcd(pivot,m)
with a unit scalar chosen by CRT. An obstruction to forming a diagonal
pivot produces a strict proper gcd divisor, so the procedure
terminates without factoring m or searching polynomial coefficient
vectors. The residue matrix has d rows and 2d columns.

Each certificate records s, a d-by-d left matrix U, and a 2d-by-d
matrix W. The independent verifier checks all s_i divide m, form
the stated divisibility chain, and gcd(det(U),m)=1. It checks every
row i of U[T_f T_g] is divisible by s_i. It then checks

    U[T_f T_g] W = diag(s) mod m.

The two containments identify the image with the exact diagonal
submodule, so validity does not depend on the generator's pivots.
The verifier additionally re-evaluates the native checks, the
resultant volume and the explicit Hensel slots as appropriate. It
rejects a one-entry mutation of W. Both paths use the Python standard
library. On the genuine M the previously pinned primitive short
annihilator has norm 97*q, coprime to M, so the genuine stock row
has all invariant factors equal to 1 without any Smith traversal.
The mixed control adjoins q^4 and 149873^3 to the real stock. Neither
adjoined prime divides reduced M. At the latter removed primitive
order-5168 prime the degree-17 component has common depth exactly 2,
hence contributes seventeen copies of 2 to the profile.

## Native boundary and non-overlap

The pinned projected p=219025005230123113870193 has exact owner-class
congruence and passes the recorded 17^3,19^2,41^2,4297^2 square gates.
The receipt keeps the inclusive endpoints, original E, exact phase
and N mod (E*p). This remainder is nonzero. The quotient k=N/(E*p)
and integer-square verdict are therefore not supplied at that address.

A different original phase supplies a stronger negative control. At
the genuine integer divisor
6065816916062199861209125813070686788456503315399162885777
the quotient k=N/e is an integer, both e and k satisfy their actual
physical cuts, the signed chart has positive trace and tag 17, and
the lower radicand has exact local phase j=2. The literal calculations

    T = g*k - 13*H*e,
    lower = sigma - T*T,
    upper = sigma + 52*A - T*T

put both radicands strictly between consecutive squares. The verifier
checks the cuts against the archived signed bridge endpoints. The
native receiver reconstruction independently verifies the two signed
Gaussian identities, heads, ordinary height, all 49 valuations and
all 42 inert conditions at the two actual seven-row anchors.

Reviewed source boundary:

- SignedDigitCRT.lean, SHA-256
  cce3073bcc697ba9bf479af93a95215a097586d40ab271d0f4ad29897dcba589,
  glues represented signed root pairs and padded quotient digits
  across moduli. Its native README fixes the #3338 control at
  cf6848ebfaf0efc0c2e532165b667868e7e2936c.
- Web R7-01 archive SHA-256
  0fbd4335ff6422f9ced11c90055478418b12d4e8496e4b64ac4912be1c8514aa.
  Its README and source-algebra proofs classify rational norm-one
  source transformations and their integer endpoints.
- Web R7-02 archive SHA-256
  d165db3a1449c8cb004e291588f171a4cd290e95fd4ae90c8a4d4b531e49e6b1.
  Its README and Kummer classification concern square classes on
  elliptic quotients of the actual genus-five curve and subgroup
  integral lifts. Its Kummer conditions concern a different algebra.

The result here computes the exact image of the two-generator
multiplication ideal in the degree-17 stock algebra. It leaves the
original N/e and both square equations as separate requirements.

## Replay

The dependency directory is the common parent of the previously
pinned source trees and the small immutable fixtures listed in
replay.py under PINS. The fixture files themselves are not duplicated.
Neither predecessor stock products nor the 17-dimensional box are run.

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py DEPENDENCIES --verify proofs.json | cmp receipt.json -
    python3 -I -B replay.py DEPENDENCIES --generate /new/proofs.json | cmp receipt.json -
    cmp proofs.json /new/proofs.json

The generator creates the named proof path exclusively. The verifier
and the arithmetic do not require network access.
