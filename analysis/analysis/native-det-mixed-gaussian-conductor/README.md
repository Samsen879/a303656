# Extend the native mixed-conductor range by Gaussian lattice packing

Gaussian lattice packing extends the fully coprime **mixed two-prime packet error** from \(f\le X^{43/200-\eta}\) to
\[
\boxed{\,2\le f\le X^{129/500-\eta}\,}
\qquad(129/500=.258).
\]
The bound is \(o(Y/\log X)\) for every fixed \(0<\eta<129/500\). It keeps both original packet bands, both unit-exclusion terms, and the previous smooth weight inside the literal physical window. The new restriction comes from the area term in the dual lattice count, rather than the first nonzero lattice point.

### Exact lattice and packet conditioning

Keep \(R=\sqrt{X/49}\), \(a=fg\), \(A=aM\), and \(k=gk_0\), with \((k_0,f)=1\). The two packet primes remain in \((X^{.27},X^{.28}]\) and \((X^{.28},X^{.29}]\). Write \(D=pq\) and
\[
\Delta=fM(iq+jp)-k_0D,\qquad 0<i<p,\quad 0<j<q.
\]
In a compatible term of the exact coprimality expansion, \(e\mid(g,b)\), \(d\mid(g,J)\), \(j_0=[e,d]\). The low progressions are \(g=g_*+Mj_0x\), \(b=b_*+Mey\). The steps are coprime to \(fD\) on the retained branches. The local unit restrictions at \(p,q\) are imposed before completion.

With \(G,B\) the positive-sign dual frequencies of \(x\bmod D\) and \(y\bmod fD\), respectively, the packet multiplier is exactly
\[
(pI_p-1)(qI_q-1)=D I_p I_q-pI_p-qI_q+1.
\]
The \(-1\) factors come from \(g\ne0\) at each packet prime. Both shifted inverse addresses also retain their unit restrictions. Simultaneous resonance is equivalent to
\[
U\equiv\omega V\pmod D,\qquad
U=(\Delta e-B)j_0,\quad V=eG,
\]
where \(\omega\bmod D\) is the CRT lift of the two actual chosen roots. This uses the progression steps in the phase. The translates contribute phases of modulus one.

For fixed \(\Delta\), the map \((B,G)\mapsto(U,V)\) is injective. Any nonzero difference of lattice points has squared length a positive multiple of \(D\), since \(\omega^2\equiv-1\bmod D\). Thus the spacing is at least \(\sqrt D\), for either root choice at each prime. In the retained rectangle \(|\Delta|\ll T,\ |G|\ll Tj_0,\ |B|\ll Te\), with \(T=X^\delta fD/R\), disjoint disks of radius \(\sqrt D/2\) give
\[
\#\{I_pI_q=1\}\ll 1+\frac{T^2e^2j_0^2}{D}.
\]
This counts the nonzero simultaneous resonances beyond the earlier cutoff. It requires no independence assumption between the two primes.

### Summing all four completed terms

Keep the previous \(W_{a,b}\) supported inside the literal pullback of the physical window, with width \(H\asymp aY/X\), and smooth cutoffs inside the comparable direction box. On the retained physical strip, \(\xi=-\Delta/(fMD)\) is fixed as \(g,b\) vary. The endpoint center and width have derivatives in the scaled directions \(a/R,b/R\) of sizes \(O(R)\) and \(O(H)\), respectively, at each fixed derivative order. Differentiating the translation-dilation formula for \(\widehat W_{a,b}(\xi)/A\) therefore costs powers of \(\log X\) for \(Y\ge X/(\log X)^C\). Repeated differences discard the dual tails outside the rectangle above with arbitrary power saving. This uses smooth direction cutoffs. The physical endpoints enter through \(W_{a,b}\).

The two direction Fourier normalizations and the packet expansion give \(1/(fD^3)\) together. The complete factors before the resonance multipliers cost \(O_\epsilon(X^\epsilon\sqrt{fD})\). The direction transform costs at most \(X^\epsilon R^2/(fej_0)\), with \(\widehat W/A\) already included. There are \(O(X^\epsilon T\varphi(f)/f)\) retained triples \((k_0,i,j)\). For a one-prime resonance at \(\ell\), fixing \(G\) fixes \(B\bmod\ell\), so its count times \(\ell\) is \(O(\ell Tj_0+T^2ej_0)\). The constant term has \(O(T^2ej_0)\) pairs. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

For any selected conductor set \(\mathcal F\), summing \(e,j_0\le E\) and the original packet bands gives
\[
\begin{aligned}
|\mathcal E_{\rm small}(\mathcal F;E)|\ll_\epsilon {}&
 X^{.785+\epsilon}\sum_{f\in\mathcal F}\frac{\varphi(f)}{f^{3/2}}
 +X^{.575+\epsilon}\sum_{f\in\mathcal F}\frac{\varphi(f)}{\sqrt f}\\
 &+X^{.355+\epsilon}E^3\sum_{f\in\mathcal F}\sqrt f\,\varphi(f).
\end{aligned}
\]
The first term is the constant part of the simultaneous lattice count. The last term includes its area part and the corresponding costs of the other three terms. In that area part the multiplier budget is \(\sum_{e,j_0\le E,\ d\mid J}ej_0\ll_\epsilon E^3X^\epsilon\). This preserves the conductor dependence for sparse sets.

### Full coprimality and scope

For \(j_0>E\), restore the full primitive determinant frequencies before estimating. Their exact recombination gives the \(v\)-progression weight \(a^{-1}W_{a,b}(v)c_f((z-v)/M)\), where \(z\) solves the fixed low class and \(bz\equiv J\bmod f\). This follows by grouping \(k_0\bmod fM\): the low-progression lift contributes \(M/A=1/a\). Every active packet hit divides the positive integer
\[
(J-bv+a^2)^2+a^2(v+b)^2=O(X^2),
\]
including on intermediate Möbius rows. Thus the sum of absolute centered packet products is bounded pointwise. The Ramanujan sum over the supported progression costs \(O(\tau(f)(H+f))\), and \(f\ll H\) in the claimed range. Counting multiples of \(e\) and \([e,d]\) gives
\[
|\mathcal E_{\rm large}(\mathcal F;E)|
\ll_\epsilon \frac{YX^\epsilon}{E}\sum_{f\in\mathcal F}\frac1f.
\]
This includes large \(d\mid J\). Conditioning on the fixed compatible low progressions is retained throughout. The estimate also permits bounded packet weights independent of the direction coordinates.

Take \(F=X^{.258-\eta}\), \(E=X^{\eta/4}\). The three completed exponents are at most \(.914-\eta/2,\ .962-3\eta/2,\ 1-7\eta/4\), before \(\epsilon\). The large tail costs \(O_\epsilon(YX^{-\eta/4+\epsilon})\). This proves the claimed signed error bound. Both singleton terms already cover this range. The mixed term at larger conductors and the Boolean pair lower bound remain open.


### Replay

Run `python3 -I -B replay.py`. Compare #1990, #1993 and #1996. A Gaussian congruence lattice with exact CRT roots and spacing at least sqrt(D) yields the candidate mixed conductor range f <= X^(129/500-eta), keeping both centered exclusions and full coprimality. Exact native simultaneous/one/off-line control passed. Analytic proof pending independent audit. No Boolean lower bound.
