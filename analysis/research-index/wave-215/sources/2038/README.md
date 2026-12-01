# Use the cofactor cluster and Jacobi symbol to reject genuine-support candidates

**The cluster at \(t\) gives a stronger discriminator than derivative truncation.** For a genuine support, an odd-prime divisor \(p\) of the literal \(C\) can have even multiplicity at \(t\) in \(\bar P\) only if \(p\) splits in \(\mathbb Q(i)\). An odd multiplicity requires \(G'(t)J(0)\) to be a square modulo \(p\). The literal Jacobi symbol of this latter quantity modulo \(C\) is **\(-1\)**. Thus the even-multiplicity primes must comprise a nonempty part of \(C\). An exact gcd computation on the coefficients of \(P(t+Z)\) extracts that part without factoring \(C\).

This rejects an entire family with \(C\mid P(t)\) and \(\gcd(C,P'(t))=1\), including the explicit irreducible septic below. It also gives a local proof that a genuine support would force \(C\) to be a two-square norm. **No genuine support has been obtained. The original \(T\) and \(C\) remain UNKNOWN.**

### Cluster criterion

Set \(\Delta=G'(t)J(0)\). The literal gcds give
\[
\gcd(C,441\cdot39929)=\gcd(C,\Delta)=1.
\]
For \(p\mid C\), put \(e=v_p(C)\). The simple \(G\)-root \(\gamma_p\) near \(t\) satisfies \(v_p(t-\gamma_p)=e\). Let \(B_t\) be the monic factor containing the support roots reducing to \(t\), and let \(m=\deg B_t\). This is precisely the multiplicity of \(t\bmod p\) in \(\bar P\), even if the monic rational support has negative slopes.

For roots outside this cluster, the evaluation ratios at \(\gamma_p,t\) are principal units. The forced negative \(G\)-word therefore gives
\[
[B_t(\gamma_p)/B_t(t)]=[-1]
\quad\text{in }\mathbb Q_p^\times/\mathbb Q_p^{\times2}.
\]
Inside the cluster, \(H(\alpha)\) has the square class of
\(-\Delta(\alpha-t)(\alpha-\gamma_p)\). Taking norms over all support factors in the cluster gives a square of class
\[
[(-\Delta)^m B_t(t)B_t(\gamma_p)]=[(-\Delta)^m(-1)].
\]
Hence **even \(m\) requires \(p\equiv1\bmod4\)**, including \(m=0\), and **odd \(m\) requires \((\Delta/p)=+1\)**.

There is a further parity gain at inert \(p\). Here \(m\) is odd and \(\Delta\) is square. For a root in the cluster with \(a=v_p(\alpha-t)<e\), the ordinate has unit class \(-\Delta\) after removal of a square. Its component must have even residue degree, so its contribution to the valuation of \(B_t(t)\) is even, as is its degree contribution to \(em\). For \(a=e\), its valuation contribution is exactly \(e\) times its degree. For \(a>e\), the ordinate valuation forces the same congruence modulo two, since the other distance has valuation \(e\). Thus
\[
v_p(P(t))=v_p(B_t(t))\equiv em\pmod2.
\]
The exact square \(P(t)\) forces \(e\) even. This closes the odd-inert case that derivative truncation alone left open, **conditional on a genuine support**.

### Factor-free discriminator

Write \(P(t+Z)=\sum_{j=0}^7 a_jZ^j\). By nested saturated gcds, partition \(C=\prod_{m=0}^7 E_m\), with \(E_m\) carrying the full prime powers at which \(m\) is the first index with \(a_m\not\equiv0\pmod p\). Then a genuine support requires
\[
E_m\equiv1\pmod4\quad(m\ \mathrm{even}),\qquad
\left(\frac{\Delta}{E_m}\right)=1\quad(m\ \mathrm{odd}).
\]
These are checkable necessary tests. The stronger primewise statement is that every even block is supported solely on split primes. Since \((\Delta/C)=-1\), the product \(E_{\rm even}=\prod_{m\ {\rm even}}E_m\) must be nontrivial. For a genuine candidate, it either gives a **proper factor** of \(C\), or equals \(C\) and certifies all of \(C\) is supported on split primes.

In particular, \(P(X)=C^2+(X-t)+(X-t)^7\) is an actual irreducible septic with \(P(t)=C^2\) and \(P'(t)=1\). Its only block is \(E_1=C\), so the literal Jacobi symbol rejects it. The same rejection applies to the whole family with \(C\mid P(t)\) and \(\gcd(C,P'(t))=1\).


### Replay

Run `python3 -B replay.py`. The signed cluster at t forces a primewise split or square test by local multiplicity, with exact Jacobi -1 and a rejected irreducible septic control. A genuine support would imply C is a two-square norm, but no such support or norm decision is obtained.
