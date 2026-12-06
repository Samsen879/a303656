I certified a new prime factor \(q=389178389\) of the auxiliary \(W\), with \(v_q(W)=1\). It gives an exact restriction on the individual factor allocations. Combining those allocations over the entire remaining 372-bit block gives a second restriction, \( \gcd(X^2,C)\equiv1\pmod4\), for every primitive rational point of the frozen quartic. **Literal \(C\) and the genus-16 target remain UNKNOWN.**

### Certified split and forced allocation

Keep \(P=39929,\ T=PC,\ r=\lfloor\sqrt T\rfloor,\ M=T-r^2\), and write
\[
M=3ABqR,\qquad A=1327,\quad B=2287.
\]
One seeded ECM curve on \(W=M/(3AB)\), with bounds \(10^4,10^5\), found \(q\). The replay verifies primality by trial division and checks the exact quotient and coprimality. A separate 16-curve budget at the same bounds yielded no further divisor of \(R\).

For a rational point, normalize \(X,Z\) to coprime integers. Set \(g_C=\gcd(X^2,C)\) and \(g=\gcd(X^2,T)=P^e g_C\). Write the two signed factors as
\[
X^2-TZ^2=\eta\,3g\,d_1u^2,\qquad
X^2-4TZ^2=\eta\,3g\,d_2v^2,
\]
where \(d_1d_2\) is the squarefree kernel of \(M\). Write \(d_1=D\delta\) and \(d_2=D'\delta'\), with
\[
D=3^a A^b B^c q^j,\qquad DD'=3ABq,\qquad
\delta\delta'=\operatorname{sf}(R).
\]
Put \(U=\eta g_C\delta\). The exact character equations are
\[
\begin{array}{c|ccccc}
\ell&3&A&B&P&q\\ \hline
(U/\ell)&(-1)^{e+j}&(-1)^{e+a+b+j}&(-1)^{e+a+b+c}
&(-1)^{1+e+a+b+c}&(-1)^{j+a+b}.
\end{array}
\]
For the new column, \(T\) is a nonzero square modulo \(q\) and \(q\equiv1\pmod4\). The factor prime to \(q\) reduces, after removing \(3\), to a square times \(T\) or \(-T\). If \(q\) goes into \(d_1\), passing from the unit \(d_2\) to \(d_1/q\) introduces \((M/q\mathbin{/}q)=-1\), where the numerator is the integer \(M/q\). The symbols of \(3,A,B,P\) at \(q\) are \(-1,-1,+1,+1\), giving the stated column.

In particular,
\[
(-1)^j=(U/q)(U/3)(U/A).
\]
This determines the \(q\)-allocation even when \(\delta\) is a proper subblock of \(R\). In the restricted class \([g_C]=[C]^f,\ [\delta]=[R]^w\), it forces **\(j=w\)**. The remaining equations give \(\eta=(-1)^{w+1},\ e=1-f,\ b=a,\ c=w\). Thus the new prime cannot be placed opposite the entire residual block in this class. Eight allocations survive, and the replay constructs both required factor square classes at \(q\) for each.

### Product over the entire residual support

For every prime of \(\delta'\), the first factor is the unit one. For every prime of \(\delta\), the second factor is the unit one. Their reductions give two **separate** Jacobi conditions:
\[
\left(\frac{\eta gD\delta}{\delta'}\right)=1,\qquad
\left(\frac{-\eta gD'\delta'}{\delta}\right)=1.
\]
These apply to any allocation, including a proper split of \(R\). Since \(R\equiv3\pmod4\), its two squarefree subblocks have opposite residues modulo 4. Quadratic reciprocity therefore cancels the cross symbols in the product, giving
\[
1=\left(\frac{\eta gD}{R}\right)
  \left(\frac{-3ABq}{\delta}\right).
\]
The second symbol equals \(\prod_{\ell=3,A,B,q}(\delta/\ell)\). Substituting the table and the replayed symbols modulo \(R\) reduces the product to \((g_C/M)\). Finally \(M\equiv-r^2\bmod g_C\), \(\gcd(r,g_C)=1\), and \(M\equiv1\bmod4\), so
\[
1=\left(\frac{g_C}{M}\right)=\left(\frac{-1}{g_C}\right).
\]
This rules out a common divisor \(g_C\equiv3\pmod4\) across **all** allocations. For the eight grouped survivors the two separate Jacobi conditions still pass. A further test via these equations needs an actual partition of the odd-valuation support of \(R\) or a class relation that retains the two factors independently. The certified prime \(q\) divides \(M\) and is coprime to \(C\).


### Independent replay and scope

`python3 -B verify.py` checks the prime by deterministic trial division, exact valuation in the auxiliary W, full character table and local checks at the new prime for eight grouped allocations. The all-allocation conclusion is the congruence of the common scale, not a conclusion on the original C. The factor is not a factor of C.
