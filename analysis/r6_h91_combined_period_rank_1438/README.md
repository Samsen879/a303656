# H91 original combined period groups and exact comparison-root rank

The two literal combined periods 15,862,275 and 16,269,825 extend [#2393](https://github.com/Samsen879/a303656/pull/2393)'s exact verified union from 1,343 to 1,399 and then 1,438 labels. The first adds 56 uniform-origin labels and the second 39 frozen labels, of which 38 hold uniformly; the last comparison prime is deliberately hit by a different allowed origin but excluded at the original E. Neither full B nor the tenth witness is claimed.

### Exact test for a common trace root

For a bucket of physical order \(d>1\), work in the quadratic ring defined by \(F(T)=T^2+356T+49284\). Set
\[
C=D_d(T)-2,\qquad G=\prod_{q\mid d,\ q\ \mathrm{prime}}\bigl(D_{d/q}(T)-2\bigr).
\]
Let \(U=[C,TC]\) and \(V=[C,TC,G,TG]\), with each entry viewed as a column in the basis \(1,T\). A prime in the bucket admits a comparison origin **if and only if** \(\operatorname{rank}(V)>\operatorname{rank}(U)\) modulo that prime.

Away from the ramified prime 11, the rank increases precisely when one root of \(F\) satisfies \(C=0\) and \(G\ne0\). This imposes exact order \(d\) on the **same** reciprocal pair. Because \(d\) is the physical order and is odd, its reciprocal pair lies in the physical cyclic torus. Its unit address modulo \(d\) lifts to a unit modulo \(B\) by CRT. At 11 the only trace root is \(-2\), of order two. Order one is excluded by \(F(2)=50000\) after stripping 2 and 5.

The test needs no factorization of the bucket modulus. Let \(u_0,u_1\) be the saturated gcd supports of the entries and the \(2\times2\) minors of \(U\). Define \(v_0,v_1\) the same way for \(V\). The eligible part is
\[
\frac{u_0}{v_0}\cdot
\frac{u_1/u_0}{\gcd(u_1/u_0,v_1)}.
\]
These are the supports where rank zero or rank one increases.

| Combined group | All possible comparison-origin pairs \((d,p)\) |
|---|---|
| \(15{,}862{,}275\) | \((13,181),\ (5423,37581391)\) |
| \(16{,}269{,}825\) | \((13,181),\ (533,44773),\ (216931,4772483)\) |

At the new prime \(p=4{,}772{,}483\), the frozen address is \(198080\bmod216931\) and \(F(T_E)\equiv3460837\pmod p\). The comparison
\[
E'=E+108277\,S/216931
\]
preserves \(\gcd(E',S)=g\), gives address \(31732\), and yields \(W(Z_{E'})\equiv700133\,p\pmod{p^2}\). This is an actual valuation-one exception to uniform exclusion.



For the first group the only period-support bucket above 10,000 is order 96,135 at 17,304,299. Both roots of F have D_96135(T)≠2; the direct rank test verifies this stricter exact-order mismatch. For an odd physical order d, d divides p−1 or p+1 in the actual torus. Any root of exact d used by the rank increase has rational trace in F_p, because Frobenius fixes that underlying root or its inverse. This justifies the split trace requirement without assuming that F splits a priori. The exceptional ramified prime has only the order-two trace and is excluded.

Compile `g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay`; run `./replay 1` and `./replay 2`. Independent root computation rebuilds the two gigantic exact norms, exact order buckets, saturated entry/minor ranks, actual E, both changed-origin controls, and union counts. Reported degrees and supports come from original input, not a prime cutoff.