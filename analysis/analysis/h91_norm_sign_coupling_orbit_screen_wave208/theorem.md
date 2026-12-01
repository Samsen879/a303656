**The non-cyclotomic norm test rules out the anchored slope \(56/325\) at every frozen height.** This is the same slope used for the locally compatible signs at 3041 and 4561. At 79 its anchored radicand has norm \(43\bmod79\), a nonsquare, and the Pell step is the identity modulo 79 throughout the frozen orbit. The exclusion covers that slope for all \(t\ge0\).

### One integer couples the split-component signs

Write \(w=\eta^{10n}\), where \(\eta=19+6\sqrt{10}\) and \(n=E+St\). For coprime \(0<a<2b\), put
\[
A=17600b^2+2ab,\qquad B=a(2b-a),\qquad C=356ab,\qquad H^2=A+B+C.
\]
The anchored square equation is \(Y^2=\mathcal F=A w+C+B w^{-1}\) in \(\mathbb Z[\sqrt{10}]\). Write \(\mathcal F=L+K\sqrt{10}\) and \(T=w+w^{-1}\). A square requires the single integer \(\nu=\operatorname{Norm}(Y)\) to satisfy
\[
 \nu^2=\operatorname{Norm}(\mathcal F)
 =ABT^2+C(A+B)T+(A-B)^2+C^2.
\]
Equivalently, it gives the integral Pell-type equation
\[
 [2ABT+C(A+B)]^2-4AB\nu^2=(A-B)^2(C^2-4AB).
\]

At each split centered prime \(p\nmid10H\) with \(e=v_p(Z_n)>0\), write the two component conditions as \(HY\equiv \sigma_{p,\pm}G_\pm\bmod p^{2e}\). The product \(G_+G_-\) is \(H^4\bmod p^{2e}\). Hence
\[
 \nu\equiv H^2\,\sigma_{p,+}\sigma_{p,-}\pmod{p^{2e}}.
\]
**All paired sign products therefore read from the same integer.** Once the exact unsigned norm root is known, the norm equation allows at most two joint product patterns, related by simultaneous reversal. This couples the products across primes while leaving individual component signs to the original square equation.

There is also an exact reconstruction test. For these anchors at \(n>0\), \(K\ne0\). An integer \(\nu\) passing the norm equation gives \(Y\) exactly when \((L+\nu)/2\) is a nonzero integer square \(U^2\). Then \(Y=U+(K/(2U))\sqrt{10}\), whose square is \(\mathcal F\). The reconstructed \(Y\) is integral because it satisfies the monic equation \(X^2-\mathcal F=0\). At most one of the two norm signs can pass reconstruction, since the product of the two candidate values for \(U^2\) is \(10(K/2)^2\). This is an exact criterion at a specified height. It does not by itself make computing the norm square root at the compressed frozen height cheap.

### Exact all-height screen at 79

The frozen powers satisfy
\[
 \eta^{10E}\equiv9+18\sqrt{10},\qquad
 \eta^{10S}\equiv1\pmod{79}.
\]
Use the two embeddings \(\sqrt{10}\mapsto\pm22\). Of the 80 projective slopes over \(\mathbb F_{79}\), **41** pass the anchor-square condition. The norm test excludes **23** of those. The two original component square tests exclude **8 more**, leaving exactly
\[
 a/b\bmod79\in\{0,5,7,16,37,42,59,63,65,76\}.
\]
These are necessary residue classes for every integer anchored square on the frozen orbit. Three actual rational anchors give distinct controls:

| \((a,b,H)\) | Component radicands mod 79 | Norm mod 79 | Result |
|---|---:|---:|---|
| \((56,325,43192)\) | \(78,36\) | 43 | Norm excludes the whole frozen slope |
| \((56,61,8168)\) | \(39,43\) | 18 | Norm passes, both original components fail |
| \((172,181,24244)\) | \(45,22\) | 42 | Four simple local roots for every frozen \(t\) |

The last control lifts uniquely from each of its four roots to \(\mathbb Z_{79}\) for every fixed \(t\), since both component roots are units. It supplies a local positive control. No tenth protected integer witness was obtained. I reran the nine positive identities, all 47 protected negative checks, and the \(e=73\) valuation control.

### Standalone replay of the new screen

Run `python3 -I -B check.py` and `python3 -I -B h91_crossphase.py`. Root exact controls passed; independent review pending. Entire-orbit exclusion is for the named anchor, not all anchors.
