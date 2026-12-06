The even \(1523\)-clock gives an exact test for a prime that would veto the **entire** surviving subfamily. It also gives an exact residual norm criterion for each point. I have not established that any prime satisfies the uniform-veto test, or that any point satisfies the residual norm criterion.

Keep the fixed-\(j\) slice \(n=n_1+Dk\) from the previous result, and take
\[
k=k_*+Mu,\qquad k_*=336788,\qquad M=761\cdot1523^2.
\]
Throughout this subfamily, the retained panel is unchanged and the valuations at \(199,6367,1523\) are exactly \(2,2,2\).

### What the new clock can change

For a residual prime \(r\), let \(d_r\) be the order of the **squared** old step \(B^{2D}\) modulo \(r\). The squared step suffices because \(Q\) is unchanged by negating the norm-one pair. At any finite depth \(r^e\), the order is \(d_r\) times a power of \(r\). For \(r\nmid M\), an old clock class survives the new restriction exactly when its index satisfies
\[
k\equiv k_*\pmod{\gcd(M,d_r)}.
\]
This is the solvability condition for the congruence \(k=k_*+Mu\) modulo that finite-depth order. In particular, when \(\gcd(M,d_r)=1\), the new clock preserves the entire local orbit and all finite-depth read frequencies. Thus the \(1523\) repair cannot remove an obstruction at such a prime. The clock factor \(761\) is itself harmless: the discriminant of \(100z^2+36z+5\) is nonsquare modulo \(761\), so \(Q\) is a unit there.

### Exact test for a fixed-prime veto

Write \(B^{DM}=X+Y\sqrt{10}\), and let \(Q_*\) be the value at \(k_*\). For a residual prime \(r\) that can have odd valuation, **\(r\) vetoes every point of the even subfamily iff**
\[
\boxed{0<v_r(Q_*)<v_r(Y),\qquad v_r(Q_*)\ \text{odd}.}
\]

Here is why the squared step has to collapse. If \(\xi=x+y\sqrt{10}\) has norm one and \(W=\xi^2\), then
\[
10000W^2Q=P(W),\qquad
P(W)=W^4+356W^3+49286W^2+356W+1.
\]
If \(r\) divides \(Q\) throughout the subfamily, the squared orbit, of order \(d\), is contained among the roots of \(P\). Hence \(X^d-c\) divides \(P(X)\) for some \(c\), and \(d\le4\). The cases above one are tightly restricted:

- \(d=4\) requires \(r\mid\gcd(356,49286)=2\).
- \(d=3\) requires \(r\mid\gcd(49286,356^2-1)=1\).
- \(d=2\) requires \(r\mid356\) or \(r\mid49284\), leaving odd primes \(3,37,89\).

None can supply the residual veto here. The \(3\)-read is a unit, and \(37,89\equiv1\bmod4\) cannot have an odd valuation in \(Q\) at an inert prime of \(\mathbb Q(\sqrt{11})\), since \(Q\) is already a norm from \(\mathbb Q(\sqrt{-11})\).

Thus \(d=1\), so \(B^{DM}\equiv\pm1\bmod r\). Change its sign if necessary, which leaves \(Q\) unchanged, and put \(s=v_r(Y)\). The norm-one identity makes the first coordinate unchanged modulo \(r^{2s}\). Hence \(Q\) is fixed modulo \(r^s\). If \(v_r(Q_*)<s\), its valuation is constant. Otherwise the simple-root tangent gives a unit slope after dividing by \(r^s\). The first two lift digits then realize exact valuations \(s\) and \(s+1\), ruling out constant odd parity. The tangent can vanish at a root only at the already settled primes \(2,3,5,11,23\).

Consequently a **new** fixed-prime veto created by the even clock must have \(1<d_r\mid M\), and it must satisfy \(r^2\mid Y\) as well as the strict valuation inequality above. If \(d_r=1\), raising the old step to the \(r\)-unit \(M\) preserves its first nonzero lift depth, so the invariant-veto status is unchanged. The remaining test is on explicit common prime factors of the anchor numerator and \(Y\). I have not evaluated that common support.

### What remains for the global norm

Write the raw numerator pair as \(a+5b\sqrt{10}\), put \(d=31^{2j}\), and set
\[
V=100b^4+36db^2+5d^2,\qquad R_u=\frac{V}{(199\cdot6367\cdot1523)^2}.
\]
Then \(Q=V/d^2\), and \(R_u\) is an integer coprime to those three primes. Both \(V\) and \(R_u\) are \(5\bmod8\). Also \(31\nmid V\): the raw numerator is a nonzero point on the norm-zero eigenline modulo \(31\), so \(b\) is a unit there and \(V\equiv100b^4\).

The identity
\[
100Q=(100z+18)^2+11\cdot4^2
\]
makes valuations even at primes inert in \(\mathbb Q(\sqrt{-11})\). At \(11\), \(Q\) is a square unit by the same identity. At \(2\), \(Q+44\equiv1\bmod8\), giving a local solution of \(U^2-11\cdot2^2=Q\). Thus the quadratic local-global norm criterion reduces exactly to the ordinary two-square test:
\[
Q\in N_{\mathbb Q(\sqrt{11})/\mathbb Q}\bigl(\mathbb Q(\sqrt{11})^\times\bigr)
\quad\Longleftrightarrow\quad
R_u\text{ is a sum of two integer squares}.
\]
Any failure must come from an **even, positive number of distinct residual primes** \(r\equiv3\bmod4\) with odd valuation, since \(R_u\equiv1\bmod4\). This identifies the remaining arithmetic condition without settling it for any \(u\).

The replay passed without a prime scan. The even control certifies the prescribed local marks. The residual global norm and any rational H91 witness remain unsolved.

Run `python3 -B verify.py`. The exact slice antecedent is [#2917](https://github.com/Samsen879/a303656/pull/2917).
