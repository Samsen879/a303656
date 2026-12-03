# Fixed-U D13 qp3 at j=8 and (s, phi)=(55777,1)

The certificate uses receiver 1694572635, frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d, and the original
positive-R, negative-L, high-t branch. It bounds all remaining
numerical factor pairs for this one signed key by 111,463,108.
The signed key remains open. The bound requires no traversal of
factor addresses.

## Original domain and surviving ownership

The original denominator is E=2465748095776648186005185390881249.
For e=E*u, the original inclusive signed quotient bounds are

    2454565786328463820568365 <= u <= 2507354555711169472599774.

In this window, the archived factor floor B=296728550909 satisfies
F*B^3>EU, where [EL,EU] is the original inclusive e interval. The
residual u has one or two prime factors with multiplicity. The
112 original signed bands admit exactly four unordered allocations
and omit all singletons and repeated blocks. Distinct blocks have
coprime stocks, so the two physical factors are strictly ordered p<q.

| Unordered blocks | Status of the physical directions |
| --- | --- |
| (29,30), (30,32) | Both directions covered on every band by the existing block-30 certificate |
| (29,33), (32,33) | Both directions covered on 56 bands by the existing block-33 certificate; both remain on the other 56 |

The live 56 bands are the Cartesian product of u mod 17 in
{7,8,9,10} and u mod 19 in {2,3,4,6,7,8,9,10,11,12,13,15,16,17}.
The original ledger has 4,429,408,447,586 projected u addresses and
the live bands have 2,214,704,223,792. Each band keeps its own
inclusive first and last u in the receipt. The phase is
u=2394525889 mod P, where P=32*3^17, and each band has step 323*P.

## Two numerical factor classes

Let X be assigned to stock 29 or 32, and Y to stock 33.
The archived orders of 3 are 2448, 7344 and 8208. They each
have 2-adic valuation 4 and are multiples of 9. An odd prime
r of any of these orders is 1 mod 12, so 3 is a quadratic
residue at r and twice the order divides r-1. Hence all
slots are 1 mod 32. Stock 33 also has Y=1 mod 27. The
phase gives X*Y=1 mod 27, forcing X=1 mod 27 in stock 29
as well. The resulting common numerical classes are

    X = 1 mod 14688, X = u mod 19,
    Y = 1 mod 16416, Y = u mod 17.

Both classes have step 279072. The residue equations follow
because X=1 mod 17 and Y=1 mod 19 by their orders. The
congruence compression combines numerical classes for stocks 29
and 32. A later stock test must still use the actual assigned stock.

When one slot is fixed, the product residue modulo P gives a
single partner class modulo P. The order constraint then gives
a single numerical partner progression of step 19*P for Y or
17*P for X. Variation of the band does not change this partner
progression. Each band still applies its own endpoint and residue
to any proposed pair.

## Integer capacity certificate

For each fixed factor lane of step 279072, take C and D to be
the minimum first and maximum last product across its compatible
bands. Let delta be the least positive distance q-p modulo
279072 among its compatible lane pairs. Let p0 be the smallest
allowed smaller factor after applying the prime floor.

For a fixed larger q, necessary bounds are q*(q-delta)>=C
and q<=floor(D/p0). The possible smaller factor interval has
width at most (D-C)/q. Each lane is certified to have this width
strictly below the smaller partner period, so each q contributes
at most one p across all of its compatible bands.

The sharper bound fixes the smaller p and uses the larger partner
period h. If at least k+1 partners survive, the highest and lowest
differ by at least k*h. Therefore

    p*k*h <= D-C,
    p*(p+delta+k*h) <= D.

For k=0 the first condition is automatic. For k>=1 the first
condition gives p<=floor((D-C)/(k*h)). The second gives
p<=floor((sqrt((delta+k*h)^2+4*D)-(delta+k*h))/2), evaluated
by integer square root. Count the exact AP prefix satisfying the
bounds for each k and sum those counts. Summation stops at
floor((D-C)/(p0*h)), with k at most 2 in this certificate.
The second checker uses monotone integer bisection on lane indices.

| Smaller slot | Larger slot | Larger-column bound | Weighted smaller-slot bound |
| --- | --- | ---: | ---: |
| 29 or 32 | 33 | 98,659,680 | 85,370,869 |
| 33 | 29 or 32 | 345,308,840 | 26,092,239 |
| Total | | 443,968,520 | 111,463,108 |

The bound allows possible extra numerical pairs because the
envelope uses the union of compatible bands. A subsequent exact
test retains the actual band, the physical roles, and e=E*p*q.
It must check e divides N, then compute the literal k=N/e and
T=g*k-13*H*e. The original two square equations are
L^2=sigma-T^2 and M^2=sigma+52*A-T^2. The original signed
branch and height still apply.

## Exact controls

Both ordered geometries have a projected integer pair at the
original height and signed phase. The pairs (p,q) are
(296728694497,8324928163873) in state 7 and
(296728589953,8318259049825) in state 143. Their assigned
stock gcds are both 1 and both literal N mod e remainders are
nonzero. Each larger factor falls below the old (1,17)
block-31 post-cover floor 373968869179217. Using that floor here
would therefore reject admissible numerical geometry for stock 33
or 29. Block 31 occurs in none of the current allocations.
The native open-window nondivisor from the predecessor is also
checked with its original remainder. No control reaches the
literal square tests.

## Portable replay

Use the native inputs itemized by
[#3021](https://github.com/Samsen879/a303656/pull/3021/files)
at afce35094cbf8d84491ebf1eda56d9ed6b516f84, with its replay
renamed to scope-replay.py. The checker uses the immutable cross-phase
table from [#2719](https://github.com/Samsen879/a303656/pull/2719)
at c42976d300689c1856d59dd350be30a519c54f29, and the inherited unit
stock products from [#3016](https://github.com/Samsen879/a303656/pull/3016)
at 1a43c693f52966548e453250017e3fd3d3be2db7. Supply
singleton-replay.py from [#3024](https://github.com/Samsen879/a303656/pull/3024)
and the native receiver replay from
[#3038](https://github.com/Samsen879/a303656/pull/3038). These
readers and each native archive input are byte-pinned.

Place the [published #3158 proof files](https://github.com/Samsen879/a303656/tree/40a449374cda7627e899ea4259c0c81f906e428b/analysis/d13-qp3-lower-phase-factor-transfer) in a directory named D13_qp3_lower_phase_transfer
alongside this package. Its two required files are replay.py
(SHA-256 43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280)
and receipt.json
(SHA-256 04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b).
The predecessor holds the canonical ordered orientation digest
and the native nondivisor. No archive is duplicated here.

Run with Python 3.11 or later from this directory.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py | cmp - receipt.json
python3 -B verify_cap.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
```
