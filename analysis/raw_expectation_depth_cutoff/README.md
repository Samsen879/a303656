**Raw-cost depth optimization has a sharp cutoff bound, and it can save a prime in an actual first-shift certificate.** At \(H=268\), with the other rows frozen, every depth-two 3-row leaves at least one earlier shift. The row \(20\bmod81\) clears all seven remaining shifts. It yields an exact first-shift certificate with modulus \(7{,}683{,}984\), a factor \(361/9\) smaller than the least modulus for a depth-two completion using a fresh inert-prime row under the same frozen tuple.

There is a limit to the raw expected gain. Over any fixed panel, even unlimited depth optimization can reduce the depth-two raw expectation by **less than \(7.15\%\)**. The exact universal multiplier below is sharp.

## Sharp cutoff for raw expectation

At an inert prime \(p\), let \(S_e(\Delta)\) be the raw probability that a uniform endpoint-legal row at depth \(e\) also preserves a shift with \(\Delta=H-h\). Zero passes the local test. Odd depths give the same probabilities as the preceding even depth. For any even cap \(e\ge2\), define
\[
\ell_p(e)=1-\frac{p+1}{p\bigl((p-1)p^e+2\bigr)}.
\]
Then for every even \(E\ge e\) and every \(\Delta\),
\[
\boxed{\displaystyle
\ell_p(e)\le \frac{S_E(\Delta)}{S_e(\Delta)}
\le 1+p^{-e-1}.}
\]
Both constants are sharp as \(E\to\infty\). A unit difference attains the lower limit, and a valuation-one difference attains the upper limit.

**Proof.** There are \(A_e=(p^{e+1}+1)/(p+1)\) legal low residues. On going from \(e\) to \(E\), all lifts of every nonzero legal low residue stay legal. The zero low residue loses a fraction
\[
z=\frac{1-p^{-(E-e)}}{p+1}
\]
of its lifts. Divide the deep counts by \(p^{E-e}\). The legal count becomes \(A_e-z\); the joint count for \(\Delta\) becomes \(A_eS_e(\Delta)-\eta\) with \(0\le\eta\le2z\), since the only possible losses are at the low residues \(0,\Delta\).

For a unit difference the two forbidden sets are disjoint, so \(S_e(1)=2-p^e/A_e\) is the minimum shallow survival probability. Both lift losses occur for a unit difference, giving \(\eta=2z\). Therefore the exact minimum ratio at finite \(E\) is \(S_E(1)/S_e(1)\). The exact maximum is \(A_e/(A_e-z)\), attained at valuation one. Taking \(E\to\infty\) gives the displayed constants.

Now fix the outer panel \(P\), a survivor set of genuine lower shifts, and any common nonnegative weights from other rows. Let \(F_{\rm cap}\) be the minimum raw expected count with depths at most \(e_p\), and let \(F_*\) be the infimum over all depths. Independent row choices multiply the raw probabilities, hence
\[
F_{\rm cap}\prod_{p\in P}\ell_p(e_p)\ \le\ F_*\ \le\ F_{\rm cap}.
\]
The same bound holds after minimizing over a common deterministic-row menu. If the two ends have the same floor, **further depth cannot improve the integer survivor guarantee obtained from the expectation**.

Starting at depth two throughout, the sharp universal multiplier is
\[
\rho=\prod_{p\equiv3\bmod4}\ell_p(2),
\qquad 0.9285<\rho<0.9287.
\]
For the numerical bounds, use the exact factors through 43 and bound the sum of the remaining deficits by
\[
\frac{24}{23}\left(\frac1{47^3}+\frac1{8\cdot47^2}\right).
\]
Sharpness uses genuine shifts. At \(H=4=3+1\), the only lower shift is \(2=1+1\). Its difference is a unit at every inert prime, so increasing finite panels and depths approaches the product lower bound.

### Exact treatment of repeated depth changes

For each \(p\), let \(e_p^\circ\) be the least even depth strictly above every \(v_p(H-h)\) among the remaining lower shifts. Beyond that depth the two exceptional low residues \(0,\Delta\) are always distinct. If \(e=e_p^\circ\), the exact one-coordinate raw mean, holding the other rows fixed, is
\[
F_E=F_e+\frac{z}{A_e-z}\bigl(F_e-2M_{\rm even}\bigr),
\]
where \(M_{\rm even}\) is the mass surviving the other rows whose difference has even \(p\)-adic valuation. Thus every step beyond \(e\) has the same sign, and the minimum on that tail is either at \(e\) or at its limit.

For several primes simultaneously, the expectation is affine in each tail coordinate \(z/(A_e-z)\) separately. Minimizing one coordinate at a time on the closed tail boxes reduces the exact infimum to options \(2,4,\ldots,e_p^\circ,\infty\) at each prime. An infinity option is a limit, and any strict threshold achieved there is achieved by sufficiently large finite depths.

## First-shift certificates and an interior optimum

**A saved prime at \(H=268=3^5+5^2\).** Freeze \(n\equiv(0,0,17)\pmod{(16,49,121)}\). Of the 21 distinct lower shifts, precisely
\[
8,\ 32,\ 86,\ 128,\ 134,\ 152,\ 206
\]
survive. All are \(2\bmod3\), with all three residues \(2,5,8\bmod9\) represented. Thus every depth-two 3-row leaves a survivor. Row \(2\bmod9\) achieves the exact optimum of one, leaving \(128\). Row \(20\bmod81\) leaves zero, because \(20-128\) has valuation three and the other survivors have valuation one against that row.

The uniform raw expectation falls from \(5\) to \(287/61\). Its unlimited-depth infimum is \(14/3\), so no subsequent depth improves the expectation-based floor of four. The exact residue optimum already reaches zero at depth four. These are distinct guarantees.

The depth-two completion uses \(n\equiv147\pmod{361}\) to reject \(128\) at 19. In the specified completion model, 19 is the smallest unused inert prime, and a fresh row needs at least two digits to certify odd valuation. The replay certifies both actual endpoints:
\[
3106208=268+36^2+1762^2,\qquad
225941744=268+470^2+15024^2.
\]
Their certificate moduli are \(7{,}683{,}984\) and \(308{,}213{,}136\), respectively. Every lower shift is excluded by its certificate, so the exact minimum shift is 268 in both cases. Adding multiples of the respective modulus to the first square coordinate gives infinitely many true targets with the same exact minimum.

**A genuine interior optimum at \(H=86=3^4+5\).** Freeze \(n\equiv(0,0,17)\pmod{(32,49,121)}\). The only remaining shift is \(32=3^3+5\), and \(v_3(86-32)=3\). The raw means at depths \(2,4,6,\infty\) are
\[
1,\qquad 60/61,\qquad 540/547,\qquad 80/81.
\]
Depth four is the unique even optimum. The tail formula applies from depth four with \(M_{\rm even}=0\), so further depth strictly worsens the raw mean. Row \(5\bmod81\) also gives a true first-shift certificate at \(21320096=86+909^2+4527^2\).

These results concern constructed targets and the cost of their finite certificates. The prescribed-integer problem remains open. [Sun's original A303656 entry](https://oeis.org/A303656)


## Replay

Run `python cut100.py`. Raw expected cost, existence of a deterministic certificate and prescribed-target representation are distinct. The saved prime result assumes the stated fixed tuple and completion model.
