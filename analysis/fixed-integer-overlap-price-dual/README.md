# An exact multiplicative dual for overlapping physical prime supports

At \(H=2312\) and \(n=521{,}749=2312+221^2+686^2\), an exact multiplicative dual gives the **minimum certificate modulus**
\[
1{,}760{,}990{,}024{,}327{,}552{,}579{,}032{,}164.
\]
It beats the best disjoint-support product bound by exactly \(729/361\). The gain comes from charging two shifts that share prime 3 but become rejectable at different depths.

### Multiplicative dual

Let \(A_{p,e}\) be the rejection mask of the legal row at prime \(p\) and depth \(e\), whose price is \(p^e\). Choose rational shift weights \(W_h\ge1\), rational prime credits \(C_p\ge1\), and a positive integer \(d\). Check the finite inequalities
\[
\prod_{h\in A_{p,e}}W_h\ \le\ C_p\,p^{ed}
\qquad\text{for every menu row.}
\]
For any certificate of modulus \(M\), multiply the inequalities for its chosen rows. Every shift occurs at least once, and each prime occurs at most once. Hence
\[
M^d\ \ge\ \frac{\prod_h W_h}{\prod_p C_p}.
\]
With a reserve cap \(k\), the denominator can use just the head credits and the \(k\) largest reserve credits. All tests are exact rational product comparisons. To exclude a proposed modulus bound, one can compare \(B^d\prod C_p\) directly with \(\prod W_h\).

Here \(d=1\), all credits are 1, and the nonunit weights are:

| Shift \(h\) | 2 | 8 | 28 | 32 | 128 | 152 | 244 | 248 | 2192 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(W_h\) | \(4\) | \(121\) | \(9\) | \(49\) | \(191^2\) | \(223^2\) | \(81\) | \(59^2\) | \(127^2\) |

Only prime 3 has two positively charged shifts in its support. Its depth-four row can charge \(244\) at \(81\). The depth-six row can also charge \(28\) at \(9\), giving \(81\cdot9=3^6\). Every other prime meets at most one charged shift, whose charge is at most its first rejecting row price. The product of the weights is attained by the eight physical rows in the replay.

### Best disjoint-support bound

Here a disjoint-support bound chooses shifts whose **full possible-prime supports** are pairwise disjoint and multiplies their cheapest individual row prices. Partition the 37 earlier shifts into:

- those whose support contains 2;
- those whose support contains 3 after removing the first group;
- the pair \(\{32,368\}\), sharing prime 7;
- the five singletons \(8,128,152,248,2192\).

Any disjoint set takes at most one shift per group. The largest individual prices in the first three groups are \(4,361,49\). The set \(\{2,28,32,8,128,152,248,2192\}\) attains the product of all group maxima, so the exact best disjoint bound is
\[
872{,}040{,}327{,}547{,}663{,}211{,}290{,}276.
\]
The dual replaces the factor \(361\) with \(729\) by charging both depths of the shared 3-adic row. This comparison and the modulus optimum are at the fixed integer \(521{,}749\).

### Minimal replay

This checks all allowed prime depths where a rejection mask changes, the best disjoint bound, and the actual attaining rows. It uses neither a covering DP nor a floating-point solver.

Run `python3 verify.py`. The dual inequalities are exact rational products, not floating-point logarithms. The example is at a fixed true integer, not a free-height optimum.
