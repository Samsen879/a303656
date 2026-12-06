# A tenth inverse moment in the original insertion order

## Statement and scope

Keep the frozen project's original common exponent pair, physical five-row
phase selector, eligibility conditions, and first-max tie rule.  Let
`Y=35801`, let `S_Y` be its normalized full inert-prime survival martingale,
and let `kappa` in `{1,2}` be the selected phase's dyadic Gaussian norm
factor.  On the original CRT target probability space, including the
uniform 216 slices and all 3,220,063 physical seed addresses with their
actual multiplicities, this note proves

    E[kappa^(-10) S_Y^(-10)] < 2869/600 < 24/5.       (1)

The same argument gives `E[kappa^(-9) S_Y^(-9)] < 6/5`.  These are finite
martingale moments.  They are used in the separate soft-square transfer;
they are not, by themselves, claims about the number of exceptional
integers.  In particular, no weighted target count is identified with an
integer count.

All continuation factors below are uniform in the selected phase, its
physical seed address, and every earlier target history.  The common
exponent coordinates remain shared between primes.  Only distinct prime
target residues are independent, by the original CRT target law.

## 1. Exact coupon law for a whole ordinary move

Take an ordinary move in the reverse order of the authenticated #166
deletion certificate, retaining its inert rows `P`.  Its prime fresh
digit has `ell` possibilities; put `m=|P|<ell`.  The original geometric
certificate says that earlier inserted rows do not read this highest
digit.  Thus it is uniform after conditioning on any earlier target
history and on all the other exponent coordinates.

Fix those other coordinates, denoting that old fiber by `omega`.  For
each `p in P`, the label map on the fresh digit is injective into
`F_p`: its varying factor has exact order `ell` and a nonzero
coefficient.  A uniform target `T_p` therefore deletes each specified
digit with probability `1/p`, or deletes none with probability
`1-ell/p`.  The `T_p` are independent.  If `j` digits have already been
deleted, the next target deletes a new one with probability
`(ell-j)/p`, independent of which `j` digits these were.  Consequently
the number `J` of distinct deleted digits has this exact recurrence:

    a_0=1, B=1 initially;
    b_j     += a_j (p-ell+j),
    b_(j+1) += a_j (ell-j),
    a=b, B=B*p at each p.                             (2)

Here `P(J=j)=a_j/B`; all coefficients are nonnegative integers.  The
implementation checks both `sum a_j=B` and

    sum a_j(ell-j)=ell*product_(p in P)(p-1).          (3)

Let `U=product p/(p-1)`.  The normalized survival ratio in the fixed
fiber is `R_omega=U(ell-J)/ell`, so for any real `r>0` its exact inverse
moment is

    F_move,r = U^(-r)*ell^r/B * sum_j a_j/(ell-j)^r.   (4)

There is no zero denominator because `J<=m<ell`.  Formula (3) checks
that `E R_omega=1`.

The actual old posterior may couple every other exponent coordinate.
Let `mu` be its distribution over `omega`; it is fixed before the new
targets are exposed.  The genuine move ratio is

    R(T)=integral R_omega(T) dmu(omega).

Convexity of `x^(-r)` gives, pointwise in the new targets,
`R(T)^(-r)<=integral R_omega(T)^(-r)dmu`.  Integrating the targets and
using the same exact distribution (2) in every fiber proves the uniform
conditional factor `E[R^(-r)|old targets]<=F_move,r`.  This does not
assert independence of different old fibers.

The first five inert insertion moves in the pinned ledger are the
singletons `7,19,31,11,71`, exactly the selected seed.  The checker
asserts this before using any continuation factor.  Therefore no move
whose fresh digit was partly read by the seed is grouped in (2).
There is no row reordering and no seven-row replacement in this proof.

## 2. Uniform convex-order factor for each native pencil

For a pencil, fix an old native fiber of its fresh `ell` by `ell` grid.
For row `p`, let `H_p(T_p)` count deleted grid points.  An axis row has
`H_p=ell` with probability `ell/p`, and zero otherwise.  A mixed row
has a certified nonzero-target capacity `m_p<ell`; its zero-target
count is either zero or `ell`, and `E H_p=ell^2/p`.

For any convex function `f`, the chord over `[0,m_p]` bounds all
nonzero-target values.  Replacing a zero-target count zero by `ell`
in that bound changes it by

    [f(ell)-f(0)-(ell/m_p)(f(m_p)-f(0))]/p >= 0,

by increasing convex secant slopes.  Thus `H_p` is dominated in convex
order by the variable having probabilities

    at 0:     1-1/p-(ell^2-ell)/(p*m_p),
    at m_p:   (ell^2-ell)/(p*m_p),
    at ell:   1/p.                                   (5)

All probabilities are nonnegative for the pinned rows; the short
verifier checks this and their exact mean.  This bound is uniform even
when a particular native fiber cannot reach target zero.  Independence
of the target residues makes `D=sum H_p` convex-order dominated by the
sum `Dbar` of the independent replacements (5).

Let `h>0` be the pinned native lower bound on surviving grid points,
`U=product p/(p-1)`, and `dmax=ell^2-h`.  The union bound and the native
support bound imply

    R >= U*max(h/ell^2, 1-D/ell^2).

Define a convex majorant on `d>=0` by

    F_r(d)=U^(-r)*ell^(2r)/(ell^2-d)^r, d<=dmax;
    F_r(d)=U^(-r)*ell^(2r)/h^r
              *[1+r(d-dmax)/h], d>dmax.              (6)

The derivative increases to `dmax` and is constant afterward, with
matching one-sided derivatives.  On the second interval (6) is above
the constant reciprocal cap.  Hence
`E R^(-r)<=E F_r(D)<=E F_r(Dbar)`.  The same posterior-mixture Jensen
argument as in Section 1 makes this a conditional factor for every old
target history.

The support `h` requires the native common-exponent geometry.  It must
not be asserted for arbitrary unrelated coefficient choices across
primes.  Nonzero-target capacities do allow arbitrary nonzero
coefficient ratios.  For zero targets, every eligible native line has
equation

    a_p(c+2u)-b_p(d+18v)=0 (mod ell),

and passes through the common point `(-c/2,-d/18)`.  The primes
`ell=13,17,19,23` do not divide 2 or 18.  Other old coordinates can
change which lines are eligible but cannot change this common point.
The authenticated original geometry check, including its refined
`ell=17` argument, supplies the four native support bounds

    (ell,h)=(13,5),(17,2),(19,115),(23,133).            (7)

## 3. Exact finite polynomial computation

For an axis row the integer probability polynomial is
`(p-ell)+ell*x^ell`, with denominator `p`.  For a mixed row it is

    (p*m_p-m_p-ell^2+ell)+(ell^2-ell)*x^m_p+m_p*x^ell,

with denominator `p*m_p`.  Multiply these positive integer polynomials.
If the coefficients are `a_d` and the denominator is `B`, the pencil
factor from (6) is exactly

    U^(-r)*ell^(2r)/B *
      [sum_(d<=dmax) a_d/(ell^2-d)^r
       +sum_(d>dmax) a_d/h^r*(1+r(d-dmax)/h)].         (8)

Only rational arithmetic is needed at integer `r`.  The ordinary
factor (4) has at most `m+1` states and the largest pencil polynomial
has fewer than 600 occupied coefficients.

Multiply (4) and (8) in the original insertion order after the seed.
Successive conditioning proves that their product is a uniform bound
on `E[(S_35803/m(k))^(-r)|seed]`, where

    m(k)=(k/1575)/(2268000/3220063),   k>=1095.         (9)

Every cumulative product is rounded upward to an integer grid of
`10^40`; all factors are computed as exact fractions.  With
`m_min=m(1095)`, define `M_r` as the resulting product times
`m_min^(-r)`.  The exact gates are

    M_10 <151,         M_9 <30.                       (10)

For information only, the outward values are about
`150.49004513302452` and `29.59185585656525`.  Those decimal displays
are not used as proof inputs.

## 4. Physical averaging and the endpoint Y=35801

The bitset reconstruction recomputes the literal 1,575 exponent
labels, the five seed-row target masks, and the original phase
eligibility and tie rule.  It counts all 216 slices and 3,220,063
physical seed addresses.  Its serialized `(slice,phase,k,count)`
histogram matches the frozen project SHA-256 below.  The dyadic
`kappa` is recomputed from the slice and selected phase in the short
gate, so the joint dependence of `k` and `kappa` is retained.

Put

    H_r=(1/(216*3220063))*sum_physical (1095/(kappa*k))^r.

Termwise upward rounding on the same grid proves

    H_10 <19/600,      H_9 <1/25.                     (11)

The continuation factor is uniform in phase and seed, hence (9)-(11)
give `E[kappa^(-r)S_35803^(-r)]<=M_r H_r`.  The extra row `35803` is
beyond the original cutoff `35801`.  The normalized martingale
identity

    S_35801=E[S_35803 | F_35801]

and conditional convex Jensen, with the already selected `kappa`
measurable in `F_35801`, transfer the same upper bound to `S_Y`.
Therefore

    E[kappa^(-10)S_Y^(-10)] <151*(19/600)=2869/600<24/5,
    E[kappa^(-9) S_Y^(-9)] <30*(1/25)=6/5.

The variable `S_Y` is the full original low-cutoff martingale used in
the conditional variance estimate, not the seven-row ratio.

## 5. Frozen inputs, minimal replay, and independent audit

The two numerical gate inputs are:

* `sf35803_extension_certificate.json.gz`, from #166 head
  `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`, SHA-256
  `3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540`.
* `winner_bitset.csv`, whose canonical histogram serialization has
  SHA-256
  `265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0`.
  For each slice 0 through 215, sort `code=phase*1576+k`, append the
  UTF-8 string `code:count;` for every nonzero row, then a newline.

The first file's hash authenticates a geometric certificate; a hash
alone does not prove it.  Replay the pinned original
`independent_extension35803_check.py`, its refined-17 checker, and
`sf35803_rows.json.gz` to verify the native capacities, support, and
private-digit insertion order.  That historical checker replay passes
all 3,802 rows.  The row-table SHA-256 is
`e15f502ab1335979a25f939ef2f7083418e8b72d54478dc83e3533a13dbd5a28`.

The independently authored `winner_bitset.cpp` reconstructs the second
input in about seven seconds in this workspace; it is independent of
the original NumPy selector implementation.  A frozen histogram hash
is used only after the eligibility, phase order, and literal exponent
labels have been matched to the original specification.

With the two inputs beside the script, the shortest scalar replay is

    python3 -I -B short_coupon_moment_gate.py

It uses only Python's standard library, imports no producer code, and
checks (10)-(11), all probability normalizers, the singleton seed
moves, the four pencils, and the frozen histogram.  An optional
argument `9` checks the ninth-moment alternative.

Root separately implemented the positive polynomial convolution, the
coupon-state integer recurrence, and the physical joint aggregation
without importing the producer implementation.  Its ninth and tenth
moments agree and pass the same strict rational gates.  Thus the
numerical moment certificate has both a derivation and an independent
implementation audit.  The final actual-integer theorem still needs
the separately audited complete conductor tail, finite-prefix error,
short-window endpoint payments, and exact integer denominator.
