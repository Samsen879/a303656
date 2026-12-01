# Constrain nonintegral roots of the original septic word at 7

**A septic realizing the designated word can have at most four nonintegral roots over \(\mathbb Q_7\), counted with multiplicity.** The possible totals are \(0,2,4\). Six nonintegral roots can coexist with a \(7\)-adic ordinate and a square sextic resultant, but the remaining integral linear component always fails the \(q\)-word. The replay constructs irreducible rational septics showing both the allowed mixed slopes and this strict failure. **The original \(T\) and \(C\) remain UNKNOWN.**

### Exact separation of the negative slopes

Work with a monic separable \(S\in\mathbb Q_7[X]\) coprime to \(H=(t-X)G(X)J(X-t)\), and factor \(S=AB\) by root valuation, with \(A\) containing exactly the negative-valuation roots and \(B\) the integral roots.

For a root \(\alpha\) of \(A\), the literal leading coefficients give
\[
H(\alpha)=-J_6\alpha^{34}(1+\varepsilon),\qquad
J(\alpha-t)=J_6\alpha^6(1+\varepsilon'),\qquad
v_7(\varepsilon),v_7(\varepsilon')>0.
\]
Since \(J_6\) is a square unit at \(7\), the ordinate exists in \(\mathbb Q_7(\alpha)\) exactly when its residue degree is even. The sextic value is always a square there, so its contribution to the sextic resultant is square.

For every branch root \(\beta\ne t\), both \(\beta\) and \(t\) are integral. Thus
\[
\frac{A(\beta)}{A(t)}
=\prod_{\alpha}\left(1+\frac{\beta-t}{t-\alpha}\right)
\]
is a principal unit in \(\mathbb Q_7(\beta)\). The negative slopes are therefore invisible to every component ratio \(S(\beta)/S(t)\). **All three corrected word bits and the sextic resultant square test reduce exactly to \(B\)**, while the outer components have the separate even-residue-degree test. The proof of the integral component criterion applies to \(B\) without a degree-seven assumption.

For a septic, \(\deg B\) must consequently be odd. If \(\deg B=1\), an ordinate allows only the residues \(1,2,3,4\). Each gives \(\chi_q(\bar B)=-1\), because \(q(r)\) is nonsquare for all four residues. The integral linear support cannot meet the quadratic \(q\), so no branch correction is available. This excludes \(\deg A=6\).

There is also an exact restriction on the coefficient denominator. The least exponent \(D\) such that \(7^D S\) has integral coefficients is
\[
D=-\sum_{v_7(\alpha)<0}v_7(\alpha).
\]
Indeed, the constant term of \(A\) attains its least coefficient valuation and the monic integral \(B\) has coefficient content zero. An outer component of residue degree \(f\) contributes \(f\) times the absolute integer-normalized valuation of its root. Hence **\(D\) is even** for every septic with a \(7\)-adic ordinate, independently of the word.

The possible nonempty outer configurations under these local tests are:

| Total outer degree | Components | Negative root depths |
|---:|---|---|
| 2 | One unramified quadratic | A positive integer |
| 4 | Two unramified quadratics | Any two positive integers, possibly equal |
| 4 | One unramified quartic | A positive integer |
| 4 | One quartic with \(e=f=2\) | A positive integer or half-integer |

These patterns can all be realized locally alongside the passing integral factors of degrees five and three used below. For unramified components, scale a unit with the required residue degree by a power of \(7^{-1}\). For \(e=f=2\), take a unit \(\eta\) generating the unramified quadratic field, with \(\bar\eta^2\notin\mathbb F_7\), and put \(\pi=\sqrt7\). The elements \(7^{-m}(\eta+\pi)\) and \(7^{-m}\pi\eta\) realize the integer and half-integer cases. Sufficiently close rational coefficient approximation preserves the separable local factors and the tested square classes, and CRT imposes Eisenstein at \(2\) on a denominator-cleared support.


### Replay

Run `python3 -B replay.py` with SymPy and included pinned input. Separates negative Newton slopes from the exact integral word. Local ordinate requires even denominator exponent; local full-word passes can have 0, 2 or 4 negative-valuation roots, but six always fails even when the scalar norm passes. Exact rational Eisenstein fixtures replayed. No global T or C resolution.
