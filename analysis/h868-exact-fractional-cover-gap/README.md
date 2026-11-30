# A certified fractional integrality gap in physical prime-power coverage

**At \(H=868\), the three-reserve fractional relaxation has exact value**
\[
L=\bigl(2^{431}3^{290}7^{152}11^{10}\bigr)^{1/76},
\qquad 226{,}450<L<226{,}451.
\]
It therefore cannot recover the previously certified integer optimum \(M=22{,}191{,}345{,}792\). The exact gap satisfies
\[
97{,}996< M/L <97{,}997.
\]

The fractional cover uses 23 legal physical rows. Dividing their integer multiplicities by 76, the total masses at \(2,3,7,11\) are \(1,1,1,5/76\), respectively. Every earlier shift receives coverage at least one. Thus the cover respects each prime’s one-row capacity and uses only **\(81/76\)** total reserve mass.

### Why the bound is exact for the relaxation

For each row with rejection mask \(A\) and price \(q=p^e\), the replay checks
\[
\prod_{h\in A}W_h\le C_p q^{76},
\qquad W_h,C_p\ge1.
\]
Only the two head credits differ from 1. Their product gives the exact objective
\[
\frac{\prod_h W_h}{\prod_p C_p}
=2^{431}3^{290}7^{152}11^{10}.
\]
These inequalities give the lower bound \(L\), even without a reserve cap. The fractional cover attains it and satisfies the cap of three.

The fractional cover also bounds **every** dual of this form that uses prime credits and a reserve-count multiplier. Multiply its row inequalities with the displayed multiplicities. Each shift’s weight appears at least 76 times, each prime credit appears at most 76 times, and any reserve-count multiplier appears only 81 times, within the \(3\cdot76\) allowed. The same argument applies when the denominator uses the three largest reserve credits: the reserve mass is at most three and each prime has mass at most one.

The row checks cover all depths. At 2, a first rejection at depth \(e\) requires \(a=h+3\cdot2^{e-2}\bmod2^e\). At an odd inert prime, first rejections occur at even depths above occupied parent prefixes, where one unused digit represents all unused digits. With \(L_p\) the maximum pair valuation among shifts and endpoint, the cutoffs are \(L_2+4\) and the first even \(E\) with \(E-1>L_p\), respectively. Above these cutoffs, projection leaves at most one unresolved element. If that element is a rejected shift \(z\), the residue \(z+3\cdot2^{E-2}\) at 2 or \(z+p^{E-1}\) at an odd prime restores its rejection and preserves all other statuses. The first inert reserve prime outside the difference factors is 199. Every such prime has only singleton rejection masks, and the replay verifies the tail inequalities directly using \(199^2\).

### Exact replay

This checks the fractional cover, the dual, and the gap by rational and integer products. It takes the known integer optimum as input and does not repeat the integer search.

Run `python3 verify.py` for exact primal/dual objective equality and bracket checks. Native integer optimum comes from [#576](https://github.com/Samsen879/a303656/pull/576); this is a proof about the specified fractional relaxation, not an estimate of witness size.
