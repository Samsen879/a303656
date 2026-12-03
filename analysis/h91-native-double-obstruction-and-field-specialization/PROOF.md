# H91: a native infinite integer norm obstruction and a specialization test

Use the literal frozen \(E+St\) and six-allocation denominator \(Q=1621(10079\cdot1439\cdot90227)^2\) from [#3205](https://github.com/Samsen879/a303656/pull/3205) and [#3208](https://github.com/Samsen879/a303656/pull/3208). Let \(W=100Z^4+36Z^2+5\) for the native coordinates \(X+Z\sqrt{250}=\gamma^{E+St}\), \(X^2-250Z^2=1\). Let \(t=t_0+T_0u\) on the existing locked line. The replay pins the original source containing \(E,S,\gamma\), and gives the exact \(t_0,T_0\) in source.

**Theorem.** Every \(u=217561979186802+404051463271823j\), \(j\ge0\), has exact valuations \(v_{5399}(W/Q)=v_{10531}(W/Q)=1\). Both primes are unramified and inert in \(\mathbb Q(\sqrt{11})\). Inert valuations of a norm in this field are even, so each prime separately rules out the cofactor norm required by all six allocations, on this infinite progression of original indices.

The checker replays both entire tame clock periods and the Pell jump for each progression modulo \(p^{e+1}\). If that jump is the identity, the residue of \(W\) is constant modulo \(p^{e+1}\) along the progression. Nonzero normalized residues therefore certify exact depth, not just divisibility. With the same two tame labels, the second, third and fourth CRT rows in the receipt give depths \((2,1),(1,2),(2,2)\); the last is a negative control for either valuation obstruction. A pass is not evidence of norm representability.

### When a field root is a native specialization

Set \(K=\mathbb Q(\sqrt{10})\), \(L=K(\sqrt{11})\), \(T=\gamma^{E+St}\), and \(G(T)=10000T^4W\), the inherited identity from #3208. For an odd prime \(p\nmid110\), suppose the native unit \(T\) on a place of \(K\) above \(p\) reduces to a simple root of \(G\), and let \(\zeta\) be its Hensel lift. Since the remaining factor is a unit and the extension at \(p\) is unramified,
\[
 v_p(W/Q)=v_{\mathfrak p}(T-\zeta)-v_p(Q).
\]
The odd *adjusted* depth proves a relative \(L/K\) obstruction at that place only when \(11\) is nonsquare in the place's residue field. The integer norm over \(\mathbb Q\) instead tests the Legendre symbol \((11/p)\), which can differ in degree two. At 5399 the checker independently matches the native unit and simple root modulo \(5399^2\), with normalized difference 3987. At 10531, both 10 and 11 are nonsquares over \(\mathbb F_p\), but \(10\cdot5775^2=11\bmod p\), so \(L/K\) splits locally. The integer odd valuation remains genuine.

There is also an all-depth native test. On \(u=a+dk\) for a root residue and a tame period \(d\), let the period jump have first nonzero digit \(1+p^h b\sqrt{250}\bmod p^{h+1}\), \(p\nmid b\), \(h\ge1\). For \(p\notin\{2,3,5,11,23\}\) the coefficient \(bX_aW'(Z_a)\) is a unit: at \(W=0\bmod p\), \(25W=(50Z^2+9)^2+44\) excludes \(W'=0\); \(X=0\) would instead give \(W=3036/625\). For odd \(p\), a jump raised to \(p^r\) has the same normalized first digit at depth \(h+r\) by the binomial expansion. If the initial depth is less than \(h\), it is fixed throughout the tame class. Otherwise adjusting the next digit of \(k\) changes \(W/p^{h+r}\) with the same unit slope at every stage. Thus the successive digits determine a unique \(p\)-adic center \(\kappa\), with \(v_p(W)=h+v_p(k-\kappa)\) away from an exact zero. The known denominator is then subtracted. At the content prime 90227 the jump begins at depth 3 but \(W\) has fixed depth 2, which disappears after dividing by \(Q\).

An auxiliary field root need not be on the native orbit. The two quartic certificate primes [#3344](https://github.com/Samsen879/a303656/pull/3344) have \(W\equiv5\bmod37\) and \(W\equiv8\bmod1721\) for the entire locked clock. No original integer witness, orientation change, or full classification is claimed.

To replay, obtain the pinned public file `h91_first_joint_odd_veto.py` from the source package in [#3208](https://github.com/Samsen879/a303656/pull/3208), then run:
```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B verify.py "$PINNED_NATIVE_SOURCE" | cmp EXPECTED.txt -
```
