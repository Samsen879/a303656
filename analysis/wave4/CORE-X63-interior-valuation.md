# CORE-X63 — Growing interior column obstruction inside #3890

Keep the corner and all offset conditions of #3890. Thus c is even, d is odd, T=3^c, P=5^d, 9/25<P/T<23/50, and n=T+P+r with 0<r<=P/4. The four conditions are r=3 mod 4, r=3 mod 9, r+4P/5=7 mod 49, and r+T-3=11 mod 121.

Put b=d-4, and let L be the largest odd integer at most c/2. For sufficiently large corners, impose
```
n = 5^b + 2*3^L (mod 3^(L+1)).
```
The new condition agrees modulo 9 because 5^(d-4)=7P mod 9, P=2 mod 3, and T=0 mod 9. It replaces only the mod-9 condition. The offsets form a single residue class modulo 4*49*121*3^(L+1). The number in the prescribed moving interval is P/(4*4*49*121*3^(L+1))+O(1), of order 3^(c/2). The corner sequence is the infinite one of #3890. The physical menu still consists of 0<=i<=c and 0<=j<=d, since 3T and 5P exceed n. All residuals are at least r>0. The discarded endpoint r=0 would have a zero residual at (c,d). Both axes fail as in #3890.

## Exact odd-depth restriction

Write A=n-5^j and R=A-3^i. Every even i is excluded by R=3 mod 4. If v=v_3(A) is odd, then for every odd i distinct from v one has v_3(R)=min(i,v), which is odd. If i=v and A/3^v=2 mod 3, then v_3(R)=v, so the whole column fails. If i=v and A/3^v=1 mod 3, that row is the sole possible candidate in the column.

For j=b, the imposed congruence gives v=L and A/3^L=2 mod 3, so the whole column fails.

For any other legal odd j, write h=(j-b)/2 and t=v_3(h). Once c is large, 1+t<L throughout the physical menu because d=O(c). The identity 25=1+24 gives
```
(25^h-1)/3^(1+t) = 2*(h/3^t) (mod 3).
```
Cubing a unit 1+3^s u with s>=1 increases its difference valuation by one and retains its leading unit modulo 3. Raising it to an exponent prime to 3 multiplies the leading unit by that exponent. These statements apply to negative h by inversion in the 3-adic units. Subtracting 5^j from n, and using 5^b=2 mod 3, now gives
```
v_3(A) = 1+t,
A/3^(1+t) = 2*(h/3^t) (mod 3).
```
Hence when t is even, h/3^t=1 mod 3 blocks the entire column, and h/3^t=2 mod 3 pins any representation to i=1+t. When t is odd, i<1+t is blocked among odd i and i>1+t has even v_3(R). The latter rows still require the other inert primes to be checked.

In particular, for every even s>=0 with 4*3^s<b, the interior column j=b-4*3^s fails for every legal i, while j=b-2*3^s permits only i=s+1. The set of such depths grows without bound. Stronger than a change in the residual cutoff, this gives a necessary exponent choice in each of a growing sequence of specified physical columns, with exact valuations across the entire 3-axis range. The constraint holds for every offset in the refined progression at each sufficiently large corner. Columns with even j and the possible cancellation rows remain open, so there is no conclusion about the whole menu.

Exact checks enumerated the entire 3-exponent range in every interior odd column at the first and last refined offsets of (52,35) and (58,39), verifying the stated leading units and odd-valuation exclusions. The first offsets were 32508349150755351 and 604809884863265079. At (14,9) the refined progression had no offset in the interval.
