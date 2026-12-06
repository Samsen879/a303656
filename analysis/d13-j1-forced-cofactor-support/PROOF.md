# D13 forced-cofactor support and the high/low stock distinction

This is a separate certificate for the genuine reduced owner-31 stock M at receiver 1694572635. The original j=1, state-1 singleton (633313,17) retains its signed bounds and both original square conditions. The new unit product removes a complete two-prime-tail family from the forced cofactor lane. It also constrains the native singleton directly through its group order. The forced lane and the singleton remain open, with 44 open signed keys in the ledger.

## Stock test for the forced lane

The preceding certificate shows that 46 distinct primes in the native singleton would force a prime divisor q of M with

    192885108681950452625 <= q <= 513319897537374005681,
    q = 2196401 mod 4744224.

In this class q is 1 modulo 289. Put t=(q-1)/(17*5168). Then t is 25 modulo 54 and lies between 2195468820364579 and 5842741503566905. It is coprime to 6 and contains at most two prime occurrences above B=350000. The earlier stock product excludes an entirely B-smooth t.

Let J be the exact bounded smooth exponent from the previous stock certificate and let A=2^(2584*J) modulo M. The new exponent G is the **squarefree** product of all primes in (350000,4194304]. It has 265,970 primes and 5,543,806 bits. Put V=A^G modulo M. Four contiguous exponent tiles evaluate

    product(1-V^j, 1 <= j <= 268435456)

with gcd 1 against the genuine M. Each tile is evaluated through two different geometric partitions with exact block seams. A separate fold verifies the full modular product and the omission of the last tile leaves the whole gcd null. No cofactor or singleton progression is traversed.

To see the implication, write t=s*a*b for two exceptional prime occurrences sorted a<=b, with s B-smooth. For a genuine stock prime q, Euler's criterion applies to 2 since q=1 modulo 8. Then (q-1)/2=2584*17*s*a*b. The actual height makes 17*s divide J. If a<=4194304 and b<=268435456, then a divides G and V^b=1 modulo q. The unit product forbids this complete case. Equality a=b is handled because G absorbs one occurrence and the outer exponent b supplies the other. Independently, the inherited product for A excludes the one-prime-tail case with tail at most 268435456.

The remaining forced-lane profiles are therefore as follows.

| Exceptional prime occurrences in t | Necessary conditions | Maximum B-smooth multiplier |
|---|---|---:|
| One | Tail greater than 268435456 | 21765908 |
| Two, larger tail at most 268435456 | Both tails greater than 4194304 | 332 |
| Two, larger tail above 268435456 | Smaller tail above 350000 | 62 |

The cofactor class t=25 mod 54 and the original closed endpoints continue to apply. The third family and the remaining portions of the first two families require further stock support evidence.

The projected prime 290232266016971801777 is a deliberate control in the actual cofactor lane. Its t is 11*3000017*100105483. Both exceptional primes are certified, and the product of the two exceptional primes is a certified divisor of the prime's predecessor large enough for Pocklington using base 2. The formal order of A at this prime is 3000017*100105483, above the previous cap; the formal order after multiplying the exponent by G is 100105483, inside the new product. The control also passes the older complementary trace gate. It has gcd 1 with M, as checked directly.

## What transfers to the final singleton

For any real owner-31 prime p write m=(p-1)/5168. The new stock product forces

    m/gcd(m,J*G) > 268435456.

Indeed V^(m/gcd(m,J*G))=1 modulo p by Euler's criterion. This direct constraint applies to the original singleton prime as well as to the forced cofactor. The original square equations fix p=188 modulo 289 in the native signed band. Combining this with its existing signed modulus gives p=4056881 modulo 4744224 and hence m=785 modulo 918, with exact endpoints

    [41830101683235255395,42729714805568551265].

There are at most three exceptional prime occurrences in m. If there are three and the largest exceeds 268435456, the smooth part is exactly 1 by the upper height. If the three are distinct and all at most 268435456, exactly one is at most 4194304. Height forces at least one under that threshold. If two were under it, the squarefree product G would absorb them both and the remaining order would be at most 268435456. The smooth part in this distinct three-tail case is at most 6; coprimality with 6 leaves 1 or 5. Repeated-prime cases are subject to the exact gcd inequality rather than the distinct-prime statement.

As a native control, the certified projected prime 219025005230123113870193 lies in this surviving three-tail profile. It passes both local square conditions at each tested precision 17^3, 19^2, 41^2 and 4297^2. Its actual stock gcd is 1 and N mod (E*p) is nonzero. The replay only evaluates the two exact signed squares after establishing the literal integer quotient k=N/(E*p).

## Why closure of the forced lane cannot close the singleton

With the native square residue, any final singleton prime has v17(p-1)=1. A forced cofactor has v17(q-1) at least 2. There is an exact algebraic separation as well. For a prime ell of M, the order of 3 is exactly 5168. If alpha^17=3 in an algebraic closure of the field modulo ell, Frobenius multiplies alpha by 3^((ell-1)/17). This multiplier has order 17 for the native low-depth class and is 1 for the forced high-depth class. Thus X^17-3 is irreducible in the first class and splits completely in the second.

In particular, for any integer polynomial f of degree less than 17 whose coefficients have no common prime factor with M, the stock gcd of its resultant with X^17-3 can only contain high-depth primes. The irreducible polynomial cannot share a root with nonzero f modulo a low-depth prime. The replay checks a linear norm control with the projected forced-lane prime, where a literal 17th root of 3 is available. The reduced stock gcd is 1; adjoining that projected prime as a control recovers only that prime, even if the removed raw low-depth factor 149873 is also included in the control.

There is genuine low-depth support in the reduced stock: every prime factor is 1 modulo 17, while M=222 modulo 289. If every unselected prime occurrence were high-depth, the number of selected native factors could be 12, 29 or 46 by the multiplicative residue identity 188^n=M modulo 289. A complete empty forced lane would only remove 46 from that conditional list and would not settle any individual native factor. No high-depth cofactor test determines the low-depth stock intersection needed for an exact signed solution.

## Replay

The existing owner-31 packing and capacity artifacts are pinned by bytes. The program reconstructs the original two anchors and checks the same literal singleton endpoints, owner stock and signed quotient chart. It reuses the geometric multiplication routines from the capacity bundle and runs only the new powered-stock fold. Python and GNU libgmp are required.

```sh
sha256sum -c SHA256SUMS
(ulimit -v 393216 && python3 -I -B replay.py /path/to/dependencies) | cmp receipt.json -
```
