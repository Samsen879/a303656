For the actual clipped signed test, I obtained an exact retained-coordinate decomposition. It keeps the frozen low projection and all label multiplicities. At \(p=81944351\), residue zero cancels from the coordinate term exactly. The remaining term has an explicit orthogonal norm bound, and an exact native control shows that this remainder can be nonzero.

### Retained-coordinate cancellation

Fix an inert \(p\mid Q_I\) outside the frozen low period \(q_0\). Write \(Q=\widehat Qp^e\), and fix the address \(a\bmod\widehat Q\), including its low address. Keep the original switch, weight \(w=ab\), and \(\gamma\). Let \(S\) be the mass of the original conditional labels surviving all the other fresh gates. Let \(A_t\) be the part of that mass whose shift is \(t\bmod p\). Then \(\sum_t A_t=S\), and the **actual** test on this coordinate is
\[
g_t=\phi(x+\gamma A_t),\qquad x=1-\gamma S,
\]
where the frozen switch chooses \(\phi(u)=u\) or \(u_+\). In particular, \(\gamma\) keeps its original normalization. [Frozen signed test and conditional label law](pinned/SIGNED_BONFERRONI_TRANSFER.md)

For each profile \(L\in\{J,H\}\), define \(T_L(t)\) by summing its original shift weights times \(\nu_{\widehat Q}(a-\sigma)\) over \(\sigma\equiv t\bmod p\). Put
\[
D_0=\sum_t(T_J(t)-T_H(t)),\qquad
\tau_t=T_J(t)-T_H(t)-D_0/p.
\]
Averaging the full \(p^e\)-kernel over the lifts of a residue gives \(\nu_p\) exactly. Since \(\nu_p(t)=1+1/p-\mathbf1_{t=0}\), the projected difference is \(D_0-\tau_t\), with \(\mathbb E_p\tau=0\). This uses each copy of each shift separately and integrates the depth \(e\) in the original \(Q\). [Frozen prime-power kernel](pinned/SIGNED_BONFERRONI_CAP.md)

Put \(b_t=g_t-\phi(x)\), and let \(I=\{t:A_t>0\}\). The entire fresh-coordinate contribution is
\[
-\langle\tau,g\rangle_p=-\langle\tau,b\rangle_p,
\]
where the inner product uses uniform measure modulo \(p\). Thus coordinates outside \(I\) cancel from this term. At \(p=81944351\), all literal and eventual shifts are nonzero modulo \(p\), so \(A_0=0\). This applies to every surviving subcollection on every low address. The previously observed Gaussian tilt at zero therefore contributes zero to this anchored coordinate term. [Retained-prime certificate](pinned/EXTRA_BASE3_BAND.md)

### Exact terms and the remaining norm

For \(I\ne\varnothing\), let \(A_c=(A-\overline A_I)\mathbf1_I\), where the bar denotes the average on \(I\). Decompose
\[
b=\overline b_I\mathbf1_I+\gamma s A_c+r,\qquad
s=\frac{\langle b,A_c\rangle_p}{\gamma\|A_c\|_{2,p}^2}.
\]
Set \(s=0\) when the denominator vanishes. Let \(\tau^\perp\) be the orthogonal residual of \(\mathbf1_I\tau\) after projection onto \(\operatorname{span}\{\mathbf1_I,A_c\}\). If \(I\) is empty, all coordinate terms are zero. The exact weighted formula is
\[
\mathbb E_Q[w g_\star(J-H)]
=
\mathbb E_{\widehat Q}
w\left[
 \overline g\,D_0
 -\overline b_I\langle\tau,\mathbf1_I\rangle_p
 -\gamma s\langle\tau,A_c\rangle_p
 -\langle\tau^\perp,r\rangle_p
\right].
\]
Both coordinate projections preserve the original low projection because \(q_0\mid\widehat Q\).

The clipped or affine score gives \(0\le s\le1\) and
\[
\|r\|_{2,p}^2\le \gamma^2s(1-s)\|A_c\|_{2,p}^2.
\]
Indeed, on \(I\) the score is increasing and \(\gamma\)-Lipschitz in \(A\). For two entries, \((b_i-b_j)^2\le\gamma(b_i-b_j)(A_i-A_j)\). Averaging over pairs gives the centered squared-norm bound, and subtracting the fitted linear component gives the displayed residual bound.

Thus a sufficient payment for the final term is
\[
\mathbb E_{\widehat Q}\!\left[
 |w|\gamma\sqrt{s(1-s)}\,\|\tau^\perp\|_{2,p}\|A_c\|_{2,p}
\right]
\le \frac{5}{7\sqrt p}\,\|w\tau^\perp\|_{2,\widehat Q\times p}.
\]
The last bound uses \(\gamma\le10/7\) and \(\sum_t A_t\le1\). The remainder vanishes on affine cells, on clipped cells where the positive-mass entries all lie on one side of the hinge, or whenever the restricted kernel lies in the stated span. In a crossing cell with \(x<0\), the exact alternative is to sum \(\tau\) and \(\tau A\) on \(I_+=\{t:x+\gamma A_t>0\}\), since \(b=(x+\gamma A)\mathbf1_{I_+}\).

For the physical mixed term, add the inherited bound on
\[
\left|\mathcal A_N\!\bigl(wg_\star(Y_X-H)\bigr)
       -\mathbb E_Q\!\bigl(wg_\star(J-H)\bigr)\right|.
\]
The original transfer keeps the literal shifts and both endpoints \(X-\sigma,2X-\sigma\), whose floor difference is \(N=\lfloor2X\rfloor-\lfloor X\rfloor\). The remaining arithmetic input for a numerical improvement is the signed collision sum in the formula and its orthogonal residual across the frozen addresses. [Physical mixed transfer](pinned/SIGNED_BONFERRONI_TRANSFER.md)

### Exact native control

At \(X=457/4\), use the literal 12 labels, the full modulus \(3\cdot7^2\cdot19\), the retained coordinate \(p=7\), and the continuation-form control with \(\gamma=61/50\) and clipping. The two rest addresses below share the same low address mod 3. Direct summation over the **49** lifts verifies the projected identity.

| Rest address | Fresh-coordinate contribution \(-\langle\tau,g\rangle_p\) | Orthogonal inner product \(\langle\tau^\perp,r\rangle_p\) |
|---:|---:|---:|
| \(0\bmod57\) | \(-11329/14543550\) | \(29/946485\) |
| \(9\bmod57\) | \(6907/27556200\) | \(169/11634840\) |

The signs differ at the same low address, and both cells have a nonzero clipping remainder. The control uses a specified clipped branch and threshold to test the identity. Evaluation of the frozen selector across its actual addresses is a separate arithmetic input.

