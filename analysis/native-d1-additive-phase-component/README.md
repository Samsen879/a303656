**A phase address separates two literal D=1 integers even after quotienting by plus reciprocity.** For the pinned minus part `43251087`, every single-piece move in a refined 27-piece stock preserves this address. Exact height and parity bounds leave at most seven address values, or four reciprocal address classes. I also found two original-coordinate controls showing that the same composite multiplier can genuinely take either phase lift. No seventh was found.

### Exact interval for two lifts

Fix the minus divisor \(a\), put \(L=a^2+(A/a)^2\), and write \(H=2V-L\). For a physical plus divisor \(d=f3^k\), the height condition is
\[
R^{-1}\le d^2/S\le R,\qquad R+R^{-1}=H/S,\qquad R\ge1.
\]
A multiplier \(x\) on the \(3\)-free part changes the required phase parity by \(\chi_2(x)\). Choose \(h\) with \((-1)^h=\chi_2(x)\) and \(1\le\rho=x/3^h<9\). Since \(R<9\) here, the only possible phase displacements are \(-h\) and \(-h-2\). Their respective source intervals for \(z=d/\sqrt S\) are
\[
[R^{-1/2},\,R^{1/2}/\rho],
\qquad
[9R^{-1/2}/\rho,\,R^{1/2}].
\]
The intervals are disjoint. Both are nonempty exactly when **\(9/R\le\rho\le R\)**. For \(\rho=x/n\), this criterion uses only two integer comparisons:
\[
S(x^2+n^2)\le Hxn,\qquad
S(x^2+81n^2)\le9Hxn.
\]
This classifies the height interval. Realizing either interval still requires a literal divisor with an admissible phase.

Take \(x=16417\cdot651169=10690241473\). Its \(h\) is \(20\), and the overlap criterion holds for seven of the 14 pinned minus parts. Both lifts actually occur at `43251087`, with the half-addresses taken after removing blocks 14 and 17:

| Half-address | Source phase | Phase after multiplying by \(x\) | Source / target \(U\bmod2^{32}\) | Source / target physical rows |
|---|---:|---:|---|---|
| `(199,256)` | 4680 | 4660 | 4054205019 / 1988950875 | none / \(73\) |
| `(859,285)` | 1042 | 1020 | 2275890523 / 1069621595 | none / none |

All four endpoints pass ordinary height, both heads, both original Gaussian identities, and all 42 inert checks. The first pair has a path through both single-piece moves. Its intermediate phases are 4672 and 4668, and both intermediate integers also pass those conditions. For the second pair, neither single-piece intermediate is height-feasible.

### A certificate against every single-piece path

Refine the six eligible blocks by taking the first verified splitter in each block and its complement, giving 27 pairwise coprime pieces \(x_i\) with exponent bounds \(e_i\). On minus part `43251087`, **every one of the 27 pieces has exactly one possible phase displacement** \(s_i\), by the interval test above.

For \(f=\prod x_i^{n_i}\), define
\[
\Phi(f)=k(f)-\sum_i n_i s_i .
\]
This is constant along every feasible single-piece edge, including paths through other stock coordinates. Under plus reciprocity, it becomes \(J-\Phi\), where \(J=N-\sum_i e_i s_i=92376\). Thus the unordered pair \(\{\Phi,J-\Phi\}\) survives either orientation.

The first literal pair has address \(46186\) at both ends. The second has addresses \(46188\) and \(46186\), hence different reciprocal labels \(\{46188\}\) and \(\{46186,46190\}\). This excludes **every** single-piece path between the second pair in the full refined stock. It remains an exclusion if additional gates are imposed on the graph.

The same address bounds the search without walking any graph. Put \(\lambda_i=x_i3^{s_i}\), so \(d=3^\Phi\prod\lambda_i^{n_i}\). Taking the minimum and maximum product over the exponent box gives exact height exclusions at \(\Phi=46181\) and \(46195\), and farther out by monotonicity. The head makes \(\Phi\) even. Thus only \(46182,46184,\ldots,46194\) can occur on this minus part. A reciprocal address class may contain more than one component.

### Offline replay

Run `python3 verify.py` in this evidence directory; the bundled pinned stock and evaluator are from #2103.
