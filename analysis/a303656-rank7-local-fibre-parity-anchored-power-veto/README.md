# Exact local fibre parity and all anchored power maps for the literal rank-7 norm

**The literal \(C\) remains UNKNOWN.** The exact \(3\)-adic fibres rule out **every anchored power substitution**, in every degree and with arbitrary rational centers and denominators. The new obstruction comes from a degree-40 Eisenstein factor. I verified a family of quadratic charts that passes all four simple rational-root fibres at \(3\) and \(7\), yet fails at that factor.

Write
\[
F(T)=T^{54}-T^{40}+A,\quad
A=3^{540}-3^{113}+7986363,\quad T_0=5^5,\quad D=441\cdot39929.
\]
Then \(C=F(T_0)/D\), and \(D\) is a Gaussian norm.

### Exact local parity test for an arbitrary rational map

Fix \(p=3\) or \(7\). For a nonconstant rational map \(\phi\) with a rational anchor mapping to \(T_0\), take any closed point \(z\) of the parameter line above a zero or pole \(t\) of \(F\). Let \(e_z\) be the local degree of \(\phi\) there and let \(k_z\) be the finite extension of \(\mathbb Q_p\) at that point. The exact condition for \(F(\phi)/D\) to be a Gaussian norm in \(\mathbb Q_p(S)\) is
\[
\boxed{\quad 2\mid e_z\,\operatorname{ord}_t(F)
       \quad\text{or}\quad
       [\overline{k_z}:\mathbb F_p]\ \text{is even},
       \qquad\text{for every such }z.\quad}
\]
Here \(\overline{k_z}\) is the finite residue field. The order formula includes poles and points at infinity. In particular, a pole of \(\phi\) contributes a multiple of \(54\), which is even.

For the proof, a factor in \(\mathbb Q_p[S]\) splits over \(\mathbb Q_p(i)\) exactly when its root field contains \(i\). Since \(p\equiv3\pmod4\), Hensel lifting gives this exactly when the finite residue degree is even. A factor that stays irreducible must have even exponent in a norm. Conversely, pairing split factors and taking half the exponents of the other factors leaves only a scalar. At the anchor that scalar is a norm because \(F(T_0)/D\) is a \(p\)-adic unit and every unit is a norm from the unramified quadratic extension. This argument works directly on the rational function, so it also applies with bad or inseparable reduction and with denominator cancellation. Fibre multiplicity over \(\mathbb Q_p\) and multiplicity of a reduced fibre are separate quantities.

### Why every anchored power chart fails

After a rational change of parameter, an off-center anchored power chart has the form
\[
\phi(S)=b+(T_0-b)S^d,\qquad b\in\mathbb Q,\quad b\ne T_0,\quad d\ge1.
\]
An odd factor of \(d\) can be removed by taking the field norm down along the corresponding odd-degree power map. It suffices to test \(d=2^a\), including \(d=1\).

At \(3\),
\[
F(T)\equiv T^{40}(T^{14}-1)\pmod3,\qquad A\equiv6\pmod9.
\]
The degree-40 Hensel factor lifting \(T^{40}\) is Eisenstein. For a root \(\beta\) of that factor, the field \(K=\mathbb Q_3(\beta)\) has residue field \(\mathbb F_3\), with uniformizer \(\beta\), and
\[
3/\beta^{40}\equiv2\pmod\beta.
\]
The last identity follows from \(A=\beta^{40}(1-\beta^{14})\). Also let \(\alpha\in\mathbb Q_3\) be the simple Hensel root with \(\alpha\equiv T_0\equiv2\pmod3\).

- If \(b\notin\mathbb Z_3\) or \(b\not\equiv T_0\pmod3\), then \((\alpha-b)/(T_0-b)\equiv1\pmod3\). Its \(d\)-th root exists in \(\mathbb Q_3\), giving a simple fibre point of odd residue degree.
- Otherwise set \(k=v_3(T_0-b)>0\) and \(u=(T_0-b)/3^k\). For odd \(k\), the fibre above \(-\alpha\) has equation \(S^d=(-\alpha-b)/(T_0-b)\) with right-hand valuation \(-k\). As \(\gcd(k,d)=1\), a root generates a totally ramified extension. Its residue degree is one.
- For even \(k\), the normalized unit in the fibre above \(-\alpha\) has residue \(2/\bar u\). In the fibre above \(\beta\), normalizing with \(\beta\) gives residue \(1/\bar u\), since \((3/\beta^{40})^{-k}\equiv1\). Exactly one unit has residue \(1\). In that field the unit has a \(d\)-th root by Hensel lifting, and adjoining a \(d\)-th root of the uniformizer supplies a fibre point in a totally ramified extension. Its residue degree over \(\mathbb Q_3\) is again one.

The selected fibre point always lies above a simple zero of \(F\), and \(S\ne0\) makes the power map unramified there. Its pulled-back order is one, so the local parity test fails.

### A family that passes the four rational-root fibres

Take \(d=2\) and \(b=T_0-441h\) with \(h\equiv97\pmod{189}\). At each of \(3\) and \(7\), write \(\alpha_p\) for the simple root reducing to \(T_0\). The pairs below record the valuation and normalized unit residue of \((\pm\alpha_p-b)/(T_0-b)\).

| Prime | \(+\alpha_p\) | \(-\alpha_p\) |
|---:|---:|---:|
| \(3\) | \((2,2)\) | \((-2,2)\) |
| \(7\) | \((0,5)\) | \((-2,3)\) |

All four valuations are even and all four units are nonsquares. Thus each of these four fibres passes by acquiring the unramified quadratic residue extension. The Eisenstein fibre still vetoes every chart in the family.


## Centered case

For a chart `T0+a*S^d` anchored at zero with any nonzero rational `a`, first remove the odd part of d. Put k=v3(a) and u=a/3^k. The same two fibres over −α and β have respectively 3-adic and β-adic rim valuations −k and −40k. If k is odd the first has a totally ramified root. If k is even (including k=0, and negative k), their normalized unit residues are respectively 2/u and 1/u. One equals 1, giving the same totally ramified root obstruction. This covers the centered case not normalized by an off-center anchor.

Run `python -I -B verify.py`. Root reproduced the exact four passing rational fibres. None of these results decides literal C.
