# Exact original-stock synchronization by two signed CRT lifts

This is a factorization-free equivalent stock gate for a GIVEN native negative-
circle point. It is not a closure of all possible negative-circle divisors, and
the uniqueness assertion does not improve on the elementary fact that a positive
square root is unique. Its value is to impose the actual F/G allocation and
ternary phase before any independent positive-circle divisor enumeration.

All constants are the actual complete frozen inputs. Put m=22610, g=3^m,
F=f[34], G=f[36], H=FG and N=S/(gH). The independently checked coprimalities
are gcd(F,G)=gcd(H,78)=gcd(H,N)=gcd(N,3)=1. In addition the actual input has
gcd(H,C)=gcd(H,Omega)=1. No primality of F, G or N is assumed.

## Exact signs and the true ternary phase

For an original stock tuple

    d=3^(m-tau)*J*e, t=3^tau*(H/J)*k, e*k=N, J in {F,G},

the original V=t+13d and T=t-13d obey

    V=T modulo 26*3^(m-tau)*J,
    V=-T modulo 2*3^tau*(H/J).

The ordinary gcds are exactly

    gcd(H,V-T)=J, gcd(H,V+T)=H/J, gcd(H,T)=1.

When tau differs from m/2, the two summands of T have different 3-adic
valuations, so v3(T)=min(tau,m-tau). At tau=m/2, v3(T) can be larger; it
must not be set equal to m/2 without further proof.

The ORIGINAL literal t window removes that central case and identifies the
orientation. For J=F, t>=3^tau*G and t<=t1 imply tau<=4732. For J=G,
d>=3^(m-tau)*G and d<=floor(S/t0) imply m-tau<=4729. Both bounds are below
11305=m/2. These are exact integer-power inequalities, not floating logarithms.

Consequently, for nu=v3(T), there are at most TWO actual branches:

    J=F, tau=nu, eligible only when nu<=4732;
    J=G, tau=m-nu, eligible only when nu<=4729.

If nu is4730,4731 or4732 only the F branch survives; if nu>4732 neither does.
The cuts are independently recomputed interface consequences, not a claim that
all phase-height information was absent from earlier rounds.

## Coprime scaled CRT and unconditional height uniqueness

For an eligible branch put nu=min(tau,m-tau),

    z=T/(2*3^nu), w=V/(2*3^nu),
    A_tau=13*J*3^(m-tau-nu),
    B_tau=(H/J)*3^(tau-nu), M_tau=A_tau*B_tau.

Then gcd(A_tau,B_tau)=1 and the original congruences are

    w=z mod A_tau, w=-z mod B_tau.

Let epsilon_tau,J be their signed CRT involution, equal to1 modulo A_tau
and -1 modulo B_tau. It satisfies epsilon^2=1 modulo M_tau. The canonical
residue is w0=epsilon*z mod M_tau, with0<=w0<M_tau. The corresponding
unscaled modulus is exactly

    Lambda_tau=2*3^nu*M_tau=26H*3^(m-nu).

Already for all tau in[0,m], the exact fixed-input inequality

    26H*3^11305 > floor(sqrt(Omega))

holds. The left side has90936 bits and the right side73211 bits. The sharper
physical-stock cuts give nu<=4732 and an even larger lower modulus. Therefore
EVERY positive integer V on the original positive circle is below Lambda_tau.
If it satisfies this stock branch, it must be the single canonical integer

    V=2*3^nu*w0.

No mod-passage is promoted to success. The candidate is next required to satisfy
the actual physical V/t bounds and the exact auxiliary equality

    V^2-T^2=52S.

Only then recover d=(V-T)/26 and t=(V+T)/2, and explicitly divide by the original
3-powers and F/G factors. The exact equality e*k=N follows and is independently
checked. The original R1 square M^2-L^2=52A, the other two root cuts, positivity,
the complete U and both original physical endpoint pairs still must pass.

Conversely every original mother tuple must occur in one of these two canonical
CRT residues. Thus this is a lossless stock synchronization gate for the original
mother domain, including every independent true phase and exact cofactor split.

## Why the coarser H modulus and a simple convergent argument do not close it

The actual physical V interval has73204-bit width, while H has73013 bits.
Its width divided by2H is a191-bit positive integer. Thus H signs alone leave
many height-eligible residue representatives; the retained 3-adic phase is what
makes the full CRT modulus exceed the original height.

The scaled exact norm is

    w^2-z^2=M_tau*N.

Equivalently with V0=V/3^nu, T0=T/3^nu and Lambda0=26H*3^(m-2nu),

    V0^2-T0^2=2*Lambda0*N.

The full original N cannot be dropped. A standard sufficient continued-fraction
criterion of the form 2V0*T0<Lambda0 is unavailable throughout the physical
window. In fact

    2V0*T0/Lambda0 = V*T/(13gH)
                     > (5/2)N,

using the lower literal t endpoint and the increasing functions
T=t-13S/t and V=t+13S/t. The strict rational inequality is checked on the actual
integers. N has37566 bits; the ratio's certified integer lower bound has37568
bits. The same obstruction persists in the half-scaled coprime formulation
with the corresponding factor of2 adjusted. This identifies a concrete first
bottleneck for any attempted short-vector or convergent shortcut.

## The resulting quadratic form is split, not a Pell equation

Writing the signed CRT lift as w=epsilon*z-M_tau*kappa gives the exact form

    ((epsilon^2-1)/M_tau)*z^2 - 2*epsilon*kappa*z + M_tau*kappa^2 = N.

Its discriminant is exactly 4. In fact the two linear forms

    e=((epsilon-1)/A_tau)*z - B_tau*kappa,
    k=((epsilon+1)/B_tau)*z - A_tau*kappa

have determinant 2, and their product is exactly the displayed quadratic form.
They are the original cofactor integers, not new independent variables.
Conversely, positive odd e,k with e*k=N give

    w=(A_tau*e+B_tau*k)/2, z=(B_tau*k-A_tau*e)/2,

and the signs, physical intervals and negative-circle square must still pass.
All A_tau,B_tau,N are odd, so the half-sums are integers. Thus the apparent
binary quadratic norm is an exact coordinate change of the original factor-pair
problem. Merely treating it as a Pell equation cannot close the remaining
search. A future method needs a genuine constraint linking these two linear
factors to the native negative-circle point and its original L square.

## Actual controls

The correct-U algebraic anchor recovers its exact V, d,t,e,k through the unique
F branch tau=3124; the alternative G branch tau=19486 produces an enormous V
above every original positive-circle height. The anchor remains below both
physical windows and is not counted as a full physical mother witness.

The prescribed h=145818665165 native negative-circle point lies strictly inside
both original physical circle windows. Its v3(T)=0, so the only stock branches
are F,tau=0 and G,tau=22610. Both canonical CRT residues exceed the global V
height before the auxiliary square is tested. This is an actual original-stock
negative control independent of a relaxed-circle point's eventual R1 failure.

No factor scan or enumeration over unknown C divisors is performed. Passing the
CRT candidate bound does not establish any original axis; the remaining exact
square/coupling and stock checks are mandatory.
