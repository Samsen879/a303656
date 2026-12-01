# A fully rational 12/5 subgroup-intersection bound

## Quantifiers

Let p be a prime and let a,h be integers satisfying

    10^9 <= a <= h <= a^2,
    4 a^2 h^2 <= p^3.

For every nonzero alpha,beta in F_p, put

    S={x in F_p: x^a=alpha, (x-1)^h=beta}.

Then, writing T=(ah)^(1/3),

    |S| < (12/5) T.

This applies in particular to intersections of arbitrary nonzero multiplicative
cosets of subgroups of sizes a and h, after normalizing any nonzero additive
shift. It does not bound the zero-shift intersection, which must be retained
separately in an energy calculation.

## Exact integer parameters

Choose

    A=floor((ah/2)^(1/3)), B=floor(h/A),
    M=2A, C=ceil(4A/B).

These are true integer parameters; no real optimization is substituted into the
sparse-polynomial theorem.

Since h>=a>=10^9, T>=10^6. The exact rational inequalities

    (793/1000)^3 < 1/2 < (4/5)^3

and the floor loss less than one imply

    (99/125)T < A < (4/5)T.

Indeed A>(793/1000)T-1>(792/1000)T because T>=10^6.

Since h<=a^2, A<a. Hence A<=a and B>=1. By its definition AB<=h.
Furthermore

    A/h < (4/5)(a/h^2)^(1/3) <= (4/5)a^(-1/3) <=1/1250.

The polynomial dimension inequality is strict:

    ABC >=4A^2 >4A^2-A=MA+M(M-1)/2.

Let d0=A-1+a(B-1). Since B<=h/A and A<a,

    d0 < ah/A < (125/99)T^2 < p.

For the last inequality, cube the comparison and use

    125^3 <4*99^3,
    T^6=(ah)^2<=p^3/4.

Also T^2<p by the same domain inequality, and
M=2A<(8/5)T<T^2<p because T>=10^6. Thus every hypothesis of the exact
sparse-polynomial theorem holds.

## Degree bound with all rounding retained

The actual polynomial degree is bounded by d0+h(C-1), so

    |S| <= [d0+h(C-1)]/M
         < ah/(2A^2)+2h/B.

Here C-1<4A/B is strict even when 4A/B is an integer. Also

    B>h/A-1,
    h/B < A/(1-A/h) < (4/5)T/(1-1/1250).

Consequently

    |S| < [15625/19602+2000/1249]T
         = (58719625/24482898)T
         < (12/5)T.

The final margin is the positive rational number

    12/5-58719625/24482898=196651/122414490.

Thus the decimal 2.4 hides no numerical approximation or omitted rounding.

## Relationship to the continuous constant

The optimized continuous leading constant is 3*2^(-1/3), about 2.3811.
The present 12/5 is a deliberately looser exact uniform constant, proved on the
complete quantified native domain above. It is valid for all primes, cosets,
and order pairs in that domain, not only for sampled finite parameters.

## Independent finite controls

The companion verifier checks the rational constants, reconstructs A,B,C,M by
integer arithmetic, and verifies the exact degree bound by cubing it on multiple
large admissible pairs, including balanced and highly unequal a,h. Such samples
check the implementation; the preceding proof supplies the infinite quantifier.
