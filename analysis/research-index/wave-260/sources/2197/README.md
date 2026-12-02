**A genuine degree-two Gaussian norm chart exists over \(\mathbb Q(U)\). It has no \(K=\mathbb Q(\sqrt{10})\)-preimage at any literal frozen Pell index.** Thus it gives a function-field identity, with no tenth integer witness.

### The chart

Set
\[
F(T)=10000T^4W(T)=T^8+356T^6+49286T^4+356T^2+1.
\]
The exact identity is
\[
F(T)=P(T)^2+T^4D(T),\qquad
P(T)=T^4-178T^2-1,\quad D(T)=712T^2+17604.
\]
At any root \(\theta\) of \(F\), this gives \(-D(\theta)=(P(\theta)/\theta^2)^2\). The conic \(Y^2=D(T)\) has the rational point \((24,654)\). Its two branch values are finite, nonzero, and their pair is not preserved by \(T\mapsto-1/T\).

Lines of slope \(U\) through \((24,654)\) give
\[
T(U)=24+\frac{34176-1308U}{U^2-712},\qquad
Y(U)=654+U(T(U)-24).
\]
The \(T\)-map has degree two, since \(34176^2-712\cdot1308^2=-4\cdot712\cdot17604\ne0\). Its Gaussian norm identity is
\[
W(T(U))=
\left(\frac{P(T(U))}{100T(U)^2}\right)^2
+\left(\frac{Y(U)}{100}\right)^2 .
\]

### Why this chart misses every frozen target

The unchanged \(E,S\) are even. For any even power of \(\gamma=39480499+2496966\sqrt{250}\), the \(\sqrt{250}\)-coordinate is divisible by \(4\) and the rational coordinate is odd. Hence \(T_t^2\equiv1\pmod{8\mathcal O_K}\) for every \(t\ge0\).

A \(K\)-preimage would give
\[
(Y/2)^2=178T_t^2+4401\equiv3\pmod{8\mathcal O_K}.
\]
The square root \(Y/2\) would be integral, so write it as \(a+b\sqrt{10}\) with \(a,b\in\mathbb Z\). Its rational coefficient forces \(a^2+10b^2\equiv3\pmod8\), hence \(a,b\) are both odd. Its \(\sqrt{10}\)-coefficient \(2ab\) then cannot vanish modulo \(8\). This excludes the preimage, while leaving the pointwise norm of \(W(T_t)\) open.

Within the ansatz \(F=P^2+T^4D\), \(\deg P\le4,\deg D\le2\), coefficient comparison gives exactly two choices up to sign. The displayed chart is one. The other has \(P=T^4+178T^2+1\) and constant \(D=17600=40^2\cdot11\), nonsquare in \(K\). **The next step is to change the factor \(T^2\) in the second norm coordinate**, for example by moving the double contact away from \(T=0\), and apply the frozen mod-\(8\) test before pursuing rational points.



Run `python3 verify.py`. The frozen E and S and original gate checks are in [#2187](https://github.com/Samsen879/a303656/pull/2187); recheck them separately. The integral square-root obstruction applies only to this chart, not to every possible representation of W on the frozen orbit. Compare the prior branch symmetry exclusions in #2195.
