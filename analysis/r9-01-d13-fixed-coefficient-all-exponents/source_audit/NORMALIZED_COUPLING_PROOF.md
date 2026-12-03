# R9-01: exact normalized coupling and the original mother predicate

This is an independently derived equivalent gate, not a claim that the mother
problem or either divisor search has been solved. All constants are reconstructed
by `verify_inputs.py` from the authenticated original archive. The target U is
the complete 146417-bit integer with tag 1694572635; its hexadecimal digest is
484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf.

## Universal original-mother to canonical-circle implication

This step applies to EVERY original mother tuple, not just the known anchor.
The actual fixed constants satisfy A=16 mod32, S odd, 13 not dividing S, and
sigma=20 mod64. These four statements are checked by the new input replay.

Let an original tuple have positive integer a,b,d,t with ab=A, dt=S and the
original two direction integers x=(3L+2T)/26 and y=(3T-2L)/26. Writing
pi=3+2i gives Z=L+iT=2*pi*(x+iy). Therefore L,T are even and
N(x+iy)=sigma/52=13C. Because dt=S and 13 does not divide S, T=t-13d is
nonzero modulo 13. Thus Z is not divisible by the rational integer 13.

In the split algebra modulo 13, i has values 5 and 8. The norm of x+iy
being divisible by 13 implies (x+5y)(x+8y)=0 modulo 13. If x+8y vanished,
then pi*(x+iy) would vanish at both split values (pi vanishes at 5), so
13 would divide both L and T, a contradiction. Hence x+8y is nonzero and
x+5y=0. It follows directly that both 3x+2y and 3y-2x are divisible by 13.
Consequently beta=(x+iy)/pi=Z/(2*pi^2) is a Gaussian integer of norm C.
This proof uses the original dt=S and the actual 13 direction, not the circle
equation alone.

Because S is odd, d and t are odd. Since L is even, a and b have the same
parity; ab=A is even, so both are even. Their 2-adic valuations sum to 4.
If both were 2, then L=b-13a would be divisible by 8; sigma=L^2+T^2=20 mod32
would then be impossible, since an even square modulo 32 is 0,4 or16.
The only remaining valuation splits are (1,3) or (3,1), which force v2(L)=1.
Then L^2 is 4 or36 modulo64. As sigma=20 mod64, the second choice would
require T^2=48 mod64, impossible for a square. Thus T^2=16 mod64 and v2(T)=2.
Writing L=2l and T=4t' with l,t' odd gives

    u=(5l+24t')/169 odd,
    v=2(5t'-6l)/169 congruent to2 modulo4.

Thus EVERY original mother lies in exactly the canonical integer-circle domain
used below. For theta=beta/beta_star the reduced denominator h divides C.
When h=1, theta is one of the four Gaussian units; +/-i would swap the odd/even
canonical coordinates, -1 makes T negative, and +1 is the actual original seed,
below both required physical windows. Therefore every physical mother candidate
has h>1. This is the universal input needed by the nonlinear-word obstruction.

## Fixed normalizations

Let g=3^22610, B=3^92378, A=(B-g)/2, S=(B+g)/2, sigma=26(U-B),
C=sigma/676, Omega=26(U+B), and Nplus=Omega/8. Put pi=3+2i, so
pi^2=5+12i and pi^4=-119+120i. Let beta=u+iv and zeta=r+is be Gaussian
integers satisfying

    u^2+v^2=C,    r^2+s^2=Nplus,
    u odd,       v congruent to 2 modulo 4.

The original directed negative and positive circles are

    Z=L+iT=2*pi^2*beta,
    W=M+iV=2*(1+i)*zeta.

Thus L=10u-24v, T=24u+10v, M=2(r-s), V=2(r+s). The original D=13
direction is automatic in this normalization:

    (3L+2T)/26=3u-2v,
    (3T-2L)/26=2u+3v.

Set P=pi^2*beta and Q=(1+i)*zeta. The four original roots, when their
cuts are exact, are

    alpha=a+id=(Q-P)/13,
    beta_axis=b+it=Q+P.

These are exactly a=(M-L)/26, b=(M+L)/2, d=(V-T)/26, t=(V+T)/2.

## A single small-coefficient integer coupling

The two fixed norms alone give

    2*Nplus-169*C=13*B.

Consequently Re(alpha*conjugate(beta_axis))=ab+dt=B. This fixed sum does
not yet restore the two ordered products A and S. Their difference is

    ab-dt=Re(alpha*beta_axis)
         =Re(Q^2-P^2)/13
         =[119(u^2-v^2)+240uv-4rs]/13.

Since A-S=-g, define

    E(u,v,r,s)=119(u^2-v^2)+240uv-4rs+13g.

Then, conditional only on the two displayed circle norm equations,

    M^2-L^2-52A=2E,
    V^2-T^2-52S=-2E.

Thus E=0 is equivalent to the original R1 equality M^2-L^2=52A and to
the auxiliary V equality. With the four exact inverse cuts it is equivalent
to ab=A and dt=S. The original R0 equality sigma-T^2=L^2 is already supplied
by the negative circle; the auxiliary V equality never replaces R0 or R1.

## The four inverse cuts are one exact congruence, under both norms

Because all four displayed coordinates are even, the divisions by 2 are
automatic. The two divisions by 26 are equivalent to Q-P being zero in
Z[i]/13. The factorization of x^2+1 modulo 13 has roots 5 and 8.
At i=5 the pi term vanishes, and the necessary equation is r+5s=0 mod13.
At i=8, (1+i)=9 and pi^2=10, so the equation is

    r+8s = 4(u+8v) modulo 13.                       (G13)

For the actual constants, gcd(C,13)=1 and v_13(Nplus)=1; these are
independently checked numerically. Therefore u+8v is nonzero modulo 13.
If (G13) holds, r+8s is nonzero. But

    (r+5s)(r+8s)=r^2+s^2=Nplus=0 modulo 13,

so r+5s must be zero. Thus (G13) alone is equivalent to all four inverse
cuts, provided the two original norms hold. Without the norm hypotheses,
one must retain both modular equations. No converse is asserted outside
that domain.

For any divisor parameter j relative to the R8 primitive positive seed,
the condition 13 divides j flips the only 13 direction and makes r+8s=0.
It therefore fails (G13) for every unit. This last interpretation is
optional; the gate and proof do not enumerate or factor j.

## Positivity, both physical windows, and the exact stock

Retain the literal L0,L1 from the raw original bridge and the integer t0,t1
obtained by ceiling/floor of the original radical trace. Require

    L0 <= L <= L1 < 0 < T,    M>0, V>0,
    T*t0 >= t0^2-13S,        T*t1 <= t1^2-13S.

When E=0, A,S>0 imply M>|L| and V>T. Hence the four inverse roots are
strictly positive if (G13) holds. The last two inequalities use the actual
rounded endpoints; they are exact because t-13S/t is increasing on positive
t. After the cuts, also verify the literal integer inequalities t0<=t<=t1.

Finally retain, without relaxation,

    J in {F=f[34],G=f[36]}, 0<=tau<=22610,
    d=3^(22610-tau)*J*e, t=3^tau*(H/J)*k, H=FG, e,k positive integers,
    e*k=N=S/(3^22610*H).

The complete U is restored by the original weighted root norm. Its heads,
49 exact marker valuations and 42 inert conditions are independently checked
on that complete fixed integer. The normalized gate therefore preserves
every original mother quantifier. It gives no new full-window point by itself.

## Actual positive and negative controls

The original algebraic anchor uses beta=beta_star and zeta=W_star/[2(1+i)].
It passes E=0, (G13), all four roots, the complete U, exact stock J=F,tau=3124,
and e*k=N. It is below BOTH original physical windows and is therefore only
an algebraic positive control and a physical negative control.

The actual primitive positive seed zeta0=(15+8i)*xi, xi=W_star/[34(1+i)],
paired with the same beta_star has both correct integer circle norms and
positive M,V. It fails E=0 and (G13), so it is not an original axis.

The supplied fixed 13 flip of zeta0 passes the positive norm in all four
Gaussian unit variants; every variant fails the four original inverse cuts.
These controls are performed on complete integers, not modular surrogate
points or short receiver tags.

## Minimal replay

    python3 -I verify_inputs.py --authenticated-parent authenticated_parent.json --extract-to fixed_inputs
    python3 normalized_mother_gate.py --inputs fixed_inputs --receipt normalized_gate_receipt.json

The first script has no third-party dependencies or inherited code imports.
The second imports only that new R9 verifier. No factor scan is performed.
