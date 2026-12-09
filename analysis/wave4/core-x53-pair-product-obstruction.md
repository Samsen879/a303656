# CORE-X53: square products of two obstructed legal residuals

Write R(c,d)=n-3^c-5^d and let I(R), for R>0, denote the product of the primes p=3 mod 4 whose valuations in R are odd. The sum-of-two-squares criterion gives R a Gaussian norm exactly when I(R)=1. In particular r₂(RS)>0 exactly when I(R)=I(S). This test pairs equal inert signatures.

## Exact obstruction on n=1 mod 12

Fix any prime p≥7 with p=3 mod 4. Let e=2 ord_p(3), f=6 ord_p(5), s=v_p(3^e−1), and t=v_p(5^f−1). For every odd k≥s, every even c≥2, and every even d≥0, there exist positive even h,b and an actual n=1 mod 12 at which the two shifts (c,d) and (c+h,d+b) have positive residuals with inert signature exactly p and valuation exactly k at p. Their product is an integer square.

Set q=p^k, H=e p^(k−s), b=f p^max(0,k+1−t), and set h=jH with j running from 1 to p−1. Define

    S₀=3^c+5^d,  S₁=3^(c+h)+5^(d+b),  Δ=S₁−S₀.

The odd-prime lifting-the-exponent identity gives v_p(3^H−1)=k and v_p(5^b−1)≥k+1. Therefore Δ/q runs through the nonzero classes mod p as j varies. Indeed (3^(jH)−1)/q is j(3^H−1)/q modulo p and the second-base term contributes zero. The gap Δ is divisible by 8 because h and b are even. It is divisible by 9 because c≥2 and b is divisible by 6. Consequently U=Δ/(36q) is a positive even integer and runs through the nonzero classes mod p. Choose a j for which U≠±1 mod p. Set x=3(U−1), y=3(U+1), and n=S₁+qx². Then

    y²−x²=36U=Δ/q,
    n−S₁=qx²,  n−S₀=qy².

Both residuals are strictly positive, so both shifts are legal. The variables x,y are odd multiples of 3 and are prime to p. Since q=3 mod 4 and all four exponents are even, n=1 mod 4. Also n=1 mod 3 because 3 divides x and d+b is even. The constructed n is thus on the required progression. The odd inert valuations of each residual consist solely of v_p=k. Their product is (qxy)², so the pair has positive representation count even under a perfect-square requirement. The prime can be chosen beyond any fixed screen cutoff. At fixed p,c,d, the actual height satisfies log n=Θ_p(p^k) as odd k grows: the bounds on h and b give log Δ=Θ_p(p^k), and n is asymptotic to Δ²/(144q) since S₁=O(Δ). This construction uses actual positive residuals at every height.

## What a connected set of positive products certifies

Build a graph on positive legal residuals at one n, joining distinct rows if their product has a positive representation count. In each connected component C the common inert signature is exactly the signature of g=gcd(R : R in C). For every inert prime, all the valuations in C have the same parity and the valuation in g is their minimum. Thus every R/g is a Gaussian norm and every row in C is a norm exactly when g is a norm. This proof also works for a connected subgraph built using any stricter product test, such as requiring square products. In particular a coprime connected subcollection certifies all its rows. A zero residual immediately represents n and is handled before building the graph.

This gives an exact requirement for a pair-product construction on a full progression: it must ensure a connected subcollection whose gcd has trivial inert signature. Even a square-product edge after an arbitrarily deep fixed cutoff can retain a single common inert prime with arbitrarily high odd valuation. The construction certifies failure of that implication on the exhibited pair. It leaves the rest of the legal menu open.

The identities and congruences were also checked with exact integer arithmetic on a bounded parameter panel. The conclusion for all allowed parameters is proved above.
