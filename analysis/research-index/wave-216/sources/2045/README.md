# Classify quadratic extensions for the H91 two-square identity

For the frozen H91 norm equation, **\(K(\sqrt{11})\) is the unique real quadratic constant extension of \(K=\mathbb Q(\sqrt{250})\) that admits a two-square identity.** It supplies an identity over that field, but even allowing arbitrary finite constant extensions cannot produce rational coordinates at infinitely many indices through a fixed rational formula. A variable quadratic cover can avoid that obstruction. I obtained an exact criterion for such covers and checked one whose norm identity is valid but whose fibers are all nonsplit on the frozen orbit.

The pinned replay passed the nine positive identities, all 47 negative checks, and the exact \(e=73\) gate. I found no tenth integer witness.

### Which extensions can support the identity?

Write \(T=X+\sqrt{250}Z\), so \(X=(T+T^{-1})/2\) and \(X^2-250Z^2=1\). At a root of
\[
P(T)=10000T^4W(Z)=(T^4+178T^2+1)^2+17600T^4,
\]
the root field over \(K\) is
\[
L=K(\eta,\sqrt a,\sqrt b),\qquad
\eta^2=-11,\quad a=-44+10\eta,\quad b=-45+10\eta.
\]
Indeed, \(X^2=a\), \((\sqrt{250}Z)^2=b\), and \(T=X+\sqrt{250}Z\) recovers the generator. The norms of \(a,b,ab\) from \(K(\eta)\) to \(K\) are \(3036,3125,3036\cdot3125\). All three are nonsquares in \(K\). For a rational number the only square classes that become squares in \(K=\mathbb Q(\sqrt{10})\) are \(1\) and \(10\), and none of these three norms has either class.

Thus \(a,b\) are independent square classes over \(K(\eta)\), giving \([L:K]=8\) and proving that \(P\) is irreducible. This also computes the quadratic subfields of \(L\) over \(K\). If \(c\in K^\times\) acquires a square root in \(L\), its class over \(K(\eta)\) is one of \(1,a,b,ab\). Its norm is \(c^2\), so the three nonsquare norms rule out the last three possibilities. The only quadratic subfield is \(K(\eta)\).

For a real quadratic extension \(M=K(\sqrt d)\), the simple factor at a root of \(P\) can cease to obstruct a norm only if \(i\in L(\sqrt d)\). Since \(i\notin L\), this is equivalent to \(\sqrt{-d}\in L\), and the quadratic-subfield calculation forces \(d\) into the class of \(11\). Conversely, the identity is explicit:
\[
W(Z)=\left(\frac{X^2+44}{25}\right)^2+
      \left(\frac{2\sqrt{11}}5\right)^2.
\]
The same classification holds for \(5W\), because \(5=1^2+2^2\) and multiplication or division by \(1+2i\) transfers the norm identity.

There is a separate rational-specialization constraint. On \(T_n=\gamma^{E+St(n)}\) with \(t(n)/\log n\to\infty\), any nonzero polynomial in \((N,T)\) over a finite constant field is eventually nonzero at \((n,T_n)\), by dominance of its highest \(T\)-term. If a rational function with algebraic constants takes rational values there for infinitely many \(n\), subtract each of its conjugates over \(K\). Since \(T_n\in K\), each difference vanishes at those same indices and must be identically zero. The function therefore descends to \(K(N,T)\), where the odd valuation at \(P\) forbids the norm identity. This applies in particular to the quadratic family \(t(n)=489+n^2\).

### What a variable cover must supply

Let \(F=K(N,T)\), and let \(H=W\) or \(5W\). A quadratic extension \(F(\sqrt\delta)\) admits \(H=A^2+B^2\) **if and only if** its defining square class can be written
\[
\boxed{\displaystyle \delta=\frac{H}{c^2+d^2}-u^2,\qquad
u,c,d\in F,\quad c^2+d^2\ne0.}
\]
To see necessity, write \(A=a+c\sqrt\delta\) and \(B=b+d\sqrt\delta\). The coefficient of \(\sqrt\delta\) gives \(ac+bd=0\). Thus \((a,b)=u(-d,c)\), and the constant coefficient gives the displayed criterion. The same expressions for \(A,B\) prove sufficiency. Odd-degree extensions cannot work. Taking the norm down from such an extension would express \(H^{2k+1}\), and hence \(H\), as a norm from \(F(i)\).

At a regular Pell specialization of a quadratic formula with a nonzero radical coefficient, rational coordinates require a split fiber over \(K\). One exact example shows how much this adds to the function-field identity:
\[
W(Z)=(10Z^2+1)^2+4(4Z^2+1),\qquad Y^2=4Z^2+1.
\]
This is a genuine quadratic cover. In the variable \(T\) its radicand has squarefree numerator \(T^4+248T^2+1\), and the formula gives \((1,2)\) at \(Z=0\). On the frozen orbit, \(Z\equiv3\bmod5\), so the radicand is a unit congruent to \(2\bmod5\). It is neither a rational square nor \(10\) times a rational square. **This cover has no \(K\)-split frozen fiber**, despite supplying a valid identity upstairs.

For a different cover that does yield rational coordinates at a frozen specialization, integrality can be recovered without factoring \(H\). Write the two coordinates as \(a/c,b/c\) with \(\gcd(a,b,c)=1\). The Gaussian gcd \(\gcd(a+ib,H)\) has norm \(H\). At a split prime dividing \(c\), primitivity forces the entire valuation into one Gaussian prime, and the gcd truncates it to the exponent in \(H\). At a split prime away from \(c\), the two valuations already sum to that exponent. At an inert prime or at \(2\), primitivity forces the prime away from \(c\), and the gcd retains exactly the norm contribution from \(H\). The missing step is therefore a genuine frozen specialization giving rational coordinates.

### Offline arithmetic check

Pass a local copy of the protected verifier as the sole argument. The added checks verify the square classes, the actual \(5483\) root, and the frozen obstruction for the variable cover. [Pinned protected verifier](https://raw.githubusercontent.com/Samsen879/a303656/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py)


### Replay

Run `python3 -I -B replay.py protected.py`. Exact constant extension classification, variable quadratic cover criterion, and a cover with no split frozen fibers. Does not provide any new integer positive. Root protected 9/47/e73 and controls passed.
