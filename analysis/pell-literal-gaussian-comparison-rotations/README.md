# Literal Pell Gaussian comparison denominators

Depends on the Pell branch and fixed removed divisor used in #878, #898 and #901. Run `python3 -I -B replay.py` with SymPy. The replay checks only the claims listed, not all 47 negative gates of the original separate certificate.

**The nine genuine Gaussian witnesses yield no nonunit comparison denominator on the literal \(W_0\).** I checked the full family formed by subtracting any two witnesses after Gaussian unit rotations and optional conjugation. Every nontrivial comparison norm is coprime to \(W_0\). In particular, none can produce a saturated \(3\bmod4\) block.

### Structural obstruction

Write \(G_o\) for the Gaussian witness at offset \(o\in\{0,1,5,13,16,17,18,26,29\}\), so \(N_{\mathbb Q(i)/\mathbb Q}(G_o)=t+o\).

For distinct offsets \(o,o'\), suppose a prime \(p\mid W_0\), \(p\equiv3\bmod4\), divides the norm of a comparison denominator \(G_o-\zeta G_{o'}\), where \(\zeta\in\{1,-1,i,-i\}\). Over \(\mathbb F_{p^2}\), a zero norm forces equality of the Gaussian elements. Taking their norms and using \(t\equiv-2\bmod p\) gives \(p\mid o-o'\). The same argument works with \(\overline{G_{o'}}\). Since \(|o-o'|\le29\) and the earlier literal order certificate excludes such small divisors of \(W_0\), these denominators cannot detect **any inert prime** of the residual. More generally, with fixed Gaussian scalars \(c,d\), the only possible inert support of a comparison between \(cG_o\) and \(dG_{o'}\) lies in
\[
N(c)(o-2)-N(d)(o'-2),
\]
provided this integer is nonzero. Equal normalized norms are outside that support argument.

### Exact check of the entire native family

The finite check also excludes split-prime hits and same-offset conjugation hits. Multiplying the four rotations gives the identity
\[
\prod_{\zeta^4=1}N(G_o-\zeta G_{o'})
=N(G_o^4-G_{o'}^4).
\]
Thus 81 orbit products cover all distinct-offset comparisons and all same-offset conjugate comparisons. The remaining same-offset rotations have norm \(2(t+o)\) or \(4(t+o)\), up to the fixed denominator-clearing scale, and are units modulo \(W_0\).

The replay uses the half-Pell coordinates \(Y_h,w\), with \(Y_h^2=1+250w^2\) and \(Z=2Y_hw\). For each orbit product, clear denominators by scaling the original Gaussian coordinates by 25. Reduce the product norm to \(A(w)+Y_h B(w)\). Any common divisor of that value and \(W_0\) divides the integer resultant
\[
\operatorname{Res}_w\!\left(
250[4w^2(1+250w^2)]^2+90[4w^2(1+250w^2)]+1,\;
A(w)^2-(1+250w^2)B(w)^2
\right).
\]
The Sylvester determinant identity gives this implication at full prime-power precision. For a resultant \(r\), reducing \(t+2\) modulo \(Dr\) and dividing by \(D\) gives \(W_0\bmod r\), so the gcd check never expands \(W_0\). All 81 gcds were one.

The included replay uses exact Python/SymPy resultants, verifies the nine norm identities and the boundary e=73, and checks the raw 2-primary collision.

This closes the native pair-comparison denominator family. It leaves other denominator constructions and the two-square status of \(W_0\) open.

## Equal-normalized scalar comparisons


**There are exactly seven distinct-offset pairs admitting equal normalization by constant Gaussian scalars. All seven canonical normalizations give only units on \(W_0\), including their rotations and conjugate comparisons.** For unrestricted rational rotations, there is an exact projective collision criterion. It can encode any *already specified* saturated divisor, but the criterion did not identify one on \(W_0\).

Put \(\delta_o=o-2\). Equal normalization of offsets \(i,j\) by nonzero scalars in \(\mathbb Q(i)\) is possible exactly when \(\delta_i/\delta_j\) is a positive rational Gaussian norm. Equivalently, the signs agree and the valuations at every prime \(3\bmod4\) have the same parity. Applied to the nine offsets, this gives the two nonsingleton classes
\[
\{0,1\},\qquad \{5,17,26,29\}.
\]
The singleton classes are \(13,16,18\). Canonical scalars \(\gamma_o\), in the displayed order in each nonsingleton class, are
\[
(1+i,1),\qquad (1,2+i,2+2i,3).
\]
For a pair \(i,j\), compare \(H=\gamma_jG_i\) with \(J=\gamma_iG_j\). Their norms agree modulo \(W_0\) and are units there. The new replay verifies that the **14** orbit products \(N(H^4-J^4)\) and \(N(H^4-\overline J^{\,4})\) are coprime to \(W_0\). This uses the fixed resultant calculation from the previous replay, with the new scalars inserted before taking fourth powers. It tests the canonical choices, not all scalar heights.

### Exact collision criterion for the unrestricted family

After removing a common Gaussian multiplier, any other rational equal normalization differs from a canonical comparison by a norm-one rational rotation. Write the rotation as \(V/\overline V\), with \(V=a+ib\) and \((a,b)\) primitive. For any \(p^h\mid W_0\), set \(H/J=x+iy\) in the Gaussian algebra modulo \(p^h\). The full-depth collision \(\overline V H-VJ=0\bmod p^h\) is equivalent to
\[
(x-1)a+yb=0,\qquad ya-(x+1)b=0\pmod{p^h}.
\]
Since \(x^2+y^2=1\), these equations give exactly one projective line. If \(x+1\) is a unit, it is \(b/a=y/(x+1)\). Otherwise \(x-1\) is a unit and the other chart applies. In particular, at an inert prime the norm of the difference sees twice its coefficient depth, up to truncation modulo the available prime power. An inert collision by itself does not give odd valuation in the target.

Conversely, **every saturated divisor \(A\mid W_0\)** can be encoded by this family once its prime-power support is supplied. Choose the collision line over each full power in \(A\), and a different nonisotropic line modulo each prime outside \(A\). Such a line exists for every odd prime at least 5: at most two lines are isotropic and at most one line is forbidden by the collision condition. CRT gives a common \((a,b)\), and dividing out its integer gcd preserves the choices because that gcd is coprime to \(W_0\). The coefficient gcd of \(\overline VH-VJ\) with \(W_0\) is then exactly \(A\). This explains the remaining arithmetic requirement. A useful construction must select a prime-dependent line pattern **without already knowing the desired support**.


The removed block `1319^2` is a boundary control, not a divisor of W0.
