# Native D=13: wider signed tangent exclusion and local determinant bounds

**The signed tangent-lattice proof closes a wider window for the same fixed native \(D=13\) stock.** It is centered at \(65B/8\) with integer radius \(\lfloor3^{45660}/2\rfloor\) and contains exactly \(3^{45660}-1\) integer magnitudes. It contains the previous \(14C^2\)-radius window and has more than \(10^{208}\) times its count. There are **76 ternary bands on each sign, all with empty integer line ranges**. The replay uses exact arithmetic without scanning the width.

### Uniform tangent bound

In a ternary band \([a,b]\), use \(X=T_xi,\ Y=T_yj\) with \(T_x=4394\cdot3^a\) and \(T_y=2\cdot3^{2K-b}\). The 13-cube stays on the original \(X\)-coordinate for either sign.

For any signed difference window of width \(D\) inside physical height, \(X>2B\), \(Q<43B^2\), and the \(X\)-span is at most \(D\). The normalized tangent remainder is bounded by \(43D^2/(8BT_y)\). If the normalized \(i\)-span is \(\ell\ge1\), choose a convergent \(p/q\) of the exact slope \(\alpha\) with \(q\le s(\ell+1)\) and \(|q\alpha-p|\le 1/(s(\ell+1)+1)\). The integer line coordinate \(qj+pi\) then has width less than
\[
\frac1s+\frac{43sD^3}{4BT_xT_y}.
\]
A singleton \(i\) is checked by exact division. This gives a uniform one-line criterion around arbitrary centers. For the expanded window, bands of at most 600 consecutive orders and \(s=3^{16}\) satisfy it. Exact endpoint arithmetic then proves that every line range is empty.

### A larger-scale bound on candidate counts

There is also a degree-\(h\) bound independent of the tangent calculation. Suppose \(2h+1\) distinct pairs in one band satisfy \(ij=R=Q/(T_xT_y)\). Form the integer determinant with columns \(1,i,\ldots,i^h,j,\ldots,j^h\). Multiplying row \(\nu\) by \(i_\nu^h\) and reordering columns gives a Vandermonde determinant times \(R^k\), where \(k=h(h+1)/2\). With \(m=h(2h+1)\),
\[
1\le|\det|
=\frac{R^k\prod_{\mu<\nu}|i_\nu-i_\mu|}{\prod_\nu i_\nu^h}
\le R^k\left(\frac{D}{2B}\right)^m.
\]
Thus \(43^kD^m<2^mB^{m-2k}(T_xT_y)^k\) rules out \(2h+1\) pairs in that band. The exact stock gives these bounds at arbitrary centers within physical height.

| Maximum difference width | Orders per band | \(h\) | Candidate ceiling per sign |
|---|---:|---:|---:|
| \(3^{50000}\) | 1,700 | 2 | 112 |
| \(3^{55000}\) | 1,200 | 8 | 608 |
| \(3^{57000}\) | 600 | 64 | 9,728 |

These are occupancy bounds. Exact exclusion at those larger scales remains open.


## Exact verification and scope

The same fixed stock and sign conventions as #2459 are used. The physical cap is (H=lfloor 13sqrt{lfloorsqrt{2B^2+25}floor^2-B^2}floor); the fixed stock satisfies (Hle 13B) and (30B^2<Q<43B^2). Indeed, at the smallest physical difference (-H), the positive first root is greater than (2B), because (2B(2B+H)le30B^2<Q). Since the derivative of the positive root in the physical difference is between zero and one, the actual (X) span is bounded by the difference width.

For the determinant control, each matrix has integer entries and distinct (i) values. Multiplying a row by (i^h) gives distinct polynomial degrees 0 through (2h) with a factor (R^j) for each (j)-th reciprocal coordinate. Thus the determinant is nonzero. Bounding each difference of (i) by (D/T_x) and each (i) below by (2B/T_x) gives the displayed explicit obstruction. This proves at most (2h) admissible pairs per band. It does not say which pairs exist.

The replay checks all 152 larger-window rounded signed root cuts and exact empty integer ranges separately. It also compares the exact new and old integer widths and checks the three determinant inequalities by factoring powers of three, avoiding a huge intermediate. Run `python3 -I -B verify.py`, standard library only. These are fixed-stock interval results, not a third witness or whole native D=13 coverage.
