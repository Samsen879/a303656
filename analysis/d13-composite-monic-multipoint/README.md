# Exact multipoint product verification over composite stock

This is a Python-only checker for ordered evaluations of products of
integer affine factors over Z/MZ with M > 1. It has a bounded native
control on a distinct genuine parent of #3453. The C++ engine and the
old parent-2652 replay are not executed by this package.

## Argument

For query nodes x_j, build their balanced tree of monic polynomials
G_S(X) = product over j in S of (X-x_j). Let G denote the full query
polynomial. Keep a balanced product of the affine factors modulo G.
When a node in the query tree has remainder R_S, reduce R_S modulo
each child's polynomial. Since the child polynomial divides G_S,
the child remainder is also the remainder of the original product.
At the leaf X-x_j the constant is exactly the product at x_j.

Monic polynomial division has a unique remainder over any commutative
ring, even in the presence of zero divisors. Subtracting a leading
multiple of the monic divisor gives existence. For uniqueness a
nonzero difference of quotients multiplied by a monic divisor has
degree at least that divisor's degree, since its leading coefficient
is multiplied by 1. This rule uses neither node separation nor
division by a factor. The checker therefore accepts repeated nodes
and nonunit differences as ordered queries. It does not infer a
polynomial from the returned evaluations.

For efficiency, let D be the reversal of the monic divisor, so
D(0)=1. From U with DU=1 modulo X^s, the update U*(2-DU) satisfies
1-DU_new=(1-DU)^2 modulo X^(2s). The truncated product of U and the
reversed dividend determines the reversed quotient. Subtracting the
quotient times the divisor gives the remainder. In audit mode the
software also checks A=QG+R in full and deg R<deg G at every division.

Coefficient multiplication can use a carry-free integer packing.
For inputs A,B with coefficient bit bounds a,b and at most t terms in
any convolution coefficient, every sum is <2^(a+b)*t. A byte radix
of size at least 2^(a+b+ceil(log2(t))) therefore keeps all coefficients
in their own slots. Python integers perform the packed operations
exactly. The checker reduces each decoded coefficient modulo M.

The native receipt binds factor order, query order, and root remainder
digest. The verification regenerates the exact factor list, monic
query tree, and all claims; a digest by itself supplies no polynomial
or product correctness.

## Nonunit and arithmetic controls

192 deterministic small trials use scalar multiplication as an
independent reference, including zero divisors, negative affine
coefficients and repeated residues. A concrete modulus-15 trial uses
queries [0,5,15,10,1] and returns [3,8,3,3,0]. The difference 5 is a
nonunit and the distinct integer queries 0 and 15 coincide modulo the
modulus. The checker also rejects an incorrect claimed remainder
3X in a modulus-15 identity where 3X agrees with the true remainder 0
at both nonunit-spaced nodes. A modulus-6 divisor 2X is rejected by
the monic interface. In that example X has no constant remainder on
division by 2X, since the coefficient of X in any multiple is even
modulo 6.

## Authentic batch and boundary

The native fixture is the original signed key (443713,17), state 1,
owner-31 singleton, phase 1348, parent root 199. Its 208-entry mask is
derived from the pinned receiver, with digest
99bea146b6c223188f80e18436e97a037bea44d1ed67884981523507fcb94cb0.
The source verifies the original physical bounds, exact N/E quotient
and signed denominator phase. The four translations are
1627, 3895, 769, 3037. For each there are exactly 12,356 complete
blocks in the original phase window. Queries are a fixed sparse
sublist of these blocks. No candidate-to-witness claim follows.

For original progression a+c*t, q=4297, w=2491, width d=64, mask J
and block id b, use the integral query Y=mu+q*d*b. One shared
polynomial provides all claimed block residues:

    F(Y) = product over 0<=v<d and j in J
              of (a+c*q*(j+w*v)+c*w*Y).

The factor is the literal address at
t=w*mu+q*(j+w*(v+d*b)). Physical admission of complete blocks uses
B_mu = floor((floor((n-1-w*mu)/q)+1)/(d*w)) and 0<=b<B_mu. The finite
geometry checker also checks the first and last factors of every
queried block against the original signed cuts and phase. This
integral parameter needs no inverse of q in the stock ring.

The audited tree evaluates 13,312 affine factors at 31 ordered
queries. These disjoint complete blocks represent 412,672 projected
addresses. Eight endpoint blocks were independently checked by
scalar multiplication. The audit checks all 31 values
deterministically; the scalar cross-checks are supplementary.
Every reported product has gcd 1.

The adverse controls modify the true value at (mu,b)=(3037,12355)
and omit that same exact label. Both fail. Its successor block 12356
is also rejected by the complete-block guard. The formal polynomial
could still be evaluated there, but the proposed full block would
include the literal factor 315187419386825762995313 beyond the
physical endpoint. Thus numerical evaluation does not authorize a
new physical cell.

## Bench and replay

The pilot on the actual modulus measured approximately 0.03 s
for 208 factors at seven nodes, 0.25 s for 832 factors at 15 nodes,
and 1.02 s for 1,664 factors at 31 nodes, with quotient auditing
enabled. The native call proceeded only after the pilot passed.
A larger full-grid replay was not attempted.

Use Python 3.10 or later. Tested with Python 3.12.16. The checker and
receipt are self-contained, and the packaged replay compiles no
C++, GMP or Lean.

    sha256sum -c SHA256SUMS
    python3 -B check_multipoint.py --pilot
    python3 -B check_multipoint.py --expect expected.json

To independently regenerate the fixture, stage the first five
immutable inputs by basename from the [#3453 input list](https://github.com/Samsen879/a303656/blob/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348/INPUTS.txt)
and add --inputs INPUT_DIR. Their exact SHA-256s are embedded in
check_multipoint.py, and the native fixture bytes must match before
evaluating. No nested source archive is shipped.
