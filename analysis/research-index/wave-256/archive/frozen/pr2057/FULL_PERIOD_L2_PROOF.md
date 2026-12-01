# Whole-period L2 approximation for actual finite exponential labels

This is a new elementary input. It uses the additive group of the whole
denominator and never replaces shared exponent variables by independent
prime-wise variables.

## 1. An exact single-axis identity

Let `a` be a prime, `d>=1`, `e=v_a(d)`, `d0=d/a^e`, and
`k=ord_d0(a)`, with `ord_1(a)=1`. Let `mu` be the probability distribution
of `a^j mod d`, for the literal integers `0<=j<L`. Let `P` be the eventual
uniform cycle distribution, of size `k`. Norms in this section are
unnormalized additive counting norms: `||f||_2^2=sum_(x mod d)|f(x)|^2`.

The first `e` values have different a-adic valuations, so are distinct
from one another and from the eventual cycle. If `L<e`, this gives exactly

    ||mu-P||_2^2 = 1/L + 1/k.

If `L>=e`, write `L-e=jk+b`, `0<=b<k`. On the cycle, the count vector
has `b` entries `j+1` and `k-b` entries `j`. Its centered squared norm is
`b(k-b)/k`. The mass deficit `e/L` is constant on the cycle, so its
inner product with that centered vector is zero. Consequently

    ||mu-P||_2^2 = [e + e^2/k + b(k-b)/k]/L^2.          (1)

This proves, for every positive `L` without any order cutoff,

    ||mu-P||_2^2 <= 1/L + e^2/L^2.                     (2)

For `L>=e`, use `b<=L-e` and `k>=1`; for `L<e`, use `1/k<=1<e^2/L^2`.
In particular, neither an unknown multiplicative order nor a large
preperiod invalidates the inequality.

## 2. The actual two-axis label distribution

On each whole additive group `Z/dZ`, write

    delta_d = mu_3*mu_5 - P_3*P_5
            = (mu_3-P_3)*mu_5 + P_3*(mu_5-P_5).

Convolution by a probability distribution is an L2 contraction. Young's
inequality and `(u+v)^2<=2u^2+2v^2` therefore give

    ||delta_d||_2^2 <= 2[1/L3+1/L5
                         +v3(d)^2/L3^2+v5(d)^2/L5^2]. (3)

Here the two axes are the actual independent exponent choices defining
the finite rectangle; no independence of their images at different primes
is used or asserted.

## 3. Transfer through the primitive Gaussian coefficients

Let `q` be any positive integer. Let `J=mu_q*nu_q` and `H=P_q*nu_q`, where
`nu_q(x)=q^-1 #{u,v mod q:u^2+v^2=x}` and the two label laws are the
whole-modulus finite rectangle and its eventual cycle law. Set
`S(q)=sum_(d|q)1/d`. The primitive Gaussian Parseval identity is

    ||J-H||_q^2 = sum_(d|q) w(d)/d^2
                     *sum_(b mod d, gcd(b,d)=1)|delta_hat_d(b)|^2,

where `w(d)=1` for odd `d`, `0` for `d=2 mod 4`, and `4` for `4|d`.
The outer norm is the normalized Haar norm `q^-1 sum |J-H|^2`.

The full additive Parseval identity gives

    sum_(b primitive mod d)|delta_hat_d(b)|^2
       <= d ||delta_d||_2^2.

Using `w(d)<=4`, (3), and the elementary geometric valuation moments,

    sum_(d|q) v3(d)^2/d <= S(q),
    sum_(d|q) v5(d)^2/d <= (3/8) S(q),

we obtain the all-order bound

    ||J-H||_q^2 <= 8 S(q)[1/L3+1/L5+1/L3^2+3/(8L5^2)]. (4)

For the actual inner rectangle with `C=log X`,

    L_a=floor(log(X/4)/log a)+1,

the inequalities `log3<11/10`, `log5<13/8`, `log4<7/5` show that
`L3>=9C/10` and `L5>=3C/5` whenever `C>=140`. Thus

    ||J-H||_q^2 <= S(q)[200/(9C)+1475/(81C^2)]
                 < 23 S(q)/C.                         (5)

This eliminates the auxiliary order parameter `U` from the period budget.
It can be used both in the actual squared-error identity and in the
sparse signed test through Cauchy-Schwarz. The remaining omitted-divisor,
shifted-convolution, lattice endpoint, low-head, and finite-window
normalization estimates must still be paid separately.

### Retaining the exact dyadic weight

For `4|q`, put `x=2^(-v2(q))`. The weighted divisor mass is exactly

    sum_(d|q) w(d)/d = [(3-4x)/(2-x)] S(q) < (3/2) S(q).

The same factor multiplies the weighted v3 and v5 moments, since those
moments involve coordinates coprime to 2. Therefore using the actual
primitive weights in (3), instead of the pointwise maximum 4, improves
the factor 8 in (4) to 3. In particular,

    ||J-H||_q^2 <= S(q)[25/(3C)+1475/(216C^2)]
                 < 9 S(q)/C,     C>=140, 4|q.          (6)

This is the version used by the final gate if its constants are updated.

## Scope and countercontrol

Formula (5) is a statement about actual finite exponent distributions,
not an assumption that they have completed a cycle. It applies even when
`k` is much greater than `L`. It is not a bound for the original Boolean
exception count by itself. The original exceptional event is contained
in the zero event of the actual inner Gaussian representation count;
the previously proved nonnegative soft-test argument makes that final
transfer after all other errors have been included.

The label counting norm and the Gaussian Haar norm are different. The
factor `d` in full Parseval and the Gaussian factor `w(d)/d^2` are both
indispensable; they are displayed explicitly above to prevent the
incorrect direct identification of those two norms.
