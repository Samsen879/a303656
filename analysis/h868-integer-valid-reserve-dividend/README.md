# An integer-valid reserve-count cut and exact fractional dividend

**An integer-valid reserve-count cut raises the \(H=868\) lower bound from about \(226{,}450\) to \(213{,}014{,}018\).** The exact optimum of the strengthened fractional relaxation is
\[
L_{\rm cut}
=\bigl(2^{59}3^{24}7^{30}11^{30}19^{24}23^4 31^2\bigr)^{1/15}.
\]
This is between 940 and 941 times the uncut fractional optimum. The previously certified integer optimum, \(22{,}191{,}345{,}792\), is still between 104 and 105 times \(L_{\rm cut}\).

### The cut and its exact price

The count cut needs only the 18 shifts
\[
\{2,4,8,14,26,34,52,86,126,128,134,248,626,634,652,730,734,854\}.
\]
Projecting the full-depth head masks onto these shifts gives 344 residual sets with 17 inclusion minima. None admits a two-reserve geometric cover. Indeed, if two classes cover a residual \(T\), one hits at least \(\lceil |T|/2\rceil\) points. Its prime must divide a pair difference. After removing that class, any two or more remaining points require a *different* allowed prime that divides their common difference gcd. The replay checks this condition on the 17 minima. Thus every physical certificate under cap three uses exactly three useful reserves.

That cut allows a **reserve dividend** \(G\) in the product dual. For every legal row with mask \(A\) and price \(q=p^e\), check
\[
G^{[p\ge7]}\prod_{h\in A}W_h\le C_pq^{30}.
\]
Multiplying the purchased rows now gives \(M^{30}\ge G^3\prod_hW_h/\prod_p C_p\). The replay gives exact rational weights and credits making this lower bound \(L_{\rm cut}^{30}\). A fractional cover with denominator 15 attains it and spends exactly three reserve units.

**The remaining gap persists even with all five prime choices fixed.** The replay also gives a half-weight cover using exactly one unit at each of \(2,3,7,11,19\), with every reserve row at depth two. Its value is \(2^{9/2}3^2(7\cdot11\cdot19)^2\), below the integer optimum by a factor of \(36\sqrt2\). Thus mixing mutually exclusive rows within each prime is itself enough to retain a large gap after enforcing the count and the prime choices.

### Exact replay

The checker uses the all-depth occupied-prefix menus. At 2 the cutoff is \(L_2+4\); at an odd prime it is the first even \(E\) with \(E-1>L_p\), where \(L_p\) is the maximum pair valuation among the shifts and endpoint. Above the cutoff, projection leaves at most one unresolved element. If that element is a shift \(z\) requiring rejection, replacing the residue by \(z+3\cdot2^{E-2}\) at 2 or \(z+p^{E-1}\) at an odd prime restores rejection while preserving the other statuses. Lifts adding no rejection have a cheaper projection. Outside the difference-factor primes, the rejection masks are singletons, and the tail inequality is checked directly at the first such reserve prime, 199.

The replay checks the two-reserve projection, rational dual, and both fractional covers. It takes the previously certified integer optimum as input.

Run `python3 verify.py` for all-depth geometric count cut, exact cover/dual equality and fixed-color mixing countercontrol.
