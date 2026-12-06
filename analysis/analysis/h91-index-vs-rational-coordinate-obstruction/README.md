# Separate H91 index progressions from rational coordinate formulas

The frozen H91 periods give a sharp obstruction to a construction along a whole arithmetic progression. A quadratic index escapes that obstruction, but a simple root at \(5483\) gives a separate algebraic obstruction to rational coordinate formulas on the quadratic family, even when the formulas can depend on the running index. I found no tenth integer witness. The pinned replay passed the nine positive identities, all 47 negative checks, and the exact \(e=73\) gate.

### What a uniform construction must do

Write \(V(t)=W(Z_{E+St})\), where \(W(Z)=100Z^4+36Z^2+5\). There exists an offset \(a\) for which **every** index \(t=a+Ln\), \(n\ge0\), passes the five named inert-prime parity tests if and only if
\[
2741\mid L,\qquad 32633\mid L,\qquad
\bigl(5483\mid L\ \text{or}\ 617\cdot1327\mid L\bigr),\qquad
\bigl(157\mid L\ \text{or}\ 65267\mid L\bigr).
\]
The smallest such step is **\(76\,998\,796\,081\,043\)**, attained with \(a=0\). Any positive step failing these conditions yields infinitely many genuine failures of two-square representability on **every** offset.

| Inert prime \(\ell\) | Pell period \(d\) | Base roots modulo \(d\) | Unique lifts to \(\ell^2\), projected modulo \(\ell\) |
|---:|---:|---|---|
| 5483 | 2741 | 1790, 2695 | 2580, 461 |
| 14551883 | \(1327\cdot5483\) | 1605464, 5766729 | 9685495, 10704570 |
| 20298067 | \(617\cdot5483\) | 2449029, 2927352 | 9494677, 13284566 |
| 65267 | 32633 | 8118, 24010 | 50618, 43679 |
| 20493839 | \(157\cdot65267\) | 2925984, 4478217 | 16268245, 12428520 |

Every row has two unit divided slopes and distinct lifted projections. If \(\gcd(L,d)=1\), both base roots occur on every progression of step \(L\). When \(\ell\nmid L\), the progression visits every next digit over each base root, so some hits have exact valuation one. When \(\ell\mid L\), the progression fixes \(t\bmod\ell\). Its fixed residue can match at most one lifted projection, so all hits of the other base root have valuation one. In either case, the failures recur in a congruence class of \(n\). This proves necessity row by row. For sufficiency choose \(a=0\). At every prime divisor of every listed period, both corresponding base roots project to nonzero residues, so sharing any such divisor with \(L\) avoids both roots.

### A quadratic escape and its algebraic limit

The actual frozen family **\(t=489+n^2\)** makes \(V(t)\) a unit at all five primes for every integer \(n\). To see this, project the base roots onto \(2741,5483,32633,157\), respectively. Each projected root minus \(489\) is a nonzero nonsquare in its field. This family still contains a genuine obstruction outside the five tests. At \(n=160\), \(t=26089\) and
\[
V(26089)\equiv145\cdot1439\pmod{1439^2}.
\]
Hence that particular protected value is not a sum of two squares.

There is also a barrier that applies to the **whole quadratic family**. Put \(K=\mathbb Q(\sqrt{250})\) and \(T_n=\gamma^{E+S(489+n^2)}\). For any two fixed rational functions \(A,B\in K(N,T)\),
\[
A(n,T_n)^2+B(n,T_n)^2=V(489+n^2)
\]
can hold at only finitely many nonnegative integers \(n\) where the formulas are defined. The same conclusion holds with \(5V\) on the right, the quantity needed for the \(+25\) objective. In fact, the proof applies to any nonnegative integer index sequence \(t(n)\) with \(t(n)/\log n\to\infty\).

Here is the obstruction. For \(Z=(T-T^{-1})/(2\sqrt{250})\), direct substitution gives
\[
10000T^4 W(Z)=P(T):=(T^4+178T^2+1)^2+17600T^4.
\]
On the actual \(5483\)-root address \(t=1790\), evaluation using \(\sqrt{250}\equiv1335\bmod5483\) gives \(T\equiv1932\). At this residue \(P=0\) and \(P'=3084\bmod5483\). Hensel lifting gives a root of \(P\) in \(\mathbb Q_{5483}\) under the embedding \(K\hookrightarrow\mathbb Q_{5483}\). Its minimal polynomial \(f\) over \(K\) occurs once in \(P\). The residue field \(K[T]/(f)\) embeds in \(\mathbb Q_{5483}\), so it contains no square root of \(-1\). That remains true after adjoining the indeterminate \(N\). Thus at the \(f\)-valuation in \(K(N,T)\), a sum of two rational squares has even valuation. If the two summands have equal valuation, cancellation of their leading residues would require a square root of \(-1\). Both \(W(Z)\) and \(5W(Z)\) have valuation one.

Finally, clear denominators in a proposed formula. Any resulting nonzero polynomial in \(N,T\) is eventually nonzero at \((n,T_n)\). Its highest power of \(T\) has a nonzero polynomial coefficient in \(n\), and that term dominates all lower powers because \(T_n\) grows faster than every power of \(n\). Infinitely many exact specializations would therefore imply the forbidden rational identity. This leaves isolated integer representations and constructions with additional arithmetic parameters open.


### Replay

Run `python3 -I -B replay.py protected.py`. Exact five-prime progression criterion, an actual quadratic escape with a separate inert failure, and simple-root obstruction to fixed rational square-coordinate identities even with an index parameter. Protected 9/47/e73 replayed. No tenth positive.
