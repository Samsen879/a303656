# CORE-X151 — Mixed order caps miss both exponent axes

A303656 remains open. This is an impossibility result for an adaptive shared-inert-prime cover close to a moving power boundary.

Let L = 601290. Take C >= 3 and D >= 2 with C = 1 (mod L) and D = 2 (mod L), and set
`n = 3^C + 5^D - 1`. At each target allow the prime 3 without restriction. Allow any other prime p = 3 (mod 4) satisfying both

```
ord_p(3) | 6C,
ord_p(5) | 6D.
```

The selector may choose any subset of these primes after seeing n, use different orders at different primes, and use any exact odd valuation. Even using the entire eligible palette, it cannot supply a witness at any of (c,d) = (0,0), (2,0), (0,2).

The three shifts are 2, 10 and 26. They are all strictly below n. The target is odd and every power sum is even, so no cell anywhere in the physical menu has residual zero. Taking C = 2Lt+1 and D = Lt+2 for t >= 1 gives n/3^C tending to 1 from above, since 5/9 < 1. Every target is exactly one below the power-sum boundary 3^C+5^D.

## Proof

For an eligible p other than 3, put x = 3^C and y = 5^D in F_p. Both are sixth roots of unity. Divisibility of one of the three residuals requires x+y = s with s in {3,11,27}. Write z=x/y. If z=1 then s^6=64, and if z=-1 then s=0. If z has order 3, then z+z^(-1)=-1 and (xy)^3=1. If z has order 6, then z+z^(-1)=1 and (xy)^3=-1. In these two cases use s^2=xy(2+z+z^(-1)) to get s^6=1 and s^6=-27, respectively. Thus p divides at least one of s, s^6-64, s^6-1, s^6+27.

| s | s^6-64 | s^6-1 | s^6+27 |
|---|---|---|---|
| 3 | 5·7·19 | 2^3·7·13 | 2^2·3^3·7 |
| 11 | 3^3·7^2·13·103 | 2^3·3^2·5·7·19·37 | 2^2·7·13·31·157 |
| 27 | 5^2·7·29·97·787 | 2^3·7·13·19·37·757 | 2^2·3^3·7·31·61·271 |

The only inert possibilities other than 3 are 7, 11, 19, 31, 103, 271 and 787. Their p-1 values have least common multiple L. The exponent phases therefore give x+y=3+25=28 modulo each of them. None divides 28-s, whose three values are 25, 17 and 1. Finally D is even, so n=0 modulo 3. The three shifts have residues 2, 1 and 2 modulo 3. This proves nondivisibility for the whole allowed palette, ruling out every odd valuation there.

## Growing order allowance

The same three cells work with 6 replaced by any integer h >= 1. For each s in {3,11,27}, let R_s be the integer resultant of X^h-1 and (s-X)^h-1. It is nonzero because complex h-th roots of unity cannot sum to s >= 3. Take L_h to be the least common multiple of 2h and all p-1 for inert primes p other than 3 dividing the product of the three resultants. Use C=2L_h+1 and D=L_h+2.

A prime with ord_p(3) dividing hC and ord_p(5) dividing hD that hits one of the three cells must divide the corresponding resultant. At every such inert prime other than 3, Fermat's theorem then gives x+y=28. The phase differences 25,17,1 have no inert factor. The same mod-3 check still holds. Orders and primes may both vary with h. In particular, taking h divisible by every integer through k allows both root orders ord_p(3^C) and ord_p(5^D) to be chosen independently up to k at each prime.

There is an elementary bound on the size of these selected targets. Each resultant is a product of h^2 complex differences s-x-y over h-th roots of unity and has absolute value at most (s+2)^(h^2). Consequently L_h <= 2h(5·13·29)^(h^2), since the product of the distinct p-1 values is at most the absolute product of the resultants. Thus log log n = O(h^2). Also L_h >= 2h, so the targets tend to infinity. This bound concerns the family constructed to defeat the capped selector.

## Independent arithmetic check

A separate elimination used the three integer resultants of X^6-1 and (s-X)^6-1 for s=3,11,27. Factoring their absolute values gave the same union of inert candidates other than 3. None of the candidates divides the three phase differences. The root-ratio argument above does not depend on the resultant calculation.

An unrestricted cover of any of these targets must supply an order-cap violation at each of the three cells, or fail there. The theorem permits the eligible palette to vary with C,D and makes no estimate on the least CRT representative for unrestricted primes. It leaves the norm status of the three residuals open.
