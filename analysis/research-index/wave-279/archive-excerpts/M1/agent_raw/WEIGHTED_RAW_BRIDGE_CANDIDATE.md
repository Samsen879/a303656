# Actual a^2-weighted raw square: complete smooth/rough/diagonal bridge

**Status: proved, with independent arithmetic, analytic and rational-gate
audits.** The explicit weighted AP theorem is proved in the companion
file. The independent root implementation of the s=73 gate agrees exactly
with this branch's implementation. Finite computations check constants and
normalizations; they do not replace the infinite arguments. This file never
takes an infinite L2 limit of a fixed finite label distribution.

## 1. Objects and sufficient domains

Let Y0=35801 and let P0 be 2 times the product of all inert primes
p<=Y0 (including 3). The weight a^2 reads exactly the original physical
phase selector and the complete low target history. Its period divides

    m0=216 product_(7<=p<=Y0,p=3 mod4) p.

Fix an integer Z>=3^31, q=lcm(1,...,Z), and a real X with C=log X.
Put eta=1/4 and c=eta*C. Require

    c>=2log Z+140, c^2>=Z, c^2>=Y0.

Use the literal shorter rectangle

    L_b=floor(log(X^eta/4)/log b)+1, b=3,5,
    S={3^u+5^v:0<=u<L3,0<=v<L5}, N=L3*L5,
    Y_X(n)=(pi*N)^(-1)sum_(s in S)r2(n-s).

Labels retain their multiplicities and lie below X^eta/2<=X/2.
Every original exceptional integer still has Y_X(n)=0.
Let J_q and H_q be the actual finite and eventual whole-period Gaussian
profiles with these same shared exponent coordinates.

Let W=a^2, B=t^(-2). From the frozen inverse-moment certificate,

    E W < cstar^2/(k0^2 A0^2)*(7/20),  W<=B.

Here the actual adaptive threshold, A0,beta,kappa and low S_Y are
unchanged. Put

    V=41*cstar^2/(k0^2 A0^2)*(7/20).

The constant 41 is the proved low Gaussian kernel-square ceiling.

## 2. High and low conductor payments

Write u=log c, L=log Z and

    G=(891/500)*(2u+1/(4u)),
    Sminus=(89/50)*(L-1/(2L))*(1-3/sqrt Z).

The exact finite low-prime product satisfies

    37/5 < 2 product_(p<=Y0,p=3 mod4)(1-1/p)^(-1) < 15/2.    (1)

It is checked by the same 1914-prime rational sieve as K_low^2<41.
Let B_H(Z) be any valid upper bound for the complete coprime-to-6
eventual conductor tail. In particular the original B_E(Z) from #2138
is valid for every Z>=3^31; the newly refined B_new is valid in its
separately stated log-Z interval.

Define

    M_H = 5G/37 - 2Sminus/15,
    E_H = (50/(9c))*M_H + (125/444)*G/c^2,
    R_H = 26*(1+2u)/c,

    T_L = 6000/Z,
    M_L = (8G/pi^2)*(1917/Z),
    E_L = (50/(9c))*M_L + (1915*2950/(81pi^2))*G/c^2,
    R_L = (208/3)*1915*(1+2u)/(Z*c).

The actual weighted raw-square bound is

    A_X[W(Y_X-H_q)^2]
      <= V*[(sqrt(B_H)+sqrt(E_H))^2+R_H]
         +2B*[(sqrt(T_L)+sqrt(E_L))^2+R_L]
         +B*[Phi(c,Z)+512*C/c^2]
         + explicit AP and lattice endpoint errors.       (2)

The AP error is at most 10^32(2m0)^4 B D32 X^(-1/256).
The inherited shaped-lattice and periodic-square errors may be paid by
the previous unweighted endpoint budget times B. They continue to use
the actual X, not exp(c). Formula (2) is the requested use of the
actual a^2 shape: only the low deep-power and diagonal/prefix pieces
retain the worst-case coefficient B.

## 3. Pointwise weighted pair-tail decomposition

Let M contain the entire p-primary part of q for p|P0, and put Q=q/M.
For two distinct actual labels s,t set h=t-s, so h is nonzero and even.
Let L_e(s,t) be the low-target average

    E_(n mod M)[W(n)nu_M(n-s)nu_M(n-t)].

Its complete p-adic analogue is L_infty(s,t). Let K_Q(h) be the
complementary finite Gaussian pair kernel and K_H,infty(h) its full
complementary Euler kernel. The exact weighted local main difference is

    (L_infty-L_e) K_H,infty + L_e (K_H,infty-K_Q).     (3)

The order in (3) is essential: the low difference is paired with the
full complementary kernel, and the high difference with the finite
low kernel. The latter satisfies 0<=L_e<=V.

For the odd complementary primes, the positive divisor expansion gives

    K_H,infty(h)-K_Q(h)
       <=sum_(d|h,(d,P0)=1,d not dividing q)1/d.      (4)

The omitted constant product of (1-p^-2) is at most one. This is an
upper bound for each real nonzero gap; no finite-label infinite norm
or primewise independence has been used.

### Low deep powers and their signs

For a low inert p, let e=v_p(q). The difference between the infinite
local norm density and its p^e conditional expectation is supported
on the one class n-s=0 mod p^e. Hence the two-shift conditional
covariance is zero unless p^e|h, and otherwise is supported on that
same class. W is constant in the p-coordinate on its support because
its p-period divides p^e. After integrating that coordinate, the
weighted increment is W evaluated at s times

    D_p(h)=K_p,infty(h)-K_(p^e)(h).

The value D_p can be negative; its sign is retained until the positive
upper bound is taken. The explicit local kernels imply

    (D_p)_+ <=(1-p^-2) sum_(j>e,p^j|h)p^-j.          (5)

At p=2, the norm-density difference is supported on
n-s=0 mod 2^(e-1), possibly two classes modulo 2^e. W's 2-period is
8 and e-1>=3, so it is constant on both classes. Integrating their
sum gives the same weighted identity with D_2. For even h,

    (D_2)_+ <=3 sum_(j>e,2^j|h)2^-j.                (6)

In particular the cancellation when v_2(h)=e-1 is preserved.

In a telescoping product, other low primes may still carry finite
kernels. They are controlled relative to the infinite ones by

    K_(p^e)(h) <= [1+p^(-e)/(p^2-1)] K_p,infty(h), p odd,
    K_(2^e)(h) <= [1+2*2^(-e)] K_2,infty(h), h even.

For odd p the possible positive difference occurs only at v_p(h)=e
and equals p^(-e-2). For p=2 it occurs only at v_2(h)=e and equals
2^(-e); K_2,infty(h)>=1/2. Summing all relative excesses is less than
1000/Z; the product is therefore below 2. After discarding negative
telescoping increments and using W<=B, (5)--(6) give

    (L_infty-L_e)K_H,infty
      <=2B sum_(d|h) m_P(d)*h0(d)/(pi^2*d),              (7)

where h0(d)=4,0,24 according as d is odd, d=2 mod4, or 4|d, and
where m_P(d) is the number of primes p|P0 for which v_p(d)>v_p(q).
Multiplicity is essential: telescoping proves this counted union,
not an indicator of the union with multiplicities deleted.
The usual complete Euler factor is exactly what converts (5)--(6)
to these h0 coefficients. Thus the Gaussian Fourier weights 1,0,4
have not been substituted for the actual shift coefficients.

## 4. Finite smooth tails with all mixed conductors

Take the smoothness cutoff y=c^2. For high conductors, exclude every
p|P0. Their total reciprocal smooth mass is at most 5G/37 by (1).
Their retained q-divisor mass is S_q/S_M>2Sminus/15 because the low
finite divisor mass S_M is below the full low Euler product 15/2.
Subtracting gives M_H. The exact whole-orbit prefix identity and Young
give

    ||mu_d-P_d||_2^2 <=2*(1/L3+1/L5+v5(d)^2/L5^2)

on these high conductors, since 3 does not divide them. Their geometric
5-adic second moment is 3/8. With L3>=9c/10, L5>=3c/5 this yields
exactly E_H, including 125/444. Hilbert-space triangle inequality over
these smooth omitted conductors bounds the finite collision tail by
(sqrt(B_H)+sqrt(E_H))^2.

The smooth conductor set includes arbitrarily deep 3- and 5-powers,
so its preperiod e can exceed the finite axis length L_b. This does
not restrict the bound: when e>=L_b, the L_b initial powers have
distinct b-adic valuations and are disjoint from the eventual support.
Their squared distance is exactly 1/L_b+1/k, with k the eventual
period length, hence at most 1/L_b+e^2/L_b^2. When e<L_b, the exact
whole-orbit identity proves the same inequality. Thus the individual
axis bound, and consequently the Hilbert sums, cover EVERY smooth
conductor without a hidden upper bound on its preperiod.

For low marked conductors, retain m_P(d), the sum of all 1915 prime
marks. The full smooth h0-weight mass before marking is 8G/pi^2.
At an odd low prime its fraction past e is p^(-e-1)<1/Z. There are
1914 such primes. At 2, the h0-weight fraction past e is
(3/2)2^(-e)<3/Z. This gives M_L with multiplicities retained.
Applying the same whole-orbit prefix identity, and using m_P<=1915
before extending the valuation terms to all smooth conductors, gives
the displayed E_L. Its factor 1915 must not be omitted.

The complete eventual marked-low tail, counting prime marks with
multiplicity, is below T_L=6000/Z.
Indeed each of the 1913 low inert primes p>=7 contributes at most
5/(4Z) to the coprime-to-6 cofactor union (I(ord_p3)<1). Restoring
2/3 gives the full coefficient

    [24*(5/4)*1913+3936/25]/(pi^2 Z) < 6000/Z.

All mixed cofactors remain inside the full I sum. Another Hilbert
triangle inequality gives (sqrt(T_L)+sqrt(E_L))^2 for the finite
marked-low smooth tail. The p-adic preperiods are included.

## 5. Actual nonzero rough gaps and the equal-label diagonal

For every nonzero actual gap |h|<=exp(c)/2, the inherited positive
rough-divisor estimate gives

    sum_(d|h, some r|d with r>c^2)1/d <=26*(1+2log c)/c.

This proves R_H. For a rough divisor that also has a low deep mark
p^(e+1), the primes p and r are distinct because c^2>=Z. The exact
positive divisor identity gives

    sum_(d|h,p^(e+1)r|d)1/d
      =sigma_-1(h/(p^(e+1)r))/(p^(e+1)r)
      <=sigma_-1(h)/(p^(e+1)r).

Summing the 1915 possible low primes (including 2), using
sum_p p^(-e-1)<1915/Z and the frozen rough-prime sum, proves R_L.
It is not necessary to pay an unmarked rough tail again in this term.

Equal-valued actual labels remain at most 3N ordered pairs. Their
weighted actual r2^2 contribution is at most

    B*512*C/c^2.

The numerator uses log X=C because the Gaussian arguments lie near X;
only the label count shrinks to order c^2. Replacing this term by
512/c would be invalid. This is the only diagonal payment in (2).

## 6. Recombination and the real integer zero event

The weighted AP theorem controls each distinct pair at both actual
real endpoints. Its main term is the weighted local coefficient in
(3). Expanding the genuine square and using the shaped-lattice first
moment for W*H gives

    [weighted raw main]-2<WJ,H>+<WH,H>.

Insert and subtract <WJ,J>. The retained expression is
<W(J-H)^2><=B*Phi(c,Z). The diagonal part subtracted from <WJ,J>
is nonpositive and can be discarded; its actual positive count has
already been paid in Section 5. Applying (4) and (7) to the distinct
pairs, followed by Sections 4--5, proves (2).

The same actual indicator majorant remains

    1_(Y_X=0) <= [g-a(Y_X-H)]^2.

Its first term uses the unchanged low-history soft-square envelope.
Its signed term still projects exactly to q_I and uses
2 sqrt(Dtest*Phi_I(c,Z)), plus the inherited signed lattice error.
The final denominator must still be floor(2X)-floor(X).

Thus the raw square now has the actual threshold shape in V, while
all shared exponents, low history, mixed cofactors, real endpoints,
rough gaps, diagonal multiplicities and finite-prefix errors have
explicit places in the bound. The two independent outward-rational s=73
gates both give 750751775 extra ticks, and hence the strict cap
224202335758185/10^18 for every real X>=2^(2^73).

## 7. Why shorter labels satisfy the full prefix theorem

The older stated sufficient condition C>=2Z was stronger than its proof
needed. Here is the replacement with all quantifiers. Let Z>=4 be an
integer, q=lcm(1,...,Z), c>=2log Z+140, and

    L_b=floor((c-log4)/log b)+1, b=3,5.

For EVERY divisor d of q, its preperiod e=v_b(d) obeys

    e<=floor(log Z/log b)<(c-log4)/log b<L_b.

The last strict inequality follows from floor(x)+1>x. Thus the exact
single-axis identity is valid on every divisor of q, including d>Z.
For d<=Z, put k=ord_(d/b^e)(b). The deterministic inequality

    b0(k-b0)/k<=k/4<=d/4, b0=(L_b-e) mod k,

does NOT require L_b>=k, L_b>=d, or completion of even one period.
Consequently the low-conductor bound

    ||mu_(b,d)-P_(b,d)||_2^2
       <=[e+e^2+d/4]/L_b^2

holds in the present domain. For all other d the unchanged bound
1/L_b+e^2/L_b^2 holds. Finally c>=140 implies
L_3>=9c/10 and L_5>=3c/5, using log3<1099/1000,
log5<161/100 and log4<7/5. Indeed
140(1-(9/10)(1099/1000))>7/5 and
140(1-(3/5)(161/100))>7/5.

Every remaining step in PREFIX_L2_REFINEMENT.md is a positive divisor
sum over exactly these same d. Therefore its complete formula remains
valid with C replaced by c:

    Phi(c,Z) <=(50/(9c))*[(3/2)(S-log Z)+8/5]
                +(325/108)*Z/c^2+(775/72)*S/c^2,
    S=sum_(d|q)1/d.

The identical argument on q_I=216 product_(7<=p<=Z,p=3 mod4)p
also remains valid for Z>=40000. In particular no short-prefix
period-completion assumption is introduced in the signed term.

## 8. A uniform inert short-mass bound at the new endpoint

Let Z_*=21*2^67, D=10^6 and let Z>=Z_* be any integer. Set
L=log Z and d0=log D. The frozen one-million divisor sieve proves
W_D>423/50. Its unique-large-prime extension proves

    W_low(Z)> (423/50)*[1+F(L)],
    F(L)=(1/2)log((L-d0)/d0)
       -(3/125)[1/d0+3/(2d0^2)
                         +1/(L-d0)+3/(2(L-d0)^2)].

This uses BMOR Corollary 1.7 on D<p<=Z/D; it is valid because
Z_* > D^2. The derivative is explicitly positive:

    F'(L)=1/[2(L-d0)]
              +(3/125)[1/(L-d0)^2+3/(L-d0)^3]>0.

Thus it suffices to certify the endpoint. The separate implementations
using 24 and 40 positive atanh-series terms, with exact remainder bounds,
both prove

    (423/50)[1+F(log Z_*)]>12.4499926>62/5.

All log brackets are rational and all remainders are outward; the printed
decimal is explanatory only. This establishes W_low(Z)>62/5 for EVERY
integer Z>=Z_*, independent of X. Together with the frozen bound
W(Z)^2<(761/100)log Z, valid for log Z>=32, Section 7 gives

    Phi_I(c,Z)<(50/(9c))*[sqrt((761/100)log Z)-62/5]
                +(325/108)*Z/c^2
                +(80/27)*sqrt((761/100)log Z)/c^2

for EVERY such Z and EVERY c>=2log Z+140. The actual s=73 theorem
fixes Z=Z_* once and applies this estimate over its full X half-line.

## 9. Monotonicity over the actual half-line

Fix Z=Z_*, and fix the rational cstar, t, w and moments selected at the
endpoint. Write c=C/4. Every c^-2 term times G decreases for c>=e,
as do (1+2log c)/c and C/c^2=4/c. For the only less immediate term,
write M_H=aG-D with a=5/37 and D=2Sminus/15. Since

    G=(891/500)[2log c+1/(4log c)],

the sign of (M_H/c)' is the sign of a(cG'-G)+D. For log c>=L-1
and 48<=L<=52, use

    cG'-G <(891/250)(1-log c),
    D<(89/375)L.

The numerator is therefore at most

    (891/1850)(2-L)+(89/375)L<0.

Our gate checks c>Z/2, hence log c>L-1, throughout the half-line.
This proves E_H decreases. The low marked E_L, rough terms, full Phi,
Phi_I and the diagonal all decrease by their displayed positive formulas.
B_H and T_L are fixed in Z, so their Hilbert-square combinations decrease
too. The AP error X^-1/256 decreases. The inherited shaped-lattice
endpoint bounds are decreasing once their verified endpoint conditions
hold. Therefore the single rational endpoint gate controls EVERY real
X>=2^(2^73), and the final denominator remains floor(2X)-floor(X).
