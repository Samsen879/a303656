# Exact tame/lift obstruction to independence for two frozen H91 rows

On the original frozen orbit, take two ordinary inert prime rows with distinct odd primes p<q, tame periods d_p,d_q, and a nonzero first-depth lifting slope at every base root. Let g=gcd(d_p,d_q), s=v_p(d_q). The large-prime coordinate is free because q cannot divide d_p, whereas the smaller prime reads the s digits fixed by the compatible upper base root. Compare those digits with the lower Hensel center. A first mismatch at digit j<s determines the exact valuation 1+j. If all s digits agree, the conditional odd-depth probability is p/(p+1) when s is even, and 1/(p+1) when s is odd. A finite cap retains only the permitted terms of the same geometric progression.

Each compatible tame pair has mass g/(d_p d_q). Multiply its conditional lower probability by the upper row's free odd-depth weight q/(q+1) or its exact finite analogue and sum. Shared tame periods need not imply overlap: the two actual rows p=3547 and q=13003 share 197 but have disjoint base roots. The actual 1523 and 3547 rows have coprime tame periods and factor exactly. The actual 10079/161263 pair reads one lower lift digit; all four compatible pairs force valuation one below, yielding true overlap above the product.

If s>0 and p does not divide the product mn of the two root counts, the finite-cap rows cannot be independent: at odd cap k the lower marginal has exact p-denominator p^k from its highest shell; conditioning fixes s low digits and leaves denominator at p at most p^max(k−s,0). The compatible-pair averaging denominators are p-units. For all depths, if A compatible pairs first disagree at an even digit and C pairs match through s, independence is equivalent to g[(p+1)A+(p for even s, or 1 for odd s)C]=pmn. When T<p for the total compatible-pair count, odd positive s is impossible by reducing modulo p; even s requires A=0 and gC=mn. In particular s=0 requires gT=mn. No conclusion about an arbitrary collection of primes or any new norm witness follows.

See the source and exact native controls for the ordinary lifting assumptions. Root independent brute-force CRT also exercises all three possibilities s=0,1,2 on small arithmetic lattices; those are synthetic checks, not extra frozen prime rows. Both primitive positive/negative control classes and the original literal 9/47/e=73 reads remain reproduced.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_two_row_overlap_digits.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
