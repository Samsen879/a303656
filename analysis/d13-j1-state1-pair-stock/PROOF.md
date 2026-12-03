# Original D13 state-1 pair exclusions

For fixed receiver 1694572635 and original j=1, all remaining two-prime allocations at state 1 of (443713,17) are excluded. The same stock coverage, plus two small follow-up intervals, excludes the two-prime allocation at state 1 of (633313,17). Each key still has its original owner-31 singleton. The j=1 ledger retains 44 open signed keys. This scope uses the literal positive-R, negative-L, high-t, low-s qp3 chart.

The replay authenticates the preceding 16 state exclusions for (443713,17) and the earlier two (31,35)/(35,31) arms of state 1. It recovers both original seven-row anchors, their original Gaussian norms and signed difference, both heads, ordinary height, all 49 exact valuations and all 42 inert conditions. No predecessor progression product or order traversal is rerun.

## Factor projection

Let E=F*s, e=E*u and N=E*Q. The original prime floor B and F*B^3>EU permit at most two primes in u. The pinned source gives all live owner allocations in the original band and keeps the original e and quotient cuts. If there are two factors, write p<q. Their classes a,b modulo D=279072 are distinct because the product is 17 modulo 32 and both factors are 1 or 17 modulo 32. This also excludes p=q.

Each stock prime of owner o has exact order t(o) with v2(t(o))=4. Hence it is 1 modulo t(o) and its residue is 1 modulo 32 precisely when it is 1 modulo 3. For the latter, the order condition decides whether 3 is a square modulo the prime, and quadratic reciprocity gives the equivalent ternary condition. Both CRT joins require a*b=u modulo D, with u in its literal signed progression.

For a class pair let p0 and q0 denote the first possible factors after all applicable stock exclusions. Write delta=(b-a) mod D in {1,...,D-1}. Every pair must have q>=q0 and q>=p+delta. Since pq<=U, the smaller factor is at most

    min(floor(U/q0), floor((sqrt(delta^2+4U)-delta)/2)).

Round this down in class a. At the first and last surviving smaller address, the checker constructs the least q in class b at least max(q0,p+1,ceil(L/p)) and verifies the original closed endpoints. The next smaller-factor address past the cap fails. Any class with p0 above the cap is excluded. In particular, increasing a certified large-factor floor limits the opposite small factor without testing that large factor in the second key.

All mixed pairs still listed for (443713,17) are empty after inherited order bounds. Its four remaining ordered class pairs have their smaller factors in the four new intervals below. Previous numeric stock tiles and order ranges are authenticated by their exact byte pins, owner, modulus, endpoints and unit receipts. Addresses from those prefixes are skipped.

| Key | Smaller class | Larger class | First new address | Last new address | New terms |
|---|---:|---:|---:|---:|---:|
| (443713,17) | 31009 | 211889 | 408005527585 | 561415312993 | 549715 |
| (443713,17) | 118865 | 217057 | 383386999889 | 561415400849 | 637931 |
| (443713,17) | 211889 | 31009 | 383387092913 | 561415214801 | 637930 |
| (443713,17) | 217057 | 118865 | 408005713633 | 561415219969 | 549714 |
| (633313,17) | 155041 | 118865 | 383387036065 | 393339859873 | 35665 |
| (633313,17) | 248065 | 211889 | 383386850017 | 393339952897 | 35666 |

After the first four unit products, classes 118865 and 211889 cannot be the smaller factor of the second key, whose smaller factor is below 470 billion. As larger factors they have new lower bounds above 561 billion, cutting their partners through floor(U/q0) to the two last intervals. The second key's raw remaining smaller-factor plan drops from 1,240,334 new addresses to 71,331. Both keys retain their singleton rows.

## Independent stock tests

The six new intervals lie below 2B. A composite address there is coprime to the reduced stock because any factor from the stock would be at least B. An exact progression-index sieve marks multiples of all primes through the integer square root of the largest address. None of the 306,586 prime terms in the six intervals passes the required half-power read. A second calculation independently folds the products of all terms in eleven reverse residue lanes and takes the gcd with the genuine reduced 3,635-bit stock. Both calculations give unit gcd on each interval. If any genuine stock nonunit were found, this exclusion would stop. In a claimed solution the remaining mandatory tests use the literal quotient k=N/e and both original signed square equations.

Dropping the final term of class 31009 reopens precisely the original ordered class at smaller factor 561415312993. The physical class contains its companion 561415493873. This pair has nonzero literal N mod e. The omitted interval does not receive a complete stock-cover conclusion.

## Remaining singleton

For (443713,17) the only remaining allocation is an owner-31 prime in the inclusive band [308551509340593416540081,315187328417021587407185], of class 273905 modulo 279072. Both signed radicands are automatically square units at every depth over 17 and 19, since they give (8,16) and (1,1) respectively at the first digit. The joint conditions at 41 and 4297 leave exactly 5,819,796,695,262,494 projected addresses, counted via the 43,120 permitted CRT classes and the exact shortened tail. The stock magnitude permits at most 46 distinct prime divisors in the band, whether they satisfy any local square test or not. Locating or ruling out these divisors remains unresolved.

The literal prime 308551509340593429377393 belongs to this original signed singleton band and passes the two local square tests at each fingerprint precision. The replay proves primality by Pocklington with certified factors 190499003 and 9939733 of p-1. The prime fails the owner-31 half-power, has stock gcd 1, and has nonzero original N mod e. It is a projected control, with no claim of an actual integer-square lift.

## Offline replay

Pass the original dependency directory containing the named paths in the source pins. It holds the existing #3021 input overlay, #3158 phase source, #3285 floor proof, #3038 anchor reader and the named predecessor receipts. All remaining arithmetic uses Python 3.11 or later and its standard library.

```sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py /path/to/dependencies | cmp receipt.json -
```
