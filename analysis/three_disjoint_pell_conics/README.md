# Three disjoint seven-positive H91 families



I extended #457's projection to three independent infinite integer families. They add offsets 4, 9, and 16 respectively to the common six \(0,5,17,18,26,29\). Each keeps all 47 required negatives and the exact \(2t+73\equiv4259\cdot4017\bmod4259^2\). They are pairwise disjoint. Each excludes \(t+1\) and \(t+8\), so it is also disjoint from both the nine-positive Pell-250 family and #457's Pell-75 family. [Projection method](https://github.com/Samsen879/a303656/pull/457) [Frozen nine positives](https://github.com/Samsen879/a303656/pull/213)

In every row set \(Y+W\sqrt d=(u+v\sqrt d)^{R+Mk}\), \(k\ge0\), and \(t=500Z^4+180Z^2\). The added coordinates are for \(t+s\).

| \(s\) | \(d\) | \((u,v)\) | \(Z\) | Integer coordinates |
| ---: | ---: | --- | --- | --- |
| 4 | 5 | (9,4) | \(W/5\) | \(10Z^2+4(1-Y)/5,\quad20Z^2+(8+2Y)/5\) |
| 9 | 3 | (2,1) | \(3W/10\) | \(10Z^2-(3+12Y)/5,\quad20Z^2+6(Y-1)/5\) |
| 16 | 5 | (9,4) | \(4W/5\) | \(10Z^2+(4+16Y)/5,\quad20Z^2+8(1-Y)/5\) |

Expansion using \(Y^2-dW^2=1\) gives the three identities. For \(Z=lW/h\) the powers at \(R\) and \(M\) are both \((1,0)\bmod20h\). Thus \(Z\) is a multiple of four, \(Y\equiv1\bmod5\), and the displayed coordinates are integral. The six common coordinates are the polynomial identities in #457. All targets are strictly increasing in \(k\).

### Compact replay for the CRT progressions

The odd-prime form order is \((2,73)\), then the listed extras as \((1,s)\), then \((1,s)\) for \(s=32,34,36,37,40,41,42\), then all \((2,s)\) with \(s=-31,-27,\ldots,89\) in ascending order except \(s=73\). The nine remaining required forms are \(t+s\) with \(s=24,27,28,30,31,38,39,43,44\). They are excluded by \(64\mid t\), since their odd parts after removing powers of two are 3 modulo 4. For each listed prime check primality, \(p\equiv3\bmod4\), \((u+v\sqrt d)^M=(1,0)\bmod p^2\), then evaluate the form at the power \(R\) mod \(p^2\) using \(Z=lW h^{-1}\). Check that the residue is a nonzero multiple of \(p\). The first row must be exactly \(4259\cdot4017\). The standalone replay checks every residue using two-by-two modular matrix powering.

**Offset 4.** Extras 1, 8.

```
R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
p = 4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7
```

**Offset 9.** Extras 1, 4, 8, 16.

```
R = 283147915208783913236400531474457588128529936953929269351488666390967079203052349500519187453370710935820
M = 1333445544318481793394803501714070948039347297585701716695079617165268756499115728774684803977458609694076000
p = 4259,79,83,107,23,67,431,179,139,263,59,3,347,479,43,19,3,11,7,3,47,131,23,503,467,3,283,227,3,311,491,251,587,367,3,547,383,3,7,79,31,823
```

**Offset 16.** Extras 1, 4, 8, 9.

```
R = 3772054762535005302096766658925657207587416184600576749080302816210960448420307386844249636181896558788354163034620308750
M = 16741633889830410078983676684251643189076727164479826444377326788360847817482780617302976202126504299270573742656239196886400
p = 4259,67,127,59,163,479,7,179,43,283,7,3,31,139,7,19,3,11,47,3,1019,619,1327,79,439,3,547,907,3,719,1399,1307,839,1319,3,7,491,3,11,1619,2383,7
```

The offset-9 family excludes 4 and 16. The offset-16 family excludes 4 and 9. That pairs each new family with a required positive of the other family, proving disjointness. As one consequence the union of these three and the Pell-75 family gives four disjoint seven-positive subfamilies, each covering a different offset beyond the common six. The certificates do not combine those shifts on the same integer.

### Exact rational-function completeness for each new conic on 0–44

Use #459's local specialization test to show that each of the three new conics admits exactly its stated seven uniform rational-function square norms in the range 0–44. For a panel triple \((p,a,T)\), set \(W=2a/(1-da^2)\), \(Z=lW/h\), and check \(t\equiv T\bmod p^2\). A shift \(s\) is excluded when \(p\mid T+s\) and \(p^2\nmid T+s\). Every row has unit denominator. An integer parameter congruent to \(a\bmod p^2\) can avoid any prescribed finite set of poles, so this tests arbitrary fixed rational-function formulas. The standalone script checks each panel. Individual extra integer values can still occur.

- Offset 4 panel `(3,0,0) (3,1,5) (7,1,19) (7,2,8) (7,0,0) (11,0,0) (23,6,130) (11,4,34) (19,0,0) (19,8,168) (23,3,79) (31,1,146)`
- Offset 9 panel `(3,0,0) (7,2,43) (7,0,0) (11,0,0) (11,4,67) (19,0,0) (19,4,281) (11,3,75) (23,3,217) (23,6,329) (31,0,0) (31,3,619) (31,4,85) (31,11,180) (47,6,1620) (139,20,19142)`
- Offset 16 panel `(3,0,0) (3,1,2) (7,3,43) (7,0,0) (11,0,0) (23,1,359) (23,2,113) (19,0,0) (19,1,186) (23,3,256) (23,5,360) (179,8037,4976)`
[Method on the separate Pell-75 conic](https://github.com/Samsen879/a303656/pull/459)


### Replay

Run `python three_pell_conics.py`. The script checks the six common quartic identities, the three extra projection identities coefficientwise, all modular periods and valuation-one gates, separation between families, and completeness for rational functions on each conic in 0–44. Additional isolated integer norms are not excluded.
