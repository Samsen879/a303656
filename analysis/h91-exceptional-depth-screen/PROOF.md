**Any finite cover of the coarse H91 escapes by inert-prime valuation tests must use a first-lift-zero prime larger than \(40{,}538{,}689\) that passes the necessary root condition.** The bound is \(6367^2\), the first lifted modulus of the existing \(6367\)-clock. Through that bound, the only first-lift-zero primes passing the root condition are \(191\) and \(643\). Both can be held at unit values on a progression through the actual escape \(n_e\).

### Exact depth and order restrictions

Put \(E=19+6\sqrt{10}\), so \(B=E^5\), and define \(U_0=0,\ U_1=1,\ U_{k+1}=38U_k-U_{k-1}\). For \(r\notin\{2,3,5\}\), let \(\chi=(10/r)\), \(N=r-\chi\), and \(m_r=\operatorname{ord}_r(B)\). Then the exact lift depth is
\[
s_r=v_r(B^{m_r}-1)=v_r(U_N).
\]
The order of \(E\) divides both \(N\) and \(5m_r\), with quotients prime to \(r\), so binomial lifting gives equal depths for the two powers. In \(E^N=U_NE-U_{N-1}\), the imaginary coefficient is \(6U_N\). The real coefficient is \(1\bmod r\), and the norm identity makes its difference from one have twice the imaginary coefficient’s valuation.

For a single prime to close the whole coarse family, the previous criterion still requires \(m_r\mid2T\) and odd \(v_r(V(j_*,n_e))<s_r\). If \(\chi=1\), then \(m_r\mid(r-1)/2\). If \(\chi=-1\), the two square roots of \(E\) have norm \(-1\), so \(v_2(m_r)=v_2(r+1)\). Since \(v_2(2T)=7\), a nonsplit candidate cannot be \(-1\bmod256\).

### Bounded certificate and simultaneous survival

The deterministic sieve screened all \(616{,}371\) primes in the range satisfying \(r\equiv3\pmod4\) and the necessary condition \((-11/r)=1\), with the separately protected small cases handled by the earlier replay. Quadratic pair powering and independent Lucas doubling agreed at every prime.

| First-lift-zero prime | \(B\)-order | Exact depth | \(V(j_*,n_e)\bmod r\) |
|---:|---:|---:|---:|
| 191 | 19 | 2 | 33 |
| 643 | 321 | 2 | 625 |

Neither order divides \(2T\). To handle these primes in a **finite family**, freeze their unit residues by adjoining their orders to \(D_*\). This pins the additional inert primes \(19,107\). Their actual \(V\)-residues are \(18,34\), and their orders are \(4,53\). Order four is already absorbed, and \(53\equiv1\pmod4\). Thus the protected progression through \(n_e\) has step
\[
D_{\rm bound}=19\cdot107\cdot53\,D_*.
\]
It retains both old valuations at exactly two and the literal fixed-\(w_1\) panel.

The increasing-prime construction now gives a further full arithmetic progression passing **all** inert valuation gates through the cutoff simultaneously, and any prescribed finite collection of additional ordinary inert primes. The full CRT representative was not expanded. The existence proof does not decide whether a larger exceptional prime can close the family, or whether the literal \(w_1\) has a rational ordinate.


