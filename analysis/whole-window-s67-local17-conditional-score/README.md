**\(s=67\) remains open.** The coefficient-weighted CRT calculation gives a uniform bound for every omitted tower \(17^\ell r\) rooted at an omitted, \(17\)-free core \(r\). It retains both exponent clocks and all powers of 17 and 5. It saves on genuinely even cores, but gives no saving in the worst class where both clocks are fixed modulo 16.

Using the frozen \(714{,}049{,}643\)-tick core envelope, the bounds for selected classes are:

| \(v_2(\operatorname{ord}_r3),v_2(\operatorname{ord}_r5)\), each capped at 4 | Upper charge for the entire \(17^\ell r\) class |
|---|---:|
| \(0,0\) | 61,928 ticks |
| \(1,1\) | 1,217,461 ticks |
| \(1,2\) | 1,565,933 ticks |
| \(1,4\) | 3,324,634 ticks |
| \(4,4\) | 26,597,071 ticks |

Each displayed charge uses the **whole** core envelope for that class. To combine classes, multiply their coefficients by their respective core masses.

### Conditional CRT bound

Use the frozen coefficients \(w_m\) for \(m=1,4,8,16,32\), so the displacement weight is \(\sum_m w_m\mathbf1_{m\mid h}\). Write \(n_0=1\) and \(n_j=4\cdot5^{j-1}\) for \(j\ge1\). The phase coordinates are the actual sum modulo \(m\) and the first exponent modulo \(n_j\). Let \(\rho(r)\) denote the collision probability of the sum modulo \(r\). The centered functional \(\mathcal D^\infty_d\) sums the weighted squared deviations from uniform on the compatible phase cells, separately for each sum modulo \(d\). The coefficient of the subtracted sum-collision term is
\[
\Theta=\frac{502294012804831}{768000000000000}.
\]

For coprime cores \(d,r\), condition first on the sum modulo \(r\). The law at \(d\), including its phase coordinates, is a mixture over the **ordered** residues \((3^c,5^e)\bmod r\) giving that sum. The centered functional is a sum of squared norms of linear projections with fixed compatible supports. Jensen therefore bounds the \(dr\) contribution by \(\rho(r)\) times the maximum conditional functional over those ordered residues. This step retains the entire cofactor, even when it is composite. The ordered residues fix the two exponent classes modulo \(\operatorname{ord}_r3\) and \(\operatorname{ord}_r5\), respectively.

For \(d=17^\ell\), set
\[
k_3=\operatorname{ord}_r3,\qquad k_5=\operatorname{ord}_r5,\qquad
h=\min(\ell-1,v_{17}k_3,v_{17}k_5),\qquad f=v_5(k_3).
\]
At resolution \(17^{1+h}\), the ordered residues fix the two exponent classes modulo \(2^u17^h\) and \(2^v17^h\). The remaining clock pairs are uniform on \(N=2^{8-u-v}\) points. For their law, let \(C\) be the collision of the sum modulo \(17^{1+h}\). Let \(J_0\) be the \(w_m\)-weighted sum of its joint collisions with the sum modulo \(m\), and \(J_1\) the same sum with the first exponent modulo 4 also recorded.

The exact local conditional functional is
\[
17^{-(\ell-1-h)}
   \left[J_0+\left(\frac14-\frac{1}{24\cdot5^f}\right)J_1-\Theta C\right].
\tag{1}
\]
Indeed, for \(j\ge1\) the additional first-axis clock modulo \(5^{j-1}\) has \(5^{(j-1-f)_+}\) equiprobable values within the ordered residue class. Exponent CRT gives this factor conditional on the dyadic and 17-adic clocks. Summing the collision multipliers \(5^{-j-(j-1-f)_+}\) gives the coefficient in (1). Both bases are primitive modulo every \(17^\ell\). After the clocks are fixed, their two higher lifts are uniform on additive cosets, at least one of which has the full width above \(17^{1+h}\). The sum is consequently uniform across that width for every phase label. This gives the prefactor in (1).

For each pair \((u,v)\), let \(A\) be the maximum of \(J_0+J_1/4-\Theta C\) at resolution 17, and \(B\) the corresponding maximum at 289. Let \(G\) be the maximum of \(J_0+J_1/4-\Theta/N\) at 289. At higher resolutions the positive collision terms can only shrink, and \(C\ge1/N\) from the \(N\) clock points. Thus the full coefficient is
\[
\sum_{\ell\ge1}\frac{\mathcal D^\infty_{17^\ell r}}{17^\ell r}
\ \le\
\frac{\rho(r)}r
\left[
\frac A{17}+
\frac{\max(A/17,B)}{289}+
\frac{\max(A/289,B/17,G)}{16\cdot289}
\right].
\tag{2}
\]
This pays every lift of every covered root. It leaves roots that were still retained, and cores outside these towers, in their existing ledger.

### Native controls and finite gate

The actual omitted prime \(p=43811017175060311549=12q+1\), with \(q=3650918097921692629\), has orders \(3q,q\). Its clocks are odd and coprime to 5 and 17. In this case the local law is the same for every ordered residue pair, so the mixture step is exact. For every \(\ell\ge1\),
\[
\frac{\mathcal D^\infty_{17^\ell p}}{\rho(17^\ell p)}
 =\frac{2349954946610833}{185088000000000000}
 \approx 0.01269642.
\]
The whole tower has coefficient \(39949234092384161/905969664000000000000\) times \(\rho(p)/p\). Even-core mass alone therefore does not force a large centered charge on this native family. A separate shared-clock control uses 5101, whose orders are \(1275,425\). Two ordered fibres have identical collision \(241/4096\) modulo 17, but collisions \(57/4096\) and \(11/2048\) modulo 289. The shared 17-clock carries real information beyond the dyadic tags.

For the physical transfer, (2) supplies a bound on the limiting collision term in the existing prefix comparison. The existing \(79{,}686\)-tick squared prefix allowance is charged once, through the norm triangle inequality. The short-exponent 5-boundary charge, adaptive \(a^2\) weight, and whole-window denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\) stay in the frozen certificate. The full limiting residual still needs an upper bound of **49,076,240 ticks**. This calculation controls only the stated tower contribution and does not pay that full residual. (see the frozen effective-window certificate #2219 and conditional residual #2233)


Run `python3 -I -B check.py` for independently replayed rational coefficients and ordered clock controls. This pays tower roots which are already omitted and 17-free only; different order tags carry different actual root masses and cannot be charged against the same whole envelope simultaneously.
