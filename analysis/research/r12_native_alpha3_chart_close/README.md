# Chart-wide original-row closure at the native alpha=3 region

I closed the **entire designated \(\alpha=3\) index‑76 graph region modulo \(11^{10}\)**. Original rows 27 and 29 rule out both noncollapsed branches, and row 27 alone rules out the collapsed branch one layer earlier. A previously unmatched sibling in this region has exactly \(11^{31}\) original roots modulo \(11^9\) and zero lifts modulo \(11^{10}\).

### Original-row certificate

Set \(p=11\). I use the \(\alpha=3\) regular graph of #223 with \(w=(U+2,V)\), \(U,V\in\mathbf F_{11}\). Original row and coordinate indices below start at zero. The graph solves the original rows \(0,\ldots,13,16,\ldots,25,32\) in coordinates \(0,\ldots,24\), using a unit block. The checker pins the original parent, affine plane and refinement directions. [Native graph construction](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template) · [Frozen original evaluator](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero/frozen)

The original eighth-layer rows force the head of the refinement parameter \(\eta\). On the full graph,
\[
 F_{27}/p^7=10(\eta_0+2\eta_1-30+15U+19V)^2\pmod p.
\]
On the resulting linear constraint, original row 15 gives
\[
 F_{15}/p^7=(\eta_1-10+5U+6V)(\eta_1-10+6U+6V)\pmod p.
\]
Thus every eighth-layer root in the graph has a head of the form
\[
\begin{aligned}
\eta_0&=10+(-5+2b)U-7V+pz_0,\\
\eta_1&=10+(-5-b)U-6V+pz_1,\qquad b\in\{0,1\},\\
(\eta_2,\ldots,\eta_6)&=(z_2,\ldots,z_6).
\end{aligned}
\]

On **each entire head region**, the source coefficient identity is
\[
\boxed{F_{29}-55F_{27}\equiv p^9(1+b)U^3\pmod{p^{10}}.}
\]
This two-row certificate factors through \(U\), with \(b\) fixed. It excludes every \(U\ne0\), independently of \(V\) and all the tail and higher-digit coordinates. For \(U=0\), the heads coincide, and a different scalar quotient gives
\[
\frac{F_{27}}{p^8}=7+6\ell^2\pmod p,\qquad
\ell=10+5V+3z_2+2z_3+4z_4+8z_5+z_6.
\]
Vanishing would require \(\ell^2=8\) in \(\mathbf F_{11}\). Thus the collapsed branch has no ninth-layer roots. These two scalar quotients close the specified graph region.

The tenth-layer checks used **165 weighted Newton nodes per branch**, compared with \(121\cdot2\cdot56=13{,}552\) nodes for checking both head identities separately at every fixed \(U,V\). The weights \(2,2,4,4,3,3,3,3,4\) are valuations of the original free-coordinate increments. The unit implicit graph has integral Taylor coefficients, so only monomials of weight at most nine can survive modulo \(p^{10}\). The nodes form a downward-closed set, and their interpolation factorials are units. This makes the compression an exact coefficient check.

### Previously unmatched sibling

Take \((U,V,b)=(3,0,1)\) and \(\eta=(1,3,0,0,2,10,10)+p d\). The original ninth-digit equation on this fixed fibre has rank three and solution space
\[
d=(9,3,\ 7+2s_0+3s_2+3s_3,\ s_0,s_1,s_2,s_3)\pmod p.
\]
Each of the \(p^4\) choices has \(p^{27}\) original representatives modulo \(p^9\), from six free-coordinate refinement directions of valuation four and one of valuation five. The origin passes all 33 original equations modulo \(p^9\), with row-29 carry \(10\) at the next layer. Its SHA256 is `9568fed7c5e3a4ec81ca11bb7f0fb2c260c4eaaaab2965ce45754bbac8ac2b87`. The chart-wide two-row identity gives the exact count \(0\) modulo \(p^{10}\).


The raw branch evaluator proves these are original equation statements. Run `python alpha3_chart.py` for exact weighted-node coefficient checks and 242 independent literal head representatives. The designated graph region is closed modulo 11^10, not the full native index-76 parent nor the original integer problem.
