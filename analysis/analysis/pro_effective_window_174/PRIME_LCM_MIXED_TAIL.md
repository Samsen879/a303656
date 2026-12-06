# Complete mixed-conductor budgets for a prime-LCM reference modulus

## Exact statement

All logarithms are natural. For an integer d>=1 write d=3^e d0,
(d0,3)=1, and put k3(d)=ord_d0(3), with ord_1(3)=1. For an integer
z>=40000 define q_z=lcm(1,...,z), L=log z, and

    B(z) = [992/175 + 2357/(105 L)]/sqrt(z)
             + 341/(375 z L).

Then the complete positive divisor tail satisfies

    R(q_z) := sum_{d not dividing q_z} 1/[d k3(d)]
       < 3 B(z) + 172/(15 z) < 24/sqrt(z).                 (P)

For the native 3/5 Gaussian profile H in #208, with primitive label energies
E_d and w(d)=1 for odd d, 0 for d=2 mod 4, and 4 for 4|d, one has

    E(q_z) := sum_{d not dividing q_z} w(d) E_d/d^2
       < (9/2) B(z) + 473/(15 z) < 36/sqrt(z).            (G)

The complete positive tail with the actual #197 shifted-correlation
coefficients also satisfies

    C(q_z) := [4 sum_{d odd,d not dividing q_z} 1/[d k3(d)]
              +24 sum_{4|d,d not dividing q_z} 1/[d k3(d)]]/pi^2
       < [24 B(z) + 2752/(15 z)]/pi^2 < 20/sqrt(z).       (C)

These bounds include arbitrary mixtures of omitted and retained primes,
all prime powers, and the nonunit 3-axis. They do not assume label-prime
independence or ordinary non-Wieferich lifting. In (G), nonnegative
Parseval gives E(q)=L_Gaussian/pi^2-||H_q||_2^2. In (C), replacing 1/k3(d)
by the true whole-modulus collision rho(d) can only decrease the quantity.
The actual finite-window error still requires the already proved period,
endpoint and shifted-correlation estimates; this note bounds their full
static conductor budget, not those other errors.

Moreover

    log q_z = psi(z) < 1.03883 z < (26/25) z.             (Q)

Thus the modulus has logarithmic size O(z), with a full mixed-energy tail
O(z^(-1/2)). This is a new reference-modulus tool, not a proof of the
Boolean pair-correlation asymptotic or of the original pointwise conjecture.

## External inputs, with their ranges

The only explicit prime estimates used are from Rosser and Schoenfeld,
*Approximate formulas for some functions of prime numbers*, Illinois J.
Math. 6 (1962), 64-94, DOI 10.1215/ijm/1255631807:

* Theorem 15, (3.41)-(3.42), printed p.72: for every integer n>=3,
  n/phi(n) < exp(gamma) log log n + 2.50637/log log n.
  The coefficient 5/2 has one exceptional n=223092870; using 2.50637
  covers that exception as well. We use exp(gamma)<9/5 and 2.50637<251/100.
* Corollary 1 to Theorem 2, (3.6), p.69: pi(x)<1.25506 x/log x
  for every real x>1. We weaken 1.25506 to 63/50.
* Theorem 12, (3.35), p.71: psi(x)<1.03883 x for every x>0.

Primary-paper copies of the exact printed pages were retrieved at
https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=9,
https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6,
https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8.

The project input E_d<=d*rho(d) and rho(d)<=1/k3(d) is the full-modulus
Fourier/collision inequality from #208/#376. Its short justification is
repeated below.

## 1. Odd low-order reciprocal mass, for every real cutoff

Define k(m)=ord_m(3), k(1)=1, on positive integers coprime to 6, and

    F(t)=sum_{(m,6)=1, k(m)<=t} 1/m,      t>=1.

For 1<=t<3, F(t)=1 exactly: order one or two forces m to divide 2 or 8,
and the only positive odd possibility is m=1.

For every real t>=3, set h=floor(t), D_h=product_{j=1}^h(3^j-1), and let
D_h^odd be its odd part. Every m in F(t) divides D_h^odd. Since this odd
part is coprime to 6, for n=6D_h^odd one has

    F(t) <= sigma_{-1}(D_h^odd)
          <= D_h^odd/phi(D_h^odd) = (1/3) n/phi(n).

Here n>=6*13=78>16. Also

    log n <= log 6 + log D_h
      < log 3 [2+h(h+1)/2] <= (log 3)h^2 < (11/10)t^2.

The quadratic inequality holds for every integer h>=3. Since log log n>1,
Theorem 15 and log(11/10)<1/10 give

    n/phi(n) < (18/5) log t + 269/100 < 4 log(2t),

where the last step uses log 2>69/100. Therefore, for every real t>=3,

    F(t) < (4/3) log(2t).                                (1)

No integer-cutoff approximation is hidden here: h=floor(t) is used
throughout and h<=t in the final upper bound.

## 2. The mixed-cofactor integral which prevents divergence

For K>=1 define

    I(K)=sum_{(m,6)=1} 1/[m max(K,k(m))].

Tonelli, applied to positive terms, gives the exact identity

    I(K)=integral_K^infinity F(t) t^(-2) dt.              (2)

In particular (1) proves convergence and, for K>=3,

    I(K) < (4/3)[log(2K)+1]/K.                           (3)

Since F=1 below 3, log 6<9/5 implies

    I(1) < 2/3 + (4/9)(log 6+1) < 86/45,
    I(3) < (4/9)(log 6+1) < 56/45 < 5/4.               (4)

For every prime p>=5, k(p)>=3. Thus I(k(p))<5/4.

This is the essential mixed-conductor step. Replacing k(pm) by k(p)
alone would leave the divergent sum sum_m 1/m. Replacing it by the product
k(p)k(m) would have the wrong inequality direction. We use only

    ord_{p^v m}(3)=lcm(ord_{p^v}(3),k(m))
      >= max(k(p),k(m))   when (p,m)=1.

This is valid even at exceptional lifting primes.

## 3. A prime-power union budget for arbitrary finite q

Let q be any positive integer divisible by 6, with h2=v_2(q)>=1,
h3=v_3(q)>=1 and e_p=v_p(q) for p>=5. Put

    B_q = sum_{p>=5 prime} I(k(p))/[(p-1)p^(e_p)].

For the positive odd cofactor tail,

    sum_{(r,6)=1, r not dividing q} 1/[r k(r)] <= B_q.    (5)

Indeed an omitted r has at least one p with v_p(r)>e_p. For each such p
write r=p^v m with (p,m)=1. The order inequality above and enlargement
of the m-sum to all (m,6)=1 give I(k(p)). Summing v>e_p contributes exactly
1/[(p-1)p^(e_p)]. Counting an r at several omitted primes only increases
this nonnegative bound. The convergence needed for this union follows
from the large-prime estimate below; there is no subtraction of infinities.

## 4. Large omitted primes: where the logarithm cancels

For an integer Y>=40000 let N_Y(t) count primes Y<p<=2Y with k(p)<=t.
Set A=log3 and B=2log2. Two elementary product bounds give, for t>=1,

    N_Y(t) <= min(A*t^2, B*Y)/log Y.                    (6)

For the first, every such p divides D_floor(t), whose logarithm is at most
A*t^2. For the second, every prime in (Y,2Y] divides binom(2Y,Y), whose
logarithm is less than B*Y. These bounds count distinct primes; repeated
factors in D cause no difficulty.

Use (3), set f(t)=(4/3)[log(2t)+1]/t, and integrate -f'(t)=(4/3)log(2t)/t^2
against N_Y(t). Splitting at T=sqrt(BY/A)>1 gives

    sum_{Y<p<=2Y} I(k(p))
      <= (4/3)sqrt(ABY)*[1+(log(B/A)+2log2)/logY]
         +(4/3)A(1-log2)/logY.                         (7)

The log k in I(k) is present. It cancels the 1/logY already in both parts
of (6), after the integral is optimized at T of order sqrt(Y).

The elementary numerical inequalities

    109/100<log3<11/10,  69/100<log2<25/36,
    sqrt(AB)<31/25,
    log(B/A)+2log2 < 269/981+25/18 <5/3,
    A(1-log2)<341/1000,
    1/(1-1/sqrt2)<24/7

are enough for entirely rational constants. Since 1/(p-1)<=1/Y, sum (7)
over Y=2^j z, j>=0, using logY>=L=logz. This yields

    sum_{p>z} I(k(p))/(p-1)
      < [992/175 + 992/(105L)]/sqrt(z)
          +341/(375 z L)
      < 20/[3sqrt(z)]  for z>=40000.                  (8)

The last inequality needs only L>10 and sqrt(z)>=200. All infinite sums
are bounded by their explicit geometric majorants.

## 5. Deep powers of small primes

For p<=z let e_p=floor(log z/log p), so p^(e_p+1)>z. For p<=sqrt(z),
p^(-e_p)/(p-1)<2/z. Using pi(x)<(63/50)x/logx gives this part of B_qz
at most 4*(63/50)*(5/4)/[sqrt(z)L].

For sqrt(z)<p<=z one has e_p=1. Since sqrt(z)>=200,

    1/[p(p-1)] <= (200/199)/p^2,
    sum_{p>sqrt(z)} p^(-2)
      <=2 integral_sqrt(z)^infinity pi(t)t^(-3)dt
      <4*(63/50)/[sqrt(z)L].

The negative lower endpoint of partial summation is discarded in this
upper bound, not given the wrong sign. By (4), both parts together are

    <4*(63/50)*(5/4)*(1+200/199)/[sqrt(z)L]
    <13/[sqrt(z)L].                                   (9)

Combining (8) and (9) proves B_qz<B(z) as stated.

## 6. Restore 2 and 3, retaining the exact weights

Write d=2^v 3^e r, (r,6)=1. Then k3(d)>=k(r). If d does not divide q,
at least one of r not dividing q, v>h2, or e>h3 occurs. Applying a positive
union and (5) gives exact general upper budgets:

    R(q) <= 3B_q + [(3/2)2^(-h2)+3^(-h3)] I(1).

For the Gaussian weights w_0=1,w_1=0,w_v=4(v>=2),
sum_v w_v/2^v=3, so

    sum_{d not dividing q} w(d)/[d k3(d)]
      <= (9/2)B_q + [6*2^(-h2)+(3/2)3^(-h3)] I(1).

For the real shifted-correlation coefficient weights c_0=4,c_1=0,
c_v=24(v>=2), sum_v c_v/2^v=16, and

    C(q) <= [24B_q + (36*2^(-h2)+8*3^(-h3))I(1)]/pi^2.

At q=q_z, 2^(-h2)<2/z and 3^(-h3)<3/z. Substituting I(1)<86/45
produces exactly the constants 172/15, 473/15, and 2752/15 in (P),(G),(C).

The project Gaussian bound used in (G) is valid for every whole modulus:
primitive E_d<=d*rho(d), and reducing a collision modulo d0=d/3^v3(d)
can only increase its probability. Conditional on the other exponent,
the 3-axis is uniform on a cycle of length k3(d), hence rho(d)<=1/k3(d).
Neither step factors the native label law prime by prime.

Finally log40000>21/2, sqrt40000=200 and pi>157/50 verify the simpler
ceilings (P)<24/sqrt(z), (G)<36/sqrt(z), (C)<20/sqrt(z) by exact rational
arithmetic. The sharper B(z) expressions should be used in a finite gate.

## Checks and remaining scope

verify_prime_lcm_tail.py verifies every displayed scalar margin using
rational logarithm enclosures, and checks the actual coupled Gaussian
energy at q=60 and q=420 in two independent ways (direct norm convolution
and primitive conductor decomposition). It also exhibits an order-lcm
countercontrol to multiplication of prime-order reciprocals.

The finite check is a normalization control, not a proof of the infinite
tail. The infinite proof is (1)-(9), the positive union, and the explicit
prime estimates above. To replace an effective reference modulus, Codex
must additionally re-run the original actual period, lattice endpoint,
slice-TV and shifted-correlation budgets with q=q_z. A Gaussian mixed
conductor estimate alone does not prove the Boolean covariance missing
from #1759, nor any pointwise representation result.

## Sharper affine F bound and the version recommended for finite gates

The preceding proof and all its constants stand independently. The following
uniform refinement, proposed by root and independently checked here, changes
only the scalar majorants, not the mixed-cofactor or prime-power logic.

For h=floor(t)>=3 the stronger elementary inequality

    log n < 9/5 +(11/20)h(h+1) <= h^2 <= t^2

holds because 9h^2-11h-36>=0. Also n>=78>exp(4), so
y=log log n>log4>69/50. The function

    g(y)=(9/5)y+(13/5)/y

is increasing on that range, since (69/50)^2>13/9. It bounds the
Theorem-15 expression from above (13/5>2.50637). Since y<2log t,

    F(t) < (1/3)g(2log t)
          = (6/5)log t + 13/(30log t)
          < (6/5)log t + 2/5,       for every real t>=3. (10)

The last inequality follows from log3>13/12. The exact statement F(t)=1
for 1<=t<3 is unchanged. Hence

    I(K) < [(6/5)log K+8/5]/K, K>=3,
    I(3)<73/75<1,
    I(1)<2/3+73/75=41/25.                              (11)

Repeating the integral in (7), with f(t)=[(6/5)log t+8/5]/t, gives

    sum_{Y<p<=2Y} I(k(p))
      <= (6/5)sqrt(ABY)*[1+(log(B/A)+2/3)/logY]
            +(4/5)A/logY.

Now log(B/A)+2/3<269/981+2/3<1. The same dyadic geometric sums give

    large-prime budget
      < (4464/875)(1+1/L)/sqrt(z) +44/(25zL).

For the small-prime depth budget one can also use p>=5, so
p/(p-1)<=5/4 rather than 2. In the p<=sqrt(z) part this gives
(5/2)C_pi/[sqrt(z)L]; the p>sqrt(z) part is unchanged except that
I(k(p))<1. Thus the total depth coefficient is less than

    C_pi*(5/2+4*200/199) < 33/4,   C_pi=63/50.

Define the recommended sharpened function

    B_*(z)=[4464/875+46731/(3500L)]/sqrt(z)+44/(25zL).

Then for every integer z>=40000, the final complete bounds become

    R(q_z) < 3B_*(z)+246/(25z) <20/sqrt(z),

    E(q_z) < (9/2)B_*(z)+1353/(50z) <29/sqrt(z),

    C(q_z) < [24B_*(z)+3936/(25z)]/pi^2 <16/sqrt(z).

The modulus bound log q_z<1.03883z is unchanged. The asymptotic leading
constant in the last bound is (24/pi^2)*(4464/875), approximately 12.406.
The exact functions, not just the rounded constants, are preferable in
the final finite-window stopping arithmetic.

The scalar checker verifies both versions. Its coupled finite controls are

    ||H_60||_2^2  = 437/400,
    ||H_420||_2^2 = 1736093/1587600,
    their difference = 41/39690,
    positive mixed-conductor majorant at the 7-extension = 22/315.

The true whole-modulus collision at 91 is 2/81, whereas multiplying its
7 and 13 collision probabilities gives 31/1728. This rejects a prime-wise
independence shortcut on the actual native labels.

## Further elementary refinement using the minimum possible large-prime order

This version is recommended over B_* above. No tail logic changes. For
Y>=z>=40000 and p>Y, we have k(p)>=10 because 3^9-1=19682<40000.
Thus N_Y(t)=0 for t<10. For t>=10, h=floor(t) gives

    log D_h < (log3)h(h+1)/2
              <= (11/10)t(t+1)/2 <= (121/200)t^2.

Consequently the all-real-t counting bound (6) remains valid after replacing
A=log3 by A_1=121/200 and B=2log2 by B_1=25/18. These constants satisfy

    sqrt(A_1 B_1)=11/12,
    log(B_1/A_1)=2log(50/33)<5/6,
    log(B_1/A_1)+2/3<3/2.

The same integral and dyadic summation therefore give

    large-prime budget
      < [132/35 + 198/(35L)]/sqrt(z) +121/(125zL).

The small-prime deep-power coefficient is still 33/4. Define

    B_min(z)=[132/35+1947/(140L)]/sqrt(z)+121/(125zL).

For every integer z>=40000, all mixed conductors and all deep prime powers
are included in the bounds

    R(q_z) < 3B_min(z)+246/(25z) <16/sqrt(z),
    E(q_z) < (9/2)B_min(z)+1353/(50z) <24/sqrt(z),
    C(q_z) < [24B_min(z)+3936/(25z)]/pi^2 <13/sqrt(z).

At the conservative endpoint L>21/2, sqrt(z)>=200, exact rational upper
bounds for the sqrt(z)-scaled final quantities are respectively less than
15.339, 23.070, and 12.486. The leading asymptotic constant for C is
3168/(35pi^2), approximately 9.171, and log q_z<1.03883z still holds.
The constant gates are included in verify_prime_lcm_tail.py. This refinement
was independently checked by the audit agent before inclusion here.

## Strongest recommended constants from the same primary source's theta bounds

The Rosser--Schoenfeld paper, Theorem 9 and the table in Theorem 10 on
printed page 71 (PDF page 8), gives theta(x)<1.01624x for x>0 and
theta(x)>.980x for x>=7481. Root checked the original scanned source.
Consequently, for every Y>=40000,

    sum_{Y<p<=2Y} log p = theta(2Y)-theta(Y)
      <(2*1.01624-.980)Y <(211/200)Y.

Replace B_1=25/18 above by B_2=211/200. With A_1=121/200,

    sqrt(A_1 B_2)<4/5,
    log(B_2/A_1)=log(211/121)<7/12,
    log(B_2/A_1)+2/3<5/4.

The all-conductor statements above now hold with

    B_theta(z)=[576/175+1731/(140L)]/sqrt(z)+121/(125zL).

Explicitly, for every integer z>=40000,

    R(q_z) <3B_theta(z)+246/(25z) <14/sqrt(z),
    E(q_z) <(9/2)B_theta(z)+1353/(50z) <21/sqrt(z),
    C(q_z) <[24B_theta(z)+3936/(25z)]/pi^2 <11/sqrt(z).

The leading asymptotic constant in C is 13824/(175pi^2), approximately
8.004. At L>21/2 and sqrt(z)>=200 the exact rational scaled upper bounds
are less than 13.458, 20.248 and 10.960, respectively. The scalar checker
includes these exact margins, and the audit agent independently checked
the replacement constants and the complete unchanged cofactor argument.
