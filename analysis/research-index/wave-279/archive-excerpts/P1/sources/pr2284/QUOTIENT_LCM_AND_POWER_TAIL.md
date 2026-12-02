# O1: quotient-LCM packing and the first omitted power

Status: proved analytical interface, independent of the nested-band route.
The present theorem improves the full mixed-conductor input. It is not by
itself an exceptional-integer theorem. The unchanged actual-prefix and
physical-window arguments must be applied after it.

## Exact objects and domains

Let Z be an integer with 40 <= log Z <= 52. Let H3,H5 be integers >=10^6.
Write

    qZ=lcm(1,...,Z),
    Lj(H)=lcm(j^r-1:1<=r<=H),
    Q=lcm(qZ,L3(H3),L5(H5)).

Let P0 be 2 times the product of all primes p<=35801 with p=3 mod 4.
For every positive d, P_d is the eventual distribution of 3^u+5^v modulo
d, where each axis is uniform on its own full eventual period and the
same two exponents are used at every prime coordinate. Set

    rho(d)=sum_x P_d(x)^2,
    B(Q)=sum_{(d,P0)=1, d not dividing Q} rho(d)/d.

For (m,P0)=1 put k(m)=ord_m(3), k(1)=1. The full cofactor function is

    I_P(K)=sum_{(m,P0)=1} 1/[m max(K,k(m))].

The authenticated low-prime Euler certificate and the elementary
logarithmic LCM proof from #2214 give, for every K>=35801,

    I_P(K) < (15/37) [(297/250)log K+86/125]/K.       (1)

All mixed cofactors occur in this function. No product of prime collision
probabilities appears anywhere below.

Put

    a=297/250, b=86/125, alpha=3/2,
    c3=28/9, c5=16/7,
    A3=167/500, A5=49/100,
    B3=3339/10000, B5=4891/10000,
    ell=9999/10000, thetaPlus=10001/10000,
    lambda=Z/(Z-1), L=log Z,
    gj(t)=cj*t^(-alpha)[alpha*a*log t+b-a*log cj].

The exact conclusion is

    B(Q) < 3/Z
      +(15/37)*lambda*thetaPlus/L * sum_{j=3,5}
          integral_{Hj}^infinity [-gj'(t)]
            log(1+(Aj*t^2-Bj*Hj^2)/(ell*Z)) dt
      +(53/10)*(15/37)*(a*log H3+b)/(H3*sqrt(Z)*L).  (2)

The final term replaces the previous complete deep-power payment
168*Z^(-7/8)+(6016+10L)/Z and the additional T_old(Z)/Z for newly retained
large primes. This is an improvement of the mathematical interface,
not just a numerical re-optimization of the old payment.

## 1. Exact LCM identity and a lower bound

For every integer j>=2 and every integer H>=1,

    Lj(H)=product_{r<=H} Phi_r(j).                    (3)

Here (3) is an equality, not just an upper divisibility statement. A
prime-valuation proof also handles all repeated cyclotomic prime factors.
If p is odd and p does not divide j, let k=ord_p(j) and
b_p=v_p(j^k-1). The p-valuation on either side is zero when H<k, and is
b_p+floor(log_p(H/k)) otherwise. On the product side the nonzero
contributions occur at r=k, with valuation b_p, and r=k*p^i, i>=1,
with valuation 1. This follows either by dividing j^n-1 into cyclotomic
factors and induction on n, or from the geometric-sum valuation.
For p=2 and j odd, Phi_1(j) contributes v2(j-1), Phi_2(j) contributes
v2(j+1), and Phi_{2^i}(j), i>=2, contributes 1. These sum to the maximum
2-valuation among j^r-1 for r<=H. Primes dividing j contribute nothing.
Thus every prime valuation agrees, proving (3).

The cyclotomic formula and -log(1-x)<=x/(1-x) give, for each r,

    |log Phi_r(j)-phi(r)log j|
      <=sum_{d|r}[-log(1-j^-d)]
      <=sum_{d>=1}j^-d/(1-j^-d)
      <=j/(j-1)^2.                                  (4)

Writing S(H)=sum_{r<=H}phi(r), the elementary Mobius identity

    2*S(H)-1=sum_{d<=H}mu(d)*floor(H/d)^2

and sum_{d>H}d^-2<1/H yield

    |S(H)-3H^2/pi^2| <= H*log H+(3/2)*H+1/2.        (5)

Combining (3)-(5) proves

    |log Lj(H)-(3log j/pi^2)H^2|
       <= log j*(Hlog H+(3/2)H+1/2)+jH/(j-1)^2.

The error divided by H^2 decreases for H>=10^6. Rational log and pi
enclosures at H=10^6 prove, for all integers H>=10^6,

    Bj*H^2 < log Lj(H) < Aj*H^2, j=3,5.            (6)

The constants B3 and B5 are deliberately rounded downward. They do not
require factoring any enormous cyclotomic value or constructing Q.

## 2. Subtract the already retained LCM before prime packing

For real t>=Hj define

    Rj(t)={p>Z: p does not divide Q, ord_p(j)<=t}.

Every p in Rj(t) divides Lj(floor t), and none divides Lj(Hj), since
Lj(Hj) divides Q. As Lj(Hj) divides Lj(floor t), each such p occurs in
the integer quotient. Consequently

    sum_{p in Rj(t)}log p
      <=log Lj(floor t)-log Lj(Hj)
      <Aj*t^2-Bj*Hj^2.                              (7)

This is the point where the old tail discarded useful information. It
bounded the first term of (7) but never subtracted the second.

For every y>=Z, the BMOR q=4 theorem implies

    ell*y < theta(y) < thetaPlus*y.

Its stated threshold is y>=8*10^9, and
1/(420*40)+1/exp(40)<10^-4, so our lower domain is sufficient. The
positive mass-packing argument, applied to (7), gives

    sum_{p in Rj(t)}1/(p-1)
      <=lambda*thetaPlus/L
            *log(1+(Aj*t^2-Bj*Hj^2)/(ell*Z)).        (8)

For t<Hj the left side is zero. The expression in (8) is positive at
t=Hj because Aj>Bj; leaving this harmless positive boundary is safe.
No false claim that the majorant vanishes at Hj is made.

The actual two-axis energy inequality and complete-cofactor
subadditivity give, for the omitted first-prime set p not dividing Q,

    rho(p)<=(85/84)/p+c3*k3(p)^(-3/2)+c5*k5(p)^(-3/2).

Every remaining order is >Hj. On that range -gj' is positive and
Hj^(3/2)/cj>35801. Partial summation of (8) therefore proves the integral
part of (2). The original p^-1 energy component retains the valid 3/Z
payment. This first-prime argument may conservatively include all
higher powers of its same unretained primes through 1/(p-1).

## 3. All omitted powers of every retained prime, without lifting

Fix a prime p dividing Q with p not dividing P0 and write e=v_p(Q)>=1.
For every nu>e,

    ord_{p^nu}(3)>H3.                              (9)

Indeed p is not 3, hence 3 is a unit modulo p^nu. If its order r were
<=H3, then p^nu would divide 3^r-1, hence L3(H3), hence Q, contradicting
nu>v_p(Q). This proof includes every exceptional lifting prime. For
p=5 it uses the base-3 orbit and is still valid; no base-5 unit
assumption is made.

Reducing the same shared-exponent collision modulo p^nu and m gives

    rho(p^nu*m)<=min(1/H3,1/k(m)).                  (10)

For the first bound in (10), fix the other three independent exponent
variables in the collision and solve for the fourth on the uniform
eventual base-3 orbit modulo p^nu. For the second bound use m instead.
The larger complete period projects uniformly to each smaller orbit.
This reasoning uses no independence across different primes.

Factor a conductor at an omitted retained prime as d=p^nu*m with
(p,m)=1. Extend its positive cofactor sum to all (m,P0)=1 and use (10):

    sum_{nu>e} sum_{(m,pP0)=1}rho(p^nu*m)/(p^nu*m)
       <= I_P(H3) / [(p-1)*p^e].                  (11)

Positive union over all retained primes can count a conductor more
than once, which only increases an upper bound. Thus all mixed
conductors whose omission is due to a retained prime power cost at
most I_P(H3)*S, with

    S=sum_{p|Q,p not dividing P0}1/[(p-1)*p^v_p(Q)].

Let W=sqrt Z. For 5<=p<=W, qZ divides Q, so
p^(v_p(Q)+1)>Z and

    1/[(p-1)*p^v_p(Q)]<5/(4Z).

The elementary pi bound pi(W)<(63/50)W/log W gives

    S_small<(63/40)/(W*log W).

For p>W retained in Q, v_p(Q)>=1, so the entire remaining contribution
is bounded by the infinite prime sum sum_{p>W}1/[p(p-1)]. The same
Rosser--Schoenfeld bounds as the source package,
theta(t)<(51/50)t for t>0 and theta(W)>(49/50)W for W>=7481, give

    sum_{p>W}log p/p^2
      =-theta(W)/W^2+2*integral_W^infinity theta(t)/t^3 dt
      <(53/50)/W.

Therefore

    S_large <[W/(W-1)]*(53/50)/(W*log W).

As W>=40000, exact rational arithmetic verifies

    2*[63/40+(40000/39999)*(53/50)]<53/10.

Hence

    S<(53/10)/(sqrt Z*log Z).                      (12)

Equations (1), (11), and (12) prove the last term in (2). This pays
every power of every newly retained p>Z, as well as all omitted deep
powers of p<=Z. Nothing is silently discarded at either interface.

Every omitted conductor has either an unretained prime factor, paid
in Section 2, or excess valuation at a retained prime, paid here. This
exhausts the full positive sum B(Q) and proves (2).

## 4. Exact evaluation and a simple certified strict gain

Write D=Aj/(ell Z), k=Bj*Hj^2/(ell Z), and assume 0<k<1. For

    I(D,H)=integral_H^infinity[-g'(t)]log(1+D*t^2)dt

one has the identity

    I_quotient(D,k,H)=log(1-k)*g(H)+I(D/(1-k),H).   (13)

The complete Mellin integral and the even alternating lower sum from
#2214 evaluate the last term when D*H^2/(1-k)<1. The negative first
term must use directed interval arithmetic; it is not discarded.

There is also a strict rational subtraction valid for every D>0,
0<k<DH^2, without requiring k<1. Set q=k/(1+DH^2),

    K=alpha^2*a*log H+alpha*(b-a*log c-a),
    B0=alpha^2*a.

For any integer M>=1,

    I(D,H)-I_quotient(D,k,H)
       >=c*H^-alpha*sum_{m=1}^M q^m/m
                  *[K/(alpha+2m)+B0/(alpha+2m)^2]. (14)

To see this, expand -log(1-k/(1+Dt^2)) as a positive series, and use
1+Dt^2 <= (1+DH^2)(t/H)^2 for t>=H. All terms are nonnegative and
K>0 in our range, so Tonelli and the exact elementary integrals are
legitimate. Equation (14) gives a strict gain already with M=1.

The accompanying standard-library rational verifier uses the example
Z=2^64, H3=40000^2, H5=35000^2. Here log Z<46. It proves the infinite
LCM constants, the all-power scalar constant, and upper/lower enclosures
of the old and new full mixed-tail payments. It does not pretend to
verify the analytic theorem by testing finite cases.

## 5. Finite physical interface and scope

The modulus is exactly the same Q as in the existing actual-window
argument. Its size and all Euler factors retain their old upper bounds;
the low history, selector, actual finite exponent rectangle, shared
exponents, and physical endpoints X-s and 2X-s are unchanged. The new
B(Q) is an eventual complete-cofactor input to the existing smooth
Hilbert comparison. One must still pay its actual-prefix error, the
rough nonzero-gap contribution, the literal diagonal, the low marked
part, the signed projected error, and both physical endpoint errors.

For any particular X range where those gates have been certified,
substitution of (2) is legitimate. This note does not assert that an
unchecked lower-domain gate or a new integer-window cap has passed.

