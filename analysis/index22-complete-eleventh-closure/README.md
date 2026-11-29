**All 20 remaining rank-two parents close at \(11^{11}\).** The batch also replayed the two previously closed \(s=0\) parents. Across **22 parents and 264 conic branches**, original row 28 has a nonzero constant carry, and corrected rows 29–31 have zero carry. There are **zero nonconstant carry packets and zero branches with a zero row-28 carry**.

Together with the earlier rank-three exclusions, this gives the full finite count for the frozen index-22 seed and gauge:
\[
N_{10}=264\cdot11^{30}+14\cdot11^{23}
      =4\,606\,642\,211\,522\,034\,937\,672\,847\,402\,454\,898,
\qquad N_{11}=0.
\]
The replay matched both frozen tenth-layer coefficient ledgers. I independently checked a genuine original-coordinate tenth root and its eleventh-layer rejection in each new parent. [Rank-two tenth-layer partition](https://github.com/Samsen879/a303656/pull/526)

Each table entry lists the six row-28 carries in increasing conic \(e\) order. Both \(T\)-branches for that \(e\) have the listed carry.

| \(s\) | \(v=0,\ t_{\rm parent}=8\) | \(u=0,\ t_{\rm parent}=6\) |
|---:|---|---|
| 0 | 745836 | 294387 |
| 1 | 846573 | 798324 |
| 2 | 465783 | 847392 |
| 3 | 385476 | 293748 |
| 4 | 564387 | 974238 |
| 5 | 375648 | 492783 |
| 6 | 854763 | 472389 |
| 7 | 435687 | 839472 |
| 8 | 834567 | 943872 |
| 9 | 543876 | 493827 |
| 10 | 786534 | 327498 |

### Why the batch check is exact

On each literal mod-\(11^2\) parent, the verified derivative matrix makes the four corrected rows \(R_{28}-11\Lambda_1 H,\ R_{29}-11\Lambda_2 H,\ R_{30},R_{31}\) functions of the free-coordinate prefix modulo \(11^8\) at precision \(11^{11}\). Here \(H=(R_{26},R_{27})^{\mathsf T}\). At any tenth root, \(11H=0\bmod 11^{11}\), so the table gives the **original** row-28 carries. Every higher digit is covered by the prefix invariance.

On a parent ball \(h=h_0+11^2Y\), integral Taylor coefficients of the unit graph give total degree at most five modulo \(11^{11}\). I compiled all eight residuals from 792 nodes per parent. The exact tenth sections and eleventh tests then reuse that polynomial. After the tenth-pivot substitutions, each branch check uses the downward support cut to the physical digit grid by the monic falling-factorial relation in each variable. Constancy on that support’s Newton nodes certifies constancy on the entire grid. The batch used **17,424 precision-\(11^{11}\) graph solves for interpolation** and **398,604 branch-node evaluations of the compiled polynomials**. Original-coordinate controls use the genuine evaluator separately.

### Pinned replay

Save this as `rank2_batch11.py` and run `python3 -B rank2_batch11.py round9.py batch10.py`. Append `0` or `1` to replay a single component. The predecessor namespaces are isolated, and the genuine graph is restored before each original-coordinate control. [Pinned `round9.py`](https://github.com/Samsen879/a303656/blob/fe8074cb631fea86998b7641194d148fac21b6ed/analysis/index22_ranktwo_ninth/index22_ranktwo_ninth.py), [pinned `batch10.py`](https://github.com/Samsen879/a303656/blob/17698d6563de44b8627d40d1e1be4f746655d741/analysis/index22-all-rank-two-tenth/batch10.py)

Independent pinned replay exited zero for both components. Rank-three is already excluded by [#534](https://github.com/Samsen879/a303656/pull/534) and [#548](https://github.com/Samsen879/a303656/pull/548). The combined obstruction is for the stated frozen seed and gauge, not every seed in the catalogue.
