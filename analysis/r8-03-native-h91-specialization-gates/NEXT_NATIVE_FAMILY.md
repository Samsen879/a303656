# Concrete next native family: c=85/86, with complete controls at 31 and 37

## Exact status

For every unchanged frozen index

    n=E+S(t0+T0*j), j>=0,

the construction below gives a rational pair a_n,b_n and an actual
K-point rho_n interpolating both T_n=gamma^n and T_n^-1. It preserves
the exact original cofactor V_n, denominator, content, progression,
9 positive and 47 negative controls, and e=73.

This family passes the complete prescribed cubic-root and squareclass
conditions in B0 tensor Q_31 and B0 tensor Q_37, not merely at one
favorable place. The tests apply to every frozen index. They do not
give a global B0-root, a function-field norm at a fixed native index,
or a true norm of V_n. Those assertions remain unproved.

The preceding c=11/12 family stays **closed at 31 for all native
indices**, as proved in MOBIUS_NATIVE_FAMILY.md. It is not relabeled
open. The specific replacement here is c=85/86; no further primes or
replacement parameters are searched in this deliverable.

## 1. Unchanged source and new actual interpolation

Use the same fields and source:

    K=Q(sqrt(10)), L=K(sqrt(11)),
    gamma=(3+sqrt(10))^10,
    T_n=gamma^n=X_n+5Z_n*sqrt(10),
    C=10079*1439*90227, D_orig=10000*1621*C^2,
    G(T)=T^8+356T^6+49286T^4+356T^2+1,
    Phi(T)=G(T)/(D_orig*T^4), Phi(T_n)=V_n.

Set, this time,

    c=85/86=(11+2*37)/(12+2*37),
    rho_n=(T_n+c)/(cT_n+1),
    s_n=[2(1+c^2)X_n+4c]/[2cX_n+1+c^2],
    Delta_n=1-cs_n+c^2
           =(1-c^2)^2/[2cX_n+1+c^2],
    a_n=(s_n-2c)/[Delta_n(s_n^3-2s_n)],
    b_n=a_n(s_n^2-1)-(1-c^2)/Delta_n,
    h_n(U)=a_n U^3+b_n/U.

All quantities a_n,b_n,s_n,Delta_n are rational. The exact identities are

    rho_n*rho_n_bar=1,
    h_n(rho_n)=T_n, h_n(rho_n^-1)=T_n^-1.

The proof uses rho^2-s*rho+1=0 and

    rho^4=(s^3-2s)*rho-(s^2-1),
    T*rho=[(s-2c)*rho-(1-c^2)]/Delta.

For actual n>0, 1<rho_n<86/85 and T_n>2>(86/85)^3.
Thus Delta_n>0, a_n>0 and b_n<0; all denominators and both coefficients
are nonzero. The map has degree four and pole orders (3,1). Its local
degree three at infinity prevents decomposition as two quadratic
rational maps, including Möbius changes of source and target coordinates.
This excludes the direct degree-two B+ composition, without claiming
that no future norm-equivalence argument could close the new family.

The new replay checks the interpolation by a cleared identity in Q[T]
at this exact c, independently of numerical samples.

## 2. The whole native congruence and why the two controls differ

At both p=31 and p=37, the original constants satisfy

    gamma^E=gamma^S=1 modp

in both K-embeddings. Therefore T_n=1 and X_n=1 modulo p for every
frozen j. In fact

    X_n-1=(T_n-1)^2/(2T_n)=0 modp^2.

The formulas are regular at both primes. At X=1 they give the exact
values

    a=1/[2(1-c)]=43, b=1-a=-42.

Hence every native member has a_n=43, b_n=-42 modulo p^2, at both
p=31 and p=37. This justifies the complete-algebra Newton replay
modulo 961 and 1369 for the entire progression.

| native interpolation parameter | (a,b) modulo 37 | (a,b) modulo 31 | established result |
|---|---|---|---|
| c=11/12 | (6,32) | (6,26) | whole native function-field family excluded at 31 |
| c=85/86 | (6,32) | (12,20) | full prescribed local factor gate passes at 31 and 37 |

The congruence c=11/12 modulo 37 was preserved deliberately; it keeps
the exact two-class theorem. The change at 31 removes the specific
verified obstruction that closed the earlier native family.

## 3. The exact global gate still has only two classes

Fix z with G(z)=0, and use

    E0=K(z), F=E0(sqrt(11)), u=z^2,
    B0=Q(u),
    M(u)=u^4+356u^3+49286u^2+356u+1=0.

G remains irreducible over L, [E0:B0]=4, and E0/B0 is biquadratic
with squareclass kernel {1,10,u,10u}. For each actual pair a_n,b_n put

    f_n(U)=U^4-(z/a_n)U+b_n/a_n,
    R_n(Y)=Y^3-4(b_n/a_n)Y-u/a_n^2.

The independently proved all-parameter theorem gives

    Phi(h_n(U)) is an L(U)/K(U) norm
    iff f_n is a monic quadratic norm over F/E0.

Since (a_n,b_n)=(6,32) modulo 37, the exact two-class sharpening gives

    Phi(h_n(U)) is an L(U)/K(U) norm
    iff there exist q,w in B0, w nonzero, delta in {1,10}, with
        R_n(q)=0 and q=11*delta*u*w^2.

There is at most one B0-root q. The reason is local uniqueness at the
B0 place u=30 over 37: the cubic reduces to

    (Y-21)(Y^2+21Y+25),

whose second factor is irreducible. That place splits completely in
E0/B0, excluding a quadratic E0-root outside B0. The place u=6 then
excludes the classes 11 and 110. The separate fifth-class branch fails
its two-sign test, whose residues are 14 and 36 at u=30.

This theorem applies to every fixed native member without a height
bound. It is not a claim that a root exists. In particular the following
local certificates must not be substituted for q,w in the global field.

## 4. Complete local positive certificate at 37

Modulo M and 37 take

    q37=25+29u+25u^2-u^3,
    w37=3+32u+28u^2+32u^3.

Since R_n(Y)=Y^3-9Y+u modulo 37, exact polynomial reduction gives

    R_n(q37)=0, q37=11u*w37^2.

The quartic splits into the four distinct u-residues 30,21,6,31.
The selected q components are 21,30,32,5 and the w components are
17,18,12,12. The derivative components are 19,27,29,29, all units.
The replay records the complete-algebra inverse

    R_n'(q37)^-1=24+2u+u^2+2u^3 mod(M,37).

Consequently the root and square identity lift in every component of
B0 tensor Q_37 by Hensel's lemma. The other residue root 22 at u=21
is double; it is not the root chosen by this certificate.

## 5. Complete local positive certificate at 31

At 31,

    M(u)=(u-3)(u-21)(u^2+8u+1).

The quadratic factor is irreducible because its discriminant 29 is a
nonsquare modulo 31. The coefficients a_n=12,b_n=20 give

    R_n(Y)=Y^3+14Y+17u
          =Y^3-17Y-14u mod31.

In the complete residue algebra B0 modulo 31 take

    q31=15u+12u^2+11u^3,
    w31=21+9u+12u^2+12u^3.

Exact reduction modulo M gives

    R_n(q31)=0, q31=11u*w31^2.

The complete component data are:

| B0 residue component | q31 | w31 | R_n'(q31) |
|---|---|---|---|
| u=3 in F_31 | 16 | 15 | 7 |
| u=21 in F_31 | 1 | 12 | 17 |
| u^2+8u+1=0 in F_(31^2) | 14+23u | 12+18u | 7+24u |

In the quadratic component,

    q31/(11u)=6+10u=(12+18u)^2,
    N_{F_(31^2)/F_31}(7+24u)=25,

so the derivative is a unit there as well. An inverse in the entire
degree-four residue algebra is

    R_n'(q31)^-1=3+5u+10u^2+17u^3 mod(M,31).

The replay verifies this inverse, both polynomial identities, and all
component values. Hensel then gives a local cubic root in the prescribed
11u squareclass at **every** B0 place above 31. The corresponding
v=z*w supplies the monic quadratic norm factor shape in every E0
completion above 31.

At both primes the program also performs one Newton lift in the entire
algebra (Z/p^2)[u]/M using a_n=43,b_n=-42 modulo p^2. It checks
R_n(q)=0 and q=11u*w^2 modulo p^2. The unit-derivative argument proves
the infinite lifting assertion; the finite computation checks its
concrete signs, coefficients and source congruences.

## 6. Global and arithmetic boundaries

The two complete local roots belong to B0 tensor Q_31 and
B0 tensor Q_37. Neither is asserted to be the image of a root in B0.
Success at these two primes is not a global norm theorem and is not a
substitute for examining all arithmetic conditions. No other primes
are searched in this final branch.

There is also a uniform generic obstruction that remains valid for
c=85/86. If X is an indeterminate, then

    Phi(a(X)U^3+b(X)/U)

cannot be a norm from L(X,U)/K(X,U). Otherwise base-change
X=(T+T^-1)/2 and specialize U=(T+c)/(cT+1). The target is Phi(T),
which is a unit at that U-place. The quadratic constant extension gives
ord N(J)=2 ord J, so the norm input is also a unit and can be specialized.
It would produce an L(T)/K(T) norm of Phi(T), contradicting the odd
valuation of G, irreducible over L. Thus a uniform rational positive
formula in X is excluded.

This generic-X no-go is not the fixed-member assertion. A special
algebraic factorization for some rational X_n could exist without a
uniform rational factorization in X. No fixed native member of the
c=85/86 family has been proved norm or nonnorm here.

If a global positive q,w is eventually produced, the explicit quadratic
is

    g(U)=U^2+sqrt(11)*v*U+11v^2/2+z*sqrt(11)/(22a_n v),
    v=z*w                  if delta=1,
    v=z*sqrt(10)*w         if delta=10.

The complete source denominator is retained:

    Phi(h_n(U))=
      [U^8 G(a_n U^3+b_n/U)] /
      [D_orig U^4(a_n U^4+b_n)^4].

The norm input is

    a_n^4*N_{F/L}(g) /
    [100C(64+15sqrt(11))*U^2*(a_n U^4+b_n)^2].

Its specialization at the actual rho_n gives V_n as an L/K norm.
It does not alone give a Q(sqrt(11))/Q norm. Even in the delta=1
branch, where the function norm descends to Q(sqrt(11))(U)/Q(U),
rho_n is K-valued. Taking the K-conjugate product only gives a true
norm of V_n^2 and loses the required odd-prime valuation information.

## 7. Specific next step for 6.2 Sol

Keep c=85/86, the literal frozen progression, and the original arithmetic
controls. The next algebraic gate is the unique possible B0-root of
R_n and the two exact square tests q/(11u), q/(110u). A certificate
must record exact B0 elements, with four rational coordinates or a
fully replayable equivalent representation, and verify the displayed
identities modulo M. Finite denominator searches and arbitrary numbers
of p-adic digits do not settle existence or nonexistence.

A negative proof for a specified native pair must exclude the B0-root
or disprove both square identities for its unique root. Even a proof
covering all native pairs would remain a function-field negative
control until an additional valid specialization theorem addresses
the original integer values.

A positive relative norm must still be upgraded to the true arithmetic
norm. Sufficient data are a direct certificate

    x^2-11y^2=d^2 V_n,

or the already proved conditional hidden-prime parity certificate
alongside the relative norm. FACTOR_FREE_TRANSFER.md then supplies
factor-free integralization and Gaussian recovery; the native
orientation is automatic. Only that true arithmetic step can produce
a tenth original norm.

## Replay

    python3 -I -B specialization/next_native_replay.py

This checks the universal interpolation, entire native congruences at
31 and 37, complete B0 residue-algebra certificates and derivative
inverses, both full Newton lifts, and the irreducible quadratic
component at 31. The output explicitly leaves the global fixed-member
and original integer questions unresolved.
