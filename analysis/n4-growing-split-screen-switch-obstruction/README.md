A growing split-prime screen still misses the leading signed term, **even if it tests squarefreeness at every prime**. On the native cell, I get this obstruction uniformly for split-prime cutoffs
\[
 z\le \exp\!\left(c\frac{\log X}{\log\log X}\right)
\]
for an explicit \(c>0\) depending on the exponent box and the requested log saving. The proof uses exact two-sided divisor switching. It gives cancellation for the screened physical sum in omitted boxes, but leaves the physical sum with **full inert support** there open.

## Growing-screen limit

Keep \(W=695533608,\ a=644012603,\ s=3^{10}+5^8,\ t=3^{12}+5^8\), and \(X/\log^C X\le Y\le X\). Both remainders are units modulo \(W\) and are \(1\bmod4\). Their gcd is one at every physical point, since \(t-s=2^3 3^{10}\) and the cell excludes both primes from the remainders.

Put
\[
 F_z(m)=\mu^2(m)\mathbf1_{\{p\mid m,\ p\equiv1\ (4)\ \Rightarrow\ p>z\}}.
\]
For a fixed exponent box \(\mathcal B=(\alpha_0,\alpha_1]\times(\beta_0,\beta_1]\) strictly inside \(0<\alpha,\beta<1,\ \alpha+\beta>1\), replace the two inert Möbius coefficients by \(\chi_4(u)F_z(u)\), \(\chi_4(v)F_z(v)\). For every fixed \(A>0\), the resulting **physical** sum over \(N\in(X,X+Y]\) in the cell and its actual divisor pairs in \(\mathcal B\) is
\[
 O_{\mathcal B,A,C}\!\left(\frac{Y}{W(\log X)^A}\right)
\]
uniformly in the stated range of \(z\).

For explicit choices, set
\[
 \gamma=\min(\alpha_0+\beta_0-1,\ 1-\max(\alpha_1,\beta_1),\ 1/2),\quad
 \eta=\gamma/10,\quad K=100(A+3),\quad c=\eta/(2K).
\]
The estimate holds for sufficiently large \(X\) with these choices.

On a covered box, the actual inert-support sum has a positive leading term of order \(Y/(W\log X)\). Thus replacing full support by this growing screen makes an error asymptotic in magnitude to the **entire** leading term. Here sharpness refers to the size of that error. The argument does not identify a maximal possible screen cutoff. For example, it gives screened cancellation on the omitted box \((0.700,0.710]^2\), where the true support’s physical discrepancy remains unresolved.

### Proof on a dyadic box

Write \(r_1=(N-s)/u\), \(r_2=(N-t)/v\). The signs switch exactly to \(\chi_4(r_1)\chi_4(r_2)\). For any fixed divisibility tests \(L_1\mid u,\ L_2\mid v\), the switched congruences have moduli \(L_1r_1,L_2r_2\). On a compatible pair those moduli are coprime and units modulo \(W\). The period is exactly \(WL_1L_2r_1r_2\), and the window is the intersection of
\[
 (X,X+Y],\qquad (s+r_1U,s+2r_1U],\qquad (t+r_2V,t+2r_2V].
\]
There are \(O(X^2/(UV))\) pairs of cofactors. For the signed main term, summing in \(r_2\) uses bounded partial sums of \(\chi_4(r_2)\) with the required coprimality, at cost \(O(\tau(WL_1r_1))\) by inclusion–exclusion. The clipped length divided by \(r_2\) has variation \(O(V)\), and interchanging the two sides gives the minimum. Thus each divisibility term costs
\[
 X^{o(1)}\left(\frac{X^2}{UV}+\min(U,V)\right),
\]
uniformly for \(L_i\le X^{O(1)}\). The endpoint part comes from exact floor counts and does not require the progression period to be short.

Use an even \(k\sim K\log\log X\) in the Bonferroni expansion for the split-prime test on \(uv\). Coprimality gives a unique allocation of each selected prime to \(u\) or \(v\) on an actual hit. The difference between truncations at \(k\) and \(k+1\) is a nonnegative count. For a product \(b\) of \(k+1\) selected primes, the \(2^{k+1}\) allocations cost at most
\[
 O\!\left(2^{k+1}\left(\frac{Y}{Wb}+\frac{X^2}{UV}\right)\right)
\]
by the same physical CRT count with signs removed. We have \(z^{k+1}\le X^\eta\). Summing the density parts gives at most
\[
 \frac YW\,O\!\left(
 \frac{(2\sum_{p\le z}1/p)^{k+1}}{(k+1)!}\right)
 \ll \frac{Y}{W(\log X)^{A+3}}.
\]
The endpoint parts are power-small.

Next truncate the two squarefree expansions \(\mu^2(m)=\sum_{d^2\mid m}\mu(d)\) at \(d\le X^\eta\). A discrepancy requires a square divisor \(d^2\) of an actual remainder with \(d>X^\eta\). The number of such physical points is \(O(Y/(WX^\eta)+\sqrt X)\). All truncation weights and divisor multiplicities on those points are \(X^{o(1)}\), so this error is power-small. The remaining \(X^{3\eta+o(1)}\) terms are literal divisibility conditions with \(L_i=[d_i^2,b_i]\), estimated by the signed switch above. The margin \(\gamma\) absorbs their number. Dyadic tiling absorbs at most two further logarithms.

## Fixed-\(Q\) CRT and endpoint audit

For an odd screen modulus \(Q\), fixed cofactors \(r_1,r_2\) are coprime and units modulo \(W\). Prescribing residues \(c_1,c_2\bmod Q\) for the two quotients gives
\[
 N\equiv s+r_1c_1\pmod{Qr_1},\qquad
 N\equiv t+r_2c_2\pmod{Qr_2}.
\]
The mutual compatibility test is modulo \(Q\). Each test against the physical cell is modulo \((W,Q)\). The period is \(\operatorname{lcm}(W,Q)r_1r_2\), **also when a cofactor shares a prime with \(Q\)**. Along the base progression of period \(Wr_1r_2\), the quotient residue pair has exact period \(Q/(W,Q)\). After clipping all three intervals, a compatible class \(c\bmod P\) contributes \(\lfloor(H-c)/P\rfloor-\lfloor(L-c)/P\rfloor\) when \(L<H\), and zero otherwise.

## Primitive and exact replay

After reflecting to \(\alpha\le\beta\), the published fraction is the integral of \(\alpha^{-3/2}(l^{-1/2}-t^{-1/2})\), with \(l=\max(\alpha,1-\alpha)\) and the three upper lines from the preceding turn. For a line \(A-B\alpha\) the primitive is \(-2A^{-1}\sqrt{(A-B\alpha)/\alpha}\). For the lower line \(l=\alpha\) it is \(-1/\alpha\). At zero the difference of primitives tends to zero. The exact result is
\[
 \sqrt2+\frac14-\frac{\sqrt{39}}5
 =0.4152139626934154076\ldots .
\]

This replay checks that integral and a native CRT case in which \(Q\) shares \(7\) with \(W\) and shares \(23\) with the first cofactor. It also checks an actual clipping endpoint.



The new bound isolates the unresolved part more narrowly: **large split-prime exclusion carries the signed leading term even after global squarefreeness is kept**. No omitted-box physical asymptotic for the exact inert support, or full Boolean correlation, follows from the screened cancellation.

Run `python3 verify.py` for the exact shared-prime CRT and endpoint checks and the previous fraction. The growth/cancellation theorem is analytical. It uses the full squarefree gate but only a growing initial segment of the split-prime exclusions, and does not control the exact support on omitted boxes; see #2164.
