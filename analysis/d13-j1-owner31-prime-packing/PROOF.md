# D13 owner-31 prime floors and complement packing

This certificate treats the genuine fixed-U receiver 1694572635, j=1, state-1 singleton bands of (443713,17) and (633313,17). It adds a stock-wide least-prime distribution and exact residue constraints on the stock left over at high occupancy. The signed bands remain open, the ledger records 44 open keys, and the predecessor capacity certificate remains intact.

## One stock product gives four least-prime bounds

Let M be the authenticated reduced owner-31 stock and let p be any prime divisor of M. Its order for 3 is 5168. Write p-1=5168*m and d=gcd(m,54). The order and quadratic reciprocity give

    p = 1 mod 32  iff  3 is a square modulo p  iff  p = 1 mod 3.

Thus the CRT classes modulo D=279072=54*5168 form a group of 18 residues. The nonsplit primes have m=5 mod 6 and d=1. The split primes have depths d=6,18,54 in classes determined by p modulo 27. Here split and nonsplit refer to Q(sqrt(3)).

Take A=2^(2584*J) modulo M from the pinned capacity receipt. J contains only primes other than 2 and 3 and contains the factor 17. For any s dividing both J and m, Euler's criterion for 2 gives A^(m/s)=1 modulo p, since p=1 modulo 16 and 2584*m=(p-1)/2. Since d is coprime to J, ds divides m. Therefore

    (A^54)^(m/(d*s)) = 1 mod p.

The new stock calculation proves that the product of 1-(A^54)^h for 1<=h<=2^28 has gcd 1 with M. Consequently m/(d*s)>2^28. The following integral lower bounds apply before rounding to the individual CRT class.

| d | Number of classes | All primes of this type | If p=1 modulo 289 |
|---:|---:|---:|---:|
| 1 | 9 | 1,387,274,436,610 | 23,583,665,422,338 |
| 6 | 6 | 8,323,646,619,650 | 141,501,992,534,018 |
| 18 | 2 | 24,970,939,858,946 | 424,505,977,602,050 |
| 54 | 1 | 74,912,819,576,834 | 1,273,517,932,806,146 |

The last column takes s=17, since the owner order already contributes exactly one factor of 17 to 5168. The proof in fact works for any shared smooth divisor s of m and J. The table applies to all prime factors of this stock, regardless of size. It also applies to repeated prime factors.

Four disjoint exponent tiles cover [1,2^28]. The two block partitions give the same product on each tile and check direct seams. Their modular fold is a unit. Omitting the last tile leaves a gap of 67,108,864 exponents and null whole gcd. The removed prime 149873 has the exact primitive order, is annihilated by the power in the unreduced stock, and is coprime to M. It independently distinguishes primitive order from membership in the reduced stock.

## Packing the actual stock complement

From the two native bands choose a and b distinct stock primes respectively. Their product P divides M, and the complement Q=M/P lies between

    ceil(M/(U1^a U2^b))  and  floor(M/(L1^a L2^b)).

The original signed residues force Q=M*r1^(-a)*r2^(-b) modulo D. For a multiset of depths and this product residue, the exact minimum in the independent floor projection is a short dynamic program. A state holds the minimum product for a partial depth multiset and a residue. Adding depth d multiplies by the first possible address of a class of depth d, and updates the product residue. The recurrence tries all the classes of that depth. Its minimum gives a necessary lower bound for actual factors without assuming that the factors are distinct.

For 45 distinct primes in (443713,17), Q is in the closed interval

    [4743729900820071349500468417233917470,
     12358571601363166697348890651170051002]

and Q=155041 modulo D. A three-factor complement requires at least

    16019110825002957740701479551094797953,

already above the upper endpoint. Four factors exceed it by the uniform floor alone. Thus Q is a single split prime in class 155041 or is a pair in one of the ten recorded class combinations. A pair has both factors split or both nonsplit. Two classes permit a repeated prime. In a pair the larger factor is at least the ceiling of the square root of the lower endpoint. Its upper bound is the upper endpoint divided by the class floor for its companion. The exact per-class bounds are in the receipt.

At 44 primes in the first band the complement has at most four prime factors counted with multiplicity. Across all 46 allocations of 45 distinct primes between the two bands, the complement has at most three factors. If there are three, all are split or exactly two are nonsplit. The signed residue and depth recurrence is replayed for every allocation, with a digest of the complete table.

The same floor gives at most 90 prime factors of M counted with multiplicity. In the extremal 90-factor case it forces 89 nonsplit primes and precisely one split prime of depth 6 or 18. In that case every factor has v17(p-1)=1. These are conditional distribution constraints on the genuine stock.

A projected complement pair of two certified primes passes the floor and class tests for the first band's 45-factor case and has stock gcd 1. The two primes have explicit Pocklington certificates. A concrete stock input sufficient to rule out 45 occupancy is any two known outside-band prime occurrences whose product is below the displayed lower endpoint. Alternatively one outside-band stock factor above the upper endpoint suffices. The new residue tables specify the full single-prime and pair cases that would need to be checked.

## The other band's literal square constraints

For the original denominator E=F*633313 and Q0=N/E, clear the unit p^2 in the two signed radicands using the polynomials

    C_j*p^2 - (g*Q0-13*H*E*p^2)^2,   C_j in {C,C+52*A}.

For the native p=1 modulo 17, evaluating the two square conditions modulo 289 leaves precisely p=188 modulo 289. At 4913 there are eight admissible nonroot cylinders with digits 0,2,3,5,6,8,12,13 above that class, in addition to the root child. In each nonroot cylinder the lower polynomial has valuation two with square unit, and the upper polynomial is a square unit. These conditions persist at every higher precision.

The sums of two of these eight digits fill all of F17. Multiplication above the common class 188 modulo 289 uses exactly this additive digit law. Two factors therefore fill all third digits of the product image. A lift of one factor then gives every higher digit, since the cylinders contain all lifts and the other factors are units. For any two or more such factors, the exact 17-adic product projection is the single class 188^n modulo 289, with no further fixed digit. This is a local projection theorem and imposes no primality or stock ownership.

For 46 occupied primes in (633313,17), the only remaining stock factor is a prime q with

    192885108681950452625 <= q <= 513319897537374005681,
    q = 2196401 modulo 4744224.

In particular q=1 modulo 289. Its normalized cofactor (q-1)/(17*5168) has residue 25 modulo 54 and lies in

    [2195468820364579,5842741503566905].

It must contain one or two prime occurrences above 350000. With one such prime its order factor exceeds 2^28, so the smooth part is at most 21765908. With two occurrences the smooth part is at most 47695. The original stock-order products and this narrow class of possible prime-factor shapes give an exact remaining source for the 46-factor edge. The primary singleton still requires genuine prime factors in its original signed band or an empty stock-intersection certificate. Any genuine in-band factor retains k=N/e and both original square equations.

## Replay

The only new long arithmetic is the four order-product tiles. The earlier capacity and geometry are imported by byte pin, and the two original seven-row anchors are replayed. The new source does not call the older capacity runner. Use Python with GNU libgmp and the existing pinned dependency directory.

```sh
sha256sum -c SHA256SUMS
(ulimit -v 393216 && python3 -I -B replay.py /path/to/dependencies) | cmp receipt.json -
```
