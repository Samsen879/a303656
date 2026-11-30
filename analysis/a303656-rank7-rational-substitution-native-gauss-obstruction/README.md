# Native Gauss-valuation obstructions for rational substitution formulas

**The literal \(C\) remains UNKNOWN.** I proved a substitution obstruction directly from its sparse expression. It excludes every odd-degree rational substitution and gives an exact residue test for a family of even-degree substitutions with arbitrary rational coefficients and denominators.

Set
\[
F(T)=T^{54}-T^{40}+3^{540}-3^{113}+7986363,\qquad
D=441\cdot39929,\qquad T_0=5^5.
\]
Then \(C=F(T_0)/D\). Since \(D=21^2(100^2+173^2)\) is a Gaussian norm, \(F(\phi)\) is a sum of two rational-function squares exactly when \(F(\phi)/D\) is.

### The substitution obstruction

1. **Every nonconstant odd-degree \(\phi\in\mathbb Q(S)\) fails.** The simple root \(T_0\bmod3\) of \(F\bmod3\) first shows that \(F(T)\) is not a Gaussian norm in \(\mathbb Q(T)\). Indeed, at an inert prime \(p\), the Gauss valuation of \(U^2+V^2\) is twice the smaller of the valuations of \(U,V\). At equal valuations the normalized reductions cannot cancel, since \(-1\) is nonsquare in \(\mathbb F_p(S)\). The normalized residue of a norm must therefore be a norm, with even multiplicity at every odd-degree irreducible factor. Now if \(F(\phi(S))\) were a norm, taking the field norm down to \(\mathbb Q(T)\), with \(T=\phi(S)\), would make \(F(T)^{\deg\phi}\) a Gaussian norm. For odd degree this would make \(F(T)\) a norm.

2. **For an anchored power substitution**
   \[
   \phi(S)=b+(T_0-b)S^d,\qquad b\in\mathbb Q,\quad b\ne T_0,
   \]
   **every prime \(p\in\{3,7\}\) at which \(b\) is integral requires \(v_p(T_0-b)\ge2\).** This also covers \(b+aL(S)^d\) for a rational Möbius function \(L\) if a rational anchor maps to \(T_0\) and is off the center. Rescaling \(L\) by its nonzero value at the anchor gives the displayed form. The literal data are
   \[
   \begin{array}{c|ccc}
   p&T_0\bmod p&F'(T_0)\bmod p&F(T_0)/p^2\bmod p\\\hline
   3&2&1&1\\
   7&3&2&2
   \end{array}
   \]
   At depth zero, the reduced composition has a root at \(S=1\) of multiplicity \(p^{v_p(d)}\), which is odd even for inseparable reduction. At depth one, the Gauss valuation of the composition is exactly one. Both are impossible for a norm.

3. **At depth exactly two, the residue test is explicit.** Put
   \[
   \kappa=F'(T_0)(T_0-b)/p^2\bmod p,\qquad
   \delta=1-\frac{F(T_0)/p^2}{\kappa}\bmod p.
   \]
   Taylor expansion shows that the normalized residue is \(\kappa(S^d-\delta)\). For even \(d\) and \(\delta\ne0\), this residue is a norm exactly when \(\delta\) is **outside** the \(2^{v_2(d)}\)-power subgroup of \(\mathbb F_p^\times\). To prove this, a nonzero root in any odd-degree extension has odd multiplicity \(p^{v_p(d)}\). Such an extension leaves the Sylow 2-subgroup of the multiplicative group unchanged, so a root requires \(\delta\) to be a \(2^{v_2(d)}\)-power already over \(\mathbb F_p\). Conversely, once that root of the 2-power part exists, the remaining odd-degree equation has an odd-degree irreducible factor. If there is no such factor, all residue factors have even degree and split into conjugate pairs over \(\mathbb F_{p^2}\). For \(\delta=0\), the residue is a norm for even \(d\).

The depth-two calculation gives a strict boundary on the literal family. For **every even \(d\)**, center \(b=T_0-441\) fails at \(7\), where \(\delta=4\). Center \(b=T_0-882\) passes the residue test at both primes, with \(\delta=2\bmod3\) and \(6\bmod7\). This latter calculation certifies residue norms only.

There are also two exact integer countercontrols in the progression \(T\equiv T_0\pmod D\). The values at \(T_0+D\) and \(T_0+3D\) have \(v_3(F/D)=1\) and \(v_7(F/D)=1\), respectively. Thus integrality throughout this progression does not allow a uniform Gaussian norm identity. Neither value is the frozen \(C\).


Run `python -I -B verify.py`. Root replay verified both depth-two centers, roots and integer countercontrols. No decision on the literal C.
