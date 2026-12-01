# Exact nonresonant physical phase switch and large-cofactor estimate

### New result: remove the nonresonant cofactors \(d\ge(\log X)^5\)

Keep \(W=695533608\), \(a=644012603\), \(s=3^{10}+5^8\), \(t=3^{12}+5^8\), the original near-balanced boxes and \(X/\log^C X\le Y\le X\). In either orientation, apply the preceding squarefree support reduction **first**. Write the outer modulus and dual numerator as \(u=dq,\ j=db,\ (b,q)=1\). On the retained primitive set \(q>X^{.481}\), the signed contribution of
\[
(d,k)=1,\qquad d\ge D_0\ge2
\]
is
\[
O_{C,W}\!\left(X^{.9995}+
     Y(\log X)^3\frac{\log(2D_0)}{D_0}\right).
\tag{1}
\]
This holds for bounded separated weights with squarefree outer support, including the actual centered coefficients after that reduction. Hence \(D_0=(\log X)^5\) gives \(o(Y/\log X)\) on the **full power boxes**. The bound applies to the signed endpoint difference. The full positive Vaaler majorant retains its separate \(O_W(X^{.999+o(1)})\) bound.

#### Exact switch to the opposite physical quotient

Temporarily restore all reduced \(b\bmod q\). The earlier central, grid and rational-center bounds allow the extra restriction on \((u,j,k)\), so removing those windows again costs \(O_W(X^{.9995})\). Put \(\Delta=t-s\). Primitive Fourier inversion for squarefree \(q\) gives
\[
\frac1q\sum_{b\bmod q}^{*}S(k\Delta\overline{Wd},-b;q)e_q(bv)
=
\sum_{r\mid q}\frac{\mu(r)c_r(k)}r\,
 1_{(v,Q)=1}e_Q(k\Delta\overline{Wdr}\,\bar v),
\qquad Q=q/r.
\tag{2}
\]
Indeed, expand \(1_{(b,q)=1}\) as \(\sum_{r\mid(b,q)}\mu(r)\). Summing \(b\) divisible by \(r\) forces the inverse variable to equal \(v\bmod Q\), and its remaining unit coordinate gives \(c_r(k)\). The outer Ramanujan factor from \(d\) is \(\mu(d)/d\) throughout \((d,k)=1\).

For a term in (2) with compatible \(Q,v\), let \(P=WQv\) and let \(R\bmod P\) satisfy
\[
R\equiv a\bmod W,\qquad R\equiv s\bmod Q,\qquad R\equiv t\bmod v.
\]
Write \(B=(t-R)/v\), \(l=dr\), and \(c\equiv-B\overline{WQ}\pmod l\). After combining the phase modulo \(W\), the inverse phase modulo \(Q\), and the moving endpoint, the argument is exactly
\[
\Phi_T\equiv \frac{T-t}{Wuv}+\frac{B\bar l}{WQ}
       \equiv \frac{T-R}{lP}+\frac{c}{l}\pmod1.
\tag{3}
\]
The second identity is inverse reciprocity. The first keeps the literal determinant: \(B\equiv\Delta\bar v\bmod Q\) and \(B\equiv(t-a)\bar v\bmod W\).

Use \(\psi(x)=\{x\}-1/2\) with its right-hand value at integers. The multiplier \(1_{(k,d)=1}c_r(k)\) acts on \(\psi\) by
\[
\sum_{y\bmod r}^{*}\sum_{h\mid d}
       \frac{\mu(h)}h\,\psi\!\left(h(\Phi_T+y/r)\right).
\tag{4}
\]
This follows from the finite shift average for \(h\mid k\), which holds also at jumps. The linear slopes cancel because \(d>1\). A jump in (4) occurs at a **physical integer** \(N=R+Pj_0\) when \(j_0+c+dy\equiv0\bmod dr/h\). Set \(z=(N-t)/v\). The congruence modulo \(r\) selects one unit \(y\) exactly if \((z,r)=1\), and the congruence modulo \(d/h\) is \(d/h\mid z\). The sum of the surviving coefficients is \(c_d(z)/d\). Thus the negative difference of (4) at the two endpoints, including the factors from (2), has the exact weight
\[
\frac{\mu(d)\mu(r)}{d^2r}\,
1_{(z,r)=1}c_d(z)
\tag{5}
\]
on each such \(N\in(X,X+Y]\). The original separated weights are still evaluated at \(u=drQ,v\). The switch moves the Ramanujan sum onto the opposite physical quotient. It does not identify the switched hits with the original \(u,v\) incidences.

#### Summing the switch

For \(r>X^{.12}\), stay in the finite Fourier polynomial. The estimate \(\sum_{1\le |k|\le H}|c_r(k)|/|k|\ll\tau(r)\log(2H)\) gives \(O(X^{.984+o(1)})\), using \(UV\le X^{1.104}\) and the factor \(1/r\). For \(r\le X^{.12}\), \(Q>X^{.361}\). Replacing the shifted polynomial by (4) costs \(O(X^{.999+o(1)})\). To see this, take the full positive Vaaler errors **after** applying the shifts \(y/r+\nu/h\). Their total shift weight after \(1/(dr)\) is at most \(\tau(d)/d\) per \(r\). For each shift, unweighted inner completion modulo \(Q\) costs \(\sqrt Q+V/\sqrt Q\), up to divisor factors and the endpoint variation \(X^{.001}\). The worst summed nonzero exponent is \(.553+.553-.361/2+.001=.9265\). The constant terms cost \(UV/H\), with \(H=\lceil(UV/X)X^{.001}\rceil\). This controls the error at both moving endpoints. [Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2), [Composite Weil bound, Pascadi Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)

For \(d\asymp D\), use \(|c_d(z)|\le(d,z)=\sum_{e\mid(d,z)}\varphi(e)\). After summing \(1/d^2\) over multiples of \(e\) in the block, the cost is \(O(1/D)\) per \(e\le2D\). Count the remaining condition \(e\mid z\) as the literal divisibility \(ev\mid N-t\). For fixed \(r,D\) the possible \(Q\) occupy a bounded number of dyadic blocks since \(drQ\asymp U\). On each such block the count with \(Q\mid N-s,\ ev\mid N-t\) is
\[
O_W(Y/e+X^{.982}).
\]
For this estimate, complete the inner progression \(ev\) with \(H_0=\lceil X^{.160}\rceil\). The progression restriction is an additive-character average. With \(Q\asymp Q_0\), the nonzero-mode bound, up to \(X^{o(1)}\), is
\[
Q_0^{3/2}(1+eV/Q_0)
       \left(1+\frac{H_0X}{Q_0eV}\right).
\]
Here \(eQ_0\ll U/r\) and \(Q_0\gg X^{.361}\). The four exponents are bounded by \(.8295,.9235,.8865,.9795\). The constant term costs at most \(Q_0eV/H_0\ll X^{.944}\). The exact CRT term is \(O_W(Y/e)\).

It follows that the block costs \(O_W(Y\log(2D)/D+X^{.982})\) before the factor \(1/r\) in (5). Sum the dyadic \(D\ge D_0\), the harmonic \(r\)-sum and the \(O((\log X)^2)\) original dyadic box pairs to obtain (1).

### Literal controls for the new switch

I ran three original-box controls at \(X=10^{22}\), all with \(d=23,\ r=43\) and a retained primitive \(b/q\). They give switched values \(1_{(z,r)=1}c_d(z)=-1,22,0\), respectively. Only the first is an original \(u,v\) hit. In the second the switched contribution is nonzero even though the original \(u\)-divisibility fails. The verifier checks both full and adjacent half-open windows and the native floors in both orientations.


`python3 -I -B switch.py` reproduces the three actual signed controls and native endpoint floor tests. The power-saving derivation is recorded for independent analytical audit; the arithmetic receipts alone are not a proof of the asymptotic. Small nonresonant d, the remaining resonant aggregate and total signed correlation remain open.
