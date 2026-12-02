# Pair geometry and product-coordinate certificate

## The four smaller-factor classes

Write (e=Fsxy), (x<y), (s=633313), with both primes in the
actual block-31 residual stock. The original height gives
```text
L_u=216177965498959797951158 <= xy <=
U_u=220827166115178276260234 .
```
The prime floor is (B=296728550909). Each block-31 prime (p)
has exact order (5168=16*323) for 3. It is (1 mod 323)
and (1 mod 16). Quadratic reciprocity gives
((3/p)=(p/3)). Since the 2-adic valuation of the order is 4,
the exact prime class mod 32 is (1) for (p=1 mod 3), and
(17) for (p=2 mod 3).

Here (xy=5 mod 9) and (xy=17 mod 32). In particular the
two primes are distinct. The possible unordered mod-9 pairs
are ({1,5},{2,7},{4,8}). The first would give a prime
(56849 mod 93024) with upper cap (floor(U_u/B)=
744205993790). This class is covered from its first point above
the floor through 373968869086193 by the inherited unit cover.
The other two unordered pairs give these four orientations.

| Smaller residue mod 93024 | Smaller first | Smaller upper bound | Larger mod 9 |
|---:|---:|---:|---:|
| 25841 | 296728632209 | 469922510755 | 7 |
| 31009 | 296728637377 | 469922510755 | 8 |
| 62017 | 296728575361 | 469922510755 | 2 |
| 87857 | 296728601201 | 469922510755 | 4 |

For each row, the upper bound is the minimum of
(floor(sqrt(U_u))) and (floor(U_u/y_0)),
where (y_0) is the first cofactor in the required class at
least (B). Each row has exactly 1,861,820 addresses.
For any (x) in the cover, its possible larger factor lies in
```text
[max(x+1,y_0,ceil(L_u/x)),
           floor(U_u/x)].
```
If (a) denotes the literal first product in the signed AP below,
the cofactor must be (a x^{-1} mod D). This inverse exists
because (x) is odd, (1 mod 323), and a unit mod 3.
The cofactor interval has width at most 15,668,194,388,
smaller than (D=12013134522912). Thus its first congruent
integer is the unique possible cofactor. This gives a reversible
first-lift test and fixes the exact endpoints for the small controls.

## Project the product before testing stock

Every valid pair product (u=xy) has (u=1 mod 323) and
satisfies the original signed classes lifted to (3^{19}) and
mod 32 in the exact height. Thus
```text
 u=a+D*i, a=216177965505216053930993,
 D=12013134522912,0 <= i <387009786.
```
The original necessary local square gates depend on the product
through (e=Fsu). This is why the sparse CRT construction
published in #3024 gives a sound product cover for the pair as
well. The connector between the four-class cover and this AP
uses only the two prime orders, genuine sign, and original
height. It places every true pair in the product cover even if
several geometric factorizations of a projected composite
would be possible. For actual primes the ordered factorization
of a product is unique.

The two wheel moduli are 34,757,393 and 6,900,259, with 73,728
and 52,800 rows. A left residue (r) permits (i=r+mt)
for a short inclusive interval of (t). Inverse-scaling the
other wheel reduces its restriction to a cyclic interval in a
sorted table. Both wheel orientations give the same 6,343
indices, and the 7 and 13 gates leave 5,042. The old 11/41
gates are already included in the wheels. The code uses no
candidate iteration over either the original (i) interval
or the 7,447,280 smaller-factor addresses.

If the two distinct primes really divide the stock (D_{31}),
then (u=xy divides D_31). The precise test is the remainder of
(D_{31}) divided by the whole product (u). A partial gcd
would be insufficient. The replay makes both checks on all 5,042
products and obtains no nonunit at all. The primitive evidence
is the set of stock tests. It does not rely on the older singleton
verdict. The test stream agrees with its published digest.

The input replay reconstructs the exact original (N) from
its cyclotomic formula and binds its digest. It checks
(D_31 divides N/(Fs)). A genuine stock divisor would therefore
enter the literal (k=N/e), the original signed height and
both exact conditions
```text
 L^2=sigma-(gk-13He)^2,qM^2=L^2+52A .
```
The zero stock intersection excludes this branch before
these square tests would be needed. The prior signed map has
only the singleton and this pair for this key, so their
separate exclusions exhaust it.

## Bounded controls

The first and last 256 addresses of each smaller class give
exactly 2,048 modular-inverse probes. The only geometric pair
there is at index 242 in class 25841:
```text
(x,y)=(296751144017, 731626473121).
```
It satisfies the exact signed product address and original
height. It fails gates 23, 31, 37, 41, 61, 79 and 89, has
stock gcd 1, and yields a nonzero original (N/e) remainder.
The other probed smaller addresses have no cofactor in their
exact window. This is a bounded geometry control with an
arithmetic rejection.
