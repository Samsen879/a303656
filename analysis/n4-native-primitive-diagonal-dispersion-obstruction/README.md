# Sharp diagonal dispersion obstruction on the actual primitive native slice

**The actual primitive remainder defeats a power-saving diagonal dispersion estimate based only on inert support and the two exact centering conditions.** The obstruction survives taking the difference of the two physical endpoints. A separate construction gives the same obstruction for the nonnegative absolute-weight majorant. The signed correlation of the actual inert Möbius coefficients remains open.

### Exact scope

Keep the native data
\[
W=695533608,\quad a=644012603,\quad
s=3^{10}+5^8,\quad t=3^{12}+5^8,\quad \Delta=t-s,
\]
the sharp boxes \(I=(X^{.550},X^{.551}]\), \(J=(X^{.552},X^{.553}]\), and \(X/\log^C X\le Y\le X\) for fixed \(C\). Write \(L=\log X\). Centering means an exact zero sum in each original residue class modulo
\[
M=W\prod_{\substack{p\le L/10000\\p\nmid W}}p^2
\]
and size bin of ratio \(1+L^{-6}\).

Take \(U=X^{.5505}, V=X^{.5525}\) in the forward orientation, or interchange \(U,V\) and \(s,t\) in the reverse. On the dyadic subboxes \((U,2U],(V,2V]\) set \(k=\lfloor UV/X\rfloor\). For prime outer \(u\), put \(A_u=k\Delta\bar W\bmod u\). Let \(\mathcal R_u\) retain the nonzero \(j\bmod u\) after the central \(X^{.340}\) cut, the \(Mj\bmod u\) cut of width \(X^{.300}\), and the reduced rational-center cut \(r|rj-a_0u|\le X^{.340}\). Every retained index has primitive denominator \(q=u>X^{.481}\).

For a coefficient \(b\) define the literal endpoint sample and its weighted diagonal energy by
\[
F_{u,T}(b,\xi)=\sum_v b_v e\!\left(\xi v+\frac{k(T-t)}{Wuv}\right),\qquad
\mathcal E_T(f,b)=
\sum_u |f_u|^2\sum_{j\in\mathcal R_u}
\frac{|S(A_u,-j;u)|^2}{u}\,|F_{u,T}(b,j/u)|^2.
\]
Here \(e(x)=e^{2\pi ix}\). The remaining inverse-phase factor modulo \(W\) is constant on the fixed residue classes used below and has modulus one. Define \(\mathcal E_{\rm diff}\) with sample \(F_{u,X+Y}-F_{u,X}\).

For all sufficiently large \(X\), **in either orientation** there are real, bounded-by-one, exactly centered test coefficients \(f,b_{\rm s},b_{\rm p}\) on genuine inert primes in the original boxes, with \(\|f\|_2^2\asymp_W U/L\), such that
\[
\mathcal E_T(f,b_{\rm s})\gg_W \frac{U^2}{L^2}\|b_{\rm s}\|_2^2,\qquad
\mathcal E_T(|f|,|b_{\rm p}|)\gg_W \frac{U^2}{L^2}\|b_{\rm p}\|_2^2
\]
for every \(T\in[X,X+Y]\). The same coefficients satisfy both bounds for \(\mathcal E_{\rm diff}\) with an additional factor \((Y/(WX))^2\) on the right. The result holds even if the rational-center cutoff is increased to \(X^{.540}\).

Thus a uniform \(X^{-\delta}\) saving over \((U^2+V)\|b\|_2^2\), or over \(U\|f\|_2^2\|b\|_2^2\), fails for every fixed \(\delta>0\) in this test class. The short-window loss is only polylogarithmic in the stated range. The ordinary additive large sieve gives the first upper-bound scale using reduced-fraction spacing, Weil, and bounded-cost separation of the smooth phase when \(k\le UV/X\). [Montgomery–Vaughan, *The large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED), [Weil bound, Pascadi Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)

### Proof

**Retained weighted samples.** Use outer primes \(23\bmod W\) and inner primes \(43\bmod W\). Both are reduced classes and consist of inert primes. Fixed-progression PNT gives \(\asymp_W U/L\) and \(\asymp_W V/L\) primes in the two slabs. Pair outer primes within each original cell, assigning \(+1,-1\). At most \(O(ML^7)=o(U/L)\) primes are discarded.

The rational cut with threshold \(K\le X^{.540}\) deletes \(O(K\log(2K))\) indices on each prime row. For every \(r\le K<u\) and nonzero \(|m|\le K/r\), \(rj\equiv m\bmod u\) determines at most one \(j\). The other two cuts delete \(O(X^{.340}+X^{.300})\). The Kloosterman mass \(|S(A_u,-j;u)|^2/u\) is at most \(4\) per atom, and complete-row Parseval gives total mass \(u-1\). The retained fractions of the paired rows therefore carry mass \(\gg_W U^2/L\).

Distinct retained fractions are separated by at least \(1/(4U^2)\) on the circle. Divide the circle into equal bins of length at most \(1/(1000V)\) and comparable to \(1/V\). Each bin carries \(O(U^2/V)\) mass. Bins carrying at least half the average have union of length \(\gg_W 1/L\), with each carrying mass \(\gg_W U^2/(VL)\). This uses the actual Kloosterman weights across the outer moduli.

**A centered coefficient concentrated in one bin.** Let \(\mathcal S\) denote the inner prime set, \(S=|\mathcal S|\asymp_W V/L\), and let \(\Pi\) average over the primes in each original cell, extending by zero. For \(z_\theta(v)=1_{\mathcal S}(v)e(-\theta v)\), orthogonality gives
\[
\int_0^1\|\Pi z_\theta\|_2^2\,d\theta
=\#\{\text{cells meeting }\mathcal S\}\ll ML^7.
\]
For each \(d(v)\in\{1,V/v\}\) and \(\ell=1,2\), the squared integral of \(\widehat{d1_{\mathcal S}}(\ell\theta)\) is at most \(S\). Hence the total bad phase measure for
\(\|\Pi z_\theta\|_2>\sqrt S/20\) or any
\(|\widehat{d1_{\mathcal S}}(\ell\theta)|>S/100\)
is \(O((ML^7+1)/S)=o(1/L)\). Pick a good phase in a heavy bin.

Set \(b_{\rm s}=\tfrac12(1-\Pi)\Re z_\theta\). For every \(\xi\) in that bin, the cosine sample at \(\xi-\theta\) is coherent, the sample at \(\xi+\theta\) is small by the good-phase condition, and the projection correction costs at most \(\sqrt S\|\Pi z_\theta\|_2\) before scaling. Quantitatively \(|\widehat{db_{\rm s}}(\xi)|>.08 S\) for both \(d\). The bin drift in any of these transforms is at most \(4\pi S/1000\).

**Positive majorant and endpoint difference.** On \(\mathcal S\) take \(w_v=(1+\cos(2\pi\theta v))/2\). The same good-phase conditions make \(|\widehat{dw}(\xi)|\gg S\) throughout the bin. Within each cell give the \(w_v\) signs greedily against the running sum, so the imbalance is at most one. Subtract the signed cell mean to get a centered \(c\). Then \(\sum_v||c_v|-w_v|\le O(ML^7)=o(S)\). The bounded centered coefficient \(b_{\rm p}=c/2\) therefore has large samples of \(|b_{\rm p}|\) for both \(d\).

The exact endpoint factor differs from one by at most \(4\pi/W\) throughout the two slabs. Integrating its derivative gives the exact endpoint difference in the form
\[
\frac{2\pi i kY}{WuV}\frac Vv(1+\varepsilon_{u,v}),\qquad
|\varepsilon_{u,v}|\le 4\pi/W .
\]
Thus the \(d=1\) samples control single endpoints and the \(d=V/v\) samples control their difference, with the same choices of coefficients. Multiplying the squared samples by the heavy-bin mass proves the claims.

The remaining input is cancellation between distinct retained frequencies and moduli with the **actual** signed coefficients, or an estimate that exploits their arithmetic beyond support and cell centering. Squaring the Kloosterman coefficients in \(\mathcal E\) removes that interaction.


Run `python3 -I verify.py` for the exact physical endpoint and frequency controls. The test weights are genuinely supported and exactly centered, but are constructed counterweights, not the original inert Möbius coefficients. The signed actual correlation remains open.
