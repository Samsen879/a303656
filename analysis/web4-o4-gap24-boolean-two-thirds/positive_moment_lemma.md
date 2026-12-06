# A positive comparison without a squarefree restriction

Author: circle_average; independently derived with root and physical_sieve,
2026-12-01. This note proves the uniform Nair--Tenenbaum moment input and
checks the resulting native Boolean window theorem. The original explicit
constant theorem from the squarefree route remains a valid separate baseline.

Throughout, r(n)=r_2(n), r0(n)=r(n)/4, and b(n)=1_{r(n)>0}. All sums below
are over positive integers. A split prime means p=1 modulo4, hence p>=5.
Logarithms are natural. The native phase alpha is either73 or181 modulo216.

## 1. Exact pointwise comparison, including all prime powers

Use the already proved Brun coefficients rho_v(d), supported on squarefree
split d<=D=v^29, with |rho_v(d)|<=1 and

    sum_{d|M} rho_v(d) <= 1_{no split p<=v divides M},
    sum_d rho_v(d) 2^omega(d)/d >= 1/(4 log v)                 (1)

for every integer M and all sufficiently large real v. Define

    y0(p)=(p+1)/(2p-1),
    y0(d)=product_{p|d} y0(p),
    w_v(N)=sum_{d|N} rho_v(d)y0(d),
    P_v(n)=product_{p|n, p split, p<=v} (1-y0(p)),
    h_v(n)=r0(n)P_v(n).                                    (2)

For every N, assign independent Bernoulli variables of probabilities y0(p)
to the finite set of split primes p<=v dividing N. Apply the first inequality
in(1) to the product M of the selected primes and take expectations. This is
an identity about a finite polynomial, not a model for the distribution of
integer divisibility. It gives exactly

    w_v(N) <= P_v(N).                                      (3)

The coefficient sign causes no problem: expectation is linear and the
underlying inequality holds for every subset of the finite prime set.
Every split prime is coprime to24; therefore it cannot divide both m and
m+24. Hence P_v(m(m+24))=P_v(m)P_v(m+24). Multiplying(3) by r(m)r(m+24)
gives the pointwise inequality

    r(m)r(m+24)w_v(m(m+24))
       <=16 h_v(m)h_v(m+24).                               (4)

No sign assumption is made on w_v. The right side is nonnegative and is
supported exactly on the genuine Boolean pairs b(m)b(m+24)=1, since
0<1-y0(p)<1 for all split primes.

For e>=1 the complete local values of h_v are

    h_v(p^e)=(e+1)(p-2)/(2p-1)  if p split and p<=v,
    h_v(p^e)=e+1                 if p split and p>v,
    h_v(p^e)=1_{e even}          if p=3 mod4,
    h_v(2^e)=1.

In particular h_v(p)<1 at small split primes, h_v(p)=2 at large split
primes, and 0<=h_v(n)<=r0(n)<=tau(n), uniformly in v. No squarefree
restriction, square-divisor expansion, or physical tail is involved.

## 2. Uniform two-variable moment theorem

For every fixed real t>1 there is C_t>0 such that for all sufficiently
large X, all real Z,H,v satisfying

    X/3<=Z<=X,  X^(1/2)<=H<=X,  5<=v<=X^(1/4),

one has

    sum_{Z<m<=Z+H} [h_v(m)h_v(m+24)]^t
       <= C_t H (log X)^(2^t-2)/(log v)^(2^t-1).             (5)

All constants are independent of v,Z,H. Consequently(5) also bounds the
sum restricted to either native phase. The exponent1/2 in the length
assumption is only a convenient safe choice, far below every later length.
Moreover, for the full parameter range1<t<=2 one may choose a single
constant C and a single starting threshold X0 in(5), independently of t.

### Primary theorem and uniformity

Use Nair--Tenenbaum, *Short sums of certain arithmetic functions*, Acta
Math180(1998),119--144, Theorem1, author manuscript printedp.6:

https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf

Take Q1(T)=T and Q2(T)=T+24. Their product Q=T(T+24) has degree g=2,
two irreducible factors, discriminant D*=576, and no fixed prime divisor:
rho_Q(2)=rho_Q(3)=1, while rho_Q(p)=2 for p>=5. In the notation of that
theorem choose epsilon=1/64 and delta=1. This gives the permitted length
y>=x^(4g^2 epsilon)=x^(1/4), and requires F in M_2(A,B,1/192).

Set f_{v,t}(n)=h_v(n)^t and F_{v,t}(n1,n2)=f_{v,t}(n1)f_{v,t}(n2).
It is multiplicative in each variable, including at zero values. For
coordinatewise coprime factors, the defining M_2 inequality follows from

    F_{v,t}(m1,m2)<=tau(m1)^t tau(m2)^t
       <=2^(t Omega(m1m2)),
    F_{v,t}(m1,m2)<=B_t (m1m2)^(1/192).

The second estimate is the elementary fixed-power divisor bound, applied
to each coordinate. The same A,B_t work for every v. Thus all constants
in Theorem1 are uniform in v. The only allowed polynomial/discriminant
dependence here is on the fixed polynomials T and T+24, not on v or X.

For1<t<=2 there is also a common choice A=4 and a common B obtained from
tau(m1)^2 tau(m2)^2. The higher-power Euler bounds below are dominated by
the same series with coefficients(e+1)^2, and all first-prime coefficients
are at most4. These observations prove the asserted uniformity in t over
that entire interval; it is not necessary to keep t away from1.

Split (Z,Z+H] into four equal consecutive real intervals (x,x+y]. Their
starting points satisfy X/3<=x<=2X, and y=H/4<=X/4<=x. Once X is large,
y>=X^(1/2)/4>=x^(1/4). The coefficient threshold x>c0||Q|| is also
automatic. This handles all real endpoints, even H>Z, without assuming
an integral interval length or discarding endpoints.

The theorem gives, on each piece,

    sum_{x<m<=x+y} F_{v,t}(m,m+24)
      <<_t y product_{p<=x}(1-rho_Q(p)/p)
                 sum_{n<=x} v(n;F_{v,t},rho).                (6)

Its dagger convention in equation(16) restricts the two factor variables
to be coprime to each other and to D*=576. Since the linear root counts
are1 at every prime power, the nonnegative Euler-product upper bound is

    sum_{n<=x} v(n;F_{v,t},rho)
       <= product_{5<=p<=x} [1+2 sum_{e>=1} f_{v,t}(p^e)/p^e]. (7)

For fixed t, uniformly in p>=5 and v, the e>=2 sum is O_t(p^-2).
For example f_{v,t}(p^e)<=(e+1)^t, and the geometric series with these
fixed polynomial coefficients is uniformly O_t(p^-2). The prime terms
satisfy

    f_{v,t}(p)<=1   if p split and p<=v,
    f_{v,t}(p)=2^t  if p split and p>v,
    f_{v,t}(p)=0    if p=3 mod4.

Since v<=X^(1/4)<x for large X, taking logarithms in(7), and using the
classical Mertens formula for primes1 modulo4, yields

    log(product in(7))
       <=2 sum_{p<=v,split}1/p
           +2^(t+1) sum_{v<p<=x,split}1/p+O_t(1)
       <=2^t log log x-(2^t-1)log log v+O_t(1).              (8)

The bounded remainder in the fixed-progression Mertens estimate is
uniform for every real v>=5; no error constant depends on v.
The sieve product in(6) is O((log x)^-2). Indeed its p>=5 factor
(1-2/p) differs from (1-1/p)^2 by an absolutely convergent product,
while p=2,3 contribute fixed positive factors. Combining(6)--(8), then
summing the four pieces and using log x comparable to log X, proves(5).

The same proof with h_v replaced by r0 gives

    sum_{Z<m<=Z+H} [r0(m)r0(m+24)]^t
       <<_t H (log X)^(2^t-2).                              (9)

In particular the moment conversion does not silently replace a Boolean
quantity by its representation-weighted mean; it is an upper bound used
in Holder's inequality on the exact Boolean support.

## 3. The weighted native first moment and its exact local factor

The proved selected-coset Gram estimate for actual determinant24 matrices
gives, for lambda supported on split primes, the two sharp endpoint formula

    W_lambda(Z,H)=(8/27) H G0(lambda)
       +O(lambda^(1/3)tau(lambda)^(4/3)X^(2/3)
                         +lambda tau(lambda)X^(39/64)log(2X)), (10)

uniformly in the native phases, when X>=C lambda^4. Its exact local factor
at a split prime is

    G0(p)=2(2p-1)/(p(p+1)).

The definition(2) satisfies the exact identity y0(p)G0(p)=2/p. Since the
Brun coefficients have squarefree support, linearity of the finite d sum
and multiplicativity of G0 give

    S_v:=sum_{native window} r(m)r(m+24)w_v(m(m+24))
      =(8/27)H sum_d rho_v(d)2^omega(d)/d+E_v,              (11)

where |E_v|<=E and, for one sufficiently large fixed absolute constant C,

    E := C [X^(2/3)D^(5/3)+X^(39/64)log(2X)D^(9/4)]         (12)

holds. To see(12), use |rho_v(d)y0(d)|<=1, the fixed divisor estimates
tau(d)^(4/3)<<d^(1/3) and tau(d)<<d^(1/4), and sum d^(2/3) and d^(5/4)
over all d<=D. This deliberately leaves a strict exponent margin and
does not suppress divisor factors inside an unjustified D^(4/3) bound.

If E<=H/(27log v), equations(1),(11) give S_v>=H/(27log v). By(4),

    T_v:=sum_{native window}h_v(m)h_v(m+24)
       >=H/(432log v).                                    (13)

The harmless constant432 follows by retaining half the main term:
(8/27)*(1/4)=2/27, and division by16 is then1/432.

## 4. A single parameter choice, uniform down to a constant times X^(2/3)

There exist absolute constants F0>1,X0 such that the following holds for
every real X>=X0, X/3<=Z<=X and

    F0 X^(2/3)<=H<=X.

Put F=H/X^(2/3), D=F^(3/8) and v=D^(1/29)=F^(3/232). Then D<=X^(1/8),
v<=X^(1/232). For d<=D the spectral gate X>=C d^4 holds uniformly once
X is sufficiently large, because d^4<=X^(1/2). Also v>=v0 for the Brun
construction once F0 is chosen sufficiently large.

The two errors in(12), divided by H, are

    E_high/H << F^(-3/8),
    E_low/H  << X^(-11/192)log(2X) F^(-5/32).                (14)

For the first, D^(5/3)=F^(5/8). For the second, D^(9/4)=F^(27/32), and
39/64-2/3=-11/192. Since log v=(3/232)log F,

    F^(-3/8)log v ->0 as F->infinity,
    sup_{F>=F0} F^(-5/32)log v <infinity.

Choose F0 so that the first error, times log v, is at most1/54 uniformly
for F>=F0. Then choose X0 so that the second error, times log v, is also
at most1/54 uniformly in that same entire F range. This order of choices
proves the full uniform error hypothesis preceding(13). It does not fix F
first and then allow the implied X threshold to depend on F.

## 5. Holder conversion to actual Boolean counts

Let B_alpha(Z,H) be the number of actual m in (Z,Z+H], m=alpha modulo216,
such that both m and m+24 are sums of two integer squares. Since h_v(n)>0
exactly when b(n)=1, Holder on this precise finite support gives

    T_v <= B_alpha(Z,H)^(1-1/t)
                 (sum_{native window}[h_v(m)h_v(m+24)]^t)^(1/t).

Combine(5),(13) and define

    E(t)=(2^t-2)/(t-1)>1.

For every fixed t>1 there is an absolute c_t>0 such that, with F0 from
section4 and a sufficiently large X0 depending at most on t,

    B_alpha(Z,H)
       >=c_t H (log F)^(E(t)-1)/(log X)^E(t).               (15)

For example one may take

    c_t=432^(-t/(t-1)) C_t^(-1/(t-1)) (3/232)^(E(t)-1),

where C_t is the uniform constant from(5). No numerical value for C_t or
the asymptotic thresholds is claimed.
For the full family1<t<=2, the preceding uniform class bound lets the
same X0 and the same C_t=C work for every t; only the displayed c_t varies.

With t=2, E(2)=2, equation(15) is the particularly simple theorem

    B_alpha(Z,H) >=c H log(H/X^(2/3))/(log X)^2.             (16)

It holds for every real endpoint in the stated range, uniformly for both
original phases. In particular, for every fixed theta>2/3 and H>=X^theta,

    B_alpha(Z,H) >=c (theta-2/3) H/log X,                   (17)

once X>=X_theta makes X^(theta-2/3)>=F0. The absolute c is independent
of theta. The interval condition H<=X makes theta>1 vacuous; ordinarily
one takes 2/3<theta<=1.

Since E(t)->2log2 as t decreases to1, for every eta>0 equation(15) gives,
throughout the same critical range F>=F0,

    B_alpha(Z,H) >=c_eta H/(log X)^(2log2+eta).             (18)

At fixed F this is a weaker density than H/log X. It is an exact2/3
length-exponent result with a sufficiently large absolute length constant;
it does not assert the same bound for H=X^(2/3) with coefficient1. Nor
does it give a positive-order H/log X lower bound at critical length.

## 6. A simpler independent check of the critical weak-density consequence

Set lambda=1 in(10). The error is O(X^(2/3)), because39/64<2/3. Thus
there are absolute C0,X1 such that every native interval with
H>=C0 X^(2/3) has sum r(m)r(m+24)>=(4/27)H. Equivalently the sum of
r0(m)r0(m+24) is at least H/108. Apply(9) and Holder directly on its
Boolean support. This proves B_alpha>=c_t H/(log X)^E(t), independently
of the Brun comparison. It confirms the critical-length quantifiers of
(18). The Brun comparison additionally supplies the useful log F factor
in(16) and the positive-order bound(17).

## 7. Scope and unresolved questions

Every conclusion concerns the original congruences73,181 modulo216 and
literal determinant24 representations. The intermediate r2 counts are
converted using a proved nonnegative comparison and a uniform moment
bound on the exact Boolean support. No finite residue model is substituted
for the actual integers.

This argument does not reach any fixed exponent below2/3, the positive-order
H/log X bound at H comparable to X^(2/3), or a sharp centered covariance
constant. Its constants and thresholds are existential; the earlier
independent theorem with an explicit c_theta remains available alongside it.
