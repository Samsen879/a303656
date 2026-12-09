# CORE-X88 · A translated chain, two closed nonaxis rows, and a lift obstruction

Scope: intermediate result for A303656. Source for the original chain: supplied CORE_P38_RESEARCH_REPORT.md, section on the uniform odd axis. Integration reference: 9ac8dbc45a6cbd78d17d94addbd9584a1a9d4296.

## Original height argument

Start with p_0=3. From (5^q−1)/4 with q=p_(i−1), choose an inert prime p_i occurring to an odd valuation e_i. The geometric sum is 3 mod 4 and is 1 mod q by Fermat. Any prime so chosen has order q for 5: its order divides q, and order one would force it to divide 4. Hence p_i≥2q+1 and v_(p_i)(5^q−1)=e_i.

Put D_j=∏_(i=0)^j p_i and M_j=72∏_(i=1)^j p_i^(e_i+1). For the last predecessor q=p_(j−1), the sum of the predecessors is <2q. Since e_i+1≤2e_i and p_i^e_i<5^(p_(i−1)), we have M_j<5^(4q+3)<5^(D_j−1), using D_j≥3p_j≥6q+3.

The least CRT target T_j with T_j≡0 mod 72 and T_j≡2 mod p_i^(e_i+1) satisfies 0<T_j<M_j. For legal odd d, if 3∤d then 5^d is 2 or 5 mod 9, giving v_3(T_j−1−5^d)=1. Otherwise take the first missing prime p_i in the divisibility chain of d, which exists since d<D_j. Then p_(i−1)|d and p_i∤d, so odd LTE and the CRT digit give exact valuation e_i. Zero is impossible mod 8. For even d the residual is 6 mod 8 and hence cannot be a sum of two squares.

## Moving row at every depth

For every j≥1 and x≥1 set N=9^x+T_j−1. The local target for c=2x is N−9^x=T_j−1, so the same bound and valuations apply to its entire physical row. In particular N≡8 mod 9 and N≡0 mod 8. For any other even c≥2 and odd d with 3∤d, the seed also gives exact valuation one, since 9|3^c. The original fixed-axis requirement T_j≡0 mod 72 is imposed on the translated target T_j, not on N.

## Two full nonaxis rows and the first interior norm

At depth one use p_1=31, e_1=1, T_1=44208 and x=16. Then N=1853020188896048. The same palette {3,31} covers the full odd part of both nonaxis rows c=2 and c=32; their even parts are 6 mod 8. Odd legal d on c=2 run from 1 through 21. The only ones divisible by 3 are 3, 9, 15, 21, whose residual residues modulo 961 are respectively 775, 527, 279, 31. Each gives exact valuation one at 31; the others have exact valuation one at 3. On c=32 the odd legal d are 1, 3, 5, with witnesses 3, 31, 3. Zero is excluded mod 8.

In increasing even positive c and then increasing odd d, the first palette escape is (4,3). It is an actual norm:
N = 41594721² + 11085999² + 3⁴ + 5³.
Indeed c=2 is fully covered and (4,1) has v_3=1.

## A uniform obstruction at depth one

Fix B=T_1−1=44207, x≥1000, N=9^x+B, and take the actual lower row y=x−15, c=2y. There is an odd d≤1116 on that row with both v_3 and v_31 exactly 2.

Since ord_31(9)=15 and B≡1 mod 961, K=N−9^y is 1 mod 31. The powers (5³)^k run over all 31 residues congruent to 1 modulo 31 in the units modulo 961, because 5³=1+4·31. Thus there is a unique class of d modulo 186 with d odd, 3|d and 5^d≡K mod 961. Take its representative d_0 between 1 and 186. Since K≡8 mod 9, all of d_0, d_0+186 and d_0+372 give 3²|K−5^d. The powers of 5 at these three exponents are distinct modulo 27 because 5^186 has order three there. At least two of the three exponents give v_3=2. Choose one such d. Adding 558 preserves its congruences modulo 961 and 27. LTE gives v_31(5^558−1)=2, so at most one of d and d+558 gives divisibility by 31³. The other has both exact valuations two.

Both choices are strictly legal: K>9^x/2≥9^1000/2>5^1116, using 9^5>5^6. Hence the unchanged depth-one palette fails on a genuine lower nonaxis row for every x≥1000. The argument certifies palette escape only. It does not settle whether its selected residual has another inert divisor, and gives no obstruction covering arbitrary tower depth or additional prime digits.
