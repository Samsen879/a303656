# Exact joint 5- and 11-adic pruning for the bounded H91 scalar test

At each original frozen Z=Z_(E+St), write A=50Z²+9, F(R)=11R²+4AR−16 and R=2+8j. The original lattice and height are those in [#3164](https://github.com/Samsen879/a303656/pull/3164) and [#3168](https://github.com/Samsen879/a303656/pull/3168). This is a local elimination on R for each fixed Z, not a count of actual H91 witnesses.

Because Z=0 mod 11, A=9 mod 11. For any r and s the difference F(r)−F(s) is (r−s)(11(r+s)+4A), whose second factor is an 11-adic unit. Hence F is a bijection modulo every 11 power. It has a unique 11-adic root, 9 mod11 and 53 mod121 on the original frozen scope. A square at depth e has even valuation e and one of the five allowed unit digits; at each even e this gives exactly five classes modulo 11^(e+1). The resulting proportion is 11/24. The unique deeper class modulo 11^(L+1) bounds the finite remaining uncertainty at this prime.

The five-adic classifications and 127/150 acceptance are those of [#3171](https://github.com/Samsen879/a303656/pull/3171). The two tables are combined by actual CRT at the same Z, not by assuming independence across frozen targets: each accepted 5 class and 11 class pair is a disjoint residue class modulo the product. The joint acceptance proportion is 1397/3600 (61.1944% rejection).

For N consecutive j, use the least K,L≥0 with 5^(K+2)≥N and 11^(L+1)≥N. There are B5=5+4 floor(K/2) retained accepted 5 classes and B11=5(1+floor(L/2)) retained 11 classes. Each counted residue class differs from proportional expectation by less than one. The tails occupy at most two and one actual positions respectively, and have at most the same total expected mass. Therefore the joint count differs from 1397N/3600 by at most B5 B11+3, and the 11-alone count has error at most B11+1 from 11N/24. Direct counting of truncated CRT intersections returns a true integer bracket of width at most three.

The source demonstrates original t=0 and t=2 at R=442; the separate t=0 values R=1626 and R=2594 pass at 5 and have the same depth two at 11 but unit digits 2 and 4, respectively, hence opposite 11 verdicts. The original t=0 interval j=201 through 1700 has exactly 579 joint survivors, independently verified. Local survival does not certify an integer square; the tenth frozen witness is still open.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_joint_5_11_adic_pruning.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
