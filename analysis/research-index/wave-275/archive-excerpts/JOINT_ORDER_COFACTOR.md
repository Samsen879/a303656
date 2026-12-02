# A joint-order envelope for the complete mixed-cofactor tail

Status: a proved analytical improvement, with an exact scalar certificate.
It concerns the original shared-exponent label distribution.  On its own
it is not an integer-window exception theorem; the real-window bridge,
retained-prime powers, and two physical endpoints must still be supplied.

## 1. Quantified statement

All logarithms are natural.  Set

\[
a=297/250,\quad b=86/125,\quad r_0=15/37,
\quad A_3=167/500,\quad A_5=49/100,
\quad \ell=9999/10000,\quad \theta_+=10001/10000.
\]

Let `Z` be any integer with `log Z >= 40`, and let `H3,H5 >= 10^6`
be integers. Let `Q` be any finite integer multiple of

\[
q_Z=\operatorname{lcm}(1,\ldots,Z),\qquad
L_3(H_3)=\operatorname{lcm}_{1\le r\le H_3}(3^r-1),\qquad
L_5(H_5)=\operatorname{lcm}_{1\le r\le H_5}(5^r-1).
\]

Let `P0` be twice the product of all primes `p <= 35801`, `p = 3 mod 4`.
For every `d`, `P_d` is the distribution of `3^u+5^v mod d` with the two
exponents independently uniform over their actual eventual periods;
one and the same `u`, and one and the same `v`, are used at every prime
coordinate of `d`.  Define `rho(d)=sum_x P_d(x)^2` and

\[
 I_{P_0}(K)=\sum_{(m,P_0)=1}
       \frac{1}{m\max(K,\operatorname{ord}_m 3)},\qquad
 J_{P_0}(r)=I_{P_0}(1/r).
\]

Write

\[
 c=\frac{16}{3}(A_3A_5)^{3/8},\qquad
 h^2=\min(A_3H_3^2,A_5H_5^2),\qquad
 \kappa_Z=\frac{Z}{Z-1}\frac{\theta_+}{\log Z},
\]

and

\[
 f_c(t)=c\,t^{-3/2}
       \left[\frac{3a}{2}\log t+b-a\log c\right].
\]

Then the full mixed-cofactor contribution from omitted large first
powers obeys

\[
 \boxed{\quad
 \sum_{\substack{p>Z\\p\nmid Q}}
       \frac{I_{P_0}(1/\rho(p))}{p-1}
 <\frac3Z+r_0\kappa_Z
       \int_h^\infty[-f_c'(t)]
           \log\left(1+\frac{t^2}{\ell Z}\right)dt .\quad}       \tag{1}
\]

The same `I_P0` retains every cofactor coprime to the frozen low set.
The left side is not obtained by multiplying separate prime collisions.
All omitted powers of primes dividing `Q` must be added separately.

The interval `log Z < 46` is genuine. The old restriction to `log Z >=46`
is not used.  The BMOR prime theorem applies because `exp(40)>8*10^9`;
its relative error is less than `1/10000` and decreases thereafter.
The cofactor and order-LCM proofs below also apply on this entire
half-line. No upper bound on `log Z` is needed for this joint lemma.

## 2. Center the actual additive energies before Cauchy--Schwarz

For a prime `p>Z`, put `A=<3>`, `B=<5>` in `F_p^*`, and write their
orders as `k3,k5`.  Let

\[
 q_A(x)=\frac{\#\{(u,v)\in A^2:u-v=x\}}{|A|^2}
\]

and define `q_B` similarly.  The actual prime collision is
`rho(p)=<q_A,q_B>`. Both distributions have total mass one. With
`1/p` denoting the uniform distribution, centered Cauchy--Schwarz gives

\[
 \rho(p)-\frac1p
 \le\sqrt{\left(\frac{E(A)}{|A|^4}-\frac1p\right)
               \left(\frac{E(B)}{|B|^4}-\frac1p\right)}.
\]

Here is the range split explicitly. Write `t=|A|`. For
`t<p^(2/3)`, the Cochrane--Pinner estimate used in the frozen
project gives `E(A) <= (16/3)t^(5/2)`, which is more than sufficient
after subtracting `1/p`. For `t>=p^(2/3)`, use the unnormalized
additive Fourier transform. The nontrivial Gauss estimate is
`|hat(1_A)(xi)|<=sqrt(p)` for `xi!=0`, and Parseval gives
`sum_(xi!=0)|hat(1_A)(xi)|^2=pt-t^2`. Consequently

\[
 E(A)=\frac{t^4}{p}+
       \frac1p\sum_{\xi\ne0}|\widehat{1_A}(\xi)|^4
 \le\frac{t^4}{p}+pt-t^2.
\]

In this range,

\[
 \frac{E(A)}{t^4}-\frac1p
 \le\frac{p}{t^3}-\frac1{t^2}
 \le\frac{p}{t^3}\le t^{-3/2}.
\]

Thus both ranges, including their boundary, satisfy

\[
 E(A)/|A|^4\le1/p+(16/3)|A|^{-3/2}.
\]

Thus

\[
 \boxed{\rho(p)\le\frac1p+\frac{16}{3}(k_3k_5)^{-3/4}.}       \tag{2}
\]

This uses the actual two base orbits at the same prime. It is stronger
than introducing a fixed Young split before the cofactor comparison.

## 3. The complete cofactor remains inside the calculation

The full-modulus collision reduction is

\[
 \rho(p^\nu m)\le\min(\rho(p),1/\operatorname{ord}_m3)
 \quad ((p,m)=1,(m,P_0)=1).
\]

It follows just by projecting the same collision and, for the second
bound, fixing the other three exponent values. Prime coordinates are
not assumed independent.  Summing the full cofactor gives `I_P0`, not
an infinite harmonic sum or an independent Euler product.

The function `J_P0(r)` is increasing and subadditive, since it is the
positive sum of `min(r,1/ord_m3)/m`. We use subadditivity only between
the `1/p` term and the geometric order term in (2). The two order
terms are not separated again.

For every `K>=35801`,

\[
 I_{P_0}(K)<r_0\frac{a\log K+b}{K}.                         \tag{3}
\]

For completeness, this is the low-prime-excluded cofactor bound in the
frozen project. It can be rederived without a prime-independence step.
For `t>=35801`, every modulus with `ord_m3<=t` divides the odd part
of `L_3(floor t)`. Adjoin `6` and call the resulting integer `n`.
Every prime in `P0` divides `n`.  Therefore

\[
 F_{P_0}(t):=\sum_{(m,P_0)=1,\,\operatorname{ord}_m3\le t}\frac1m
 \le \frac{n}{\varphi(n)E_{\rm low}},\qquad
 E_{\rm low}=2\prod_{p\le35801,p\equiv3(4)}(1-1/p)^{-1}>37/5.
\]

The elementary cyclotomic and totient estimates give
`log n < (9/25)t^2` for `t>=1000`. Rosser--Schoenfeld's explicit
totient inequality then gives
`n/(3 phi(n)) < (297/250)log t-1/2`, exactly as in the project proof.
The displayed finite Euler product consequently yields
`F_P0(t)<r0*(a log t-1/2)`. Tonelli gives
`I_P0(K)=integral_K^infinity F_P0(t)/t^2 dt`, proving (3) because
`a-1/2=86/125=b`. In particular all of its mixed cofactors converge.

The same fixed low Euler product in fact satisfies the stronger exact
inequality `E_low > 1200/161`. The standalone sieve and rational product
in `verify_joint_tail.py` certify all 1914 primes. Consequently every
occurrence of `r0=15/37` in this note may be replaced by `161/400`.
This reduces the complete-cofactor factor without changing a single
low-history coordinate. Including this refinement, the exact integer
example of Section 5 has ratio less than `973/1000` to the old tail
integral times its original cofactor factor.

The `1/p` portion of (2) costs less than `3/Z`, by the original
whole-cofactor prime estimate, since `I_P0<=I` and the original
coefficient `85/84` was larger. That proof needs only `log Z>30`.

## 4. A joint distribution inequality, not an independence assertion

For each remaining prime set

\[
 x_p=\sqrt{A_3}\,k_3(p),\qquad
 y_p=\sqrt{A_5}\,k_5(p),\qquad w_p=1/(p-1).
\]

Both `x_p` and `y_p` exceed `h`. The logarithmic order-LCM bounds
`log L_j(t)<A_j t^2` for `t>=10^6` and prime packing imply

\[
 \sum_{x_p\le t}w_p\le U(t),\qquad
 \sum_{y_p\le t}w_p\le U(t),\qquad
 U(t)=\kappa_Z\log(1+t^2/(\ell Z)) .                       \tag{4}
\]

Below the relevant individual cutoff the corresponding sum is zero;
using `U(t)` above the smaller common cutoff is conservative.

Define

\[
 g(x,y)=c(xy)^{-3/4}
   \left[\frac{3a}{4}\log(xy)+b-a\log c\right].
\]

For `x,y>=h`, the argument `K=(xy)^(3/4)/c` exceeds `35801`.
Hence `g` is positive, decreasing in each coordinate, tends to zero
as either coordinate tends to infinity, and

\[
 g_{xy}(x,y)=\frac{9c}{16}(xy)^{-7/4}
       [a\log K+b-2a]>0.                                  \tag{5}
\]

Twice the fundamental theorem of calculus and Tonelli now give

\[
 \sum_p w_p g(x_p,y_p)
  =\int_h^\infty\int_h^\infty g_{xy}(u,v)
        \sum_{x_p\le u,\,y_p\le v}w_p\,du\,dv.
\]

The joint cumulative mass is bounded by the smaller of the two
marginal cumulative masses. Using (4),

\[
 \sum_p w_p g(x_p,y_p)
 \le\int_h^\infty\int_h^\infty
          g_{xy}(u,v)\min(U(u),U(v))\,du\,dv
 =\int_h^\infty[-f_c'(t)]U(t)dt.                           \tag{6}
\]

For the equality, partition the double integral into `u<v` and `v<u`.
The diagonal has Lebesgue measure zero. The two inner integrals are
`-g_x(t,t)` and `-g_y(t,t)`, whose sum is `-f_c'(t)`.
Equivalently, the right side contains the boundary
`U(h)f_c(h)+integral_h^infinity f_c(t)U'(t)dt`. That boundary is not
discarded or assigned the wrong sign.

Equations (2), (3), and (6) prove (1). The extremal comonotone
coupling in (6) is an upper bound for arbitrary dependence; it does
not assert that the actual two orders are comonotone or independent.

## 5. Why this is a strict improvement

For the auxiliary real-threshold comparison, suppose the two filters
are balanced, `A3*H3^2=A5*H5^2=h^2`. Exact balance is impossible for
positive integer `H3,H5` here, since `A3/A5=167/245` has irrational
square root; the actual integer comparison follows separately below.
The optimally balanced Young splitting has normalized coefficients `c/2,c/2`.
Its two cofactor majorants add to

\[
 f_c(t)+a(\log2)c\,t^{-3/2}.
\]

Its integrated bound therefore exceeds (6) by the explicitly positive
quantity

\[
 \frac{3a c\log2}{2}\int_h^\infty t^{-5/2}U(t)dt>0.         \tag{7}
\]

The gain comes from keeping the nonlinear cofactor calculation jointly;
it is not a new decimal estimate of the asymptotic exception constant.

The standalone rational verifier uses integer filters

\[
 Z=2^{65},\quad H_3=60000^2,\quad H_5=54520^2,
\]

and directly compares against the actual old coefficients `28/9,16/7`.
It proves `45<log Z<46` and that the new integral is less than `49/50`
of the old integral with the same filters and modulus budget. Its
diagnostic ratio is about `0.9794619810084232`; the comparison itself
uses exact rational inequalities, not the printed decimal.

## 6. Compatibility with the quotient-LCM refinement

Suppose an independently proved log-LCM lower bound gives numbers
`B3,B5>0` with `log L_j(Hj)>=Bj*Hj^2`.  Every remaining prime divides
the integer quotient `L_j(floor t)/L_j(Hj)`.  Put

\[
 K_0=\min(B_3H_3^2,B_5H_5^2)<h^2.
\]

The two marginal envelopes in (4) can then be replaced by the common

\[
 U_q(t)=\kappa_Z\log\left(1+\frac{t^2-K_0}{\ell Z}\right),
 \qquad t\ge h.
\]

The entire argument (5)--(6) is unchanged. If `K0<ell Z`, the exact
scalar integral is

\[
 \int_h^\infty[-f_c'(t)]\log\left(1+\frac{t^2-K_0}{\ell Z}\right)dt
 =\log\left(1-\frac{K_0}{\ell Z}\right)f_c(h)
  +\int_h^\infty[-f_c'(t)]
         \log\left(1+\frac{t^2}{\ell Z-K_0}\right)dt.        \tag{8}
\]

The negative boundary term is legitimate because it is an exact
algebraic identity. The verifier supports any certified `K0` through
its `subtract` parameter; the proof of a particular `Bj` remains the
responsibility of the separate quotient-LCM lemma.

## 7. Exact integral evaluation and finite-window interface

For `D>0`, the full Mellin integral is

\[
 F(c,D)=c\pi\sqrt2 D^{3/4}
 \left[\frac{3a}{4}\log(1/D)+b-a\log c-\frac{3a\pi}{4}\right].
\]

For `v=D h^2<1`, set `alpha=3/2`,
`A=alpha^2*a*log h+alpha*(b-a*log c-a)` and `B=alpha^2*a`.
The integral from zero to `h` equals

\[
 c h^{-3/2}\sum_{m\ge1}\frac{(-1)^{m+1}v^m}{m}
 \left[\frac{A}{2m-3/2}-\frac{B}{(2m-3/2)^2}\right].
\]

Here `A>4B` throughout the stated filter range. The alternating
summands decrease; an even sum is a lower bound and an odd sum an
upper bound. The verifier subtracts 24/25-term sums from outward
rational enclosures of `F`, using integer roots, an atanh logarithm
series, and Machin's arctangent formula for pi. It also handles
non-square normalized `h`; no floating quadrature is required.

To insert (1), or (8), into the actual integer-window theorem, use it
only for the eventual high-tail norm `B_Q`. The true finite exponent
rectangle still needs its smooth-divisor Hilbert comparison, rough
nonzero differences, equal-label diagonal, complete prefix errors,
weighted raw-square AP estimate, and both lattice endpoints. All
these objects and their shared exponents remain exactly as in #2214.
No infinite conductor norm of a finite atomic label law is asserted.
