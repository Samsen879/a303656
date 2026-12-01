# Std-only Lean proof of the original D=13 orientation and trace identity

Lean 4.28.0 checked the symbolic original-orientation \(D=13\) identities and the all-depth trace equivalence using `Std` alone. The replay is standalone.

`original_identity` proves all four doubled Gaussian norms \(U-B,U-C,U+C,U+B\) and the trace \(26U=169a^2+b^2+169d^2+e^2\). `coordinate_gate` proves that both original coordinate numerators are divisible by 26 exactly when \(a\equiv b\pmod2\), \(d\equiv e\pmod2\), and \(b\equiv8e\pmod{13}\). `offset_norm` combines the opposite norms into integer two-square representations of \(U^2-B^2\) and \(U^2-C^2\). [Original orientation and five-row anchor](https://github.com/Samsen879/a303656/pull/2224)

For fixed \(d,e\) and \(ab=a_0b_0\), write \(a=13s\), \(a_0=13s_0\). Under the original coordinate gates, \(13\nmid s_0\), and \(13\nmid B=a_0b_0+de\), Lean proves for every \(k\ge0\)
\[
13^k\mid U-U_0\quad\Longleftrightarrow\quad13^{k+1}\mid s-s_0.
\]
The proof derives the common nonzero phase from the gates. It then factors the cleared trace difference as
\[
26s^2(U-U_0)=(s-s_0)(s+s_0)(13^4s^2-b_0^2).
\]
The two remaining factors on the right are units at 13. A checked corollary reads the same equivalence for a rational factor ratio with denominator prime to 13. [Published trace neighborhoods](https://github.com/Samsen879/a303656/pull/2242/files), [ratio formulation](https://github.com/Samsen879/a303656/pull/2248/files)

A fresh pinned replay rejected both a flipped sign in the original \(y\)-numerator and omission of the extra factor digit. The digit control uses two exact points with \(B=3^{15},C=3^3\), outside the published height band. I also reran the published five-row anchor and internal-split control in Python. The symbolic Lean theorems report `propext`, `Classical.choice`, and `Quot.sound`. This work checks the lift for the specified orientation and unit hypotheses. It adds no row or unrestricted exclusion. No GitHub writes were made.


Run `sh replay.sh` with Lean 4.28.0. The staged Sol runner used that pinned version for the actual formal proof and mutations; root verified the exact portable archive and the source theorem names. This establishes the generic identity and every-depth equivalence under the exact stated units/orientation, not an unrestricted exclusion or a sixth row.
