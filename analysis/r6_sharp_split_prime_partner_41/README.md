# Sharp all-height split-prime thresholds for a strict two-axis gcd partner

For each listed split prime p, every actual source label (c,d) with positive residual r=n−3^c−5^d divisible by p and r>D(p) has an actual partner (a,b), with a≠c and b≠d, whose residual R>0 satisfies p|gcd(r,R) and 1<gcd(r,R)<min(r,R). At r=D(p) there is the displayed equality failure. The theorem assumes no norm representation of either residual.

| \(p\) | Sharp cutoff \(D(p)\) | Equality target \(n\) | Source \((c,d)\) |
|---:|---:|---:|:---:|
| 13 | 80,080 | 80,208 | \((1,3)\) |
| 17 | 18,615 | 19,349 | \((6,1)\) |
| 29 | 1,148,516 | 1,183,824 | \((9,6)\) |
| 41 | 3,814,700,062,950 | 3,814,700,122,004 | \((10,1)\) |



### Exact reduction to weight differences

Write \(w=3^c+5^d\). Filter prospective partner labels by both axes and by weight modulo \(p\), then deduplicate their weights. A weight equal to \(w\) cannot qualify, since it gives \(R=r\).

For a finite weight bound \(B\), check that every source phase and axis-exclusion pattern has at least two different compatible weights \(V\) at most \(B\). Keep actual source indices on the template axes. Beyond each axis, one full multiplicative-order period suffices because no template label can be excluded by equality on that axis. If \(w>B\), all these partners have \(R>r\). Failure then forces \(r\mid v-w\) for every \(v\in V\), hence
\[
r\mid \gcd\{v-\min V:v\in V\}.
\]
The maximum of this gcd over the finite patterns is below the claimed sharp cutoff in all four cases.

For \(w\le B\), there are two exact ways to reduce the search.

- If a compatible weight is smaller than \(w\), failure requires \(r\) to divide the gcd of all smaller-weight differences.
- Otherwise let \(\delta=v_1-w>0\) for the first compatible unequal weight. Every \(p\)-multiple \(r\le\delta\) fails for lack of a positive partner. For \(r>\delta\), failure requires \(r-\delta\mid\delta\), since the first partner has \(R=r-\delta<r\).

Thus it suffices to enumerate divisors of **weight differences**. Every candidate needing a partner test has \(n=w+r\le2B\), so the replay checks every possible positive partner for those candidates. It does not factor the residuals or scan all targets up to \(2B\).

### What makes \(41\) different

The orders of \(3,5\bmod41\) are \(8,20\). The weight class \(14\bmod41\) has exactly two phase pairs, \((2,1)\) and \((6,18)\). At the equality source \((10,1)\), changing the \(5\)-axis removes the first phase until exponent \(21\). The only eligible positive partner at the equality target is therefore \((6,18)\). Its residual is \(2{,}855{,}650\), and \(r=1{,}335{,}843R\), so the gcd equals the smaller residual.

Two controls isolate the failure:

- At the **same target**, source \((2,1)\) and partner \((6,18)\) give residuals \(3{,}814{,}700{,}121{,}990\) and \(2{,}855{,}650\), with strict gcd \(410\).
- At target \(n+41\), the original labels \((10,1)\) and \((6,18)\) give strict gcd \(41\). The source residual is \(3\bmod4\), so this positive control cannot be a two-square norm.

The same phase also gives a sharp permanent family. Every weight in the two phase pairs is \(14\bmod820\), by reduction modulo \(4,5,41\). For any source in that weight class with \(c>10,d>18\), failure is **equivalent** to \(r\mid820\). The forward obstruction holds for every partner. For the converse, the three smaller weights at \((2,1),(10,1),(6,18)\) differ pairwise by a set with gcd \(820\), so at least one gives a proper gcd whenever \(r\nmid820\). In particular, \(r=820=28^2+6^2\) fails along the unbounded source family \((2+8u,1+20v)\), whereas \(r=1640\) has a proper match at \((18,21)\) with partner \((6,18)\) and gcd \(820\).

### Offline replay

Run `python3 verify.py` without optimization. The last control also shows a P1 witness at the new equality target; the source-row obstruction is not a counterexample to the target-level G1 assertion. No all-target coverage bound is claimed.
