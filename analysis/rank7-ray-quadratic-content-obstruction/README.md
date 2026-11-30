**The full ray quotient admits the square of the relative quartic character.** This leaves one exact extension test on the lower ray group’s order-four classes. I could not settle that test for literal \(C\). The same quadratic character does give a new literal exclusion: **every integer point on the anchor line must have nontrivial rational content in its correction at \(d\)**. This applies to the unrestricted line, including points without primitive Gaussian coordinates. **\(C\) remains UNKNOWN.**

### The quadratic lift and the remaining quartic test

Write \(G=G_M\), \(H=G_{M/53}\), and \(K=\ker(G\to H)\simeq\mathbb F_{53}^{\times}\), using the positive-norm scalar ray quotients from the preceding turn. On \(K\), let \(\chi(r)=r^{13}\) be the relative quartic character.

The literal \(M\) is a primitive Gaussian norm, so each \(p\mid M\) is \(1\bmod4\). Choose a quartic residue character \(\omega_p\) at each such prime and define, on ideals prime to \(2M\),
\[
\Psi(\mathfrak a)=\prod_{p^e\parallel M}
             \omega_p(N\mathfrak a)^e .
\]
This is **quadratic** on the ideal group. By reciprocity its square is \((M/N\mathfrak a)\), which is \(+1\): a split rational prime contributes a norm with symbol \(+1\), and an inert prime contributes an even exponent. A principal ray generator with scalar residue \(1\bmod M\) has norm \(1\bmod M\), so \(\Psi\) descends to \(G\). On a rational representative of \(K\) with residue \(r\bmod53\), the ideal norm contributes \(r^2\), giving
\[
\Psi|_K=(r/53)=\chi^2.
\]
In particular, the relative order-four element represented by \(23\bmod53\) is **not a square in \(G\)**, since \((23/53)=-1\).

The quartic character \(\chi\) extends to \(G\) with values in fourth roots of unity exactly when it is trivial on \(K\cap G^4\). Necessity is immediate. For sufficiency, descend to \(G/G^4\), where a character on a subgroup extends with values in fourth roots of unity. Equivalently, for \(h\in H[4]\), choose any lift \(g\) and test \(\chi(g^4)\). This is independent of the lift. If \(h\in H[2]\), then \(g^2\in K\), and
\[
\chi(g^4)=\Psi(g^2)=1.
\]
Thus the remaining obstruction is an exact character on **\(H[4]/H[2]\)**. It requires fourth-power relations for lifts of lower-ray classes of exact order four. The known relative kernel and unit rigidity do not settle those relations.

### A literal constraint on the correction ideal

For an integer point of the literal line, its normalized element \(\eta\) has norm \(Cd^2\), where \(d=(z-u)/1908\). Since \(\gcd(C,d)=1\), split the principal ideal into parts of norm \(C\) and \(d^2\). The second is \((c)\mathfrak b^2\) after stripping its common rational factors. The first, \(\mathfrak a_C\), may be one-sided or not. In either case, the quadratic character gives
\[
\Psi(\mathfrak a_C)=(u/M),\qquad
\Psi((c))=(c/M),\qquad
\Psi(\mathfrak b^2)=1.
\]
Here the first equality uses \(C\equiv u^2\bmod M\). On the whole ideal, \(Cd^2\equiv(ud)^2\bmod M\), so its character is \((ud/M)\). Therefore
\[
\boxed{(c/M)=(d/M).}
\]

For literal \(C\), the exact Jacobi values are
\[
(u/M)=-1,\qquad (d/M)=-1,\qquad (ud/M)=+1.
\]
Moreover, the normalization formulas identify \(c=\gcd(|V|,|d|)\). At a prime dividing \(d\), all scaling factors \(36,1908,M/53\) are units. The common content of the normalized coefficients is therefore the common content of \(V,B,d\), and the line equation makes every common divisor of \(V,d\) also divide \(B\). **Every integer point must therefore satisfy**
\[
\left(\frac{\gcd(|V|,|d|)}{M}\right)=-1.
\]
In particular, the entire branch \(\gcd(V,d)=1\) is impossible on **both** absolute ray orientations. This does not identify an odd inert factor of \(C\).

There is also an elementary check of the same restriction. After removing \(c\), a prime dividing \(d/c\) cannot be inert in the auxiliary real order: the reduced norm vanishes there but the two coefficients are not both zero. Hence each such prime has \((M/p)=1\). Reciprocity gives \((d/c\,/\,M)=1\), as required.

### Exact positive control

Take \(M=3869=53\cdot73\), \(u=-27126\), \(z=-6138\), and \(D=735823745\). These are genuine anchors:
\[
M=5^2+62^2,\qquad D-z^2=8101^2+25150^2.
\]
Here \(d=11\) and \((11/M)=-1\). The accepted element is
\[
\eta=11(27199+32\sqrt M),
\]
giving \(V=396,\ B=671616\), with \(c=\gcd(396,11)=11\). The target has the primitive representation \(27073^2+1696^2\). Thus the correction-content obstruction can exclude a full branch even when the target and the line both have genuine positive witnesses.

### Inline replay

Run `python3 -I -S -B verify.py`.

Verified output:

```text
literal -1 -1 -1 1
content control 735823745 11 -1 396 671616
```

The literal quartic extension still needs exact order-four ray relations downstairs. The new content condition is independently checkable on any proposed integer \(V\), without those relations or a factorization of \(C\).