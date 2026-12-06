**The low-\(er\) full resonances can be grouped by the total removed divisor \(m=dr\).** For each small \(m>1\), the full-resonance term cancels exactly against its partial-resonance partners, at each frequency and each endpoint. The isolated full-resonance tail \(m\ge(\log X)^4\) is \(o(Y/\log X)\). With the actual centered weights, the surviving \(m=1\) term is still the original near-balanced physical discrepancy.

### Exact cancellation at fixed \(m\)

Keep the native \(W=695533608\), address \(644012603\), shifts \(s=3^{10}+5^8,\ t=3^{12}+5^8\), and the original power boxes and half-open window \((X,X+Y]\). Take \(Y\ge X/(\log X)^C\) with fixed \(C\). Work after the squarefree support reduction. The original separated weights, including the actual \(h_I,h_J\), remain evaluated at \(u,v\).

On an original dyadic block retain \(H=\lceil(UV/X)X^{.001}\rceil\). Write \(u=dq\), put \(e=(d,k)\), \(A=d/e\), and let \(r\mid q\) be the divisor from primitive inversion. Group by
\[
m=dr,\qquad Q=u/m,\qquad er=m/A.
\]
The phase is common to all these factorizations of \(m\). For compatible \(Q,v\), let \(R\bmod P\), \(P=WQv\), be the literal CRT root for \(Q\mid N-s,\ v\mid N-t\) and the native address. Then
\[
\Phi_T\equiv \frac{T-t}{Wuv}+\frac{B\bar m}{WQ}
\equiv\frac{T-R}{mP}+\frac c m\pmod1,
\qquad
B=(t-R)/v,\quad c\equiv-B\overline{WQ}\pmod m.
\]
In particular \(B\equiv(t-s)\bar v\bmod Q\). This uses the actual determinant and both endpoints.

The coefficient before the common phase is
\[
\frac{\mu(r)c_d(k)c_r(k)}{dr}=\frac{\mu(r)c_m(k)}m,
\]
since \(m\) is squarefree. At fixed \(m,A,k\) the possible \(e\) are precisely the divisors of \((m,k)\), provided \(A\mid m/(m,k)\). Summing \(\mu(r)=\mu(m/A)\mu(e)\) over them gives zero unless \((m,k)=1\). The resulting coefficient is
\[
\boxed{\ \frac{\mu(A)}m\,1_{(m,k)=1}\ }.
\tag{1}
\]
The cutoff \(er\le H\) preserves this identity because \(er=m/A\) is constant throughout the sum over \(e\).

The central, projection-grid, rational-center and \(q\le X^{.481}\) exceptions can be restored at their existing \(O_W(X^{.9995})\) cost before this grouping. Their estimates allow the original \((u,j_{\rm dual},k)\) masks. The \(q=1\) mode is included in the central exception. With \(A\le X^{.001}\), it contributes nothing to the nonzero polynomial in any event, since \(q=1\) would require \(e=d/A=u/A>H\).

For \(1<m\le X^{.001}\), every \(A\mid m\) is present under \(A\le X^{.001}\), \(m/A\le H\). Equation (1) therefore sums to zero by \(\sum_{A\mid m}\mu(A)=0\). **The isolated \(A=1\) term can be nonzero.** The cancellation is with its \(A>1\) partners, using the same actual weight \(h_I(u)h_J(v)\).

### Size of the isolated full-resonance tail

For \(A=1\) the fused coefficient is \(m^{-1}1_{(m,k)=1}\). Write \(D(Q,w)\) for the literal compatible count on \((X,X+Y]\) minus its compatible CRT term \(Y/(WQw)\). Finite shift averaging of the sawtooth gives the physical version of (1),
\[
\frac{\mu(m)\mu(A)}{m^2}
    \sum_{j\mid m}\mu(j)j\,D(Q,jv).
\tag{2}
\]
For \(m>1\) the slopes in (2) cancel. On a literal hit with \(z=(N-t)/v\), the physical weight is \(\mu(A)c_m(z)/m^2\).

Here are the quantitative bounds needed to use (2) across the full boxes.

- Discard \(er>H\) as complete discrepancies by the preceding resonance switch. For retained \(A\le X^{.001}\), \(Q\gg X^{.445}\). The finite shift averages for the new \((m,k)=1\) projection have total absolute averaging weight at most \(\tau(m)\). Unweighted inner completion bounds their positive Vaaler errors by \(O_W(X^{.999+o(1)})\) after summation. The constant term costs \(UV/H\). The nonzero exponent is at most \(.553+.553-.445/2+.001=.8845\), with divisor factors absorbed. [Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2), [composite Weil bound, Pascadi Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0)
- On \(m\asymp D\), use \(|c_m(z)|\le\sum_{j\mid(m,z)}\varphi(j)\). Summing \(1/m^2\) over the multiples of \(j\) costs \(O(1/(Dj))\). The remaining literal count with \(jv\mid N-t\) and \(Q\mid N-s\) is \(O_W(Y/j+X^{.946})\). To see this, complete the unweighted progression \(jv\) with cutoff \(X^{.160}\). Its scales satisfy \(QjV\ll UV\) and \(Q\gg X^{.445}\). The largest moving nonzero exponent is \(1.160-.445/2=.9375\); the constant term has exponent at most \(.944\). This leaves \(O_W(Y\log(2D)/D+X^{.946})\) per dyadic block.
- For the isolated full resonance this gives
  \[
  O_{C,W}\!\left(X^{.9995}
       +Y(\log X)^2\frac{\log(2D_0)}{D_0}\right)
  \quad(m\ge D_0).
  \]
  Taking \(D_0=(\log X)^4\) gives \(o(Y/\log X)\).
  For the combined \(A\)-sum there is at most an extra \(\tau(m)\). Use \(\sum_{m\asymp D,\ j\mid m}\tau(m)/m^2\ll\tau(j)\log(2D)/(jD)\). The \(Y\)-term then has \((\log(2D_0))^3\) in the numerator. Taking \(D_0=X^{.001}\), together with the preceding bound for \(A>X^{.001}\), makes the combined tail \(O_{C,W}(X^{.9995})\).

Consequently the combined switched terms with \(m>1\) cancel or have a power-saving aggregate bound. At \(m=1\), (2) is \(D(u,v)\) itself. This identifies the remaining signed problem without providing a bound on that physical correlation.

### Transport of the actual \(h\) on isolated small resonances

There is also an exact way to retain the arithmetic of \(h\) when inspecting the isolated \(A=1\) terms for \(m\le(\log X)^4\). Let \(g_I\) be the original cell mean of \(f=\mu_-\), \(h_I=f-g_I\), and \(M\) the original projection modulus. Set
\[
f_m(Q)=f(Q)1_{(Q,m)=1},\qquad
h_m=f_m-\Pi_m f_m ,
\]
where \(\Pi_m\) averages on the original bins divided by \(m\), in residue classes modulo \(M/\gcd(M,m)\). The pointwise identity is
\[
h_I(mQ)=f(m)h_m(Q)+
  \bigl[f(m)\Pi_m f_m(Q)-g_I(mQ)\bigr].
\tag{3}
\]
The bracket is the difference between the mean on original-cell multiples of \(m\) and the mean on the whole original cell. It is cellwise constant in \(Q\).

In the **full signed discrepancies** (2), this permits replacing \(h_I(mQ)1_{\mathrm{sf}(mQ)}\) by \(f(m)h_m(Q)\), in aggregate for \(m\le(\log X)^4\), at cost \(O_W(X^{.99})\). Specifically, apply one-sided completion to the scaled cell means. For the old mean with the squarefree and coprimality restrictions, expand \((Q,m)=1\) by divisors of \(m\) and truncate the squarefree expansion at \(X^{.04}\). The progression completion costs \(X^{.924+o(1)}\) per term and the positive square tail costs \(O_W(X^{.97})\), with the polylogarithmic dilations absorbed in the margins. Then insert the new mean by one-sided completion again. Thus the isolated small-\(m\) transport keeps a concrete centered arithmetic coefficient, and its split-\(m\) terms have power-saving aggregate cost. This does not estimate the remaining inert \(h_m\) discrepancies individually.


Run `python3 -I -B verify.py` for independently reproduced native modal controls. Asymptotic switch bounds remain scoped in the declared masks and pending independent audit. The surviving m=1 term is the actual original discrepancy, not estimated here.
