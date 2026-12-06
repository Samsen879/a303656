# Original gap-24 Q4: shared even modes and grouped negative variation

**The negative variation persists in the common even-frequency part of the post-smooth remainder.** It also persists after grouping up to
\[
J=\left\lfloor\frac{X/H}{(\log X)^{\log 2+\varepsilon}}\right\rfloor
\]
different \(q\)-values into each block, for any fixed \(\varepsilon>0\). The grouping can depend on the window. This improves the earlier \(X^{1/6-\delta_b}\) grouping range and gives an obstruction on a fixed dyadic interval as well as on the full range.

### Exact phase exchange

With Q4’s variables \(q=2^eQ\), \(k_0=24/(g2^e)\), \(L=dQ\), the phase gate is
\[
2^e(r'^2+k_0^2+g^2Q^2)\equiv(4\alpha+48)Q\pmod{864}.
\]
On a live gate with \(e=0\), \(r'\equiv0\bmod4\). This follows by reducing modulo \(16\), since exactly one of \(g,k_0\) is twice an odd integer and the other is divisible by four. On a live gate with \(e=1\), \(r'\) is odd. For odd \(g\) this follows from parity. For even \(g\), the cases \(g=2,6\) fail modulo \(16\) and \(g=4,12\) force odd \(r'\).

It follows that \(r'\mapsto r'+108\) swaps the two gates modulo \(216\). Translating by \(108L\) also preserves all residues modulo \(L\), including the full shared prime-power lifts. The Fourier multiplier of that translation is \((-1)^h\). Thus, on **every** native \((g,q,d)\)-block,
\[
\mathcal C_{181}(h)=(-1)^h\mathcal C_{73}(h).
\]
The effective-conductor mask and the previously removed smooth strip band are phase-independent, so this identity survives both operations with the same two physical endpoints. The continuous terms coincide exactly. The average of the two post-smooth Fourier remainders is the even-frequency remainder.

### Grouped negative variation at nearly \(X/H\) scale

Fix the previous common range \(0<\beta<1/87\), fixed \(C>0\), and the Q4 lower \(q\) cutoff \(Q_*=X^{2/3-\delta}\) with \(0<\delta\le1/3\). Let \(R_{\alpha,q}\) be the post-smooth double-high remainder and \(R_q^+=(R_{73,q}+R_{181,q})/2\). For every admissible start and every partition of \(q>Q_*\) into groups \(G\) with \(\#G\le J\),
\[
\boxed{\displaystyle
\sum_G\left(-\sum_{q\in G}R_q^+\right)_+
\ge \left(\frac2{27}-o(1)\right)\frac H{\log v}.}
\]
The same bound holds for either phase separately, with the same proof. The \(o(1)\) is uniform in the start and grouping.

Call a group occupied if a literal representation pair in either phase has a \(q\) in that group. The total number of occupied \(q\)’s is \(O_C(H)\). Apply Nair–Tenenbaum Corollary 3 to the fixed coprime forms \(m,m+24\) and the nonnegative multiplicative function \(r_2/4\). The two harmonic sums are \(O(\log X)\) by lattice counting. The root product is \(O((\log X)^{-2})\), since the two roots are distinct at all primes greater than three. The prime-power growth and \(n^\eta\) bounds follow from \(r_2(n)/4\le\tau(n)\). The corollary applies uniformly at the literal width \(H=CX^{2/3}\). [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7).

Let \(S\) be the union of \(q\)’s in the occupied groups. Then \(\#S\ll X/(\log X)^{\log2+\varepsilon}\). The same corollary, now for the single form \(q\), gives for fixed \(\theta>0\)
\[
\sum_{q\ll X}r_{-1}(q)^{1+\theta}
\ll_\theta X(\log X)^{2^\theta-1}.
\]
Here the first-prime value is \(2^{1+\theta}\) at split primes and zero at inert primes. Higher-prime-power factors contribute a bounded product. Hölder, with \(\theta\) small enough that \((2^\theta-1)/\theta<\log 2+\varepsilon/2\), now gives
\[
\sum_{q\in S}r_{-1}(q)\ll X(\log X)^{-\eta}
\]
for some fixed \(\eta>0\). [Split-prime Mertens theorem](https://doi.org/10.1016/0022-314X(74)90032-8).

The continuous mass estimate keeps both actual endpoints. Write
\[
a_g(q)=\frac{g^2q+(24/g)^2/q-48}{4},\qquad
F_Y(q)=\sqrt{(Y-a_g(q))_+/q}.
\]
Take \(D=X/(\log X)^{\eta/2}\). For \(q>D\) and \(Z-a_g(q)>D\), the exact radius difference is at most \(H/D\). Hence the continuous mass of \(S\) on these rows is \(O(H(\log X)^{-\eta/2})\). The omitted rows cost \(o(H)\):

- At \(q\le D\), the radius difference is \(O(H/\sqrt{Xq})\). Summing primitive directions gives \(O(H\sqrt{D/X})\).
- Near a turning point, \(q\asymp X\) and \(a_g'(q)\asymp_g1\). The layer \(|Z-a_g(q)|\le H\) contains \(O(H+\sqrt X)\) primitive directions and has radius difference \(O(\sqrt{H/X})\). At depth \(U\) between \(H\) and \(D\), the corresponding bounds are \(O(U+\sqrt X)\) and \(O(H/\sqrt{XU})\). The dyadic sum is \(O(H\sqrt{D/X})\).

Thus occupied groups carry \(o(H)\) unweighted continuous mass. Groups empty in both phases have exact raw discrepancy equal to minus their Brun continuous mass. Using the Q4 continuous lower factor \(1/(4\log v)\) and the inherited unweighted mass \((8/27+o(1))H\) gives the constant \(2/27\). The already paid low conductors, sharp endpoint atoms, and smooth band cost \(o(H/\log v)\) in \(q\)-block \(\ell^1\). Grouping and averaging cannot increase that cost, and the negative part is \(1\)-Lipschitz.

### A fixed dyadic interval with ordinary phase gates

The same conclusion at a positive constant scale holds within the single interval
\[
X/32<q\le X/16.
\]
For \(g=2\), take primitive directions \((a,b)\equiv(1,2)\bmod864\). Then \(q\equiv5\bmod864\), and the two phase gates are exactly \(\{76,140\}\) and \(\{32,184\}\bmod216\). Each direction contributes unweighted continuous mass \((F_{Z+H}-F_Z)/27\ge H/(54X)\) for large \(X\), uniformly in the start. Primitive lattice counting in this annulus gives at least \(3X/(256\cdot864^2)\) such directions for large \(X\). Consequently, the grouped common even remainder in this dyadic interval has negative variation at least
\[
\frac{1}{20000\cdot864^2}\frac H{\log v}.
\]
The example can avoid degeneracies at any fixed panel of split primes. Add \((a,b)\equiv(1,1)\bmod p\) at those primes, so \(q\equiv2\bmod p\) avoids \(0,\pm6\) for \(g=2\). The same proof uses \(864\prod p\) in place of \(864\).



Root independently reran both phase gates and the original integer empty-group reconstruction. The analytic proof retains physical half-open endpoints and uses the absolute payable slice and exact conductor context in [#2409](https://github.com/Samsen879/a303656/pull/2409). The conclusion concerns negative variation across groups with bounded cardinality, not the signed sum over a whole interval or all-start Boolean density.