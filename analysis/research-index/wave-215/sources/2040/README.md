# Extract a proper split divisor conditionally and delimit the all-split local method

**A genuine candidate with \(\gcd(C,P(t))>1\) and \(0<|P'(t)|<C\) would yield a proper split divisor of the literal \(C\)** by gcd arithmetic. The derivative bound holds whenever \(P'(t)\ne0\) and the coefficients of \(P\) have absolute value at most \(2^{682}\).

There is also a strict limit to the local method. I constructed an irreducible rational septic with \(P(t)\) an exact integer square, a square coefficient denominator, seven real roots admitting ordinates, and the positive signed words at \(23,31,47\). Its local tests at **all** primes dividing the literal \(C\) pass if and only if **every prime divisor of \(C\) splits in \(\mathbb Q(i)\)**. Thus the tested constraints leave the all-split possibility open. **The original \(T\) and \(C\) remain UNKNOWN.**

### Extracting a proper split divisor

Let \(E_m\) be the product of the full prime powers of \(C\) at which \(t\) has multiplicity \(m\) in \(\bar P\), computed by the preceding saturated Taylor gcds. Put \(E_{\rm even}=\prod_{m\ \mathrm{even}}E_m\). For a genuine support, all primes in \(E_{\rm even}\) split. The literal Jacobi symbol
\[
\left(\frac{G'(t)J(0)}{C}\right)=-1
\]
forces \(E_{\rm even}>1\).

Now assume \(\gcd(C,P(t))>1\). If \(E_0>1\), then \(E_0\) itself is a proper split divisor, since at least one prime of \(C\) divides \(P(t)\). If \(E_0=1\), every prime in \(E_{\rm even}\) has multiplicity at least two, so it divides \(P'(t)\). Therefore
\[
1<\gcd(E_{\rm even},P'(t))\le |P'(t)|<C.
\]
This gcd is a proper split divisor even when \(E_{\rm even}=C\). The **ordinary gcd** matters here. A bound on \(|P'(t)|\) does not rule out its being divisible by every prime of a nonsquarefree \(C\).

The height assertion follows from \(|P'(t)|\le 28t^6 2^{682}<C\). These are conditional extraction rules for genuine supports. A proper numerical gcd is a factor regardless of provenance, but a panel pass cannot certify that the gcd is supported only on split primes.

### Exact all-even control on the literal \(C\)

The construction imposes
\[
P(X)\equiv1\pmod C,\qquad C^2\mid D,\qquad P(t)=s^2.
\]
At any \(p\mid C\), every root of \(S=P/D\) has negative valuation. Indeed an integral root would contradict the constant unit reduction of \(P\). The literal gcd \(\gcd(C,J_6)=1\) ensures the ordinate on such a root has square class \(-1\). If \(p\) splits, every component passes. If \(p\) is inert, some component has odd residue degree because the total degree is seven, and that component fails.

All branch roots are integral at these primes, so \(P(\beta)/P(t)\) is a principal unit. At a split prime this passes both the negative \(G\)-word and positive sextic word. Thus the construction is an exact local control for the all-split alternative, without identifying any factor of \(C\).

The real roots are placed in seven disjoint intervals immediately below \(t\), with \(G>0\) and \(J(X-t)>0\) throughout. They give actual real ordinates. The unique real \(G\)-root is negative, so it also has the required negative ratio. The literal sextic has no real root.


### Replay

Run `python3 -B replay.py`. A genuine bounded candidate with nontrivial P(t) gcd yields an ordinary proper split divisor. Exact irreducible septics pass the selected signed panels and all cofactor tests iff C is all split; these are local controls, not rational supports or a decision of original C.
