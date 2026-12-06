# Independent index delta for the #768 to #774 factor completion

The previous two #367 seed results are recorded in DEPENDENCIES.json without a replay. The new check uses only the native marked-triple interface. It retains the original H,h1,h2 of [#736](https://github.com/Samsen879/a303656/blob/635ab49b1fdce9f64a2020a4ecaa85c707af7906/analysis/native-effective-tangent-map-marked-rational-gram/README.md), the actual near-H geometry of [#768](https://github.com/Samsen879/a303656/blob/6ba2498138db49cef716b33bf6accd800d060edc/analysis/r12-marked-two-early-norms-ordinary-height/README.md), and the signed factor completion in [#774](https://github.com/Samsen879/a303656/blob/cc422d7177ff28206aba16b8946c4e8ad3fbbfa3/analysis/r12-marked-primitive-triple-factor-window/README.md).

## Exact edge and countercontrol

Put d²=delta1=(H−h1)/G and T=(h1−h2)/G as in #768. Use the old phase of L,Y that gives the unit 262 modulo 529 for the normalized third remainder. Enlarge the common period to B=236531289143232·47³. Require L=2 modulo 47³. Compare Y=4 and Y=1978 modulo 47³, with all preceding residues held fixed. Verify.py forms the CRT representatives independently, using the original exponents for all reductions. The point construction below chooses the same integer L for both cases.

The normalized early coordinates are (X,Y) and (X+1,L) with 2X=T−1−L²+Y². With n=h1+G(X²+Y²) this gives n−h2=G((X+1)²+L²), with actual integer square coordinates obtained by (a,b)↦(S(a+b),S(a−b)). The third remainder is n−H=Gm where m=X²+Y²−d². The replay checks all six original markers, both ordered early labels at every reserve prime, and m=262 modulo 529 for both points. The two literal values of Gm modulo 47³ are 103635 and 94987. The first is 43·47 modulo 47² and the second is 43·47² modulo 47³. They yield exact valuations one and two.

To verify the interface directly put s=L−Y and A=(T−1−s²)/2, so X=A−sY. If the #774 completion uses anchor coordinates (X+k,V), equality to the third remainder reduces to
```
(X+k)²+V² = m
    iff (Y+ks)²−V² = delta1 + k(T−1) + k² + k(k−1)s².
```
The right side is the signed product of Y+ks−V and Y+ks+V, of the same parity. Conversely a signed factor pair of the right side with the prescribed sum 2(Y+ks) recovers an integer V. Since 47 is inert and G is a unit at 47, valuation one excludes *every* integer square-sum for that exact n−H, and thus all such signed completions. The second point passes this parity check only. Neither point is claimed to be a near-height triple. The two new CRT lifts do not decide the original unrefined representatives or other primitive directions.

## Strict physical bounds on both constructed points

From the exact powers one has 3^K < GT < 3^(K+U) < 3^C and 5^C/2 < Gd² < 2·5^C. For the first bound, the two 5-exponents are U and U+W and 5^(U+W)<3^(K−1), using 2(U+W)<K−1. The second follows by retaining 5^C−5^U in H−h1 and bounding H above by 2·5^C. The finite comparisons in verify.py then give sqrt(T)>100B, d>1000B sqrt(T), and T>100d. For the last inequality use 6K>5C in the lower bound for T²/d².

Set L0=sqrt(T−1+2d) and take the unique L in the specified residue class with L0+B≤L<L0+2B. Set b=(L²+1−T)/2 and e=b−d. The preceding bounds give sqrt(T)≤L0<1.01 sqrt(T) and B sqrt(T)<e<3B sqrt(T)<d/4. The polynomial
```
m(Y)=(Y²/2−b)²+Y²−d²
```
is decreasing as a function of Y² through 4e, is positive at 2e, and negative at 4e. Its first positive root Y* has sqrt(2e)<Y*<sqrt(4e). In either CRT class take the largest nonnegative Y strictly below Y*. This exists because Y*>B and gives 0<Y*−Y≤B. In particular Y<L and s is positive even. Bounding the derivative in Y² by b in absolute value gives
```
0 < m(Y) < 2b Y* B < 10 d B^(3/2) T^(1/4) < d².
```
The final inequality follows from d⁴/(B⁶T)>(25/3)^C/(4GB⁶)>10⁴, checked by the short-power guard. Thus the exact integer points satisfy H<n<2H. Neither radical is approximated or materialized in the replay. The modular arithmetic is exact at the stated radical-defined representatives because each residue check uses the full CRT conditions and the required extra bit for halving.

## Replay

`python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. The optional three filename arguments check the Git blobs in dependency order (#736, #768, #774). The standard replay has no external input.
