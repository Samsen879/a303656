# Exact simple/square switching for moving p-adic critical points

A uniform quadratic normal form can follow a moving critical point across a family. On a fixed residue disk \(D=d+p^r\mathbb Z_p\), the switching criterion is exact: **use the square form when \(c_\lambda\equiv d\bmod p^r\), and the simple form when \(v_p(d-c_\lambda)<r\)**.

### Uniform family theorem

Let \(p\) be odd. On a common disk \(a+p^R\mathbb Z_p\), suppose
\[
F_\lambda(a+p^Rz)
=b_\lambda+A_\lambda\bigl(z^2+\ell(\lambda)z+pH(\lambda,z)\bigr),
\qquad A_\lambda\ne0.
\]
Assume \(\ell\) and \(H\) are integral restricted power series in the normalized parameter and source coordinates. In particular, the normalized linear coefficient is integral, the quadratic coefficient is \(1\bmod p\), and all higher normalized Taylor coefficients are divisible by \(p\), uniformly in \(\lambda\).

The normalized critical point \(z_c(\lambda)\) is the unique solution of
\[
z_c=-\tfrac12\bigl(\ell(\lambda)+pH_z(\lambda,z_c)\bigr).
\]
The right side is a contraction with factor at most \(p^{-1}\), uniformly in \(\lambda\). The same iteration converges in the restricted power-series algebra, so the critical point depends analytically on \(\lambda\). Write \(c_\lambda=a+p^Rz_c\) and \(\beta_\lambda=F_\lambda(c_\lambda)\). Translation to the critical point gives
\[
F_\lambda(c_\lambda+p^Rz)=\beta_\lambda+A_\lambda z^2U(\lambda,z),
\qquad U\in1+p\mathbb Z_p\langle\lambda,z\rangle .
\]
The coordinate \(w=z\sqrt{U(\lambda,z)}\), using the square root congruent to \(1\bmod p\), preserves all residue levels. Indeed, differences of the square-root factor are divisible by \(p(z-z')\), so \(v_p(w-w')=v_p(z-z')\). This gives a uniform normal form \(F_\lambda=\beta_\lambda+A_\lambda w^2\).

### Switching on a subdisk

Let \(D=d+p^r\mathbb Z_p\) lie in the common disk, and put \(k=r-R\), \(s=v_p(A_\lambda)\). In the \(w\)-coordinate, \(D\) is \(w_d+p^k\mathbb Z_p\).

- **Critical point inside.** The \(w\)-disk is \(p^k\mathbb Z_p\). The restriction has square form \(\beta_\lambda+A_\lambda p^{2k}z^2\), with scale valuation \(s+2k\).
- **Critical point outside.** Put \(h=v_p(d-c_\lambda)<r\). Then \(v_p(w_d)=h-R<k\). Expanding the square on the \(w\)-disk gives
  \[
  F_\lambda(d)+2A_\lambda w_dp^k
  \left(z+\frac{p^k}{2w_d}z^2\right).
  \]
  The expression in parentheses is a residue-preserving isometric coordinate. The image is the full ball centered at \(F_\lambda(d)\) of scale valuation \(s+k+h-R\).

These are finite-level normal forms. If the resulting scale has valuation \(s_D\ge r\) and \(N>s_D\), each solution in the normalized coordinate modulo \(p^{N-s_D}\) contributes \(p^{s_D-r}\) original source residues modulo \(p^N\).

### Finite example at \(p=11\)

Take \(F_\lambda(x)=\lambda x+x^2+px^3\) on \(D=p^2\mathbb Z_p\). Compare the parameters \(\lambda=p\) and \(\lambda=p^2\). Both critical points reduce to \(0\bmod p\), but their valuations are \(1\) and \(2\), respectively.

For \(\lambda=p\),
\[
F_p(p^2z)=p^3(z+pz^2+p^4z^3).
\]
Every target in \(p^3\mathbb Z_p\bmod p^8\) has exactly \(p=11\) source residues in \(D\).

For \(\lambda=p^2\),
\[
F_{p^2}(p^2z)=p^4(z+z^2+p^3z^3).
\]
The critical coordinate is \(z_c\equiv-\tfrac12-\tfrac38p^3\bmod p^4\), so the actual critical value satisfies
\[
\beta\equiv-\frac{p^4}{4}-\frac{p^7}{8}\pmod{p^8}.
\]
At the target \(\beta\bmod p^8\), the square form gives \(p^2\) square-zero residues in the normalized coordinate and \(p^2\) free top-digit choices, for **\(p^4=14{,}641\)** source residues. At the unperturbed quadratic target \(-p^4/4\bmod p^8\), the difference from \(\beta\) has valuation \(7\). After dividing by the square scale \(p^4\), its valuation is \(3\), so there are **zero** source residues. The cubic term changes the finite-level pass decision.

The finite example is independently enumerated over all input residues in the prescribed disk modulo 11^8. Run `python3 -I -S -B verify.py`. This is a reusable analytic local lemma and does not assert a new source chart satisfies its hypotheses.
