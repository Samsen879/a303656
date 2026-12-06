# Exact denominator certificate for the D13 shared product

The pinned engine is [#3453 at b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4](https://github.com/Samsen879/a303656/tree/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348). Its suffix calls the original [fast progression interpolation at #2691](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp). The checker authenticates both files, the #3453 caller, and the five remaining original inputs.

## Proof of the exact unit condition

Work in R = Z/MZ for the literal stock M > 1. An interpolation request uses
degree k, scale lambda, translation alpha, and count c. For c > 0 the
engine inverts the product of D_t = alpha + lambda*t over integers
-k <= t <= c-1. It separately inverts lambda when lambda != 1.
The prefix and backward update yield every D_t inverse. A product is a
unit exactly when each factor is a unit in this commutative ring.

The shared schedule has mask size m, power-of-two width d >= 2, and final
degree bound K = m*d. Initialization inverts K!. Its individual factors
supply every factorial inverse, so interpolation on 0,...,k is unique
for k <= K. For example, the Vandermonde determinant is a product of
positive node differences at most K and hence a unit.

At each h = 1,2,4,...,d/2, let k = h*m.

- The right call uses (alpha, lambda, c) = (h, d, 2*k+1).
  Each D_t equals h*(1+(d/h)*t), with -k <= t <= 2*k.
  Both h and d are units from K!.
- The left call uses (k+1, 1, k). Its D_t are exactly 1,...,2*k.
  They are units from K!.
- For an exterior shift mu != 0 and full block count B_mu, the final
  call has degree K and (alpha, lambda, c) = (mu, q*d, B_mu).
  Its D_t are mu+q*d*t for -K <= t <= B_mu-1; q must also be a unit.
  For mu = 0 the engine reads the table directly and skips this call.

Consequently the schedule's inversions all exist iff the gcd with M of

    K! * q^[there is a nonzero mu]
    * product over h and -hm <= t <= 2hm of (1+(d/h)*t)
    * product over nonzero mu and -K <= t <= B_mu-1 of (mu+q*d*t)

is 1. This equivalence concerns the displayed divisions. For example,
a genuine target might coincide with a source node and admit a direct
read even though a different interpolation implementation would fail
at a denominator of zero. The modulus need not be factored. The replay
checks the literal expanded stream and the reduced stream separately,
and supplies a modular inverse of the exact reduced residue.

## Why a faithful product receipt composes

For a requested output x = alpha/lambda + j and polynomial F of
degree at most k, write Lagrange evaluation as

    lambda^(-k) * product over r=0,...,k of D_(j-r)
    * sum over i=0,...,k of
      F(i) * (-1)^(k-i) * (i!*(k-i)!)^(-1) * D_(j-i)^(-1).

Indeed, x-r = D_(j-r)/lambda, and the unit node differences give the
ordinary Lagrange weights. The convolution coefficient at k+j uses
the inverse-buffer position k+j-i, exactly the entry for D_(j-i).
The common product slides by deleting D_(j-k) and adding D_(j+1).
This gives the weighted sum over the composite ring.

For the mask J, put b=c*q, and define

    P_h(X) = product over 0 <= v < h and j in J
               of (a + b*(j + w*(v+X))).

The source stores P_h(d*x) for integer nodes x. The right call gives
P_h(d*x+h) and the left call extends P_h(d*x) past the old nodes.
The identity P_2h(X) = P_h(X)*P_h(X+h) gives the new table. A final
shift x + mu/(q*d) makes each factor literally

    a + c*(w*mu + q*(j + w*(v + d*x))).

For eta = w*mu and the exact physical index window 0 <= t < n, put
t = eta+q*i. This gives lo = -floor(eta/q) and
hi = floor((n-1-eta)/q). Since -w < lo <= 0, the leading fringe has at
most one period; the complete blocks cover [0,B_mu*d*w), and the final
fringe covers [B_mu*d*w,hi+1). Restrict each to the distinct mask J.
The count for residue j is floor((hi-j)/w)-floor((lo-1-j)/w).
This proves disjointness, exact coverage and the product identity,
including a shortened fringe. At this point faithful block and fringe
products compose by ordinary modular multiplication.

This certificate checks the hypotheses about units and geometry. An
actual residue additionally needs faithful sample values, exact
convolutions and fringe multiplication, linked to the authentic
execution. The denominator residue is a different quantity from the
candidate product. The original packed integer implementation and GMP
behavior are outside this independent replay. The fixture uses an
independent small scalar product to check the resulting receipts.

## Native scope and controls

The check reconstructs all four 53-depth-two parents and the four
4297 residues of phase 1348 for the original (443713,17), state-1
owner-31 singleton. It retains the literal N/E quotient, signed phase,
physical endpoints, and exact 208-entry mask at each parent.
The replay checks 726,080 denominator factors with multiplicity,
or 621,212 after algebraic reduction. All four batches have gcd 1
with the authentic 3,635-bit stock. The maximum absolute literal
operand is 3,660,905,727, at root 199 and mu=769. The exact value is
769 - 275008*13312. This exceeds the signed 32-bit range, so a port
cannot substitute 32-bit signed arithmetic for the denominator slots.
The 16 cells account for 2,631,908,384 addresses. This replay evaluates
none of those production candidate products.

The mod-899 control shares a table across mu=0,1,2. Its exact residues
are 699, 589, and 0, with gcds 1, 31, and 899, although every needed
inverse exists. Modulo 377 the factorial and table setup pass, but
the final translated difference 1+6*2=13 is a nonunit. With q=29
and M=899 the translated differences are units but the scale 58
fails. At mu=0 the direct read bypasses that scale inversion.

## Replay

Use Python 3 with assertions enabled. The two additional inputs
shared_suffix.cpp and replay.py come from the pinned #3453 directory.
Place them alongside the six by-basename inputs listed in
[#3453 INPUTS.txt](https://github.com/Samsen879/a303656/blob/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348/INPUTS.txt).

    sha256sum -c SHA256SUMS
    python3 -I -B D13SharedDenominators.py
    python3 -I -B D13SharedDenominators.py --native INPUT_DIR \
        --expect phase1348-denominators.json

The earlier BlockStockReceipt3440.py module still has uncompiled
Lean status. This bundle is an independently replayed arithmetic
certificate and ordinary proof.
