# R7-06: completed quadratic Gauss sums transport the full Gaussian profile

## Scope

The following gives a full-conductor endpoint tool for the actual finite Gaussian rectangle. It changes no reference modulus and removes no conductor. Every prime power, mixed conductor, nonunit frequency, original label occurrence, and both physical annulus endpoints are retained. It supplies new general inequalities, not by itself a new exception cap. In particular, the clipped signed test in the present best certificate needs an additional argument before this can replace every old endpoint guard.

The untruncated test discussed in #2193 is inherited, not new here. The conductor-cut method of #2625 is also inherited; the present estimate instead sums **all** conductors using a square-root conductor loss for each disk, without a cutoff or a discarded Fourier tail.

**Assembly status.** This note is the general analytic layer. Its
initially open signed/head assembly requirements are closed in the
companion `02_full_unclipped_endpoint.md`, with the historical
supremum guard replaced explicitly. The adversarial review is recorded
in `03_endpoint_adversarial_audit.md`. The separate new numerical receipts
are not claims made by the general theorem alone.

## 1. Elementary disk lemma, valid for all conductors

Write e(t)=exp(2 pi i t). For coprime integers a,d with d>=1, let

\[
G(a,d)=\sum_{x\bmod d}e(ax^2/d),\qquad \mu=G(a,d)/d.
\]

At d=1 use a=0 and G=1. For every real Y>=1,

\[
\left|\sum_{x^2+y^2\le Y}e(a(x^2+y^2)/d)
-\pi Y\mu^2\right|
\le16\sqrt{dY}(1+\log d). \tag{D}
\]

There is no condition d<=sqrt(Y), d<=Y, primality, or oddness. At a nonunit frequency relative to a larger ambient modulus, d means the **reduced true conductor**.

### Proof of the one-dimensional completion bound

For every linear twist h, expanding the square and putting x=y+u gives

\[
\left|\sum_{x\bmod d}e((ax^2+hx)/d)\right|^2
=d\sum_{\substack{u\bmod d\\ d\mid2au}}e((au^2+hu)/d).
\]

There are gcd(2,d)<=2 terms, so the absolute value is at most 2d. The nonzero discrete Fourier coefficients of x -> e(ax^2/d) therefore have modulus at most sqrt(2/d). For any integer interval I,

\[
\left|\sum_{x\in I}(e(ax^2/d)-\mu)\right|
\le\sqrt{2d}(1+\log d)=:B_d.\tag{1}
\]

Indeed the geometric kernel is bounded by 1/|sin(pi h/d)|, and pairing h with d-h gives

\[
\sum_{h=1}^{d-1}\frac1{|\sin(\pi h/d)|}
\le d H_{\lfloor d/2\rfloor}\le d(1+\log d).
\]

This is an exact completion argument, including incomplete cycles and either sign of the interval endpoints.

### Proof of (D)

Put R=sqrt(Y), g(x)=e(ax^2/d), and

\[
w_x=2\lfloor\sqrt{Y-x^2}\rfloor+1\qquad(|x|\le R).
\]

First apply (1) to each y-row. The resulting error is at most (2R+1) B_d. The main row sum is mu sum_x g(x) w_x. The nonnegative sequence w_x is symmetric and unimodal. Each nonempty superlevel set is an integer interval. Expanding w_x as the sum of its superlevel indicators and applying (1) again gives

\[
\left|\sum_x(g(x)-\mu)w_x\right|\le(2R+1)B_d.
\]

Consequently, with N_circle(Y) the unweighted lattice-point count,

\[
|S(Y)-\mu^2N_{\rm circle}(Y)|
\le(2R+1)B_d(1+|\mu|).
\]

Unit squares centered at lattice points give

\[
|N_{\rm circle}(Y)-\pi Y|\le5R+2\le7R.
\]

For d>=2, use |mu|<=sqrt(2/d), 2R+1<=3R, and the preceding two estimates. The coefficient after division by R sqrt(d)(1+log d) is at most

\[
3\sqrt2+6/\sqrt d+14/d^{3/2}<16.
\]

For d=1 only the unweighted circle error remains. This proves (D).

## 2. Two actual annulus endpoints

Let X>=2 be real and let sigma be an integer with 0<=sigma<=X/2. Apply (D) separately at Y1=X-sigma and Y2=2X-sigma. Since their difference is exactly X and sqrt(Y1)+sqrt(Y2)<(5/2)sqrt(X),

\[
\left|\sum_{X<n\le2X}r_2(n-\sigma)e(an/d)
-\pi X e(a\sigma/d)\mu^2\right|
\le40\sqrt{dX}(1+\log d).\tag{A}
\]

Both physical endpoints are used. No integer rounding is inserted into the continuous main-term length. The actual integer count is separately

\[
N_X=\lfloor2X\rfloor-\lfloor X\rfloor.
\]

The estimate applies to each occurrence in a label multiset, so equal shifts such as the two occurrences of28 are counted twice.

## 3. Full weighted raw mixed term

Let Q be any positive integer, let M|Q, and let W be M-periodic with |W|<=B. Let the finite physical label multiset S_X have m>0 occurrences, each an integer in [0,X/2]. Define

\[
Y_X(n)=\frac1{\pi m}\sum_{\sigma\in S_X}r_2(n-\sigma),
\quad J_Q=\mu_{X,Q}*\nu_Q,
\quad H_Q=P_Q*\nu_Q,
\]

where mu is the literal finite multiset probability, P may be any actual eventual shared-exponent label law, and nu_Q(n)=Q^(-1)#{(a,b) modQ:a^2+b^2=n}. Both label laws can have arbitrary correlations across CRT coordinates.

### Theorem 3: complete raw mixed transport

For every such Q,M,W,X and label multiset,

\[
\left|\frac1{N_X}\sum_{X<n\le2X}W(n)Y_X(n)H_Q(n)
-\frac X{N_X}\mathbb E_Q(WJ_QH_Q)\right|
\le\frac{32BM(1+\log(MQ))\sqrt X}{N_X}
\sum_{d\mid Q}\sqrt d.\tag{R}
\]

In particular, the right-hand side is at most

\[
32BM\tau(Q)(1+\log(MQ))\frac{\sqrt{QX}}{N_X}.
\]

### Proof

At a primitive frequency a/d, d|Q, the exact Gaussian coefficient is G(a,d)^2/d^2. Its magnitude is at most 2/d. Multiplication by the actual label transform cannot increase this. Hence the total Fourier l1 mass of a true-conductor-d block of H is at most 2 phi(d)/d<=2.

The l1 norm of the M-point Fourier transform of W is at most sqrt(M)||W||2<=sqrt(M)B. A product of one W mode and a conductor-d H mode has true conductor q dividing lcm(M,d), hence q<=Md. Apply (A) to this product character and average the literal labels. The main term is exactly X <WJ,H>_Q by projection of the actual finite profile; it is not an approximation based on independent exponent coordinates.

Since pi>3, the total unnormalized error is less than

\[
\frac{80}{3}BM\sqrt X(1+\log(MQ))\sum_{d\mid Q}\sqrt d.
\]

Replacing 80/3 by32 and dividing by the exact N_X proves (R). Every d|Q is present in the sum, including the complete mixed prime powers.

The same proof permits J_Q in place of H_Q, because any finite probability law also has transform bounded by1.


The scope of this draft stops at raw mixed transport. It does not claim the signed tail budgets or the finite numerical frontier. Run python3 -I -B verify.py for independent even-conductor and literal shifted-annulus controls.
