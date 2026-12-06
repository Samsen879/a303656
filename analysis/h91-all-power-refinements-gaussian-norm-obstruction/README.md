# No uniform rational +25 norm identity on any Pell power refinement

A squareclass obstruction rules out a **uniform rational-function \(+25\) construction on every arithmetic subprogression of the frozen Pell orbit**. This includes subprogressions that pass the 5483 gate. The obstruction comes from a simple zero that remains inert after adjoining \(i\), and it persists through every power substitution used to pass to a narrower Pell progression.

### The fixed squareclass obstruction

Let \(K=\mathbb Q(\sqrt{10})\) and write \(Z=(x-x^{-1})/(2\sqrt{250})\). The \(+25\) target is \(5W\), where
\[
W=100Z^4+36Z^2+5=\frac{P(x)}{10000x^4},\qquad
P(x)=x^8+356x^6+49286x^4+356x^2+1.
\]
I prove that for **every** \(c\in K^{\times2}\) and \(m\ge1\), \(5W(cU^m)\) is not a sum of two squares in \(K(U)\).

Take a root \(\alpha\) of \(P\), and put \(w=\alpha^2+\alpha^{-2}\). Then \(w=-178\pm40\sqrt{-11}\). Over \(F=K(\sqrt{-11})\), put
\[
s=\alpha+\alpha^{-1},\qquad d=\alpha-\alpha^{-1},\qquad
s^2=w+2,\quad d^2=w-2.
\]
The norms of \(w+2,w-2\), and their product from \(\mathbb Q(\sqrt{-11})\) to \(\mathbb Q\) are respectively
\[
48576,\qquad 50000,\qquad 2428800000.
\]
All three are nonsquares. An element of \(\mathbb Q(\sqrt{-11})\) that becomes square upon adjoining \(\sqrt{10}\) is either a square or ten times a square in the smaller field. Both cases give square rational norm. This also applies to the negatives of the three elements, and \(-1\) itself is nonsquare in the biquadratic field \(F\). Thus \(w+2,w-2,-1\) have independent squareclasses in \(F\). It follows that \(P\) is irreducible over \(K(i)\): its root field there is \(F(i,s,d)\), of degree eight over \(K(i)\).

The additional step handles **even** power substitutions. The relation
\[
\alpha=\frac{(\alpha+1)^2}{s+2}
\]
reduces the squareclass of \(\alpha\) to that of \(s+2\). If \(s+2\) were square in \(F(s,d,i)\), its squareclass in \(F(s)\) would be represented by one of \(1,-1,w-2,-(w-2)\). Each of these has square norm from \(F(s)\) to \(F\). But
\[
N_{F(s)/F}(s+2)=2-w
\]
is nonsquare in \(F\). Hence \(\alpha\), and therefore \(\alpha/c\), is nonsquare in \(K(i,\alpha)\).

Now \(X^{2^e}-\alpha/c\) is irreducible over \(K(i,\alpha)\) for every \(e\ge0\). For the induction, the norm of a root of the irreducible even-degree binomial is \(-\alpha/c\), which is nonsquare because \(i\) is in the base field. So that root cannot itself be square. The tower degrees then show that \(P(cU^{2^e})\) is irreducible over \(K(i)\). Its prime divisor has valuation one in \(5W(cU^{2^e})\), whereas every norm from \(K(i,U)\) has even valuation at that divisor.

Finally, if \(m=2^e h\) with \(h\) odd, pass from \(U\) to \(V\) with \(U=V^h\). A Gaussian norm upstairs would descend by the field norm to a Gaussian norm for the \(h\)-th power downstairs. Dividing out the square factor would make the original element a norm downstairs, a contradiction. The same argument applies to any finite odd-degree extension after the power substitution.

### Scope on the protected orbit

On a frozen subprogression \(k=k_0+dj\), the Pell variable is
\[
x=\beta^{2(R+Mk_0)}U^{2Md},\qquad U=\beta^j.
\]
The leading constant is a square in \(K\). A fixed pair of rational functions giving \(+25\) coordinates on infinitely many such indices would therefore give the forbidden function-field identity. The theorem covers every further CRT refinement, even one with no valuation-one hit at 5483. It does not exclude isolated integer witnesses.

I reran the pinned original verifier and obtained `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 verifier also passed. On its sparse class \(k=K_0+Au\), I rechecked the matched controls \(u=274\) and \(u=4895700\). Both pass all 22 original bans and retain
\[
2t+73\equiv4259\cdot4017\pmod{4259^2}.
\]
Their actual 5483 valuations are respectively one and two, with divided units \(2678\) and \(4491\). The second control passes the 5483 parity gate, and the new squareclass theorem still applies to the entire refined progression through it. [Pinned 9+47 verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

The new obstruction closes the rational-function construction route under arbitrary Pell power refinements. The tenth positive integer witness remains open.
Run `python -I -B squareclasses.py` to reproduce the reciprocal polynomial and exact field-norm controls. The three nontrivial radicand products, along with -1, give the stated independent squareclasses and the field proof above. Root independently checked these arithmetic controls and the pinned #1436 replay for the original odd/even samples. This excludes uniform rational functions, not isolated witnesses.
