# Identifiability of finite native Gap-24 kernels under two real cuts

A finite signed combination of Gap‑24 pair kernels vanishes on a real cut rectangle **if and only if its mixed-cut coefficient, both grouped endpoint coefficient lists, and its constant term all vanish**. The criterion allows overlapping supports, repeated endpoints, and shared rows. A native four-pair test gives rank four in each phase at the original reflected lags \(B_0\pm r\).

### Exact endpoint criterion

Keep the original signed Brun coefficients, anchor labels and midpoint-miss masks. For a row \(i\), let \(I_i(U,V)\) be its literal clipped support. Use the temporal band \(|Ht|\le1/4\) and write
\[
k_H(x)=\frac{\sin(\pi x/(2H))}{\pi x},\qquad
\Phi''=k_H,\qquad \Phi(0)=\Phi'(0)=0.
\]
The primitive \(\Phi\) is even. For supports \([a,b)\) and \([c,d)\), the exact pair kernel is
\[
K=\Phi(b-c)+\Phi(a-d)-\Phi(b-d)-\Phi(a-c).
\]

Partition the real cut plane at the literal support atoms. On each open rectangle where the clipping choices are fixed and \(U<V\), drop empty supports. Each remaining endpoint is either \(U\), \(V\), or a fixed atom. After multiplying the signed mean by \(V-U\), its numerator therefore has the form
\[
S(U,V)=C+\gamma\Phi(V-U)
       +\sum_x L_x\Phi(U-x)+\sum_y R_y\Phi(V-y).
\]
The coefficients are obtained by grouping the four endpoint differences of every pair with its original fixed coefficient. Equal atoms are grouped before testing vanishing.

If \(S\) vanishes on the rectangle, its mixed derivative gives \(-\gamma k_H(V-U)=0\), so \(\gamma=0\). Two derivatives in \(U\) then give \(\sum_x L_x k_H(U-x)=0\). The translates at distinct atoms are linearly independent. To see this, extend the equality by analyticity and multiply it by \(\prod_x(U-x)\). The result is a sine times a polynomial plus a cosine times a polynomial. Evaluating on the two infinite progressions of sine and cosine zeros forces both polynomials to vanish. Evaluating the polynomials at each atom \(x\) forces \(L_x=0\). The same argument in \(V\) gives \(R_y=0\), leaving \(C=0\). The converse follows from the formula.

Thus a single unbalanced endpoint coefficient certifies failure of an all-cut identity. If all endpoint coefficients balance, the constant still has to be checked. This is an identifiability statement for the **window mean**. It gives neither a quantitative full-pool bound nor pointwise cancellation at real starts.

### Native rank-four replay

In each phase the replay uses two lower-clipped pairs sharing a right row and two upper-clipped pairs sharing another right row. The left supports overlap within each group. All four pairs retain their true anchors, original rational weights, and both midpoint misses. Their two lower-cut and two upper-cut pivot atoms give a diagonal \(4\times4\) coefficient minor with nonzero diagonal. Hence their actual signed fold at \(B_0\pm r\) cannot vanish identically on the tested rectangle. The read-only replay passed in both phases.

## Offline replay

Stage the exact immutable sources from `INPUTS.txt` preserving the listed paths. From that input directory run `python3 -I -B /path/to/replay.py`. Expected output includes both phase rank-four lines. The offline replay uses finite exact algebra; the endpoint criterion follows from the analytic argument above. It allows shared rows, repeated endpoints and overlapping supports, but it gives no control on the nonlocal signed full pool.
