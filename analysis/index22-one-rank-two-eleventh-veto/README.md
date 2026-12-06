The frozen index-22 rank-two parent \(u=0,\ t_{\rm parent}=6,\ s=0\) has **\(12\cdot11^{30}=209392827226636887822705645045612\) roots modulo \(11^{10}\) and zero roots modulo \(11^{11}\)**. I checked all twelve conic branches. Row 31 vanishes at layer eleven on each branch, while original row 28 has a nonzero constant carry. The other 21 rank-two parents are outside this classification. [Tenth-layer classification in #526](https://github.com/Samsen879/a303656/pull/526)

| Conic \(e\) | Both values of \(T\) | \(F_{28}/11^{10}\bmod 11\) |
|---:|---|---:|
| 0 | 4, 7 | 2 |
| 2 | 4, 7 | 9 |
| 5 | 1, 10 | 4 |
| 6 | 5, 6 | 3 |
| 7 | 5, 6 | 8 |
| 8 | 1, 10 | 7 |

The literal parent modulo \(121\) is
```text
(1,45,81,16,3,81,0,11,85,56,15,61,100,60,0,44,
 71,56,35,103,15,97,0,55,20,87,82,60,34,46,44,66)
```

### Prefix and row correction

Let \(p=11\), and write \(R_i(h)\) for original row \(i\) restricted to the regular unit graph with seven free coordinates \(h\). The determinant potentials \(A_{16},B_{16},C_{16}\) vanish modulo \(p^2\) on this parent. The identity \(R_{31}=A_{16}B_{16}-C_{16}^2\) therefore gives a sufficient original prefix modulo \(p^9\) for evaluating row 31 modulo \(p^{11}\). The stronger \(p^4\) valuation used on the split rank-three parents fails here.

There is a shorter evaluation on the unit graph. On the **entire literal mod-\(p^2\) graph parent**, the replay certifies
\[
D_h\bigl(R_{28}-p(6R_{26}+R_{27})\bigr)\equiv0\pmod{p^3},
\qquad D_hR_{31}\equiv0\pmod{p^3}.
\]
To verify this, it uses the parent center and the seven \(p^2\)-step basis shifts. The derivative on this ball is affine in the first free digit vector modulo \(p^3\). At each of those eight points, seven \(p^3\)-step differences evaluated modulo \(p^6\) recover the derivative modulo \(p^3\). Consequently, both corrected rows are determined modulo \(p^{11}\) by the **free-coordinate prefix modulo \(p^8\)**. At any prospective eleventh root the head rows vanish, so the corrected row 28 equals the original row 28.

I used #526’s literal sections and solved its two tenth equations using the fixed minor on each branch. The resulting weighted support has 1517 indices. Two are outside the physical digit grid. Reduction by the monic polynomial \(\prod_{d=0}^{10}(X-d)\) in each digit reduces to 1515 nodes. This is an exact check on the physical digit grid. The two-row packet on each branch is precisely the constant \((\text{carry in the table},0)\) after division by \(p^{10}\). I also constructed and checked a genuine original tenth root on each branch, including the nonzero original row-28 carry and zero ambient row-28 Jacobian.

### Pinned incremental replay

Save the two predecessor files as `round9.py` and `batch10.py`, and run `python3 -B rank2_11.py round9.py batch10.py` with the block below. The predecessors load in separate namespaces. The only instrumentation of #526 exposes its already-computed weighted support. The replay prints one full original tenth root and checks all twelve branches and their tenth packet ledger. [Pinned ninth source](https://github.com/Samsen879/a303656/blob/fe8074cb631fea86998b7641194d148fac21b6ed/analysis/index22_ranktwo_ninth/index22_ranktwo_ninth.py), [pinned #526 source](https://github.com/Samsen879/a303656/blob/17698d6563de44b8627d40d1e1be4f746655d741/analysis/index22-all-rank-two-tenth/batch10.py)

Independent pinned replay exited zero for all twelve branches.
