# The exact weighted mean of the frozen H91 finite window

The exact weighted mean of the full frozen #1434 panel on \(\boldsymbol{[-332904757,333015868]}\) is enclosed by
\[
0.880605872909112270246044
\ \le\ \overline F\ <\
0.880605872909112270246045.
\]
Subtracting the product of the complete-period component means gives the certified discrepancy
\[
-0.000000123161849820017231
\ \le\ \overline F-\prod_i\mu_i\ <\
-0.000000123161849820017230.
\]
The product serves as the comparator. The window sum is evaluated at the original signed endpoints.

### Exact branch closure

Within each of the 92 native components, contract the signed factors by generalized CRT. Write \(F_i\) for the resulting component weight, \(D_i=1-F_i\) for its loss, and retain an integer denominator \(d_i\) for its coefficients. The pinned root ledger and component coefficients come from #1434. The signed interval read follows #3070. [Frozen #1434 verifier](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/verify.py) · [Pinned #3070 replay](https://github.com/Samsen879/a303656/blob/e951782d93600f9162262a7cd31e1035b27b2432/analysis/h91_signed_window_shared_crt_count/replay.py)

Across components, use the pointwise identity
\[
\prod_{j\ge i}F_j(k)
=1-\sum_{j\ge i}D_j(k)\prod_{\ell>j}F_\ell(k).
\]
A recursive term carries one congruence \(k\equiv a\bmod m\). In the inclusive signed window its exact quotient endpoints are
\[
\left\lfloor\frac{L-1-a}{m}\right\rfloor+1,\qquad
\left\lfloor\frac{U-a}{m}\right\rfloor .
\]
An empty term contributes zero. A singleton term evaluates the entire remaining product at its unique index. Only a term with two or more indices expands further. This gives an exact sum with signed integer numerators and a common denominator.

Sorting by decreasing component period gave **1,776,509 attempted joins**, **41,590 expanded terms**, and **64,221 singleton closures**. The original calculation verified the same sum by splitting at zero and reversing the component order. A separate pointwise evaluation of the original 103 row weights on \([-407,219]\) also matched. The replay rebuilds all 221 root addresses and checks the frozen ledger hash. The result concerns the supplied finite weights.

## Replay

Place the two pinned Python files from the linked #1434 directory in a separate input folder. Run `python3 -I -B replay.py INPUT_FOLDER`. The script checks both file hashes before loading them and checks the complete reduced rational by SHA-256. For a second exact path, run `python3 -I -B replay.py INPUT_FOLDER --verify-split` to evaluate both sides of zero in reverse component order. These checks do not supply a new panel or an infinite-tail theorem.
