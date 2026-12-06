# A literal cubic order and a discriminant-square lift test

Scope: the frozen H91 offset w1, and a separate explicit comparison offset on its own cubic. No second rational Selmer class, no Cassels–Tate result and no full discriminant factorization is claimed.

Let g(X)=X³+aX²+bX+c be the literal w1 cubic specified by the checker. The exact discriminant is Δ=2^12·3²·5^6·43·p·R*, with p=9438893953 prime and v_p(Δ)=1. The check uses p² and modular powering to verify this factor; it never builds 2^(p−1). At p the two distinct reduced roots, simple then double, are 3951764118 and 985457145.

## Explicit order closure and known-prime maximality

With H=12000, let r=121372789 and m=102502400. Checking g(X) ≡ (X−r)(X−m)² modulo H² gives an integral polynomial V(X) of degree at most two with g=(X−m)G+H²V and G=(X−r)(X−m). In the cubic algebra at its generator ξ, put ζ=G(ξ)/H. Then
$$
\xi\zeta=m\zeta-HV(\xi),\qquad
\zeta^2=-(\xi-r)V(\xi).
$$
Also ξ²=Hζ+(r+m)ξ−rm, so the span of 1,ξ,ζ is closed. Reducing the two linear coefficients modulo H gives the basis $1,\xi,(\xi^2-3189\xi+5600)/12000$. The discriminant of this order is 4·43·p·R*, proving maximality at 3, 5, 43 and p by the discriminant index identity. At 2 the simple root has odd derivative, and its quadratic complement has discriminant 2^12 times a 2-adic unit equal to 3 mod 8. Thus the local quadratic field is Q_2(sqrt 3), whose maximal-order discriminant has valuation 2, the valuation already attained. No claim of maximality at an unknown divisor of R* is made.

## Exact offset digit

Let F(e)=Δ(e)/64000000 for the integer offset family. The checker verifies F(w1)=3652851959811·R* and gcd(F'(w1),R*)=1. For every supplied prime q dividing R*, the unique square-lifting digit satisfies
$$
 j\equiv -(F(w_1)/q)(F'(w_1))^{-1}\pmod q .
$$
Therefore q has valuation at least two precisely when this digit is zero. More generally let j0 be the single corresponding affine solution modulo R* obtained using F(w1)/R*. Taylor expansion gives
$$
\gcd(F(w_1+R_*j)/R_*,R_*)=\gcd(j-j_0,R_*).
$$
So testing simultaneous shifts by multiples of the entire remaining block cannot, by this quotient-GCD construction alone, bypass the ordinary divisor problem. The statement does not exclude other structural approaches.

The comparison e'=145143196559569287228686761269362984834 belongs to the stated offset progression, has the exact same cubic reduction modulo p, and has v_p(Δ(e'))=2. At abscissa 325313328335307446770916519039 its cubic value has valuation two and a square unit, giving a genuine local point by Hensel lifting. This comparison shows that separated roots modulo p alone do not determine whether the exact discriminant exponent is one or two. It does not add a row to the literal w1.

Run the standard-library replay. Dependencies: #2411 and #2417.
