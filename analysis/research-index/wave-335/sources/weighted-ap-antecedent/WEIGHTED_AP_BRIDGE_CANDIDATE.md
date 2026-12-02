# Explicit weighted arithmetic-progression shift bridge

**Status: proved and independently audited.** The arithmetic main term,
congruence spectral argument, orbit bound, normalization and downstream
weighted-tail bridge have passed independent checks. The finite controls
below check normalization; the stated theorem rests on the proof.

## 1. Quantified result

Let r2(n) count ordered signed two-square representations, with r2(0)=1.
Let M>=1 be an integer and W:Z/MZ -> [0,B] any function, B>=0. Put

    D32 = 2^(10*2^33).

For every real Y>=2, every real 0<=x<=Y, every integer
1<=h<=Y^(1/4), and every integer t, define

    S_W(x,h;t)=sum_(0<=n<=x) W(n+t) r2(n)r2(n+h).

For q_j=lcm(1,...,j), define the weighted local coefficient

    K_W(h;t)=pi^2 lim_(j->infinity)
      E_(n mod q_j)[W(n+t)nu_(q_j)(n)nu_(q_j)(n+h)],

once M divides q_j. The limit exists for h!=0. The bound is

    |S_W(x,h;t)-K_W(h;t)*x|
      <= 10^30 (2M)^4 B D32 Y^(255/256).               (AP)

The exponent 1/4 in h may safely be weakened. No independence
of W from any residue or exponent history occurs in this statement.
W can in particular be the actual frozen a^2, whose period contains the
entire low target history and the physical phase selector.

## 2. Exact arithmetic main term, including primes dividing h and M

Let N=2M and G_N=SL2(Z/NZ). Let H_h be the complete Hermite set

    H=[[a,b],[0,d]], ad=h, a,d>0, 0<=b<d.

Its cardinality is sigma(h). For an integer matrix A=(A_ij) define

    eta(A)=1_(A11=A22 mod2, A12=A21 mod2),
    F(A)=eta(A) W(((A11-A22)^2+(A12+A21)^2)/4+t).

On eta=1 the argument is an integer and its residue modulo M depends
only on A modulo 2M. Set F=0 on eta=0. Also F(-A)=F(A). The exact
main coefficient, with no limits or transcendental constants,
is the finite expression

    K_W(h;t)= (24/h) sum_(H in H_h) E_(g in G_N) F(gH).   (A)

### 2.1 Quadruples and integer matrices

The map

    (a,b,c,d) -> [[a+c,b+d],[d-b,a-c]]

is a bijection between integer quadruples and the index-four parity
lattice eta=1. Its determinant is a^2+b^2-c^2-d^2. Conversely the
two smaller coordinates are (A11-A22)/2,(A12+A21)/2, so their norm
is exactly the argument used in F, before adding t. For det A=h>0,

    sinh^2(dist(i,Ai)/2)=(||A||_F^2-2h)/(4h)
                       =(c^2+d^2)/h.

Thus the weighted correlation is the literal weighted determinant-h
matrix ball count. This works for even as well as odd h; no weighted
version of the old alternating dyadic recurrence is needed.

### 2.2 Why the Hermite mixture gives the local density

Here are the details needed when h and M are not coprime.
Partition determinant-h integer matrices by their content g, the gcd
of all four entries. Necessarily g^2|h. Primitive determinant-m matrices,
m=h/g^2, form the single integral double orbit

    SL2(Z) diag(1,m) SL2(Z)

by Smith normal form. Their number of left cosets is
psi(m)=m product_(p|m)(1+1/p). The identity
sum_(g^2|h)psi(h/g^2)=sigma(h) is multiplicative and checked at prime
powers by the geometric series. Uniform averaging of these left
cosets and uniform left multiplication modulo N is also right
SL2(Z/NZ)-invariant: right multiplication permutes the left cosets.
The reduction map SL2(Z)->SL2(Z/NZ) is onto. The left-right action on
primitive matrices of prescribed determinant modulo each p^e is
transitive, by the same elementary Smith operations with a unit entry.
Consequently this mixture is uniform on each primitive local orbit.

At a prime p, write v=v_p(h). The content-j part has weight

    psi(p^(v-2j))/sigma(p^v),  0<=j<=floor(v/2).

Independently, count matrices modulo p^k with determinant h, for k>v.
After removing their content p^j, the primitive count modulo p^r is

    (1-p^-2)p^(3r)                 if p does not divide h/p^(2j),
    (1-p^-2)(1+1/p)p^(3r)         otherwise.

The first formula is |SL2(Z/p^r)|. In the second, the primitive
rank-one count modulo p is p^3+p^2-p-1; its gradient has a unit
coordinate, so lifting contributes exactly p^3 per level. The content
scaling then makes the normalized local mass

    (1-p^-2)p^(-2j)
      times [1+1/p if v-2j>0, and 1 if v-2j=0].

Dividing by the total local determinant density
(1-p^-2)sigma(p^v)/p^v gives precisely the Hermite content weights.
This proves equality of the local conditional distributions for every
p, including p|h and p|M. At primes not dividing M, the weight is
constant and the factors sum to the usual determinant density. Thus
the complete determinant singular density with weight F is

    (6/pi^2) * (1/h) sum_(H in H_h) E_g F(gH).

At odd primes the quadruple-to-matrix linear map is invertible over
Z_p. At p=2 its image has index four, so pushforward of normalized
Haar measure has density four on the parity lattice. Therefore the
weighted quadratic-form singular density is four times the preceding
determinant density. Multiplication by pi^2 gives exactly (A).

This also proves existence and the value of the limit in Section 1:
once the p-adic level exceeds v_p(h) and the weight's level, the
primitive lifts have fixed conditional proportions; the remaining
primes supply the absolutely convergent product of (1-p^-2).

As a normalization check, W=1 gives the established formula

    K_1(2^k u)=8|2^(k+1)-3|*sigma_-1(u)/2^k, u odd.

The native verifier checks this for h=1,...,24 and separately checks
the full target-congruence distribution in 63 prime-power cases.

## 3. The analytic inputs and the reason Hecke is not required

Use the exact pre-trace formula, the positive hyperbolic heat kernel,
and the compactly supported radial bump already proved in #1548.
The additional input is Selberg's uniform bound lambda_1>=3/16 for
congruence subgroups. A primary public exposition states this bound
for congruence subgroups in the first paragraph of Bourgain--Gamburd--
Sarnak, *Generalization of Selberg's 3/16 theorem and affine sieve*:
https://www.ias.edu/sites/default/files/math/Bourgain_Gamburd_Sarnak_GenSel.pdf
Another public primary source identified by root is Sarnak's Baltimore
lecture: https://web.math.princeton.edu/sarnak/baltimore.pdf .

Let Gamma=PSL2(Z), and let Gamma_N be the kernel of its reduction
modulo N up to sign. It is a normal congruence subgroup and its
index I is at most N^4. The orbit count is decomposed over I cosets
and all sigma(h) Hermite points. No Hecke eigenvalue bound is asserted
for this congruence-restricted matrix family. The price is explicit
powers of h, which are affordable because h<=Y^(1/4).

For H=[[a,b],[0,d]], the point z=Hi has

    0<=Re z<1,  h^(-1)<=Im z<=h.

Write z=x+iy. If dist(z,gamma z)<=r for gamma=[[a,b],[c,d]], the
imaginary-part ratio gives |cz+d|<=exp(r/2). Thus the number of
possible c is at most 2exp(r/2)/y+1, and for each c the number of
possible d is at most 2exp(r/2)+1. If (c,d) is primitive, all top
rows completing determinant one are (a0,b0)+k(c,d). The image gamma z
then changes by the real translation k. The Euclidean disk describing
the hyperbolic radius-r ball about z has horizontal projection of
length 2y sinh r. Consequently there are at most y exp(r)+1 possible k.
Nonprimitive bottom rows produce no matrices. Multiplying and using
2exp(r/2)+1<=3exp(r/2) yields the orbit count

    <=(9+6/y+3y)exp(2r) <=18h exp(2r).                (O)

This includes every Gamma_N orbit element. Normality makes the same
bound valid at g z, for every g in Gamma, without depending on the
chosen coset representative. The bound (O) replaces the earlier,
unnecessarily crude h^4 count.

At heat time T^(-2), the shifted positive kernel from #1548 satisfies

    0<=K_T(r)<=T^2/(4pi) exp(-T^2*r^2/4).

For T>=1, split r into [j/T,(j+1)/T). Using
exp(-j^2/4+2(j+1))<=3^10(8/9)^j, the preceding orbit count gives
heat spectral mass at z at most 10^8 h T^2. Thus local mass for
|spectral parameter|<=T is at most 3*10^8 h T^2. This includes
continuous spectrum and the low complementary parameters.

Use the same bump b_delta as #1548, for 0<delta<=1. Its transform
has modulus at most one, and for real t at most 10^6 delta^(-4)|t|^(-4).
The mass below delta^(-1) and the dyadic tails therefore give

    sum/integral |bhat_delta(t)| |u_t(z)|^2
          <=2*10^15 h delta^(-2).

At i the same bound holds with h=1. Cauchy--Schwarz gives the
corresponding off-diagonal absolute spectral mass at (i,gz):

    <=2*10^15 sqrt(h) delta^(-2).                     (B)

This is an ordinary congruence pre-trace estimate; Hecke operators do
not enter it.

## 4. Ball transforms, smoothing, and explicit exponents

Selberg's gap means that every nonconstant complementary parameter
has imaginary part at most 1/4. The spherical-function argument used
in #1548 then gives

    |phi_t(r)|<=3(1+r)exp(-r/4)

on the entire nonconstant unitary spectrum. Integrating over a ball
with y=sinh^2(R/2) gives, with a generous upper constant,

    |h_R(t)|<=200[1+log(4(1+y))](1+y)^(3/4).

The ball of radius R+delta convolved with b_delta is an upper bound
for the sharp ball; radius max(0,R-delta), or zero if R<delta, is
a lower bound. Since y=x/h<=Y/h and delta<=1, both transforms are
bounded by

    12000*(Y/h)^(3/4)*log(2Y)

when 0<=x<=Y, 1<=h<=Y. Combining with (B), summing I<=N^4 cosets
and sigma(h)<=h*tau(h) Hermite points, and counting both matrix signs,
gives the nonconstant error

    <=10^23 N^4 B tau(h) h^(3/4)
           Y^(3/4) delta^(-2) log(2Y).              (C)

The constant spectral term is exactly the expression (A), times x.
Its upper/lower smoothing change is at most

    144 B tau(h) Y delta.                            (D)

Indeed |Delta y|<=e(1+y)delta, and the factor I from the coset sum
cancels the same factor in vol(Gamma_N\H)=I*pi/3. Each sign has
been included in 144. The lower cutoff case R<delta obeys the same
area bound.

Take delta=Y^(-1/64). The elementary divisor bound already used in
#2138 gives tau(h)<=D32*h^(1/32). Also log(2Y)<=128Y^(1/128).
Under h<=Y^(1/4), the two exponents are

    (C): 3/4+1/32+3/16+1/128+1/128=63/64,
    (D): 63/64+1/128=127/128,

both strictly below 255/256.
All constants sum to less than 10^30 N^4 B D32. This proves the
claimed numerical bound (AP).

Finite regularity is handled exactly as in #1548: first convolve with
a smooth probability approximate identity, use (B) for spectral
domination, and pass to the limit; each fixed determinant geometric
sum is locally finite. No unproved sharp pre-trace interchange is used.

## 5. What this does and does not establish downstream

Apply (AP) to each pair of actual labels contained
in 3^c,5^d<=X^(1/4)/4. These are still genuine original integer
representations. The low-history test and the eventual exponent laws
are unchanged; only the literal finite exponent lengths shrink.
Their discrepancy must be recomputed using those shorter lengths.

The real-window endpoint subtraction incurs at most
10^32(2M)^4 B D32 X^(-1/256) after normalization by X. This is tiny at
the double-exponential scales of interest. The weighted local main
term is connected to the finite-modulus tail theorem with
all low deep-prime powers, rough conductors, diagonals and prefix
errors explicitly paid in WEIGHTED_RAW_BRIDGE_CANDIDATE.md. The filename
records its development stage; its current status is the proved weighted
raw bridge. This new argument is separate from the simpler s=75 calculation.

## 6. A longer-label form without the divisor-constant loss

There is a further elementary improvement. In the sum over Hermite
matrices keep its exact cardinality sigma(h)=h*sigma_-1(h), instead
of bounding it by h*tau(h). Since

    sigma_-1(h)<=sum_(1<=d<=h)1/d<=1+log h<=2log(2Y)

for 1<=h<=Y and Y>=2, the derivation of (C) gives directly

    nonconstant error
       <=2*10^23 N^4 B h^(3/4)Y^(3/4)
                    delta^(-2)[log(2Y)]^2.           (C')

The constant-term smoothing error (D) similarly becomes

    <=288 B Y delta log(2Y).                         (D')

These statements use the exact same congruence spectrum and orbit count;
they introduce no Hecke estimate and no additional analytic input.

Take delta=Y^(-1/384), assume 1<=h<=Y^(8/25), and use
log(2Y)<=1024Y^(1/1024). The exact exponents in (C') and (D') are

    3/4+(3/4)(8/25)+2/384+2/1024
       =38291/38400 <1023/1024,
    1-1/384+1/1024=3067/3072 <1023/1024.

The first coefficient is at most
2*10^23*1024^2<10^30; adding 288*1024 leaves this inequality strict.
Consequently the following stronger theorem holds for EVERY M>=1,
EVERY weight W:Z/MZ -> [0,B], EVERY Y>=2, EVERY 0<=x<=Y,
EVERY integer 1<=h<=Y^(8/25), and EVERY integer t:

    |S_W(x,h;t)-K_W(h;t)x|
       <=10^30(2M)^4 B Y^(1023/1024).                (AP')

The main coefficient K_W is exactly (A). The divisor constant D32 is
absent. This is an improvement in the explicit theorem, not an
asymptotic decimal refinement. It allows the literal rectangle
3^u,5^v<=X^(8/25)/4, with c=(8/25)log X; after both real endpoints
the normalized AP budget is at most

    10^32(2M)^4 B X^(-1/1024).

The weighted raw proof uses no special property of eta=1/4 beyond its
AP shift range. Thus its formulas remain valid with eta=8/25 and
c=eta log X, retaining the diagonal as 512(log X)/c^2.
The s=73 gate above does not need this stronger variant.
