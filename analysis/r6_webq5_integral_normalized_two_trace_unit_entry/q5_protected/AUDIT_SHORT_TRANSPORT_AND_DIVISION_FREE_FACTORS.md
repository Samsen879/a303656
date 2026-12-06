# Independent audit: short transport and exact division-free factor units

## Scope

The short transport identities and the actual P/K factor-unit compiler are
correct, with the canonical factor-name binding added during review. They
do not supply the missing unit certificate for the remaining full-B
generator A. H_B remains UNKNOWN.

This audit separates three kinds of evidence:

1. Universal algebraic proofs of the Euclidean, affine and carry identities.
2. Independent exact polynomial controls in `audit_short_transport.py` and
   independent matrix-ring replay of the actual factor data in
   `audit_sharp_primitive_entry.py`.
3. A second execution of the factor compiler/checker. This last run is a
   replay of the same implementation, not a separately written compiler.

## Short composition quotient

For positive coprime a,b, write b=qa+r after arranging 1<a<b. The claimed
Euclidean recurrence for

```
Delta_(a,b) = ((x^(ab)−1)(x−1))/((x^a−1)(x^b−1))
```

is valid over Z[x]. Indeed Delta_(a,b)=S_a(x^b)/S_a(x), and subtracting the
expression with b replaced by r gives

```
(S_a(x^b)−S_a(x^r))/S_a(x)
  = (x−1)x^r S_q(x^a) S_a^[1](x^b,x^r).
```

The last expression is an integer polynomial because the divided
difference is evaluated gate by gate with no division. Repeated Euclidean
reduction reaches index one. Binary geometric sums and gatewise divided
differences give the claimed O(log²(ab)) arithmetic-circuit bound.

With T=alpha+alpha⁻¹ and B odd, the exact identity

```
C_B(D_c(T))/C_B(T)
  = alpha^(−(c−1)(B−1)/2) Delta_(B,c)(alpha)
```

has an integer exponent for either parity of c. Delta is palindromic of
degree (B−1)(c−1). Symmetric Laurent polynomials have the integer basis
1, alpha^j+alpha^(−j)=D_j(T), so descending to Z[T] requires no division
by two. Computing in R[alpha]/(alpha²−T alpha+1) is legitimate; alpha⁻¹
is exactly T−alpha, and the final alpha coordinate vanishes as an exact
polynomial identity. A modular zero of that coordinate is only an
implementation control.

The independent checker verifies six exact Delta identities, including
even c. It also independently counts 428 Euclidean reductions for the
literal full original B and least positive c. The reported millions of
nodes are rank-four algebra gates, not expanded scalar integer gates.

## Affine quotient and all four ideal-membership witnesses

For B=2n+1, the asserted values

```
G_0=0,
G_1=D_(n+2)−D_(n+1),
G_(-1)=D_n−D_(n−1)
```

satisfy C_B G_j=D_(1+jB)−T. The recurrence

```
G_(j+1)=D_B G_j−G_(j−1)+T(T−2)C_B
```

follows from the Dickson product identity. Its affine 3×3 matrix has
determinant one, so positive and negative index powering both use integer
circuits. The four displayed witnesses in
`SHORT_COMPOSITION_QUOTIENT_PROOF.md` have the correct signs and evaluation
points: each follows by adding and subtracting the same composed
polynomial and using the appropriate divided difference.

`audit_short_transport.py` checks the four identities directly in Z[T,t]
for six separate index pairs, and checks the affine quotient for positive
and negative indices. These are implementation controls; the preceding
recurrences prove the universal statements.

## Fixed-modulus quotient compilation

For a fixed positive integer m, the invariant is

```
x=r_x+m q_x,   0≤r_x<m.
```

The multiplication rule

```
q_(xy)=q_x y+r_x q_y+(r_x r_y−r_(xy))/m
```

is exact. The last term is a known integer literal obtained from the
already computed residues. The source y is reused as a node, not
expanded. Addition and subtraction have the corresponding carry terms.
The independent checker verifies all three as sparse integer polynomial
identities with a symbolic modulus. Induction at each DAG gate proves
the output quotient, including its integrality. A fixed finite number of
such compilation passes only multiplies circuit size by a constant.

No integer equality is inferred from a modular fingerprint here. Modular
calculations determine the finite residue and carry constants; the
explicit quotient DAG retains the exact omitted multiples of m.

## Actual original P/K unit DAGs

The reviewed `factor_unit_division_free.py` constructs the actual original
f₂=D_c(T)−T_g, with c of 771 bits and g=600836544. The source matrix DAG
uses the companion matrix over R for D_c, and the literal original Pell
matrix to exponent 2g for T_g. The checker binds all four entries of each
matrix multiplication, proves exponent labels by addition, and binds
the final exported two coordinates of f₂ to those certified matrices.
The gamma norm and companion Cayley–Hamilton identity are also checked.

For each actual fixed factor Q=P,K, the exported residual is checked to
be exactly 1−V f₂ in both coordinates. The carry checker then certifies
every node of its quotient by Norm(Q), including zero final residues.
The exported A_Q is checked to be conjugate(Q) times that actual quotient.
Together with Q conjugate(Q)=Norm(Q), this proves

```
A_Q Q+V f₂=1
```

as an exact integer-ring equality. The checker now binds the name P or K
to its stipulated actual coordinate pair, so a valid certificate for an
unrelated factor cannot merely be relabelled as one of these factors.

The actual source DAG has 95,160 integer nodes. Removing the two fixed
divisions produces 816,884 integer nodes, with maximum integer literal
length 152 bits. The unchanged node-stream SHA-256 is

```
6dadbb2025937d99d59a274130eb2b1c1a71b7e8c9e27bb4f3b301f6f8ec73db
```

The two actual V coefficients, factor norms and original f₂ residues
match the independent matrix-ring audit. The count of local polynomial
checks includes repeated checks during negative mutation tests; it is not
a count of distinct DAG nodes. The report marks this explicitly.

A small literal control is expanded exactly, and actual residual/actual
output mutations are rejected. The real original enormous integers are
not expanded. The delivered generator deterministically reconstructs the
DAG and checks its exact semantics; it does not merely output a numerical
hash assertion.

## Remaining limit

These are two genuine original-full-B proper-factor unit certificates,
now represented without division gates. They certify the cancellation of
P and K and make the exact ideal transport constructible. They do not
certify that C_(B/25)(D_25) is a unit modulo f₂. That final arithmetic
question remains unresolved.
