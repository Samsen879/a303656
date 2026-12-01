# Project the original rank-seven difference to the actual mixed scalar Kummer image

**The scalar descent attached to the rational two-torsion point is explicitly soluble, but any global preimage of \(T\) must come from a mixed Mordell–Weil class.** In particular, halving known anti-invariant classes cannot produce a preimage, and an off-branch Mumford representative with rational abscissa polynomial cannot represent one. This narrows the global search without deciding \(T\) or the literal \(C\).

### The scalar projection of the actual descent

Write \(K=\mathbb Q(i)\), \(\Gamma=\operatorname{Jac}(H_-)(K)\), \(z=X-t\), \(g(z)=G(t+z)\), and \(a=-g(0)J(0)\). In the monic odd model with \(u=a/z\), let \(j_*(u)\) be the monic sextic factor obtained from \(J\). Its divisor is twice the rational two-torsion divisor \(\tau\). Evaluation gives the scalar Kummer projection
\[
\lambda:\Gamma/2\Gamma\longrightarrow K^\times/K^{\times2}.
\]
Equivalently, take the field norm of the full Kummer class on the sextic component. Regularized evaluation is valid at shared support because the orders of \(j_*\) are even.

Since \(u(I_+)=0\) and \(j_*(0)=a^6\operatorname{lc}(J)/J(0)\),
\[
\lambda(T)=[J(0)]=[D],\qquad D=13\cdot17\cdot39929=8824309.
\]
The scalar equation for a preimage \(E\) is therefore
\[
\lambda(E)/\overline{\lambda(E)}=[D].
\]
It has an exact ambient solution:
\[
h=(3+2i)(4+i)(100+173i)=-903+2830i,\qquad N(h)=D.
\]
In fact **every** solution in \(K^\times/K^{\times2}\) is \([h]\) times a rational square class. If \(c/h\) is the ratio of representatives, its norm is a positive rational square. Dividing by a rational square root and applying Hilbert 90 makes its square class rational. Thus the required valuation parities differ between the two Gaussian primes above **each** of \(13,17,39929\). The unresolved step is whether this coset is attained by the actual Mordell–Weil Kummer image.

### What this excludes globally

Put \(R=\operatorname{Res}(J,g)\). At a \(j_*\)-branch use the local parameter \(Y\), so the regularized value of \(j_*\) is \(1/g_*\). This gives
\[
\lambda(\tau)=[J(0)R].
\]
The exact resultant has \(v_{2447}(R)=1\), and \(J(0)\) is a unit there. Hence:

- \(\tau\) has no half in \(\Gamma\), since its scalar Kummer class is nontrivial. As \(\Gamma[2]=\langle\tau\rangle\), its entire \(2\)-primary torsion is \(\langle\tau\rangle\).
- \(\tau\) is neither a trace nor a difference. The valuation parity of \(\lambda\) at the inert prime above 2447 is zero on both images and one on \(\tau\).
- Both \(\Gamma^+\) and \(\Gamma^-\) are individually \(2\)-saturated in \(\Gamma\). For example, if \(2^mE\) is anti-invariant, the trace of \(E\) is \(2\)-primary torsion. It cannot be \(\tau\), so it is zero. The invariant case uses the difference in the same way.

The precise remaining group is the elementary \(2\)-group
\[
\Xi=\Gamma/(\Gamma^++\Gamma^-).
\]
It injects into \(\Gamma^-/2\Gamma^-\) by the difference map. Literal \(T\) is a global difference exactly when its class is in that image. The scalar norm \(N_{K/\mathbb Q}(\lambda(E))\bmod\mathbb Q^{\times2}\) descends to \(\Xi\), and any successful class must map to \(D\). Thus a proof that this scalar image omits \(D\) would decide \(T\) negatively without a presentation of all of \(\Gamma/2\Gamma\). The explicit \(h\) shows why the ambient norm equation alone cannot provide that proof.

There is a direct search exclusion as well. For an effective support away from the branch points and infinity, with monic abscissa polynomial \(S(u)\), \(\lambda(E)=[\operatorname{Res}(S,j_*)]\). If \(S\in\mathbb Q[u]\), this class is rational, even if the ordinates lie only over \(K\). Such a support cannot realize a difference preimage of \(T\).


### Independent replay

Run `python3 -I -B verify.py` with SymPy for the explicit Gaussian norm representative, literal irreducibility reductions, direct reciprocal resultant mod 2447², and torsion character check. The ambient scalar norm equation is soluble, but a genuine class must occur in the actual mixed Mordell–Weil quotient. The search exclusion is restricted to the stated off-branch Mumford support. No global difference or literal C decision.