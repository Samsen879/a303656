# Uniform original row-31 obstruction closes the last X8 rank-one head

**The literal \(X=8,s=9\) sibling first fails at \(11^{10}\).** Every ninth-layer root in that head has the same original row-31 carry, \(10\bmod 11\). Its \(11^{18}\) ninth-layer roots therefore have no tenth-layer children. The veto comes from this sibling’s own original evaluator.

### Uniform row-31 veto

Use frozen catalog index 1, twist \(1\), gauge \(x_2=1\), and the unreduced rank-one chart from the predecessor. Set \(p=11\). The earlier gates fix \((q,d,r)=(2,6,8)\). Write \(v_0(j)\) for the literal first-digit section, and write \(v=v_0(j)+pw+p^2z\), where \(z\) includes all higher free digits.

The new coefficient identity on the original-coordinate graph is
\[
F_{31}(v)\equiv
p^9\bigl(5+4j+(3,-4,-5,-5,1)\cdot w\bigr)
\pmod{p^{10}}.
\]
The coefficient check uses **126 degree-four Newton nodes** at fixed \(X=8,s=9\). The free-coordinate change is scaled by \(p^2\), so terms of degree five already vanish modulo \(p^{10}\). All row-31 coefficients are divisible by \(p^8\). After substituting \(v_0(j)+pw+p^2z\), the \(w\)-dependence is therefore linear and the \(z\)-dependence vanishes. Five \(j\)-nodes certify the constant term and four nodes per coordinate certify the slopes.

After the predecessor’s head and seventh-layer row-28 pivots, \(w=w_*(j)+lR+mE\). The displayed linear functional annihilates both \(R\) and \(E\). On the literal pivot section \(w_*(j)\), its value is \(5-4j\bmod p\) for each of the eleven physical \(j\)-digits. Thus the carry is \(10\) throughout the admissible section, even before the ninth-layer row-29 equation fixes \(l\).

### Native controls and replay

The replay reconstructs two genuine ninth-layer roots in this head, at \(j=0\) and \(j=1\). Their free coordinates are `(10530711,80206555,4859,132,10302666)` and `(17954545,104728052,7521,253,17766914)`. It verifies row-31 carry \(10\) and inconsistency of the full original 33-row next-digit system for each.

Run `python3 -B verify.py rankone9.py rankone8.py rankone7.py rankone56.py seed.py FROZEN_DIR` with the pinned [#615 ninth replay](https://github.com/Samsen879/a303656/blob/9e160c8db7bf3d11bcf82ab03851eadcb07746c9/analysis/index1-scoped-ninth-layer-rankone/verify.py) and its dependencies. The predecessor checks the frozen source digests. I ran the incremental check against those local files. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
