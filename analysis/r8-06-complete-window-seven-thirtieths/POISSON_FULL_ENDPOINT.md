# R8-06: an independent complete-conductor endpoint by Poisson smoothing

## Status and separation from R7

This proof does not use the R7 completed-one-dimensional-Gauss disk estimate,
its annulus constant, or its claimed full endpoint gate. It uses a different
smoothing argument in two dimensions and proves all new analytic constants
below. Complete quadratic Gauss sums are evaluated directly by a one-line
orthogonality identity. The input profile, conditional head, and weighted AP
theorems remain inherited project inputs, as explicitly listed in Section 7.
No old head/AP computation is claimed to be independently repeated here.

The new sufficient full endpoint gate is

    X >= 2^(2^30) Q^(4099/4096).                              (G)

It retains full Q, full Q_I, the original two shared exponents, the same
physical finite menu at both endpoints, and N_X=floor(2X)-floor(X).
This gate is stronger than the numerical requirement of the new .28 tuple.
It alone is not an exception-rate theorem; the complete scalar ledger and
its inherited inputs must also be supplied.

## 1. Fourier transform of a disk, with an explicit elementary bound

Use the Fourier transform integral of f(x) exp(-2 pi i x dot xi). For the
radius-R disk D_R in R^2 and xi!=0,

    |hat(1_D_R)(xi)| <= sqrt(R) |xi|^(-3/2).                  (1)

Here and below only the elementary inequalities 3<pi<4 are needed.
For completeness, rotate xi onto the first coordinate and put t=2pi R|xi|.
The divergence theorem gives

    hat(1_D_R)(xi) = -R/(2pi i |xi|)
                    integral_0^(2pi) cos(theta)e^(-it cos(theta)) dtheta.

When t>=1, remove the neighborhoods of radius delta=t^(-1/2) around 0
and pi on the circle. Their total length is 4delta. On the other two
intervals integrate by parts using the phase derivative sin(theta).
The two endpoint contributions plus the integral of csc^2(theta) total
at most 8cot(delta)/t <=8/(t delta). Thus the integral has absolute value
at most 12/sqrt(t). The resulting coefficient in (1) is
6/[pi sqrt(2pi)]<1, since 36<2pi^3. When t<1, the trivial area bound
pi R^2 is smaller than the right side of (1). This proves (1) everywhere.

Let rho_epsilon be the uniform probability measure on the radius-epsilon
disk. Scaling (1) and using that it is a probability measure gives

    |hat(rho_epsilon)(xi)|
       <=min(1,(epsilon |xi|)^(-3/2)).                        (2)

No lower bound epsilon>=1 is used.

## 2. Disk smoothing and complete two-dimensional Gauss coefficients

Let d>=1, gcd(a,d)=1 (a=0 at d=1), Y>=1 and R=sqrt(Y). Set

    chi(x,y)=e(a(x^2+y^2)/d),
    mu=G(a,d)/d,   G(a,d)=sum_(x mod d) e(a x^2/d).

For every linear twist h, exact orthogonality gives

    |sum_(x mod d) e((a x^2+h x)/d)|^2
      =d sum_(u mod d: d|2u) e((a u^2+h u)/d),

so the absolute square is at most 2d. Therefore every two-dimensional
Fourier coefficient of the d-periodic weight chi has absolute value at most
2/d; its zero coefficient is **mu^2**, not |mu|^2.

First suppose d<=Y. Choose

    epsilon=d^(2/3) R^(-1/3),

so 0<epsilon<=R, epsilon<=d and T=d/epsilon>=1. Smooth 1_D_R by rho_epsilon.
The original and smoothed lattice sums differ only on the annulus
R-epsilon<=|(x,y)|<=R+epsilon, by at most its lattice-point count. Unit
squares about the lattice points show that this count is at most

    32 R(epsilon+1).                                        (3)

Indeed enlarge its radial half-width to delta=epsilon+sqrt(2)/2<=2R.
The area of the enlarged annulus is at most 5pi R delta<20R(epsilon+1),
which is already smaller than (3). This also covers epsilon<1 and all
lattice points exactly on a physical boundary.

Periodize the continuous compactly supported convolution over dZ^2. Its
Fourier series is absolutely convergent by (1)-(2), so its pointwise Fourier
series equals the periodization. This is a direct proof of the Poisson step;
there is no interchange of a conditionally convergent unsmoothed series.
The h=0 term is exactly pi Y mu^2. For h!=0, (1)-(2) and the complete Gauss
bound give an error at most

    2 sqrt(Rd) sum_(h in Z^2, h!=0) |h|^(-3/2)
                            min(1,(T/|h|)^(3/2)).

There are exactly 8j lattice vectors with max(|h1|,|h2|)=j, and |h|>=j.
With n=floor T>=T/2,

    sum_h ... <=8 sum_(j<=n) j^(-1/2)
                +8T^(3/2) sum_(j>n) j^(-2)
             <=16sqrt(T)+16sqrt(T)=32sqrt(T).                (4)

The smoothed error is consequently at most 64 d sqrt(R/epsilon). Combining
(3)-(4), with the chosen epsilon, proves

    |sum_(x^2+y^2<=Y) e(a(x^2+y^2)/d) -pi Y mu^2|
      <=96 d^(2/3)Y^(1/3)+32sqrt(Y).                         (D)

This is valid for ALL d,Y>=1: if d>Y, the simple bounds
#{x^2+y^2<=Y}<=(2sqrtY+1)^2<=9Y and |mu|<=1 give an error at most13Y,
already smaller than the first term in (D). Thus the smoothing proof is
never applied outside its legitimate epsilon<=R range.

## 3. The two actual physical endpoints

For every real X>=2 and integer 0<=sigma<=X/2, apply (D) to Y1=X-sigma
and Y2=2X-sigma, retaining the same sigma. Their continuous difference is
exactly X. Since 1+2^(1/3)<8/3 and 1+sqrt2<5/2, a safe annulus inequality is

    |sum_(X<n<=2X) r2(n-sigma)e(an/d)
         -pi X e(a sigma/d)mu^2|
       <=256[d^(2/3)X^(1/3)+sqrt(X)].                         (A)

This estimate holds for every true conductor, including a nonunit ambient
frequency reduced to its true d. No conductor truncation is present. Every
occurrence in the original labelled multiset is averaged separately. Both
28 labels remain. The denominator is always

    N_X=floor(2X)-floor(X),
    floor(2X-sigma)-floor(X-sigma)=N_X,
    |N_X-X|<=1/2.

The physical prefix has sigma<=X^.99/2<=X/2, so the lemma applies to the
original finite menu without altering the two exponent ranges.

## 4. Complete raw and signed mixed terms

Write

    T_(2/3)(Q)=sum_(d|Q) d^(2/3).

Let M|Q and let W be M-periodic with |W|<=B. Its Fourier l1 norm is at most
B sqrt(M). For the full actual H_Q=P_Q*nu_Q, each true-d block has Fourier
l1 mass at most 2, by the complete Gauss identity and |P_hat|<=1. This uses
the actual shared two-exponent law, with no independent prime replacement.
A product frequency has true conductor dividing lcm(M,d), hence dividing Q,
and at most Md. Applying (A) gives

    |N_X^(-1)sum W Y_X H_Q -(X/N_X)Haar_Q[W J_Q H_Q]|
      <=(512/pi)B/N_X
          [M^(7/6)X^(1/3)T_(2/3)(Q)+sqrt(MX)tau(Q)].         (6)

The exponent7/6 is 1/2 from ||W_hat||1 plus2/3 from the true product
conductor. The product conductor remains in the same complete Q; Md is only
an upper estimate in the summation bound, not a changed ambient modulus.

For the inherited untruncated signed test write

    F=a b(1-a lambda kappa S_A),
    0<t<1, a<=t^(-1), lambda<=1, kappa<=2, 0<b<=1.

All coefficients a,b,kappa and chooser indicators have period dividing M.
The exact36-phase expansion is

    F=a b -sum_phi (a^2 lambda kappa b 1_phi) S_A^phi.        (7)

For every fixed phase,

    S_A^phi=P_phi * product_(p in A) [p/(p-1)](1-1_(p|n)).

The zero local Fourier coefficient is1 and each nonzero coefficient has
absolute value1/(p-1). Hence every complete true-conductor block has l1
mass at most1. The same proof as (6), with 36 coefficients bounded by
2t^(-2) and one bounded by t^(-1), applies to (7). After using N_X>=X/2,
both the raw mixed term with W=a^2b^2 and the signed mixed term satisfy

    error <=2^14 t^(-2)
        [M^(7/6)T_(2/3)(Q) X^(-2/3)
                              +sqrt(M)tau(Q) X^(-1/2)].     (8)

For example, 73*256/pi<8192 before the factor2 from N_X>=X/2. The raw
constant is smaller. The scalar-square expansion has only finitely many
such errors with coefficients at most2; the margins below absorb them.

## 5. Complete divisor bounds and the new endpoint gate

For every positive integer Q,

    T_(2/3)(Q)<2^131072 Q^(2/3+1/2048),
    tau(Q)<=2sqrt(Q).                                       (9)

For the first inequality, divide by Q^(2/3) and bound the reversed local
geometric series by (1-p^(-2/3))^(-1). Every factor for p<2^16 is smaller
than4, and there are fewer than65536 such primes. For p>=2^16 the factor
is smaller than1024/1023<p^(1/2048), the last comparison following from

    1024^128 <2*1023^128.

Multiply all prime factors, using rad(Q)<=Q. The second inequality in (9)
is the elementary pairing of a divisor with Q divided by that divisor.
Neither estimate requires factoring the enormous actual Q.

Assume the convenient size gates

    log2 Q<2^77, M<2^26000, t^(-1)<2^20,
    0<t<1, lambda<=1, kappa<=2.

Under (G), substitution in (8) gives for its first term a binary exponent
strictly below

    14+40+30334+131072 -(2/3)2^30
       =161460 -(2/3)2^30 <-300.                            (10)

The second term, by tau(Q)<=2sqrt(Q), has exponent strictly below

    14+40+13000+1 -2^29
       =13055 -2^29 <-300.                                 (11)

All omitted Q powers in these displays are nonpositive: the first is
cancelled exactly by (2/3)(4099/4096)=2/3+1/2048, and the second has
power1/2-(4099/4096)/2<0. Thus the complete mixed errors are paid without
any hypothesis about unexplored Fourier cancellation.

## 6. Periodic terms and normalization retain their original objects

These elementary bounds also do not depend on R7's disk lemma. For a
Q-periodic complex f on N consecutive integers,

    |E_window f-Haar_Q f| <=2(Q/N)Haar_Q|f|.                 (12)

Nonnegative f permits the smaller factor1. Local Gaussian Parseval gives

    Haar nu_(p^e)^2=1+1/p-p^(-e-1) (p odd),
    Haar nu_(2^e)^2<=2.

Jensen for convolution by the actual probability laws, and ordinary Cauchy-
Schwarz, therefore give

    Haar H_Q^2, Haar J_Q^2, Haar H_Q J_Q
      <=2 Codd(Q)<=2(1+log Q),
    Codd(Q)=product_(odd p|Q)(1+1/p).

The last inequality follows by expanding the product into a reciprocal
divisor sum and bounding it by sum_(1<=n<=Q)1/n.

The original pointwise profile b H_Q>=lambda kappa S_A implies

    |F|<=t^(-1)+t^(-2)H_Q,
    Haar |F H_Q|, Haar |F J_Q|
      <=t^(-1)+2t^(-2)(1+log Q).

Also a^2b^2 H_Q^2 is bounded in Haar L1 by2t^(-2)(1+log Q).
The inherited conditional quadratic argument gives Haar g0^2<1; pointwise
boundedness of g0 is neither required nor asserted. Applying (12) to these
functions retains the complete Q and costs at most a deliberately enlarged
2^128 Q/X. Under (G) this is at most2^(128-2^30). The factor X/N_X differs
from1 by at most1/(2N_X), and the same Haar L1 estimates pay all such bridges.
The period Q is fixed on the whole asserted half-line; J_X continues to use
the actual finite menu at each real X.

The inherited low-period weighted AP error, after converting to N_X, is at
most 2*10^39*(2M)^4*t^(-2)*X^(-1/8192). Its binary exponent under (G) is
smaller than

    1+130+4*26001+40 -2^30/8192
       =104175-131072=-26897.                              (13)

Thus all new endpoint and normalization errors, and this unchanged inherited
AP endpoint error, lie well within the old 2^(-220) reserve. This conclusion
holds for every real X satisfying (G), with Q,M,t fixed, because each displayed
positive envelope decreases as X increases.

## 7. Inputs which remain inherited, and the actual first gate

To combine this endpoint theorem with a global exception cap one still needs:

- the original first-max chooser and actual shared-exponent profiles;
- the low-history conditional moments and their global head bound;
- the pointwise marked profile and the actual marked-weight range;
- the weighted AP theorem on the original eta=.99 physical menu;
- the complete raw mixed tail, all prime powers and omitted cofactors;
- valid complete signed-band norm and tail budgets;
- the directed scalar sum at the chosen reference point.

This note supplies the endpoint mechanism and its constants, not those old
inputs or a new class-8, limsup, natural-density, or pointwise result.
At the r=7/25 reference point, qbar=(1001/1000)Z+(167/500)H3^2+(49/100)H5^2
is the inherited complete log-Q bound. A separate exact replay evaluates

    C_lower -(4099/4096)qbar -2^30 log(2)_upper.

It is strictly positive. The old period guard fails there. Consequently a
passing complete scalar ledger at this point can use the new Poisson theorem
without relying on R7's disputed/audited endpoint interface. If the complete
ledger fails, that scalar deficit is the next bottleneck, not a missing
physical endpoint allowance.
