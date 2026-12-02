# Preserve the modular norm profile in the lattice error

This elementary refinement replaces the supremum bound on the modular
Gaussian norm kernel by its genuine positive shape. It applies to every
real X>=1 and every integer q with 1<=q<=sqrt(X), provided all finite labels
s lie in [0,X/2]. Labels may repeat; they are averaged with their actual
multiplicities.

Let r2(m) count signed ordered representations as two squares, K be the
number of labels, and define

    U(n)=(1/(pi K)) sum_s r2(n-s),
    nu_q(a)=(1/q) #{u,v modq:u^2+v^2=a},
    J_q(a)=(1/K) sum_s nu_q(a-s).

For every real q-periodic test F,

    |(1/X)sum_(X<n<=2X)U(n)F(n)-<J_q,F>_q|
      <=[11q/(pi sqrt(X))+4q^2/(pi X)]<J_q,|F|>_q
      <=5q/sqrt(X) <J_q,|F|>_q.                      (1)

The inner product is normalized Haar average modulo q. In particular,
there is one power of q in the leading error, rather than two.

## Proof of the exact shape factor

For one coset of qZ^2, associate to every lattice point its centered square
of side q. Comparing the union of these squares with disks of radii
R +/- q/sqrt(2) gives, for every real R>=0,

    |#(coset intersect disk(R))-pi R^2/q^2|
       <=sqrt(2)pi R/q+pi/2.

The statement remains true for R<q/sqrt(2), when the smaller disk is empty.
Apply it to the two closed disks whose difference is the half-open annulus
`X-s <u^2+v^2<=2X-s`. Since s<=X/2, both radii are real, and they are at
most sqrt(X) and sqrt(2X), respectively. Thus every coset has error at most

    pi(2+sqrt(2))sqrt(X)/q+pi <11sqrt(X)/q+4.

For a fixed target residue a there are exactly `q nu_q(a-s)` qualifying
cosets. Summing their errors therefore gives

    |sum_(X<n<=2X,n=a modq)r2(n-s)-pi X nu_q(a-s)/q|
        <=(11sqrt(X)+4q)nu_q(a-s).

Average the genuine labels, multiply by F(a), sum a, and divide by pi X.
This is (1). No equidistribution of exponent labels is used, and replacing
nu_q by its maximum is unnecessary.

## Uniform norms available in this project

The complete positive-cofactor theorem gives, for the eventual profile H_q,

    ||H_q||_q^2 <=sum_d w(d)/[d k3(d)]
       <=(9/2)I(1)<369/50<121/16.

This uses every conductor, including 2- and3-powers, and the same genuine
whole-modulus cycle law. If the independently proved finite-prefix bound
`||J_q-H_q||_q^2<=Phi` satisfies Phi<=1/16, then

    ||H_q||_q<11/4,   ||J_q||_q<3.

Consequently (1) costs less than 45q/sqrt(X) for F=H_q, and less than
15q/sqrt(X) for any test |F|<=1. It also applies to a test supported on one
fixed mod216 slice, as long as 216 divides q.

For any nonnegative q-periodic G, exact residue counts differ from X/q by
less than one, so

    |(1/X)sum_(X<n<=2X)G(n)-<G,1>_q|
      <=(q/X)<G,1>_q.                                (2)

Thus the periodic H_q^2 comparison costs less than 8q/X, and a test
H_q g with |g|<=1 costs less than 3q/X. A squared-error identity whose
raw second moment has already been paid therefore incurs at most

    2*45q/sqrt(X)+8q/X <100q/sqrt(X)

from the mixed and periodic-square lattice comparisons. The signed soft
test incurs at most `15q/sqrt(X)+3q/X<20q/sqrt(X)`.

In particular, `q/sqrt(X)<2^-227` pays each of these by less than2^-220.
This replaces the former sufficient leading requirement involving
q^2/sqrt(X). All raw shifted-correlation remainders, finite label-period
errors, and exact window/slice normalizers remain separately necessary.

## Effective consequence and scope

With the final reference choice `z=21*2^(s-6)` rather than
`21*2^(s-7)`, the bound `log_2 q_z<(104/69)z` fits the new condition
`log_2 q_z+227<2^(s-1)`. Keeping z fixed while decreasing s by one preserves
the complete omitted-conductor budget and all head constants. The period
and raw finite-label errors increase only through the explicit smaller C;
the exact final gate must recompute those positive terms before asserting
any new threshold. No changed threshold is inferred merely from the
scaling comparison.

The lattice argument was independently derived by the global-constant and
finite-threshold agents and submitted for a separate adversarial audit.
It is an analytic bound for the actual half-open integer window, not a
local finite experiment or an assumption of independence.
