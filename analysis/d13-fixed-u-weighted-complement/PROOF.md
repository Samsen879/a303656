# Exact quotient intervals and weighted square constraints on the D=13 bridge

## Frozen scope

The fixed receiver has tag 1694572635. Retain the original positive-R,
negative-L, high-t bridge and the sector where blocks 34 and 36 are
absent from k. Put H=f[34]f[36], N=N0/H, and e=N/k, so d=H e.
The exact original integer interval [E0,E1] is replayed from the source.
Its endpoints are

    6052340913597920775225260228174851431103096879347420921089
    6182504721181719864649965336131991909024182184542026695705.

Both original seven-row anchors, tags 1694572635 and 337744603, are
reconstructed and checked for the two oriented Gaussian products and
their signed difference, ordinary height, both heads, all 49 exact
valuations, and all 42 inert nondivisibilities. The predecessor's
negative controls and block-28 prime certificate are replayed.

Let P be the known prime-power part of N used by the preceding
certificate, and write s=gcd(e,P), r=e/s. The predecessor excluded
r=1 at ordinary height. Its prime block f[28] is larger than E1
and hence is wholly in k. The remaining six reduced blocks F_i
are mutually coprime and share these individual prime orders:

    i:    29    30    31    32    33     35
    M_i:  2448  2736  5168  7344  8208   46512.

The checker verifies their cyclotomic divisibility and coprimality
with the indexes. Therefore every prime of F_i is 1 mod M_i.

## Exact large-known-part exclusion

For an arbitrary closed integer interval [a,b], all possible primes
of F_i in it occur among the actual integers 1+j M_i in the interval.
Compute ordinary integer products of these terms in batches of 1024
and take a GCD of each product with F_i. Unit GCDs certify that
no prime of F_i occurs in the entire interval. This extraction works
with further progression restrictions when those restrictions are
necessary for the prime in question. It does not assume a prime
density or test only a subset of the integer lane. For an extraction,
if all primes of F_i are at least p0 and b<p0(M_i+1), then a candidate
integer v=1 mod M_i divisible by such a prime p must equal p.
Indeed v/p=1 mod M_i, and a larger quotient is at least M_i+1.

With R0=floor(E1/2^160)=4230241392, the checker verifies these unit
GCDs from 2 through R0 in all six lanes. Every residual prime is
therefore larger than R0. Since e=s r<=E1, the whole sector s>=2^160
and r>1 is impossible. Put

    P_i=1+M_i(floor((R0-1)/M_i)+1).

This is the first possible lane integer above R0. Each active residual
block costs at least P_i in r. The inequality r>=min_i P_i also
forces s<=1461501504428483134582301520335061432358451738807.
Consequently f[25] is wholly in k, and s can contain at most one of
f[22], f[23] and f[24].

## Multiplicative support cost from both original square equations

For a known part s, reuse the exact projected square reads at
9, 27, 17 and 19. The source values are L²=sigma-R² and
M²=sigma+52A-R², with R=g k-13 H e. If a read fails when r is
replaced by 1 at its required precision, at least one block of the
actual support J must lack that modulus in its common order.
The required sets for the four failures respectively are

    {31}; {29,30,31,35}; {30,33}; {29,32}.

For 9 or 27 the replacement follows from g divisible by the modulus.
For 19 the unit formula uses gN/s-13Hs. At 17 write j=v17(s),
z=s/17^j and define T=g(N/17²)/z and D=13Hz modulo 17. These are
valid since v17(N)=2 and r=1 mod 17 on the projected support.
If j=0 or j=2, the reading uses R=-D or T respectively. When
j=1, the first read is the unit 9, while the second divided by
17² reads 1-(T-D)² modulo 17. This uses the exact source value
(sigma+52A)=289 mod 17³.

For each s the verifier finds a minimal product B(s) of P_i over
nonempty supports meeting every required set. Actual prime products
satisfy e=s r>=s B(s). Thus a failing inequality s B(s)>E1 is a
complete integer exclusion for that s throughout the literal bridge.
For example failures at 9, 17 and 19 require three different residual
blocks and force r>=75700019314571309430196771793. The literal known
stock product s=577 f[24] violates the resulting height upper bound.

The largest three admissible known prime blocks 22, 23 and 24 give
disjoint families. Over all genuine s|P containing the indicated
block through the global s cap, the exact counts of s and exclusions
are respectively (8301,3239), (8279,3172), (7582,2886).
These are known divisor addresses. A surviving address still needs
an actual residual divisor and both integer squares.

## One forced-block interval beyond the small-r exclusion

For s=17 f[21] f[23], the exact r interval is
[67283672598,68730699316]. Its upper endpoint is below (R0+1)^2,
so any residual divisor there is prime. The failed read modulo 9
forces the unique block 31. Intersecting r=1 mod 5168 with the
original order classes r=1 or 17 mod 96 and the two actual square
reads modulo 27 gives four classes modulo 279072:

    31009, 56849, 124033, 242897.

Each class has 5185 actual integers in the closed interval. The
batch-product GCD is a unit in all four, closing that entire
fixed-s region without using a larger prime panel.

The known extracted factor 3650447809 gives a positive raw GCD
control at block 35 before stripping. The literal shallow in-height
complement 6169001160531375746695993141384335776480390994187720841953
contains it and is a genuine divisor of N. Its k has residue
305 mod 864. The original radicands read (25,10) modulo 29 and
both fail the direct integer-square tests. All residual factors
above the certified bounds in blocks 29, 30, 31, 32, 33 and 35
remain to be handled subject to the new support costs and exclusions.
