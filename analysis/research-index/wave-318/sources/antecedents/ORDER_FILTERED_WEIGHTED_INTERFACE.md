# The order-filtered modulus in the actual weighted window

Status: proved and independently audited. This file makes all changes
to the modulus explicit. Root and a separate raw-square agent checked
the enlarged-modulus interfaces. The fixed-prime lifting argument
received a separate audit. Two independently written outward-rational
gates, with different logarithm/root enclosures and different treatments
of the alternating Mellin sum, both pass. The conservative cap below
uses the larger of their sufficient payments.

Let E be the positive integers with no representation

    n=a^2+b^2+3^c+5^d, a,b,c,d nonnegative integers.

Then for EVERY real X>=2^(2^70), with the actual integer denominator,

    #(E intersect(X,2X])/[floor(2X)-floor(X)]
        <224202350191918/10^18
        =224.202350191918 ppm.                      (THEOREM)

This improves the sufficient starting point while preserving a strict
improvement on the s76 cap224.202358692674 ppm. It does not assert the
optimal starting point or dominate the smaller s77 cap. No actual
exception integers have been enumerated at this enormous scale.

## 1. Exact objects

Fix integers Z,H3,H5, with 46<=log Z<=52 and H3,H5>=10^6. Put

    qZ=lcm(1,...,Z),
    L_j(H)=lcm(j^r-1:1<=r<=H),
    Q=lcm(qZ,L_3(H3),L_5(H5)),
    QI=216 product_(p|Q,p>=7,p=3 mod4)p.

All these are fixed as X varies. QI divides Q. The shared exponent
laws P_d are the original simultaneous whole-period laws; they are
not changed to separate prime laws. The low history, physical phase,
and low moment certificate stop at35801 exactly as before.

For eta=99/100 and every real X in the proposed range, retain the
literal rectangle L_a=floor(log(X^eta/4)/log a)+1, a=3,5, all labels
with multiplicity, and the true integer window (X,2X]. Write C=log X,
c=eta C, and let J_Q,H_Q be the actual and eventual Gaussian profiles.

## 2. The low-history head is valid for this finite set

The frozen source2057/LOW_HEAD_PROOF.md explicitly states its Gaussian
lower bound for any reference modulus containing1,...,40000, and its
conditional variance for every finite inert set containing the low
panel. source2138/agent_endpoint/ADAPTIVE_SOFT_SQUARE_PROOF.md §1 has
the same finite-terminal-set quantifier. Consequently

    H_Q >= k0*kappa*S_A/Csplit(Q), k0=8/225,
    Var(S_A|F_low)<=alpha*S_Y^2+beta*S_Y,

where A is the inert support of Q. The source constants alpha,beta
and every authenticated low moment remain unchanged. The threshold
T=max(t,(k0/cstar)*kappa*(A0*S_Y+beta)) is measurable in the same
fixed low period m0. The actual W=a^2=T^-2 therefore still reads
all the original low history. Define explicitly

    zeta=(k0/cstar)*kappa*S_A, a=1/T, g=(1-zeta/T)_+.

Then H_Q>=zeta and1_(Y_X=0)<=[g-a(Y_X-H_Q)]^2 pointwise.
The soft function g reads QI; it is
not incorrectly declared measurable in the old qI(qZ).

## 3. Every extra Euler factor is paid

Let L=log Z and K=(167/500)H3^2+(49/100)H5^2. The complete new-prime
log mass is at most K. Since every such prime exceeds Z,

    sum_(p|Q,p>Z)log(1-1/p)^(-1)<=V:=K/((Z-1)L).

For V<1/2, the following sufficient bounds apply:

    Csplit(Q)^2 < [(301/500)L]/(1-2V),
    S_Q=sum_(d|Q)1/d < [(891/500)(L+1/(2L))]/(1-V),
    W_I=sum_(d|QI)w(d)/d <sqrt((761/100)L)/(1-V).

This also permits all higher powers of old primes because the old
upper bounds already use their complete Euler factors. The extra
inert factor1+1/p is bounded by(1-1/p)^(-1). No density or split/inert
proportion is assumed for the added primes.

The coarser V is chosen deliberately for a short certificate. The
sharper packing bound lambda*ctheta/L times the sum of
log(1+A_jHj^2/(ell Z)) is optional and is not used in the gate.

## 4. Complete high tail, including newly retained primes' powers

Set ell=9999/10000, ctheta=10001/10000, lambda=Z/(Z-1),
a=297/250,b=86/125,c3=28/9,c5=16/7,D_j=A_j/(ell Z), and

    g_j(t)=c_j*t^(-3/2)*[(3a/2)log t+b-a log c_j].

BMOR gives ell*y<theta(y)<ctheta*y for every y>=Z in this domain.
For t>=Hj>=10^6, the refined cyclotomic LCM bound gives

    W_j(t)=sum_(p>Z,ord_p(j)<=t)1/(p-1)
       <=lambda*ctheta/L*log(1+D_j t^2).

Every p>Z not dividing Q has both orders>Hj. The low-prime-excluded
cofactor estimate in HIGH_COMPLEMENT_COFACTOR_TAIL.md gives an
additional factor15/37 on each g_j, since Hj^(3/2)/c_j>35801.
Positive complete-cofactor union and partial summation therefore give
the following high-complement tail, excluding2 and all inert p<=35801:

    B_Q <=(15/37)*lambda*ctheta/L *
                 sum_j integral_Hj^infinity(-g_j'(u))log(1+D_j u^2)du
          +3/Z+168Z^(-7/8)+(6016+10L)/Z+T_old(Z)/Z,

    T_old(Z)=12Z^(-3/4)+(3+37/L)/Z.

The last term is essential. If p>Z was newly retained in Q, its
remaining omitted powers cost at most(1/Z) times its old unrestricted
prime-union contribution, because p^(-v_p(Q))<=1/p<1/Z. Primes<=Z
retain the entire old unconditional deep-power union. The p^(-1)
energy component retains3/Z. There is no initial-order or middle-order
payment, since all remaining orders exceed Hj>=10^6.

The exact Mellin integral minus a16-term even alternating lower
sum from0 toHj is used to bound the displayed truncated integrals.
Its formula and monotone alternating remainder are proved in
ORDER_FILTERED_TAIL.md §3. In the current gate D_jHj^2<1/10,
and Hj is a perfect square. This is a rational series certificate,
not numerical quadrature. The complete mixed cofactor remains inside
I_P; no primewise independence has entered.

## 5. The weighted finite bridge still uses the actual rectangle

On the high coordinates the finite smooth space is the set of
c^2-smooth d coprime to the fixed low set and not dividing Q. The
eventual norm is bounded by B_Q. Its finite-prefix error uses exactly
the earlier E_H, conservatively subtracting only the qZ retained
mass. This is valid because Q contains qZ. It does not subtract
possibly nonsmooth divisors of Q from the smooth Euler mass.

For the low coordinates, use the full p-primary part of Q. Its
omission exponents are at least those of qZ, so the marked low tail
and its finite smooth/rough error can all be bounded using the old
marks v_p(d)>v_p(qZ). The pointwise factor2 proof remains valid,
since the relative finite-kernel excesses only decrease at larger
levels. The independent fixed-prime lifting certificate supplies

    T_low(Z)<(360000L+4500000)/(pi^2 Z^2).

This bound counts marked-prime multiplicity. Its exact2/3 factors
and every mixed cofactor are retained. It is used only as an eventual
input to the finite smooth Hilbert comparison; no infinite norm of
an atomic finite label law is asserted.

For every pair of actual shifts the high low-coordinate coefficient
is bounded by Holder and Cauchy--Schwarz:

    E[W nu_M(n-s)nu_M(n-t)]
       <=(E W^3)^(1/3)*(E nu_M^3)^(2/3)
       <= cstar^2/(k0^2 A0^2)*(K6*Klow^4)^(1/3)
       < (137/20)cstar^2/(k0^2 A0^2).

Here K6<19/100 and Klow^2<41 are authenticated exact inputs.
The final comparison follows from(137/20)^3>(19/100)*41^2.
The kernel facts E nu_M=1 and nu_M<=Klow hold at every finite depth.
This is a bound for the actual threshold shape, with no independence
assumption about its correlation with the norm kernels.

Thus the complete weighted raw bridge uses the same E_H,R_H,E_L,R_L,
diagonal512C/c^2, and full Phi formulas, with B_Q and T_low substituted
and with S_Q enlarged as in Section3. All nonzero actual gaps remain
bounded by X^eta/2. The eta99/100 AP theorem gives the explicit
normalized remainder10^39(2m0)^4*t^(-2)*X^(-1/8192).

## 6. Full and signed prefix norms on the enlarged modulus

Every d<=Z still divides Q, so the original short-conductor bound
and harmonic subtraction remain valid. For large d the all-order
prefix estimate1/L_a+v_a(d)^2/L_a^2 is valid even if the preperiod
is longer than the prefix; the finite terms then have distinct
valuations and disjoint support from the eventual orbit. No assertion
that all periods or preperiods complete is required.

Use S_Q from Section3 in Phi. Use W_I from Section3, the same
binned lower mass on d<=Z, and the sparse cyclic coefficient793/648
in Phi_I. The binned products all already divide qI(qZ), hence QI.
The sparse count holds for QI as well: every d<=Z with d|QI is
squarefree at all inert primes>=7 and has the same2/3 restrictions.
Its original proof extends to Z>2^67 because

    .609+6/2^13<.61.

Conditional projection of ag is onto QI, whose extra target factors
are expressly included in W_I. The signed-test moment Dtest itself
still uses only the same low inverse moments and cstar.

## 7. Modulus size, fixed parameters, and the real half-line

The root's elementary prime-power estimate gives psi(Z)<1.001Z:
theta(Z)<1.0001Z, and

    psi(Z)-theta(Z)<(51/50)[sqrt Z+76 Z^(1/3)]

when logZ<52. For Z>2^66 this leaves far more than the required
.0009Z. Consequently

    log Q <=(1001/1000)Z+K.

The current exact parameters are

    Z=19*2^64, H3=96000^2, H5=88000^2,
    eta=99/100, w=53/500,
    cstar=5355177/10^6, t=33920/48196593.

The gate proves log Q+230log2<C0/2 for
C0=(693147/10^6)*2^70<log(2^(2^70)). The normalized AP error and
all shaped-lattice errors are below explicit multiples of2^-220.
The old true integer denominator conversion and two-tick reserve
are retained. The script uses a larger10epsilon/t^2+10epsilon/t
endpoint allowance, still less than one probability tick.

All parameters, including Q, are fixed for every larger real X.
The finite high error E_H decreases once c>=Z/2: differentiating
its main numerator(G(c) constant minus retained mass)/c verifies
this directly with logZ>46. The rough, low error, full and signed
prefix, diagonal, and actual endpoint terms likewise decrease.
Hence verification at C0 controls the entire required real half-line.

The producer-independent gate in this folder gives765185508 probability
ticks at scale10^-18. Root's separately written standalone gate gives
765185499 ticks; its finer square-root grid reduces the harmless low
remainder rounding. Freeze the more conservative765185508. Adding the
authenticated base224201585006408 and the retained two-tick reserve
gives224202350191918, proving(THEOREM).

The numerical code verifies the scalar assembly. The mathematical
proof consists of the weighted AP theorem, actual pair decomposition,
complete-tail arguments, fixed-prime lifting, low-history inputs, and
all interfaces above. The independent audits establish those steps;
the tests alone are not substituted for them.
