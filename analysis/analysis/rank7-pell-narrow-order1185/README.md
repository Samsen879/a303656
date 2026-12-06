# Characterize the literal Pell split via a norm-1185 narrow class

Verifies exact fourth power of the oriented real quadratic ideal J of norm 1185. Exact narrow order four would certify a proper Pell split, and a separate mod-5 criterion applies only to a certified global unit. No actual order-four proof, unit or literal factor. C/T still UNKNOWN; root exact controls passed.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I verified an exact fourth-power relation for a literal ideal of norm \(1185\). Its narrow class has order \(1,2,\) or \(4\). **Order \(4\) is equivalent to the existence of a positive Pell unit that splits \(C\).** I also obtained a sufficient test using a single residue modulo \(5\) of a certified global unit. Neither test has yet produced a literal factor.

### The ideal of norm \(1185\)

Put \(D=CN\), \(\theta=\sqrt D\), \(k=2370/2=1185\), \(M=(C+N)/2\), and \(w=(1+\theta)/2\). In the real quadratic order \(\mathbb Z[w]\), let
\[
J=(1185,w-16),\qquad \mathfrak n=(N,\theta).
\]
The exact relations are
\[
\left(\frac{N+\theta}{2}\right)=\mathfrak n J^2,\qquad
\left(\frac{M+\theta}{2}\right)=J^4.
\]
To verify them, the polynomial of \(w\) is \(F(z)=z^2-z-(D-1)/4\). At \(r=(1-N)/2\) and \(s=(1-M)/2\), it satisfies \(F(r)=-Nk^2,\ F(s)=k^4\), with \(r\equiv s\bmod k^2\) and \(r\equiv16\bmod k\). At primes of \(k\) the roots are simple, so these congruences give the oriented ideal powers. At \(N\), the valuation of \(D\) is one, and \(\mathfrak n\) is the invertible ramified ideal of norm \(N\). The displayed element norms account for all support.

The generator of \(J^4\) is totally positive. The generator of \(\mathfrak n J^2\) has opposite real signs. Thus \(J^2\) is narrowly principal exactly when \(\mathfrak n\) has a generator of norm \(-N\). This is equivalent to \(Ca^2-Nb^2=1\). In one direction use \(Nb+a\theta\). In the other direction an integral generator in the basis \(1,\theta\) has constant coefficient divisible by \(N\). If the generator is \(\delta=(u+v\theta)/2\) with \(u,v\) odd, then \(N\mid u\), and
\[
\frac{\delta^3}{N}
=\frac{u(u^2+3N)}{2N}+\frac{v(u^2+N)}{2N}\theta
\]
is integral in that basis and still has norm \(-N\).

The previous positive-Pell classification makes \(Ca^2-Nb^2=1\) equivalent to failure of all positive units to split the literal \(C\). Therefore exact narrow order \(4\) for \(J\) would certify that the fundamental positive unit gives a proper split. The verified fourth-power relation alone leaves the order unresolved.

### A sufficient residue test for a global unit

For an odd prime \(p\nmid D\), reduce a **certified global positive norm-one unit** \(\epsilon=x+y\theta\) modulo \(p\), and put
\[
\sigma_p(\epsilon)=\epsilon^{(p-(D/p))/2}\in\{1,-1\}.
\]
If the fundamental unit has the uniform branch, it is \(\delta^2/N\) for a generator \(\delta\) of norm \(-N\). At split \(p\), the sign is \((N/p)=(C/p)\). At inert \(p\), \(\delta^{p+1}=-N\), and the sign is \(-(N/p)=(C/p)\). Hence for any finite panel, a uniform fundamental unit allows only the **all-positive vector** or the vector \(((C/p))_p\) on its powers.

For the literal primes \(3,5,79\), the latter vector is \((-1,+1,-1)\). In particular, **\(\sigma_5(\epsilon)=-1\) on an actual global unit is sufficient**. Its residue \(x\bmod C\) then gives the proper saturated factors \(\gcd(x-1,C)\) and \(\gcd(x+1,C)\). A local norm-one point or rational norm-one element alone is insufficient: the replay constructs one on the literal radicand with \(\sigma_5=-1\).

The controls recover \(145=5\cdot29\) with a split-prime mismatch and \(1505=5\cdot301\) with an inert-prime mismatch. The latter split is invisible at \(19\), so a matching bit is inconclusive. The true two-square norm \(1769=13^2+40^2\) exhibits the uniform branch. These tests do not change the earlier global impossibility of an **integral** norm-\(-1\) unit, or the original two-square verdict.

### Standalone replay

Run `python3 -I -B check.py` in this directory.
